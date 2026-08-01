#!/usr/bin/env python3
"""Re-roll E01/E03/E04 with corrected product description + E02 as an in-context anchor."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["FAL_KEY"]
MOOD = "https://v3b.fal.media/files/b/0aa49060/MmNVrhOZ6i8ySv7lcCxdH_db4xo6Jm.png"
SHEET = "https://v3b.fal.media/files/b/0aa49073/cyKIoPWirw7BbD1shRrwC_YRsOvx9V.png"
PROD = "https://v3b.fal.media/files/b/0aa49086/8mbdPEDR8VZ9n6vwq6ReI_product-anchor.png"
E02 = "https://v3b.fal.media/files/b/0aa490a5/-AljRRP6-hqshsmkmqs3E_KPJAFFnO.png"

PRODUCT = (
    "THE PENDANT — render it exactly like IMAGE 3 and IMAGE 4, and ignore any other "
    "necklace shape: THREE small CHUNKY GOLD BAND-RINGS, each one a short thick tube "
    "roughly as deep as it is wide, like three miniature napkin rings. They are "
    "THREADED SIDE BY SIDE on a fine gold cable chain and overlap each other in a "
    "loose row. Each band carries a row of small round white cubic zirconia pave-set "
    "all the way around its outer circumference, catching light. "
    "They are NOT flat thin circles, NOT flat interlocking hoops lying in one plane, "
    "and NOT two rings — there are exactly THREE chunky three-dimensional bands with "
    "visible inner gold walls. "
)

PREAMBLE = (
    "Four reference images are attached. IMAGE 1 is a 2x2 moodboard: use ONLY its "
    "BOTTOM-RIGHT panel for styling and light — warm brass-lamp interior, deep oxblood "
    "and antique-gold saree, mogra flowers pinned in the hair, dark warm wall. "
    "IMAGE 2 is the character sheet: her face, bone structure, age, skin tone, eyebrows "
    "and hair must match EXACTLY. "
    "IMAGE 3 is the product photograph. "
    "IMAGE 4 is a previously approved frame from this same shoot showing the pendant "
    "rendered CORRECTLY in this exact lighting — match the jewellery to IMAGE 4. "
    + PRODUCT +
    "Vertical 9:16 editorial campaign still, photographic. Single warm brass-lamp source "
    "from camera left, deep falloff into shadow. Natural skin texture with visible pores "
    "and slight facial asymmetry, a few flyaway hairs. No on-screen text, no logos, no "
    "lens flare, no orange-and-teal grade, no falling petals, no glossy plastic skin. "
)

PANELS = [
    ("E01", "Wide environmental portrait: she is seated beside a lit brass diya lamp "
            "against a dark warm wall, in an oxblood and antique-gold saree, looking "
            "slightly away from camera, calm and still. The necklace is worn and clearly "
            "visible at the collarbone — the three chunky pave bands must be legible "
            "even at this distance — but is not yet the focus. Generous negative space "
            "above her head. Authored imperfection: a loose thread trailing from the "
            "saree pallu."),
    ("E03", "Her hand rising to touch the pendant, a slight turn of the head toward the "
            "lamp, caught mid-gesture and unposed. Three-quarter framing from the chest "
            "up. Her fingertips rest just beside the three chunky pave bands, which are "
            "clearly three-dimensional and catch the lamp light. Authored imperfection: "
            "slightly asymmetric drape of the pallu at the shoulder."),
    ("E04", "Final centered portrait: she is still and facing camera, the pendant "
            "centered at her collarbone with the three chunky pave bands clearly "
            "resolved, the brass lamp glowing out of focus behind her. Symmetric and "
            "composed to hold on a freeze. Authored imperfection: one flyaway hair "
            "catching the lamp light."),
]


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=200).stdout


def run(panel):
    pid, body = panel
    payload = {"prompt": PREAMBLE + body,
               "image_urls": [MOOD, SHEET, PROD, E02],
               "image_size": "portrait_16_9", "quality": "high",
               "num_images": 1, "output_format": "png"}
    out = curl(["curl", "-sS", "--max-time", "90", "-X", "POST",
                "https://queue.fal.run/openai/gpt-image-2/edit",
                "-H", f"Authorization: Key {KEY}",
                "-H", "Content-Type: application/json", "-d", json.dumps(payload)])
    try:
        rid = json.loads(out)["request_id"]
    except Exception:
        return pid, None
    for _ in range(60):
        st = curl(["curl", "-sS", "--max-time", "30",
                   f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}/status",
                   "-H", f"Authorization: Key {KEY}"])
        try:
            if json.loads(st).get("status") == "COMPLETED":
                break
        except Exception:
            pass
        time.sleep(6)
    res = curl(["curl", "-sS", "--max-time", "90",
                f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}",
                "-H", f"Authorization: Key {KEY}"])
    try:
        url = json.loads(res)["images"][0]["url"]
    except Exception:
        return pid, None
    curl(["curl", "-sS", "--max-time", "120", "-o", f"{pid}_v2.png", url])
    return pid, url


with ThreadPoolExecutor(max_workers=3) as ex:
    for pid, url in ex.map(run, PANELS):
        print(pid, "|", url or "FAILED")
