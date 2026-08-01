#!/usr/bin/env python3
"""adcreative Stage B — 5 new beat stills (A01 x3 hooks, A03 proof, A04 CTA), PARALLEL."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor

KEY = os.environ["FAL_KEY"]
MOOD = "https://v3b.fal.media/files/b/0aa4946c/loiY-cfedB4f7JeveD6f5_JxOR9qKC.png"
SHEET = "https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png"
PROD = "https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg"

PREAMBLE = (
    "Three reference images are attached. "

    "IMAGE 1 is a 2x2 moodboard: use its BOTTOM-RIGHT panel for styling and light -- warm "
    "late-afternoon sunlight, low and from camera left, honey coloured, long soft leaf "
    "shadows across a warm lime-plaster wall; she wears an ivory cotton kurta with small "
    "pale floral embroidery and a sheer ivory dupatta; hair loose and slightly wavy past "
    "the shoulders. Ignore the jewellery drawn in IMAGE 1. "

    "IMAGE 2 is the character sheet, AUTHORITATIVE FOR THE PERSON ONLY: Indian woman, late "
    "twenties, warm medium-brown skin, oval face with softly squared jaw, straight nose "
    "with slightly rounded tip, full unarched dark brows set close to the eye, dark brown "
    "eyes with the left fractionally lower, a small mole on the right cheek, unglossed "
    "lips. Her face, bone structure, age and skin tone must match EXACTLY. She wears no "
    "jewellery in IMAGE 2 -- deliberate; take only her identity from it. "

    "IMAGE 3 is the AUTHORITATIVE PRODUCT PHOTOGRAPH and overrides everything else for the "
    "jewellery. By construction: a FINE gold-plated chain, no wider than a shoelace, of "
    "small oval gold links alternating with tiny round white pearls and small pale "
    "bezel-set stones. At its centre ONE round flat medallion about the width of a "
    "thumbnail, densely set with many small deep ruby-red stones in concentric rings "
    "around a single larger ruby-red teardrop stone, scalloped gold edge, and ONE white "
    "pearl drop hanging beneath. Matching earrings: a small ruby-red cluster with ONE "
    "white pearl drop below. Gold-plated brass, bright-cut synthetic ruby-red stones, faux "
    "pearls -- honest costume jewellery, bright and clean. NOT a wide ruby collar, NOT a "
    "row of large rubies across the neckline, NOT kundan, NOT uncut polki. A slim chain "
    "with one round red medallion. "

    "CONTEXT: a Raksha Bandhan gifting advertisement. Where a brother appears he is HANDS "
    "AND FOREARM ONLY, cropped at the elbow, sleeve of a plain warm-white cotton kurta. "
    "HIS FACE IS NEVER IN FRAME. She is the only person whose face is seen. "

    "Vertical 9:16 advertising still, photographic realism -- a real photograph of real "
    "people, documentary quality. Single warm late-afternoon sun from camera left, "
    "consistent, no second source. Natural skin texture with visible pores and slight "
    "facial asymmetry, a few flyaway hairs, unretouched. "
    "COMPOSITION FOR A FEED PLACEMENT: keep the subject and all important detail within "
    "the central band -- leave the top 14 percent and the bottom 20 percent of the frame "
    "visually quiet and free of anything important, for platform overlays. "
    "No on-screen text, no captions, no logos, no watermarks, no price, no graphics. No "
    "lens flare, no orange-and-teal grade, no glossy plastic skin, no bokeh balls, no "
    "falling petals, no marigolds, no diyas. "
)

PANELS = [
    ("A01_v1_problem",
     "HOOK — PROBLEM STATED VISUALLY. A man's hands and forearm only, in a warm-white "
     "cotton sleeve, hovering indecisively over a row of identical boxed sweet packets on "
     "a shop shelf, not picking one up. Shot from his point of view looking down. Warm "
     "afternoon light. No face anywhere in frame. The hesitation is the whole image, and "
     "it is fully legible in the first frame. Authored imperfection: one packet sits "
     "crooked and out of line with the rest."),
    ("A01_v2_face",
     "HOOK — FACE AND REACTION. Tight on her face, already mid-delight at full strength "
     "the instant the frame opens: eyes widening, a real open smile breaking, looking just "
     "off camera at someone. Head and shoulders, warm plaster behind. She is NOT building "
     "up to the expression, she is already in it. She wears the necklace but it is not the "
     "subject here -- her reaction is. Authored imperfection: one flyaway hair across her "
     "cheek and visible skin texture."),
    ("A01_v3_offer",
     "HOOK — OFFER, PRODUCT FORWARD. The small kraft gift box caught at the instant it "
     "opens, the necklace inside snapping into the low afternoon sun, the ruby-red "
     "medallion and its pearl drop flaring bright against the cream cotton pad. Hands at "
     "the edges of frame only. Product large, central and immediately legible. Authored "
     "imperfection: a faint scuff on the box lid."),
    ("A03_proof",
     "PROOF-IN-USE. Close on the necklace worn at her collarbone, shot near enough to read "
     "the finish: bezel edges even and bright, the concentric rings of ruby-red stones "
     "crisp, the pearl drop hanging true, the medallion reading substantial and "
     "well-made rather than thin or flimsy. Her chin, mouth and eyes are soft but clearly "
     "legible above it and she is plainly pleased. The piece must look considered and "
     "good quality up close. Authored imperfection: visible pores and one stray hair "
     "lying across the chain."),
    ("A04_cta",
     "CTA END CARD. The necklace and its matching earrings alone, no person, laid clean "
     "and symmetric on the raw cotton cloth against the warm lime-plaster wall, low "
     "afternoon sun and a soft leaf shadow. Product held in the upper-middle of the frame "
     "with a GENEROUS EMPTY LOWER THIRD of plain cotton cloth for an offer lockup. "
     "Composed to hold on a freeze. Authored imperfection: the cotton cloth creased "
     "unevenly at one edge."),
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
    curl(["curl", "-sS", "--max-time", "180", "-o", f"{pid}.png", url])
    return pid, url, "ok"


with ThreadPoolExecutor(max_workers=5) as ex:
    results = list(ex.map(run, PANELS))
for pid, url, note in results:
    print(pid, "|", note, "|", url or "FAILED")
json.dump({p: u for p, u, _ in results}, open("still_urls.json", "w"), indent=2)
