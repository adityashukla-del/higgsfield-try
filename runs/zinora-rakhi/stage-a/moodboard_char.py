#!/usr/bin/env python3
"""Stage A — foundation moodboard, 4 treatments in a 2x2 grid. quality: medium."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]

PROMPT = (
    "editorial campaign photography, 2026 luxury print vibe. "
    "4 DIFFERENT editorial treatments in a 2x2 grid. "
    "SLOW EDITORIAL mode: campaign stills register, restraint, negative space, "
    "single-source light. "
    "Subject: a young Indian woman wearing a gold-plated necklace set with ruby-red "
    "stones and small white pearl drops plus matching earrings, festive everyday Indian "
    "jewellery, quietly luxurious Raksha Bandhan gifting. "
    "Each quadrant is a DIFFERENT styling and lighting treatment of a woman wearing the "
    "set -- vary the wardrobe, the setting, the hair and the quality of daylight between "
    "quadrants. She is the subject in all four. "
    "Contemporary-minimal register, honest about the material: polished gold plating and "
    "bright cut stones, not heirloom uncut goldwork. Settings of lime plaster walls, raw "
    "cotton and chanderi drape, unglazed terracotta and plain daylight. Modern Indian "
    "wardrobe, not bridal costume. "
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
open("result.json", "w").write(res)
url = json.loads(res)["images"][0]["url"]
print("URL:", url)
curl(["curl", "-sS", "--max-time", "180", "-o", "moodboard.png", url])
