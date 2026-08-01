#!/usr/bin/env python3
"""Register test — same beat (face hook), two anti-polish registers."""
import json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor
KEY=os.environ["FAL_KEY"]
SHEET="https://v3b.fal.media/files/b/0aa4940a/5XmzrUx5N15KTRFUEFXR__uNpOFZQn.png"
PROD="https://v3b.fal.media/files/b/0aa49407/lyoWqTR2X607abZAyOyA2_listing.jpg"

IDENT=("IMAGE 1 is the character sheet, AUTHORITATIVE FOR THE PERSON ONLY: Indian woman, "
 "late twenties, warm medium-brown skin, oval face with softly squared jaw, straight nose, "
 "full unarched dark brows, dark brown eyes with the left fractionally lower, a small mole "
 "on the right cheek. Her face and bone structure must match EXACTLY. She wears no "
 "jewellery in IMAGE 1 -- take only her identity from it. "
 "IMAGE 2 is the AUTHORITATIVE PRODUCT PHOTOGRAPH: a FINE gold-plated chain of small oval "
 "gold links alternating with tiny round white pearls, carrying ONE round flat medallion "
 "about a thumbnail wide, densely set with small deep ruby-red stones in concentric rings "
 "around a larger ruby-red teardrop, scalloped gold edge, ONE white pearl drop beneath. "
 "Matching ruby-red cluster earrings with one pearl drop. NOT a wide ruby collar, NOT "
 "kundan. She is wearing it. ")

BEAT=("She has just been given it and is reacting -- a small, real, slightly awkward smile "
 "caught between expressions, not a posed peak-emotion grin, looking off to one side at "
 "whoever gave it to her. Head and shoulders, vertical 9:16. ")

UGC=(IDENT+
 "A CANDID SNAPSHOT TAKEN ON A PHONE by a family member standing a bit too close. "
 "iPhone photo, no professional lighting of any kind. Ordinary indoor daylight from an "
 "off-frame window mixed with a warm ceiling bulb, so the white balance is slightly "
 "inconsistent across the frame. Mildly underexposed with the window blown out behind "
 "her. Faint sensor noise in the shadows, slight motion softness, mild wide-angle phone "
 "lens distortion, framing a little off-centre and tilted. "
 "Background is a REAL lived-in middle-class Indian living room -- a cluttered shelf, a "
 "wall calendar, a switchboard, a folded blanket on the sofa arm, a phone charger cable. "
 "Not a studio, not an empty wall. "
 "Her skin is completely unretouched: uneven tone, visible pores, a little shine on the "
 "forehead and nose, faint dark circles, a small blemish near the chin, fine baby hairs. "
 "Her kurta is creased from sitting. "
 +BEAT+
 "This must look like a real photo somebody actually took, not an advertisement. "
 "NO studio lighting, NO softbox, NO golden-hour glow, NO shallow bokeh, NO colour grade, "
 "NO beauty retouching, NO smooth skin, NO symmetric composition, NO clean empty "
 "background. No text, no logos, no watermarks.")

DOC=(IDENT+
 "A PHOTOJOURNALISTIC DOCUMENTARY FRAME, 35mm reportage, available light only. Hard "
 "directional afternoon light through a window on one side of her face and genuine deep "
 "shadow on the other -- real contrast, with the highlights slightly clipped and the "
 "shadows crushed, the way an unlit reportage frame actually falls. Visible 35mm film "
 "grain, slight lens vignette, a trace of chromatic aberration at the edges. "
 "Background is a real Indian home interior with everyday clutter, partly in deep shadow. "
 "Her skin is unretouched: texture, pores, uneven tone, natural shine, faint dark circles, "
 "a small blemish, flyaway hair. "
 +BEAT+
 "Serious documentary realism -- an unposed frame from a real family afternoon. "
 "NO advertising polish, NO beauty retouch, NO even fill light, NO glow, NO orange-and-teal "
 "grade, NO bokeh balls, NO staged symmetry. No text, no logos, no watermarks.")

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
    for pid,u,n in ex.map(run,[("REG_ugc",UGC),("REG_doc",DOC)]): print(pid,"|",n,"|",u)
