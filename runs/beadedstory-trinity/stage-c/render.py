#!/usr/bin/env python3
"""Stage C — Omni Flash reference-to-video, 10s / 9:16, six bound references."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]
REFS = [
    "https://v3b.fal.media/files/b/0aa490b0/dyxxnz4Z6OT6-WRTcgh1g_YTYQHkfe.png",   # 0 E01
    "https://v3b.fal.media/files/b/0aa490a5/-AljRRP6-hqshsmkmqs3E_KPJAFFnO.png",   # 1 E02
    "https://v3b.fal.media/files/b/0aa490b0/1SdqPTeoa43ROsSZdY4cL_eoQ1ryu8.png",   # 2 E03
    "https://v3b.fal.media/files/b/0aa490b0/fAoSiB_vZtAl0QdDSOnCB_Kcf9HEkj.png",   # 3 E04
    "https://v3b.fal.media/files/b/0aa49073/cyKIoPWirw7BbD1shRrwC_YRsOvx9V.png",   # 4 sheet
    "https://v3b.fal.media/files/b/0aa49086/8mbdPEDR8VZ9n6vwq6ReI_product-anchor.png",  # 5 product
]

PROMPT = (
    "A 10-second vertical editorial jewellery film in four shots of 2.5 seconds each. "
    "Slow-cinema restraint throughout: unhurried, quiet, campaign-stills register. "
    "One warm brass-oil-lamp source from camera left, deep falloff into shadow, "
    "consistent in every shot. "

    "The same woman appears in every shot — her face, bone structure, skin tone, brows "
    "and hair are locked to <IMAGE_REF_4> and must not change between shots. "
    "The necklace is locked to <IMAGE_REF_5>: three short thick gold bands, roughly as "
    "deep as they are wide, threaded side by side on a fine chain, each pave-set with "
    "small white cubic zirconia around its outer circumference. Three chunky bands, not "
    "flat interlocking hoops. "

    "SHOT 1 (0.0-2.5s), composition from <IMAGE_REF_0>: she sits beside the lit brass "
    "diya against a dark warm wall in an oxblood and antique-gold saree, gaze off camera, "
    "still. Camera does a SLOW PUSH-IN, then a RACK-FOCUS REVEAL pulling sharpness from "
    "the lamp flame onto her. "

    "MATCH CUT ON FORM to "

    "SHOT 2 (2.5-5.0s), composition from <IMAGE_REF_1>: extreme macro at her collarbone, "
    "the three pave bands resting on skin, flame warmth crawling across the stones. "
    "Camera does a CREEPING MACRO DRIFT, then a SKIN-GRAZE TRACK sliding along the "
    "collarbone. "

    "MATCH CUT on the moving highlight to "

    "SHOT 3 (5.0-7.5s), composition from <IMAGE_REF_2>: her hand rises to touch the "
    "pendant and her head turns gently toward the lamp, unposed. Camera continues the "
    "SKIN-GRAZE TRACK, then settles into a SLOW PUSH-IN. "

    "MATCH CUT across the negative space to "

    "SHOT 4 (7.5-10.0s), composition from <IMAGE_REF_3>: she is still and facing camera, "
    "the pendant centered at her collarbone, the brass lamp glowing out of focus behind "
    "her. Camera does a final RACK-FOCUS REVEAL onto the pendant, then a BREATH HOLD, "
    "and the last 1.3 seconds freeze completely. "

    "Every cut is a hard match cut on a physical form or a moving light — no cross-fades, "
    "no dissolves, no whip pans, no fast moves anywhere. "

    "AUDIO: sparse and diegetic only. Fine metal chain settling, soft silk friction as "
    "she moves, distant quiet room tone, and one low sustained tanpura swell entering "
    "under the final shot. Keep it near-silent and intimate — no percussion, no melody, "
    "no voiceover, no narration, no cinematic riser, no stock music bed. "

    "Photographic realism with natural skin texture and visible pores. "
    "Clean frame with no on-screen text, no captions, no subtitles, no logos and no "
    "watermarks anywhere. Natural warm grade, no lens flare, no falling petals."
)

payload = {"prompt": PROMPT, "image_urls": REFS, "duration": 10, "aspect_ratio": "9:16"}
json.dump(payload, open("request.json", "w"), indent=2)


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=200).stdout


out = curl(["curl", "-sS", "--max-time", "120", "-X", "POST",
            "https://queue.fal.run/google/gemini-omni-flash/reference-to-video",
            "-H", f"Authorization: Key {KEY}", "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)])
print("submit:", out[:220])
rid = json.loads(out)["request_id"]
print("request_id:", rid)

base = "https://queue.fal.run/google/gemini-omni-flash"
for i in range(120):
    st = curl(["curl", "-sS", "--max-time", "30", f"{base}/requests/{rid}/status",
               "-H", f"Authorization: Key {KEY}"])
    try:
        s = json.loads(st).get("status")
    except Exception:
        s = st[:120]
    if i % 5 == 0 or s == "COMPLETED":
        print(f"[{i}] {s}")
    if s == "COMPLETED":
        break
    time.sleep(10)

res = curl(["curl", "-sS", "--max-time", "120", f"{base}/requests/{rid}",
            "-H", f"Authorization: Key {KEY}"])
open("result.json", "w").write(res)
print(res[:400])
try:
    url = json.loads(res)["video"]["url"]
    print("VIDEO:", url)
    curl(["curl", "-sS", "--max-time", "300", "-o", "reel.mp4", url])
except Exception as e:
    print("no video url:", e)
