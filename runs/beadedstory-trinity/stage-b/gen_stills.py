#!/usr/bin/env python3
"""Stage B — 4 character-led stills via gpt-image-2/edit, each against three anchors."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["FAL_KEY"]
MOOD = "https://v3b.fal.media/files/b/0aa49060/MmNVrhOZ6i8ySv7lcCxdH_db4xo6Jm.png"
SHEET = "https://v3b.fal.media/files/b/0aa49073/cyKIoPWirw7BbD1shRrwC_YRsOvx9V.png"
PROD = "https://v3b.fal.media/files/b/0aa49086/8mbdPEDR8VZ9n6vwq6ReI_product-anchor.png"

PREAMBLE = (
    "Three reference images are attached. IMAGE 1 is a 2x2 moodboard: use ONLY its "
    "BOTTOM-RIGHT panel for styling and light — warm brass-lamp interior, deep oxblood "
    "and antique-gold saree, mogra flowers pinned in the hair, dark warm wall. "
    "IMAGE 2 is the character sheet: the woman's face, bone structure, age, skin tone, "
    "eyebrows and hair must match her EXACTLY — same person in every frame. "
    "IMAGE 3 is the AUTHORITATIVE product photograph and overrides IMAGE 2 for the "
    "jewellery: the pendant is THREE interlocking gold rings, each pave-set with small "
    "white cubic zirconia running all the way around the band, on a fine gold cable "
    "chain. Render the pendant exactly as in IMAGE 3 — pave-set, not plain gold rings. "
    "Vertical 9:16 editorial campaign still, photographic. Single warm brass-lamp "
    "source from camera left, deep falloff into shadow. Natural skin texture with "
    "visible pores and slight facial asymmetry, a few flyaway hairs. "
    "No on-screen text, no logos, no lens flare, no orange-and-teal grade, "
    "no falling petals, no glossy plastic skin. "
)

PANELS = [
    ("E01", "Wide environmental portrait: she is seated beside a lit brass diya lamp "
            "against a dark warm wall, in an oxblood and antique-gold saree, looking "
            "slightly away from camera, calm and still. The necklace is worn and "
            "visible at the collarbone but is not yet the focus of the frame. Generous "
            "negative space above her head. Authored imperfection: a loose thread "
            "trailing from the saree pallu."),
    ("E02", "Extreme macro at the collarbone: the three pave-set rings resting against "
            "her skin, brass-lamp flame warmth crawling across the cubic zirconia and "
            "the gold. Her jaw and the edge of the saree are soft in the background but "
            "still legible as the same woman. Authored imperfection: visible skin "
            "texture and one stray hair lying across the chain."),
    ("E03", "Her hand rising to touch the pendant, a slight turn of the head toward the "
            "lamp, caught mid-gesture and unposed. Three-quarter framing from the chest "
            "up. Authored imperfection: slightly asymmetric drape of the pallu at the "
            "shoulder."),
    ("E04", "Final centered portrait: she is still and facing camera, the pendant "
            "centered at her collarbone, the brass lamp glowing out of focus behind "
            "her. Symmetric and resolved, composed to hold on a freeze. Authored "
            "imperfection: one flyaway hair catching the lamp light."),
]


def curl(args):
    return subprocess.run(args, capture_output=True, text=True, timeout=180).stdout


def run(panel):
    pid, body = panel
    payload = {
        "prompt": PREAMBLE + body,
        "image_urls": [MOOD, SHEET, PROD],
        "image_size": "portrait_16_9",
        "quality": "high",
        "num_images": 1,
        "output_format": "png",
    }
    out = curl(["curl", "-sS", "--max-time", "90", "-X", "POST",
                "https://queue.fal.run/openai/gpt-image-2/edit",
                "-H", f"Authorization: Key {KEY}",
                "-H", "Content-Type: application/json",
                "-d", json.dumps(payload)])
    try:
        rid = json.loads(out)["request_id"]
    except Exception:
        return pid, None, f"submit failed: {out[:200]}"
    for _ in range(60):
        st = curl(["curl", "-sS", "--max-time", "30",
                   f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}/status",
                   "-H", f"Authorization: Key {KEY}"])
        try:
            s = json.loads(st).get("status")
        except Exception:
            s = None
        if s == "COMPLETED":
            break
        time.sleep(6)
    res = curl(["curl", "-sS", "--max-time", "90",
                f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}",
                "-H", f"Authorization: Key {KEY}"])
    try:
        url = json.loads(res)["images"][0]["url"]
    except Exception:
        return pid, None, f"result failed: {res[:200]}"
    dest = f"{pid}.png"
    curl(["curl", "-sS", "--max-time", "120", "-o", dest, url])
    return pid, url, dest


with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run, PANELS))

for pid, url, note in results:
    print(pid, "|", note, "|", url or "FAILED")
json.dump({p: u for p, u, _ in results}, open("still_urls.json", "w"), indent=2)
