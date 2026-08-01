#!/usr/bin/env python3
"""Register test 3 — vlog/UGC creator register, urban modern flat. Product spec LAST."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor
KEY=os.environ["FAL_KEY"]
SHEET="https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png"
PROD="https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg"

IDENT=("IMAGE 1 is the character sheet, AUTHORITATIVE FOR THE PERSON ONLY: Indian woman, "
 "late twenties, warm medium-brown skin, oval face with softly squared jaw, straight nose, "
 "full unarched dark brows, dark brown eyes with the left fractionally lower, a small mole "
 "on the right cheek. Her face and bone structure must match EXACTLY. She wears no "
 "jewellery in IMAGE 1 -- take only her identity from it. ")

SETTING=("SETTING: a CONTEMPORARY URBAN INDIAN APARTMENT living room, high floor. A large "
 "sliding glass balcony door is the only light source, sheer white curtains half drawn, "
 "city high-rises visible and blown out white beyond the glass. Off-white walls, a low "
 "grey fabric sofa, light wood coffee table, a big potted monstera, framed prints hung "
 "slightly unevenly, a ceiling fan, a wall-mounted AC unit. Modern and aspirational but "
 "genuinely LIVED IN: a laptop and a half-finished mug of chai on the table, cushions "
 "pushed out of place, a charger cable trailing off the sofa arm. Not a showroom. ")

CAM=("SHOT ON A PHONE FRONT CAMERA, held by her at arm's length -- a vlog / UGC creator "
 "self-recording for her own social feed. Selfie framing: the lens is close, slightly "
 "above or below eye level, the perspective a little distorted the way a front camera "
 "distorts, one shoulder nearer the lens than the other, the frame handheld and not level. "
 "SHE LOOKS DIRECTLY INTO THE LENS and is caught MID-SENTENCE, mouth open mid-word, "
 "talking to camera -- animated, casual, unrehearsed, mid-gesture. Not a posed portrait. "
 "Backlit by the balcony door so she is slightly underexposed against a blown-out window, "
 "mixed daylight and a warm indoor bulb so the white balance shifts across the frame. "
 "Faint sensor noise in the shadows, slight motion blur from the handheld phone. "
 "Her skin is completely unretouched: uneven tone, visible pores, shine on the forehead "
 "and nose, faint dark circles, a small blemish, flyaway baby hairs. Casual everyday "
 "kurta, creased, no styling. ")

BAN=("This must look like a real clip a real person filmed on their own phone, not an "
 "advertisement. NO studio lighting, NO softbox, NO ring light, NO glow, NO shallow bokeh, "
 "NO colour grade, NO beauty retouching, NO smooth skin, NO symmetric composition, NO "
 "styled interiors staging, NO professional camera look. "
 "No on-screen text, no captions, no logos, no watermarks, no graphics. ")

# Product spec LAST and re-negated -- fixes the AR-11 drift where a long register block
# diluted the construction language and the chain collapsed to a plain pearl strand.
PRODUCT=("CRITICAL -- THE JEWELLERY. IMAGE 2 is the AUTHORITATIVE PRODUCT PHOTOGRAPH and "
 "overrides every other instruction above for the necklace. Render it EXACTLY as in "
 "IMAGE 2, by construction: the chain is NOT a plain string of pearls. It alternates -- "
 "small OVAL GOLD LINKS and small pale bezel-set stones ALTERNATING with tiny round white "
 "pearls, all along its length, so gold metal is clearly visible between every pearl. At "
 "the centre hangs ONE round flat medallion about the width of a thumbnail, densely set "
 "with many small DEEP RUBY-RED stones in concentric rings around a single larger ruby-red "
 "teardrop stone, with a scalloped gold edge, and ONE white pearl drop hanging beneath it. "
 "Matching earrings: a small ruby-red cluster with ONE white pearl drop below each. "
 "NOT a plain pearl necklace. NOT a wide ruby collar. NOT kundan, NOT uncut polki. "
 "Gold-plated brass with bright-cut synthetic ruby-red stones and faux pearls.")

TALK=(IDENT+SETTING+CAM+
 "She is sitting on the sofa holding a small opened kraft gift box up toward the lens with "
 "her free hand, tilted so the necklace inside catches the window light, talking to camera "
 "about it. She is wearing the matching earrings. Vertical 9:16. "
 +BAN+PRODUCT)

SHOW=(IDENT+SETTING+CAM+
 "She is already wearing the necklace and has lifted her chin and leaned in close to the "
 "front camera to show it off, pulling the dupatta back from her collarbone with one hand "
 "so the pendant is clearly visible, still talking to the lens. The necklace is large in "
 "frame at the bottom third. Vertical 9:16. "
 +BAN+PRODUCT)

def curl(a): return subprocess.run(a,capture_output=True,text=True,timeout=300).stdout
def run(t):
    pid,prompt=t
    p={"prompt":prompt,"image_urls":[SHEET,PROD],"image_size":"portrait_16_9",
       "quality":"high","num_images":1,"output_format":"png"}
    o=curl(["curl","-sS","--max-time","120","-X","POST",
      "https://queue.fal.run/openai/gpt-image-2/edit","-H",f"Authorization: Key {KEY}",
      "-H","Content-Type: application/json","-d",json.dumps(p)])
    try: rid=json.loads(o)["request_id"]
    except Exception: return pid,None,o[:200]
    for _ in range(100):
        st=curl(["curl","-sS","--max-time","30",
          f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}/status",
          "-H",f"Authorization: Key {KEY}"])
        try: s=json.loads(st).get("status")
        except Exception: s=None
        if s=="COMPLETED": break
        time.sleep(6)
    r=curl(["curl","-sS","--max-time","120",
      f"https://queue.fal.run/openai/gpt-image-2/requests/{rid}",
      "-H",f"Authorization: Key {KEY}"])
    try: u=json.loads(r)["images"][0]["url"]
    except Exception: return pid,None,r[:200]
    curl(["curl","-sS","--max-time","180","-o",f"{pid}.png",u]); return pid,u,"ok"

with ThreadPoolExecutor(max_workers=2) as ex:
    for pid,u,n in ex.map(run,[("VLOG_talk",TALK),("VLOG_show",SHOW)]): print(pid,"|",n,"|",u)
