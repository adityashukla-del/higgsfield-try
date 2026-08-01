#!/usr/bin/env python3
"""Stage C v2 — Rakhi gifting narrative. Omni Flash, 10s / 9:16, six refs, ONE variant.
Camera and performer movement specified per shot to a cinema standard."""
import json, os, subprocess, time

KEY = os.environ["FAL_KEY"]
REFS = [
    "https://v3b.fal.media/files/b/0aa49468/aynLQkDLhrHwjJPtE1NXT_qIjhxzHo.png",  # 0 E01
    "https://v3b.fal.media/files/b/0aa49468/i7XoAfhj3q-Dn-Fe-zBl2_zwbs79gn.png",  # 1 E02
    "https://v3b.fal.media/files/b/0aa49468/vCpT5a6_G5gmCdaw_ljya_Y97sii5h.png",  # 2 E03
    "https://v3b.fal.media/files/b/0aa49478/-cYPPMWlhnxSMSzcG3nPM_L974vB0b.png",  # 3 E04
    "https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png",  # 4 sheet
    "https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg",   # 5 product
]

PROMPT = (
    "A 10-second vertical Raksha Bandhan campaign film in four shots of 2.5 seconds "
    "each: a brother gives his sister a necklace, she ties his rakhi, she wears it. "

    "PHOTOGRAPHIC AND CAMERA STANDARD, applies to every shot: shot on a full-frame "
    "cinema camera at 24 frames per second with a 180-degree shutter, so movement "
    "carries natural motion blur and never looks sped up, stuttered or hyperlapsed. "
    "Prime lenses at a wide stop, shallow depth of field with a soft creamy falloff and "
    "no busy background. All camera movement is on a fluid-head dolly or a slider -- "
    "smooth, weighted, slightly damped at the start and end of every move, never "
    "handheld shake, never a snap, never a drone move, never a zoom. Every move is SLOW: "
    "no camera travels more than a hand's width across a whole shot. Focus pulls are "
    "manual and gentle, landing exactly on the beat. Warm late-afternoon sun from camera "
    "left, low and honey-coloured, long soft leaf shadows on lime plaster, identical in "
    "every shot. Natural filmic grade, gentle highlight rolloff, fine grain. "

    "PEOPLE. The same woman appears in every shot -- her face, bone structure, skin "
    "tone, brows, the small mole on her right cheek are locked to <IMAGE_REF_4> and must "
    "not change between shots. She wears an ivory cotton kurta with small pale floral "
    "embroidery and a sheer ivory dupatta, hair loose and slightly wavy. Her brother is "
    "present ONLY as hands and forearm in a warm-white cotton sleeve -- his face is "
    "never in frame, not even partly, not out of focus in the background. "

    "THE JEWELLERY is locked to <IMAGE_REF_5>: a FINE gold-plated chain of small oval "
    "gold links alternating with tiny round white pearls, carrying ONE round flat "
    "medallion about a thumbnail wide, densely set with small deep ruby-red stones in "
    "concentric rings around a larger ruby-red teardrop at its centre, with ONE white "
    "pearl drop hanging beneath. A slim chain with one round red medallion -- not a wide "
    "ruby collar, not kundan. "

    "SHOT 1 (0.0-2.5s), composition from <IMAGE_REF_0>. "
    "CAMERA: a 35mm lens at eye level. SLOW PUSH-IN -- the dolly creeps forward roughly "
    "ten centimetres across the full 2.5 seconds, easing in and easing out, tightening "
    "the two-shot by a fraction. It finishes on a RACK-FOCUS REVEAL: focus starts on the "
    "small kraft box in his outstretched hands in the foreground and pulls back to land "
    "softly on her face just as she reacts. "
    "PERFORMER: his hands hold the box steady and still. She lifts her eyes from the box "
    "to him, her hand rising unhurriedly into frame toward it, and a small delighted "
    "smile spreads across the shot -- it starts closed and opens. One slow blink. She "
    "does not lunge or grab; the whole movement is soft and small. "

    "MATCH CUT ON FORM, on the round shape of the box lid becoming the round medallion, to "

    "SHOT 2 (2.5-5.0s), composition from <IMAGE_REF_1>. "
    "CAMERA: a 100mm macro lens, very shallow focus. CREEPING MACRO DRIFT -- the camera "
    "slides a few centimetres laterally across the open box, so the low sun rakes along "
    "the ruby-red stones and the highlight travels the length of the chain. It resolves "
    "into a RACK-FOCUS REVEAL, focus pulling from the coiled chain forward onto the "
    "medallion and its pearl drop, which snaps gently into sharpness. "
    "PERFORMER: only hands. Her fingertips tilt the box a few degrees toward the light. "
    "His fingers stay steady beneath it. No other movement -- the shot is about the "
    "light crossing the metal, not about action. "

    "MATCH CUT on the travelling highlight to "

    "SHOT 3 (5.0-7.5s), composition from <IMAGE_REF_2>. "
    "CAMERA: a 50mm lens, chest-height. SLOW PUSH-IN easing gently toward her hands at "
    "work, then releasing into a LATERAL DOLLY GLIDE that drifts a few centimetres to "
    "the right, opening the frame so the necklace at her collarbone comes clear of her "
    "wrist. Focus stays on the knot she is tying, with her face soft but readable behind "
    "it. "
    "PERFORMER: she is already wearing the necklace. Her fingers work the red-and-gold "
    "rakhi thread around his wrist, pulling the knot snug with two small deliberate "
    "tugs. His forearm holds steady, then his fingers relax once the knot sets. She "
    "looks down at her work, smiling to herself, and near the end of the shot lifts her "
    "eyes a little toward him. Unposed, ordinary, warm. "

    "MATCH CUT across the warm negative space of the plaster wall to "

    "SHOT 4 (7.5-10.0s), composition from <IMAGE_REF_3>. "
    "CAMERA: an 85mm portrait lens. A final gentle BREATH HOLD -- the camera is "
    "essentially locked off, with only the faintest residual settle in the first half "
    "second, then absolutely still. Focus rests on her eyes with the medallion sharp at "
    "her collarbone. Motion drains away to nothing by the final frame. "
    "PERFORMER: her hand comes to rest lightly at the medallion. She turns a few degrees "
    "toward the window light and looks just off camera toward her brother with a real, "
    "warm, open smile that reaches her eyes. One slow blink, then she holds -- still, "
    "happy, settled. She does not speak and her mouth does not move as if talking. "

    "Every cut is a hard match cut on a physical form or a moving light -- no "
    "cross-fades, no dissolves, no whip pans, no fast moves, no shaky handheld anywhere. "

    "AUDIO: a warm instrumental score written to the cuts. Sitar and tanpura over a low "
    "sustained drone, unhurried and major-key, opening sparse and gaining warmth across "
    "the film, with a gentle swell landing exactly on each of the three cuts and a final "
    "swell resolving and settling under the last shot. Underneath it, sparse and quiet: "
    "the box lid opening, fine chain settling, soft cotton friction, distant afternoon "
    "room tone. No vocals, no singing, no voiceover, no narration, no dialogue, no tabla "
    "or any percussion, no drums, no cinematic riser, no whoosh, no stock music bed. "

    "Photographic realism, real people, natural skin texture with visible pores. Clean "
    "frame with no on-screen text, no captions, no subtitles, no logos, no watermarks, "
    "no price. No lens flare, no orange-and-teal, no falling petals, no marigolds, no "
    "diyas."
)

payload = {"prompt": PROMPT, "image_urls": REFS, "duration": 10, "aspect_ratio": "9:16"}
json.dump(payload, open("request_v2.json", "w"), indent=2)


def curl(a):
    return subprocess.run(a, capture_output=True, text=True, timeout=250).stdout


out = curl(["curl", "-sS", "--max-time", "120", "-X", "POST",
            "https://queue.fal.run/google/gemini-omni-flash/reference-to-video",
            "-H", f"Authorization: Key {KEY}", "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)])
rid = json.loads(out)["request_id"]
print("request_id:", rid)
base = "https://queue.fal.run/google/gemini-omni-flash"
for _ in range(150):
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
open("result_v2.json", "w").write(res)
url = json.loads(res)["video"]["url"]
print("VIDEO:", url)
curl(["curl", "-sS", "--max-time", "400", "-o", "reel_v2.mp4", url])
