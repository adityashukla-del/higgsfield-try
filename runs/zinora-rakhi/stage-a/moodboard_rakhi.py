#!/usr/bin/env python3
"""Stage A — foundation moodboard, 4 treatments in a 2x2 grid. quality: medium."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]

PROMPT = (
    "editorial campaign photography, 2026 luxury print vibe. "
    "4 DIFFERENT editorial treatments in a 2x2 grid. "
    "SLOW EDITORIAL mode with human warmth: campaign stills register, restraint, "
    "negative space, single-source light, but genuine affection in the moment. "
    "Subject: an Indian Raksha Bandhan gifting moment -- a brother giving his sister a "
    "small jewellery gift box, her tying a red-and-gold rakhi thread on his wrist, her "
    "wearing a gold-plated necklace with ruby-red stones and a pearl drop. "
    "In every quadrant the brother is HANDS AND FOREARM ONLY, cropped, never his face. "
    "She is the only person whose face is seen. Each quadrant is a different beat and a "
    "different framing of the same warm afternoon: the box offered, the box opened, the "
    "rakhi being tied, her smiling as she wears it. "
    "Warm late-afternoon sunlight, low and from camera left, honey coloured, long soft "
    "shadows across a lime-plaster wall and a raw cotton cloth. "
    "Contemporary-minimal register, honest about the material: polished gold plating and "
    "bright cut stones, not heirloom uncut goldwork. Modern Indian wardrobe, not bridal "
    "costume. Real warmth, a real smile, unposed. "
    "Natural skin texture with visible pores and slight facial asymmetry. "
    "No text, no logos, no lens flare, no orange-and-teal grade, no falling petals, "
    "no marigold-and-diya shorthand, no glossy plastic surfaces."
)

payload = {
    "prompt": PROMPT,
    "image_size": "landscape_4_3",
    "quality": "medium",
    "num_images": 1,
    "output_format": "png",
}


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=200).stdout


out = curl(["curl", "-sS", "--max-time", "90", "-X", "POST",
            "https://queue.fal.run/openai/gpt-image-2",
            "-H", f"Authorization: Key {KEY}", "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)])
print("submit:", out[:300])
rid = json.loads(out)["request_id"]
base = "https://queue.fal.run/openai/gpt-image-2"
for i in range(80):
    st = curl(["curl", "-sS", "--max-time", "30", f"{base}/requests/{rid}/status",
               "-H", f"Authorization: Key {KEY}"])
    try:
        s = json.loads(st).get("status")
    except Exception:
        s = st[:120]
    if s == "COMPLETED":
        break
    time.sleep(6)
res = curl(["curl", "-sS", "--max-time", "90", f"{base}/requests/{rid}",
            "-H", f"Authorization: Key {KEY}"])
open("result_rakhi.json", "w").write(res)
url = json.loads(res)["images"][0]["url"]
print("URL:", url)
curl(["curl", "-sS", "--max-time", "180", "-o", "moodboard_rakhi.png", url])
