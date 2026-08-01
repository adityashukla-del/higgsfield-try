#!/usr/bin/env python3
"""Stage B — 4 character-led stills via gpt-image-2/edit, three anchors, in PARALLEL."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["FAL_KEY"]
MOOD = "https://v3b.fal.media/files/b/0aa49404/AoYK5sqNngAMc31ja_3Ia_3HBL9tYR.png"
SHEET = "https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png"
PROD = "https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg"

PREAMBLE = (
    "Three reference images are attached. "

    "IMAGE 1 is a 2x2 moodboard: use ONLY its BOTTOM-RIGHT panel for styling and light "
    "-- pale lime-plaster wall, a sage-olive chanderi drape over a warm bone blouse, "
    "hair in a low loose bun, soft single-source north-window daylight from camera left "
    "with gentle falloff to the right. "

    "IMAGE 2 is the character sheet and is AUTHORITATIVE FOR THE PERSON ONLY. The same "
    "woman appears in every frame: Indian, late twenties, warm medium-brown skin, oval "
    "face with a softly squared jaw, straight nose with a slightly rounded tip, full "
    "unarched dark brows set close to the eye, dark brown eyes with the left fractionally "
    "lower than the right, a small mole on the right cheek, unglossed lips, thick "
    "slightly wavy black hair in a low loose bun with flyaways at the temples. Her face, "
    "bone structure, age, skin tone and hair must match her EXACTLY. She wears no "
    "jewellery in IMAGE 2 -- that is deliberate; take only her identity from it. "

    "IMAGE 3 is the AUTHORITATIVE PRODUCT PHOTOGRAPH and overrides everything else for "
    "the jewellery. Describe it by construction, not by name: a FINE gold-plated chain, "
    "no wider than a shoelace, made of small oval gold links alternating with tiny round "
    "white pearls and small pale bezel-set stones, sitting high and light on the "
    "collarbone. At its centre hangs ONE round flat medallion about the width of a "
    "thumbnail, densely set with many small deep ruby-red stones arranged in concentric "
    "rings around a single larger ruby-red teardrop stone at its middle, with a scalloped "
    "gold edge. ONE single white pearl drop hangs from the bottom of that medallion. "
    "The matching earrings are a small cluster of ruby-red stones with ONE white pearl "
    "drop below each. Gold-plated brass with bright-cut synthetic ruby-red stones and "
    "faux pearls -- honest costume jewellery, bright and clean, NOT heavy heirloom "
    "goldwork. It is NOT a wide ruby collar, NOT a row of large rubies across the whole "
    "neckline, NOT kundan, NOT uncut polki. A slim chain with one round red medallion. "

    "Vertical 9:16 editorial campaign still, photographic realism -- a real photograph of "
    "a real person, documentary portrait quality. Single soft north-window daylight from "
    "camera left, consistent falloff, no second source. Natural skin texture with visible "
    "pores and slight facial asymmetry, a few flyaway hairs, unretouched. "
    "No on-screen text, no captions, no logos, no watermarks, no price. No lens flare, "
    "no orange-and-teal grade, no glossy plastic skin, no bokeh balls, no falling petals, "
    "no marigolds, no diyas. "
)

PANELS = [
    ("E01", "CHARACTER ESTABLISH. Wide environmental portrait: she stands three-quarters "
            "turned away from camera beside a pale lime-plaster wall, sage-olive chanderi "
            "drape over a warm bone blouse, looking down and away, calm and still. The "
            "necklace is worn and visible at the collarbone but is not yet the subject of "
            "the frame. Generous negative space above and to the right of her head. On a "
            "narrow plaster ledge behind her, well out of focus, a small red-and-gold "
            "cotton rakhi thread coiled on an unglazed terracotta dish. Authored "
            "imperfection: a loose thread trailing from the edge of the chanderi drape."),
    ("E02", "MACRO AGAINST SKIN. Extreme macro at her collarbone: the round ruby-red "
            "medallion and its single pearl drop resting against her skin, the fine chain "
            "running away to either side, window daylight sliding across the bright-cut "
            "red stones and picking out the scalloped gold edge. Her jaw and the sage "
            "drape are soft in the background but still legible as the same woman. "
            "Authored imperfection: visible skin texture and open pores, one stray hair "
            "lying across the chain."),
    ("E03", "GESTURE. Her hand rises to rest two fingers on the medallion and her head "
            "turns gently toward the window light, caught mid-movement and unposed, not "
            "smiling. Framed from the chest up, three-quarter. Her short unpainted "
            "fingernails and the tendons of the hand are clearly visible. Authored "
            "imperfection: the chanderi drape has slipped slightly asymmetric at the "
            "shoulder."),
    ("E04", "FINAL PORTRAIT. She is still and facing camera, chin level, the round "
            "ruby-red medallion centered exactly at the hollow of her collarbone, the "
            "plaster wall clean and empty behind her. Symmetric and resolved, composed to "
            "hold on a freeze. Authored imperfection: one flyaway hair catching the "
            "window light at her temple."),
]


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=300).stdout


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
    out = curl(["curl", "-sS", "--max-time", "120", "-X", "POST",
                "https://queue.fal.run/openai/gpt-image-2/edit",
                "-H", f"Authorization: Key {KEY}",
                "-H", "Content-Type: application/json",
                "-d", json.dumps(payload)])
    try:
        rid = json.loads(out)["request_id"]
    except Exception:
        return pid, None, f"submit failed: {out[:200]}"
    for _ in range(100):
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
    res = curl(["curl", "-sS", "--max-time", "120",
                f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}",
                "-H", f"Authorization: Key {KEY}"])
    try:
        url = json.loads(res)["images"][0]["url"]
    except Exception:
        return pid, None, f"result failed: {res[:200]}"
    curl(["curl", "-sS", "--max-time", "180", "-o", f"{pid}.png", url])
    return pid, url, "ok"


with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run, PANELS))

for pid, url, note in results:
    print(pid, "|", note, "|", url or "FAILED")
json.dump({p: u for p, u, _ in results}, open("still_urls.json", "w"), indent=2)
