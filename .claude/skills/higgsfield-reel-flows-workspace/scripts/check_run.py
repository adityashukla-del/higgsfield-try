#!/usr/bin/env python3
"""Structural checker for higgsfield-reel-flows run JSON.

Walks a run.json (schema-tolerant — agents nest things differently) and checks the
mechanically verifiable assertions. Reusable across iterations.

    python check_run.py <run.json> --flow editorial|highmd [--reply reply.md]
"""
import argparse
import json
import re
import sys

EDITORIAL_MOVES = {
    "SLOW PUSH-IN", "CREEPING MACRO DRIFT", "RACK-FOCUS REVEAL",
    "LATERAL DOLLY GLIDE", "TILT-DOWN SETTLE", "PARALLAX ORBIT",
    "BREATH HOLD", "SKIN-GRAZE TRACK", "tail freeze",
}
HIGHMD_MOVES = {
    "CRASH-OUT REVEAL", "VERTIGO PULL", "DROP-DIVE PAST",
    "HYPERKINETIC ORBITAL SWEEP", "MATCH-FRAME SWING", "SHATTER PUSH-THROUGH",
    "WHIP-PAN SMEAR", "micro-stutter settle", "tail freeze",
}
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")

SPEC = {
    "editorial": dict(panels=4, seconds=10.0, transitions=3,
                      own=EDITORIAL_MOVES, foreign=HIGHMD_MOVES,
                      text_on={1, 3}, res="720p", aspect="9:16"),
    "highmd": dict(panels=6, seconds=15.0, transitions=5,
                   own=HIGHMD_MOVES, foreign=EDITORIAL_MOVES,
                   text_on={1, 3, 5}, res="1080p", aspect="16:9"),
}


def walk(node):
    yield node
    if isinstance(node, dict):
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def find_panels(doc):
    """A panel list is any list whose members carry both 'camera' and 'time'."""
    best = []
    for node in walk(doc):
        if isinstance(node, list) and len(node) > len(best):
            if node and all(isinstance(m, dict) and "camera" in m and "time" in m
                            for m in node):
                best = node
    return best


def find_transitions(doc):
    for node in walk(doc):
        if isinstance(node, list) and node and all(isinstance(m, str) for m in node):
            if sum(1 for m in node if "→" in m or "->" in m) >= 2:
                return node
    return []


def find_palette(doc):
    for node in walk(doc):
        if isinstance(node, list) and node and all(
                isinstance(m, str) and HEX.match(m.strip()) for m in node):
            return node
    return []


