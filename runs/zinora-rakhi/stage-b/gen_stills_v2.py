#!/usr/bin/env python3
"""Stage B v2 — Rakhi gifting narrative. 4 stills via /edit, three anchors, PARALLEL."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["FAL_KEY"]
MOOD = "https://v3b.fal.media/files/b/0aa4946c/loiY-cfedB4f7JeveD6f5_JxOR9qKC.png"
SHEET = "https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png"
PROD = "https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg"

PREAMBLE = (
    "Three reference images are attached. "

    "IMAGE 1 is a 2x2 moodboard: use its BOTTOM-RIGHT panel for styling and light -- "
    "warm late-afternoon sunlight, low and from camera left, honey coloured, long soft "
    "leaf shadows falling across a warm lime-plaster wall; she wears an ivory cotton "
    "kurta with small pale floral embroidery and a sheer ivory dupatta; hair worn loose "
    "and slightly wavy past the shoulders. Ignore the jewellery drawn in IMAGE 1. "

    "IMAGE 2 is the character sheet and is AUTHORITATIVE FOR THE PERSON ONLY. The same "
    "woman appears in every frame: Indian, late twenties, warm medium-brown skin, oval "
    "face with a softly squared jaw, straight nose with a slightly rounded tip, full "
    "unarched dark brows set close to the eye, dark brown eyes with the left fractionally "
    "lower than the right, a small mole on the right cheek, unglossed lips. Her face, "
    "bone structure, age and skin tone must match her EXACTLY. She wears no jewellery in "
    "IMAGE 2 -- that is deliberate; take only her identity from it, not her hair, "
    "wardrobe or expression. "

    "IMAGE 3 is the AUTHORITATIVE PRODUCT PHOTOGRAPH and overrides everything else for "
    "the jewellery. By construction: a FINE gold-plated chain, no wider than a shoelace, "
    "of small oval gold links alternating with tiny round white pearls and small pale "
    "bezel-set stones. At its centre ONE round flat medallion about the width of a "
    "thumbnail, densely set with many small deep ruby-red stones in concentric rings "
    "around a single larger ruby-red teardrop stone, scalloped gold edge, and ONE white "
    "pearl drop hanging beneath it. Matching earrings: a small ruby-red cluster with ONE "
    "white pearl drop below. Gold-plated brass, bright-cut synthetic ruby-red stones, "
    "faux pearls -- honest costume jewellery, bright and clean. It is NOT a wide ruby "
    "collar, NOT a row of large rubies across the neckline, NOT kundan, NOT uncut polki. "
    "A slim chain with one round red medallion. "

    "THE SCENE is a Raksha Bandhan afternoon: a brother giving his sister this necklace. "
    "The brother is present as HANDS AND FOREARM ONLY -- cropped at the elbow, sleeve of "
    "a plain warm-white cotton kurta, a man's hands, slightly larger and squarer than "
    "hers. HIS FACE IS NEVER IN FRAME, not even partly, not blurred in the background. "
    "She is the only person whose face is seen. Warm, unforced affection between them. "

    "Vertical 9:16 editorial campaign still, photographic realism -- a real photograph of "
    "real people, documentary quality. Single warm late-afternoon sun source from camera "
    "left, consistent in every frame, no second source. Natural skin texture with visible "
    "pores and slight facial asymmetry, a few flyaway hairs, unretouched. "
    "No on-screen text, no captions, no logos, no watermarks, no price. No lens flare, "
    "no orange-and-teal grade, no glossy plastic skin, no bokeh balls, no falling petals, "
    "no marigolds, no diyas. "
)

PANELS = [
    ("E01", "THE OFFER. Wide, warm establishing frame: the brother's hands and forearm "
            "enter from the left holding out a small plain kraft-brown jewellery box "
            "across a raw cotton cloth. She sits to the right in the honey afternoon "
            "light, beginning to reach for it, her face lit and openly delighted, a "
            "small unguarded smile starting. Generous negative space and long leaf "
            "shadows on the plaster wall above them. A red-and-gold cotton rakhi thread "
            "lies coiled on the cloth between them. Authored imperfection: the cotton "
            "cloth is rumpled and creased unevenly."),
    ("E02", "THE OPENING -- EXTREME MACRO. Close on the opened box in her hands: the "
            "necklace lying on its cream cotton pad, the round ruby-red medallion and its "
            "single pearl drop catching the low afternoon sun, the fine chain coiled "
            "beside it. Her fingertips are at the edge of the frame; the brother's "
            "fingers steady the underside of the box. Warm light rakes across the "
            "bright-cut red stones. No face in this frame. Authored imperfection: a "
            "faint scuff on the box lid and one thread lifting from the cotton pad."),
    ("E03", "THE EXCHANGE. She is now wearing the necklace, and she leans in to tie the "
            "red-and-gold rakhi thread around her brother's wrist -- her hands working "
            "the knot, his forearm held out steady, sleeve pushed back. She is looking "
            "down at the knot, smiling to herself, caught mid-movement and unposed. The "
            "necklace sits clearly visible at her collarbone. Framed from the chest up, "
            "both pairs of hands in frame, his face out of frame entirely. Authored "
            "imperfection: the dupatta has slipped off one shoulder and hangs asymmetric."),
    ("E04", "THE RESOLVE. Final portrait, close: she is turned slightly toward the "
            "afternoon window, one hand resting lightly at the medallion, looking just "
            "off camera toward her brother with a real, warm, open smile that reaches her "
            "eyes -- happy, not posed. The ruby-red medallion sits centered at the hollow "
            "of her collarbone. Clean warm plaster behind her with a soft leaf shadow. "
            "Composed to hold on a freeze. Authored imperfection: one flyaway hair "
            "catching the sun at her temple."),
]


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=300).stdout


def run(panel):
    pid, body = panel
    payload = {"prompt": PREAMBLE + body, "image_urls": [MOOD, SHEET, PROD],
               "image_size": "portrait_16_9", "quality": "high",
               "num_images": 1, "output_format": "png"}
    out = curl(["curl", "-sS", "--max-time", "120", "-X", "POST",
                "https://queue.fal.run/openai/gpt-image-2/edit",
                "-H", f"Authorization: Key {KEY}",
                "-H", "Content-Type: application/json", "-d", json.dumps(payload)])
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
    curl(["curl", "-sS", "--max-time", "180", "-o", f"{pid}_v2.png", url])
    return pid, url, "ok"


with ThreadPoolExecutor(max_workers=4) as ex:
    results = list(ex.map(run, PANELS))
for pid, url, note in results:
    print(pid, "|", note, "|", url or "FAILED")
json.dump({p: u for p, u, _ in results}, open("still_urls_v2.json", "w"), indent=2)
