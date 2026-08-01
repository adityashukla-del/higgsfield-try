#!/usr/bin/env python3
"""Character sheet — one generation, three shots, studio ground, NO product."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]

PROMPT = (
    "A character reference sheet: ONE woman, THREE shots of the SAME person laid out "
    "side by side in a plain photographic studio on neutral light-grey seamless "
    "background with flat, even, shadowless lighting. "
    "LEFT SHOT: tight portrait, shoulders up, facing camera, neutral relaxed expression. "
    "CENTER SHOT: full length head to toe, standing front-on, arms relaxed at her sides. "
    "RIGHT SHOT: full length head to toe from directly behind, showing the nape of the "
    "neck, the shoulder line and how her hair falls. "
    "THE PERSON: an Indian woman, late twenties, warm medium-brown skin, oval face with "
    "a softly squared jaw, straight nose with a slightly rounded tip, full but not "
    "arched dark brows set close to the eye, dark brown eyes, a small natural "
    "asymmetry with the left eye fractionally lower than the right, unglossed lips. "
    "Black hair, past shoulder length, thick and slightly wavy, pulled into a low loose "
    "bun at the nape with a few flyaways escaping at the temples. "
    "Photographic realism, real photograph of a real person, natural documentary "
    "portrait quality. Visible skin texture, open pores, faint under-eye shadow, a "
    "small mole on the right cheek, minimal barely-there makeup. Not a rendering, not "
    "airbrushed, not glossy, not symmetrical, not a beauty retouch. "
    "WARDROBE: plain unadorned oatmeal cotton kurta and trousers, no pattern, no "
    "embroidery. "
    "SHE WEARS NO JEWELLERY OF ANY KIND. Bare neck, bare ears, bare wrists, bare "
    "fingers. No necklace, no earrings, no bangles, no rings, no nose stud, no bindi. "
    "No text, no labels, no logos, no watermarks, no lens flare, no orange-and-teal "
    "grade."
)

payload = {"prompt": PROMPT, "image_size": "landscape_16_9", "quality": "high",
           "num_images": 1, "output_format": "png"}


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=250).stdout


out = curl(["curl", "-sS", "--max-time", "90", "-X", "POST",
            "https://queue.fal.run/openai/gpt-image-2",
            "-H", f"Authorization: Key {KEY}", "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)])
rid = json.loads(out)["request_id"]
base = "https://queue.fal.run/openai/gpt-image-2"
for _ in range(100):
    st = curl(["curl", "-sS", "--max-time", "30", f"{base}/requests/{rid}/status",
               "-H", f"Authorization: Key {KEY}"])
    try:
        s = json.loads(st).get("status")
    except Exception:
        s = None
    if s == "COMPLETED":
        break
    time.sleep(6)
res = curl(["curl", "-sS", "--max-time", "90", f"{base}/requests/{rid}",
            "-H", f"Authorization: Key {KEY}"])
open("result.json", "w").write(res)
url = json.loads(res)["images"][0]["url"]
print("SHEET:", url)
open("sheet_url.txt", "w").write(url)
curl(["curl", "-sS", "--max-time", "180", "-o", "character-sheet.png", url])
