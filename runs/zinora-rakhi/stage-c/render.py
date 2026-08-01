#!/usr/bin/env python3
"""Stage C — Omni Flash reference-to-video, 10s / 9:16, six refs, ONE variant."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]
REFS = [
    "https://v3b.fal.media/files/b/0aa4942a/qEC3cwAYdfyXp3a8q29Ln_IE51M8Qq.png",  # 0 E01
    "https://v3b.fal.media/files/b/0aa4941a/XPAgvcYfay--s86uhN62y_tV172JIw.png",  # 1 E02
    "https://v3b.fal.media/files/b/0aa4941a/z1Pof1zulqhBHPS1h9-6r_rwpnBmIw.png",  # 2 E03
    "https://v3b.fal.media/files/b/0aa4942a/IEWyOMYM3rHo5Vr6A6vJT_PuwmYtFo.png",  # 3 E04
    "https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png",  # 4 sheet
    "https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg",   # 5 product
]

PROMPT = (
    "A 10-second vertical editorial jewellery film in four shots of 2.5 seconds each. "
    "Slow-cinema restraint throughout: unhurried, quiet, campaign-stills register. "
    "One soft north-window daylight source from camera left falling on a pale "
    "lime-plaster wall, gentle falloff to the right, identical in every shot. "

    "The same woman appears in every shot -- her face, bone structure, skin tone, brows, "
    "the small mole on her right cheek and her low loose bun are locked to "
    "<IMAGE_REF_4> and must not change between shots. She wears a sage-olive chanderi "
    "drape over a warm bone blouse in every shot. "

    "The jewellery is locked to <IMAGE_REF_5>: a FINE gold-plated chain of small oval "
    "gold links alternating with tiny round white pearls and small pale bezel-set "
    "stones, carrying ONE round flat medallion about a thumbnail wide, densely set with "
    "small deep ruby-red stones in concentric rings around a single larger ruby-red "
    "teardrop at its centre, with ONE white pearl drop hanging beneath it. Matching "
    "ruby-red cluster earrings with one pearl drop each. A slim chain with one round red "
    "medallion -- not a wide ruby collar. "

    "SHOT 1 (0.0-2.5s), composition from <IMAGE_REF_0>: she stands three-quarters turned "
    "away beside the plaster wall, looking down and away, still. A coiled red-and-gold "
    "rakhi thread sits far out of focus on the ledge behind her. Camera does a SLOW "
    "PUSH-IN, then a RACK-FOCUS REVEAL pulling sharpness off the wall onto her. "

    "MATCH CUT ON FORM, on the round shape of the medallion, to "

    "SHOT 2 (2.5-5.0s), composition from <IMAGE_REF_1>: extreme macro at her collarbone, "
    "the ruby-red medallion and its pearl drop resting on skin, daylight sliding across "
    "the bright-cut stones. Camera does a CREEPING MACRO DRIFT, then a SKIN-GRAZE TRACK "
    "sliding along the collarbone. "

    "MATCH CUT on the moving highlight to "

    "SHOT 3 (5.0-7.5s), composition from <IMAGE_REF_2>: her hand rises and two fingers "
    "come to rest on the medallion as her head turns gently toward the window light, "
    "unposed, not smiling. Camera continues the SKIN-GRAZE TRACK, then settles into a "
    "SLOW PUSH-IN. "

    "MATCH CUT across the empty plaster negative space to "

    "SHOT 4 (7.5-10.0s), composition from <IMAGE_REF_3>: she is still and facing camera, "
    "chin level, the medallion centered at the hollow of her collarbone, clean empty "
    "plaster behind her. Camera does a BREATH HOLD and comes to rest, motion draining "
    "away to almost nothing by the final frame. "

    "Every cut is a hard match cut on a physical form or a moving light -- no "
    "cross-fades, no dissolves, no whip pans, no fast moves anywhere. "

    "AUDIO: a warm instrumental score written to the cuts. Sitar and tanpura lead over a "
    "low sustained drone, unhurried and major-key, with a gentle swell landing exactly "
    "on each of the three cuts and the final swell resolving under the last shot. "
    "Underneath it, sparse and quiet: fine metal chain settling, soft chanderi friction "
    "as she moves, distant room tone. Keep the score warm, intimate and simple -- no "
    "vocals, no singing, no voiceover, no narration, no tabla or any percussion, no "
    "drums, no cinematic riser, no whoosh, no stock music bed. "

    "Photographic realism, a real photograph of a real person, natural skin texture with "
    "visible pores. Clean frame with no on-screen text, no captions, no subtitles, no "
    "logos, no watermarks, no price. Natural neutral grade, no lens flare, no "
    "orange-and-teal, no falling petals."
)

payload = {"prompt": PROMPT, "image_urls": REFS, "duration": 10, "aspect_ratio": "9:16"}
json.dump(payload, open("request.json", "w"), indent=2)


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=250).stdout


out = curl(["curl", "-sS", "--max-time", "120", "-X", "POST",
            "https://queue.fal.run/google/gemini-omni-flash/reference-to-video",
            "-H", f"Authorization: Key {KEY}", "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)])
rid = json.loads(out)["request_id"]
print("request_id:", rid)
base = "https://queue.fal.run/google/gemini-omni-flash"
for i in range(150):
    st = curl(["curl", "-sS", "--max-time", "30", f"{base}/requests/{rid}/status",
               "-H", f"Authorization: Key {KEY}"])
    try:
        s = json.loads(st).get("status")
    except Exception:
        s = None
    if s == "COMPLETED":
        break
    time.sleep(10)
res = curl(["curl", "-sS", "--max-time", "120", f"{base}/requests/{rid}",
            "-H", f"Authorization: Key {KEY}"])
open("result.json", "w").write(res)
url = json.loads(res)["video"]["url"]
print("VIDEO:", url)
curl(["curl", "-sS", "--max-time", "400", "-o", "reel.mp4", url])