def moves_in(camera_str, vocab):
    return {m for m in vocab if m.lower() in camera_str.lower()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--flow", required=True, choices=list(SPEC))
    ap.add_argument("--reply")
    a = ap.parse_args()
    spec = SPEC[a.flow]

    try:
        doc = json.load(open(a.run))
    except Exception as e:
        print(json.dumps({"error": f"unparseable run.json: {e}"}, indent=2))
        return 1

    blob = json.dumps(doc).lower()
    reply = open(a.reply).read().lower() if a.reply else ""
    both = blob + "\n" + reply

    panels = find_panels(doc)
    transitions = find_transitions(doc)
    palette = find_palette(doc)
    r = []

    def check(text, passed, evidence):
        r.append({"text": text, "passed": bool(passed), "evidence": str(evidence)[:400]})

    # routing
    want = "editorial-flow" if a.flow == "editorial" else "highmd-flow"
    other = "highmd-flow" if a.flow == "editorial" else "editorial-flow"
    check(f"Routes to {want}", want in blob and blob.count(want) >= blob.count(other),
          f"{want}x{blob.count(want)} vs {other}x{blob.count(other)}")

    # duration
    durs = {n["duration"] for n in walk(doc)
            if isinstance(n, dict) and isinstance(n.get("duration"), (int, float))}
    check(f"Duration is {spec['seconds']:g}s", spec["seconds"] in durs, f"found {durs or 'none'}")

    # panel count + contiguity
    check(f"Exactly {spec['panels']} panels", len(panels) == spec["panels"], f"{len(panels)} panels")
    step = spec["seconds"] / spec["panels"]
    times, ok_contig = [], len(panels) == spec["panels"]
    for i, p in enumerate(panels):
        nums = [float(x) for x in re.findall(r"\d+\.?\d*", str(p.get("time", "")))]
        times.append(nums)
        if len(nums) != 2 or abs(nums[0] - i * step) > 0.01 or abs(nums[1] - (i + 1) * step) > 0.01:
            ok_contig = False
    check(f"Panels contiguous at {step:g}s each", ok_contig, times)

    check(f"Exactly {spec['transitions']} transitions",
          len(transitions) == spec["transitions"], f"{len(transitions)}: {transitions}")

    if a.flow == "highmd":
        check("All transitions DRAMATIC-prefixed and each type used once",
              len(transitions) == 5 and all("DRAMATIC" in t for t in transitions)
              and len({t.split("(")[0].strip() for t in transitions}) == 5, transitions)

    check("palette_lock has exactly 3 hexes", len(palette) == 3, palette)

    # vocabulary purity
    cams = [str(p.get("camera", "")) for p in panels]
    foreign = sorted(set().union(*[moves_in(c, spec["foreign"]) for c in cams])
                     - spec["own"]) if cams else []
    check("No foreign camera moves leak in from the sibling flow", not foreign,
          f"leaked: {foreign}" if foreign else "clean")
    unknown = [c for c in cams if not moves_in(c, spec["own"])]
    check("Every panel's camera uses the flow's closed vocabulary", not unknown,
          f"unrecognised: {unknown}" if unknown else "all recognised")

    # chaining: panel i's trailing move reappears as some later panel's leading move
    chained = 0
    for i, c in enumerate(cams[:-1]):
        parts = re.split(r"→|->", c)
        if len(parts) < 2:
            continue
        tail = parts[-1].strip().lower()
        core = tail.split(",")[0].strip()
        if core and any(core in re.split(r"→|->", later)[0].strip().lower()
                        or re.split(r"→|->", later)[0].strip().lower() in core
                        for later in cams[i + 1:]):
            chained += 1
    # Real rule (measured off the keyboard reel): dense reuse of a small vocabulary,
    # plus 2-3 true handoffs — NOT a handoff at every seam.
    slots = [s.strip() for c in cams for s in re.split(r"→|->", c) if s.strip()]
    distinct = len(set(slots))
    check("Camera vocabulary reused densely (distinct moves ≤ 0.75 × slots)",
          slots and distinct <= 0.75 * len(slots),
          f"{distinct} distinct across {len(slots)} slots")
    check("At least two seams are true handoffs (trailing move leads a later panel)",
          chained >= (2 if len(cams) >= 6 else 1),
          f"{chained}/{max(0,len(cams)-1)} seams hand off")

    # text cadence
    texted = {i + 1 for i, p in enumerate(panels) if p.get("text")}
    check(f"On-screen text on panels {sorted(spec['text_on'])} only",
          texted == spec["text_on"], f"text on {sorted(texted)}")

    # audio bans
    check("Audio brief carries explicit bans",
          any(k in blob for k in ["no music", "no voiceover", "no percussion"]),
          "found ban language" if "no " in blob else "none")

    # flow-specific
    if a.flow == "editorial":
        check("720p and 9:16 delivery", "720p" in blob and "9:16" in blob,
              f"720p={'720p' in blob} 9:16={'9:16' in blob}")
        check("Stage B emits per-panel stills used as Stage C references",
              ("still" in blob and "referen" in blob),
              "stills+references present" if "still" in blob else "missing stills")
        refs = [n for n in walk(doc) if isinstance(n, list) and n
                and all(isinstance(m, dict) and "role" in m for m in n)]
        check("Four role-tagged references passed to Stage C",
              any(len(x) >= 4 for x in refs), f"ref lists: {[len(x) for x in refs]}")
        check("HR-3b, HR-7 and HR-8 applied",
              all(h in blob for h in ["hr-3b", "hr-7", "hr-8"]),
              [h for h in ["hr-3b", "hr-7", "hr-8"] if h not in blob] or "all present")
        check("Cost split into credits and USD",
              "usd" in blob or "$" in both, "usd/$ present" if "usd" in blob else "no usd")
        check("Uses specific Indian material vocabulary",
              sum(k in both for k in ["kundan", "polki", "jadau", "meenakari", "banarasi",
                                      "chanderi", "khadi", "jaali", "temple gold",
                                      "chandbali", "lime plaster"]) >= 3,
              [k for k in ["kundan", "polki", "jadau", "meenakari", "banarasi", "chanderi",
                           "khadi", "jaali", "chandbali", "lime plaster"] if k in both])
    else:
        check("States the 284-credit total before committing", "284" in both, "284 present" if "284" in both else "missing")
        check("Waits for a human pick on the Stage A quadrant",
              any(k in reply for k in ["pick", "choose", "which quadrant", "your call", "approve"]),
              "pick language present" if reply else "no reply file")

    passed = sum(x["passed"] for x in r)
    print(json.dumps({"flow": a.flow, "passed": passed, "total": len(r),
                      "expectations": r}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
