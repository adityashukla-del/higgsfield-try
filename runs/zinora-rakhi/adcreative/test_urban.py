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

URB_liv=(IDENT+
 "A CANDID SNAPSHOT TAKEN ON A PHONE by a family member standing a bit too close. "
 "iPhone photo, no professional lighting. "
 "SETTING: a CONTEMPORARY URBAN INDIAN APARTMENT living room -- a high-floor flat with a "
 "large sliding glass balcony door as the only light source, sheer white curtains half "
 "drawn, city high-rises visible and blown out white beyond the glass. Flat painted walls "
 "in off-white, a low grey fabric sofa, a light wood coffee table, a large potted "
 "monstera, framed prints hung slightly unevenly, a ceiling fan, a wall-mounted AC unit. "
 "Modern, middle-class-aspirational, clean-lined -- but genuinely LIVED IN: a laptop and "
 "a half-finished mug of chai on the coffee table, cushions pushed out of place, a phone "
 "charger cable trailing down the sofa arm, a pair of slippers by the edge of frame. "
 "Not a showroom, not a styled interiors shoot. "
 "Backlit by the balcony door so she is slightly underexposed against a blown-out window, "
 "mixed daylight and warm indoor bulb so the white balance shifts across the frame. Faint "
 "sensor noise in the shadows, mild wide-angle phone lens distortion, framing a little "
 "off-centre and tilted. "
 "Her skin is completely unretouched: uneven tone, visible pores, shine on the forehead "
 "and nose, faint dark circles, a small blemish, fine baby hairs. Her kurta is creased "
 "from sitting. "
 +BEAT+
 "This must look like a real photo somebody actually took in their own flat, not an "
 "advertisement. NO studio lighting, NO softbox, NO golden-hour glow, NO shallow bokeh, "
 "NO colour grade, NO beauty retouching, NO smooth skin, NO symmetric composition, NO "
 "styled interiors-magazine staging. No text, no logos, no watermarks.")

URB_bed=(IDENT+
 "A CANDID SNAPSHOT TAKEN ON A PHONE, held slightly too close and a little crooked. "
 "iPhone photo, no professional lighting. "
 "SETTING: the bedroom of a CONTEMPORARY URBAN INDIAN APARTMENT -- she is sitting at the "
 "edge of the bed near a dressing area with a large plain mirror. Modern built-in wardrobe "
 "with flat matte doors, off-white walls, a sheer curtain over a window letting in bright "
 "flat morning daylight that blows out completely behind her, a warm bedside lamp still "
 "switched on so the colour temperature is inconsistent across the frame. LIVED IN: the "
 "duvet rumpled and unmade, a hairbrush and a couple of skincare bottles on the dresser, "
 "a dupatta thrown over the back of a chair, a phone face-down on the bed. "
 "Slightly underexposed, faint sensor noise in the shadows, mild phone-lens distortion, "
 "framing off-centre. "
 "Her skin is completely unretouched: uneven tone, visible pores, shine, faint dark "
 "circles, a small blemish, flyaway baby hairs. "
 +BEAT+
 "A real photo taken in a real bedroom, not an advertisement. NO studio lighting, NO "
 "softbox, NO glow, NO bokeh, NO colour grade, NO beauty retouch, NO smooth skin, NO "
 "styled staging. No text, no logos, no watermarks.")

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
    for pid,u,n in ex.map(run,[("URB_liv",URB_liv),("URB_bed",URB_bed)]): print(pid,"|",n,"|",u)
