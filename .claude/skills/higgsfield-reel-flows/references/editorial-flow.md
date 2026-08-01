# editorial-flow — Indian editorial jewellery, prompting model

Sibling of `highmd-flow.md`. Same 3-stage gate architecture, inverted temperament, and
**a different Stage C contract** because Gemini Omni Flash is reference-driven, not
storyboard-driven.

Brief that governs every choice below: **must not look realistic — must feel realistic.**
Authored, art-directed, unmistakably a shoot. Not photoreal literalism, not CGI plastic.

---

## 0. Job envelope

| Field | Value | Why |
|---|---|---|
| `workflow` | `editorial-flow` | |
| `project` | `<COLLECTION> Indian editorial jewellery reel` | |
| `style` | 4-slot string, see below | |
| `duration` | **10** | Omni Flash hard ceiling |
| `panels` | **4 × 2.5s** | see §2 — 6 panels would mean 1.67s holds, fatal to slow-cinema |
| `aspect_ratio` | **9:16** default, `16:9` alt | Omni Flash supports only these two |
| `resolution` | **720p** | Omni Flash ceiling — see §6 caveat |
| `image_model` | `gpt_image_2` | Stages A + B |
| `video_model` | `google/gemini-omni-flash/reference-to-video` | Stage C |

### `style` grammar — same 4 slots, editorial register

    <palette/design-school>, <energy register>, <signature material behaviour>, <typography school>

Reference instantiation:

    warm bone/oxblood/antique-gold editorial, slow-cinema restraint,
    caustic light crawling across polki facets, thin didone serif with Devanagari counterpart

Slot 3 is load-bearing, as in highMD — but where highMD used a **violence gimmick**
(shattering rock), editorial uses a **material behaviour**: how light refracts through an
uncut stone, how a chandbali swings and settles, how a kundan setting holds shadow. Same
job (unifying every panel into one film), opposite temperament.

### Indian specificity — mandatory, not decorative

Name real things. Generic "gold jewellery" produces the beige-Western-studio default;
Diwali-diya-marigold-everything produces the other cliché. Draw from:

- **Pieces:** kundan, polki, jadau, meenakari, temple gold, chandbali, maang tikka,
  haath phool, kamarbandh, nath, vanki, jhumka.
- **Textile grounds:** banarasi silk, chanderi, raw khadi, tussar, bandhani — as surface
  and drape, not costume parade.
- **Light:** harsh vertical Indian noon, jaali-screen cast shadow, brass-lamp warmth,
  monsoon overcast diffusion, single-window north light on lime plaster.
- **Surfaces:** lime-plaster wall, aged brass tray, terrazzo, red-oxide floor, marble jali.

Pick **one** light and **one** ground for the whole reel. Mixing them is the single
fastest way to lose the "one shoot" read.

---

## 0b. Product intake — get a real photo before anything else

AR-11's ancestor: **the product anchor is not optional and it has to be a real photograph.**
Everything in §7b depends on having one.

Scraping a PDP: fetch with a **browser user-agent** — a plain fetch gets you a shell,
because the gallery is JS-rendered. The image URLs are usually still in the server-rendered
JSON payload even when the gallery isn't, so grep the HTML for the CDN path rather than
trying to drive the gallery. On Nushop-hosted storefronts that path is
`<cdn>/NushopCatalogue/tr:<transforms>/<id>/cat_img/<file>`; the `tr:` segment is an image
transform, so swap whatever width you find for `w-1600` to pull the largest version.

Two things to check on arrival:

- **How many photos actually exist.** Often the answer is one. Say so in the run JSON rather
  than implying a multi-angle reference set — it changes how much the anchor can be trusted
  at oblique angles, and it is the reason a macro beat may drift.
- **The price.** It decides the register (§6) before you write a word of prompt.

Then write the `construction` string from the photo — by shape and material, never by motif
name — and reuse that exact string in every downstream prompt. It is the single most copied
field in the run.

## 1. Stage A — Foundation moodboard  (`gpt_image_2`, 3:2, 2k)

Unchanged in function: **generate 4 candidate styles, human picks a quadrant.** `style`
gets written *after* this, from the pick. Prompt is 4 fixed sentences; only sentence 4
varies. Sentence 3 is where the register flips from highMD:

1. `editorial campaign photography, 2026 luxury print vibe.`
2. `4 DIFFERENT editorial treatments in a 2x2 grid.`
3. `SLOW EDITORIAL mode: campaign stills register, restraint, negative space, single-source light.`
4. `Subject: <EXACT PIECE>, <CATEGORY>, <ASPIRATIONAL CATEGORY>.`
   — three widening rings, e.g. `polki chandbali earrings, bridal heritage jewellery, museum-grade Indian craft.`

Record the pick as position **plus prose** — Stage B reads the prose, not the position.

## 2. Stage B — 4-panel board **+ per-panel stills**  (`gpt_image_2`)

Two outputs now, and this is the architectural change from highMD:

- **B1 — contact sheet:** the 4-panel board as one image, for human approval. Same as
  highMD's role.
- **B2 — four individual stills**, one per panel, each rendered standalone at delivery
  aspect. **These are Stage C's reference images.** Omni Flash accepts up to 10 refs with
  inline role tags and *requires at least one* — it cannot read a 4-up grid as four shots.
  Skipping B2 is the main way this flow fails.

**Generate the four B2 stills in parallel.** They share anchors and a preamble but are
otherwise independent, so a four-worker thread pool turns four sequential queue waits into
one. `assets/../runs/*/stage-b/gen_stills.py` is the working shape. There is no quality
cost — the coherence comes from the shared anchors, not from generation order.

**Quality tiers.** Stage A `medium`, B1 `medium`, B2 `high`. The moodboard and the contact
sheet are both disposable judgement artifacts — you are reading style direction and
composition, not detail. Only B2 is inherited by the video, so only B2 needs the pixels.

`duration / 4` = 2.5s panels, contiguous: `0.0–2.5`, `2.5–5.0`, `5.0–7.5`, `7.5–10.0`.

Panel keys are unchanged from highMD (`id`, `time`, `content`, `text`, `camera`).

### Panel rhythm — jewellery leads with the macro

| Panel | Function | Text? |
|---|---|---|
| E01 | **Still-life establish** — piece on the chosen ground, negative space, no body | ✅ collection word |
| E02 | **Extreme macro** — stone / setting / facet, the material behaviour beat | ❌ |
| E03 | **On-body crop** — neck, ear, wrist, hands; scale cue (see HR-3b) | ✅ 2–4 words |
| E04 | **Final centered still** — symmetric, the piece resolved, hold into freeze | ❌ |

Text on **E01 and E03 only** — preserves highMD's on/off cadence at the shorter length.
Editorial copy is a noun or a short phrase (`KUNDAN`, `WORN, NOT DISPLAYED`), never an
imperative bark, never a feature claim, never a price.

`palette_lock`: exactly 3 hexes. Ink / accent-metal / ground.

### Camera vocabulary — closed set, replaces highMD's entirely

    SLOW PUSH-IN              CREEPING MACRO DRIFT       RACK-FOCUS REVEAL
    LATERAL DOLLY GLIDE       TILT-DOWN SETTLE           PARALLAX ORBIT (quarter-speed)
    BREATH HOLD               SKIN-GRAZE TRACK           tail freeze

### Naming the move is half the job

A move name gets you the *shape* of the camera. It does not get you craft, and on its own
these models default to a drifting handheld wobble that reads as stock. Each panel's move
needs two things attached to it:

- **A lens / mount / travel spec.** `SLOW PUSH-IN` becomes "35mm at eye level, dolly creeps
  ~10cm across the full 2.5s, eased in and eased out". Name the glass, the mount and the
  distance. State a **global standard** once in the Stage C prompt — 24fps at a 180-degree
  shutter so movement carries natural motion blur, prime lenses, fluid-head dolly or slider
  only, eased at both ends, no handheld shake, no snap, no drone move, no zoom, and **no
  camera travels more than a hand's width in a shot** — then vary lens and distance per
  panel. Omni Flash honours this direction reliably; it is one of the cheapest quality wins
  available.
- **A performer beat, written separately from the camera.** What the subject physically
  does, at what speed, and where they look. "She lifts her eyes from the box to him, hand
  rising unhurriedly into frame, a smile opening from closed, one slow blink. She does not
  lunge." Unspecified performance is where these models invent fidgeting, mouth movement
  that reads as talking, and sped-up gestures.

Keep the two separate in the prompt. Collapsing them into one sentence reliably produces a
camera that performs and a performer who drifts.

Recirculation discipline is inherited: every panel is `X → Y`, and moves are reused across
the reel rather than spent once. At four panels there are 8 slots, so target ~5–6 distinct
moves with **at least one true handoff** — a trailing move returning as a later leading
move. Don't force a handoff at every seam; highMD's source reel manages only two of five
and still reads continuous. E04 ends `BREATH HOLD → tail freeze`.
`CRASH-OUT REVEAL`, `SHATTER PUSH-THROUGH`, `WHIP-PAN SMEAR` and the rest of the highMD
set are **banned here** — they read as ad-tech, not editorial.

## 3. Stage C — Omni Flash reference-to-video

Endpoint `google/gemini-omni-flash/reference-to-video`, on fal. Schema confirmed against
fal's OpenAPI (`https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=<id>`):

```
required: prompt, image_urls
  prompt        string   — bind refs inline with <IMAGE_REF_0> tags, numbering from 0
  image_urls    array    — minItems 1, maxItems 10
  duration      integer  — DEFAULT 8, range 3–10; set 10 explicitly
  aspect_ratio  enum     — '16:9' | '9:16' only, default '16:9'
```

There is **no `resolution`, `negative_prompt` or `seed` parameter.** Output is 720p and
carries native synchronised audio. Two consequences worth planning around: you cannot
steer negatively, so everything HR-8 bans has to be handled as positive direction in the
prompt; and there is no seed, so runs are not reproducible — when a take is good, keep the
file, because you cannot regenerate it.

- **Refs:** the four B2 stills, in shot order, bound in the prompt as `<IMAGE_REF_0>`
  through `<IMAGE_REF_3>`. Add a fifth ref only for a material/texture swatch if the
  ground needs locking. Safety filters run on input images and output.
- **Transitions:** `panels − 1` = **3**, still match cuts, never fades (HR-6):

      EDITORIAL MATCH-ON-FORM   (E01→E02)
      CAUSTIC WIPE              (E02→E03)
      NEGATIVE-SPACE SLIDE      (E03→E04)

  Reserve `TEXTURE MORPH` and `FABRIC OCCLUSION` as substitutes if a seam fights.
- **Audio:** no separate pass — Omni Flash generates it. Brief it the highMD way, positive
  list then explicit bans. Two registers, and the choice matters more than it looks:

  *Sparse diegetic* — the default. `Sparse diegetic only: metal-on-metal chain settle, silk
  friction, distant room tone, one low tanpura swell under E04. No percussion, no
  voiceover, no stock cinematic riser.` Correct for a pure product film.

  *Scored* — when the reel carries a narrative or has to feel warm rather than austere.
  Name the instruments, the key, and **tie the swells to the cuts**: `Warm instrumental
  score written to the cuts: sitar and tanpura over a low sustained drone, unhurried and
  major-key, opening sparse and gaining warmth, a gentle swell landing exactly on each of
  the three cuts and a final swell resolving under the last shot. Underneath it, sparse and
  quiet: <diegetic list>. No vocals, no voiceover, no dialogue, no tabla or any percussion,
  no cinematic riser, no whoosh, no stock music bed.` Omni Flash honours "written to the
  cuts" — it does place the swells on the seams.

  Keep the bans explicit in both. Percussion and stock risers are what it reaches for
  unprompted, and there is no negative prompt to take them back out.
- **Variants:** 2 by default. **1 is a legitimate run** when the board is already approved
  and you are rendering a known-good storyboard rather than exploring — it halves the
  dominant cost line. Note that with no seed, a second variant is a different take rather
  than a safety net, so the case for two is *choice*, not insurance.

---

## 4. Hard rules

Carried over from highMD: **HR-2, HR-5, HR-6, HR-9, HR-10.** highMD's HR-1/4/7/8 were
never observed in that run, so the numbers below are **authored for this flow**, not
recovered — treat them as editorial-flow's own.

| id | rule | enforced where |
|---|---|---|
| HR-1 | **ONE-LIGHT LOCK** — a single named light source and one ground for all 4 panels | `style`, every `content` |
| HR-2 | MIN-TEXT — on-screen text ≥ headline cap-height. **Text, logo, CTA and price are never baked into a generation** — they change per market and per test while the render does not, and generators render type badly at 720p. Carry them as panel `text` values and composite in post (§7c) | panel `text`, then the edit |
| HR-3b | **CROP-FORWARD HUMAN** (replaces highMD's HR-3 realism ban, which an on-body shoot cannot satisfy) — photoreal skin permitted; **no sustained full-frontal face**. 3/4 turn, crop at the brow, or gaze down/away. Hands and neck are the heroes. *Superseded by HR-3c on character-led runs — see §7.* | E03 |
| HR-4 | **CRAFT-TRUTH** — settings, stone cuts and clasps must be physically buildable; no floating stones, no impossible symmetry, no invented technique | E02, E04 |
| HR-5 | Named camera moves per shot, from the §2 closed set | panel `camera` |
| HR-6 | Match-cut morphs between shots, no cross-fades | Stage C `transitions` |
| HR-7 | **IMPERFECTION QUOTA** — every panel carries ≥1 authored flaw: dust on the ground, a loose thread, an unpolished facet, slight asymmetry in drape. This is what makes it *feel* real | every `content` |
| HR-8 | **NO STOCK-AI TELLS** — ban: lens flare bloom, orange-teal grade, glossy plastic skin, over-symmetric bokeh balls, gratuitous petal/particle fall, marigold-and-diya shorthand | negative direction, all stages |
| HR-9 | Strict 3-colour palette lock | `palette_lock` |
| HR-10 | Tail freeze on final 1.3s — **not achievable by prompt on Omni Flash; do it in post** (see §7b) | E04, then the edit |

HR-1, HR-4, HR-7 and HR-8 are the four doing the "feel real, don't look real" work.
HR-7 and HR-8 are a matched pair — add authored imperfection, subtract machine gloss.

## 5. Cost model

Two ways to run this. On **Higgsfield**, stages A/B cost credits and only Stage C is
dollars. Run it **entirely on fal** (`openai/gpt-image-2` + the Omni Flash endpoint) and
the whole thing is dollars — that's the version costed here, since it's the one you can
price exactly.

fal's published rates: gpt-image-2 bills image output tokens at **$30/1M** (quality
defaults to `high`), text input at $5/1M; Omni Flash reference-to-video is
**~$0.13/second** of 720p.

    Stage A   moodboard, 1536×1024 high      ~6,240 tok   ≈ $0.19
    Stage B   contact sheet 1536×1024 high   ~6,240 tok   ≈ $0.19
              4 stills 1024×1536 high        ~24,960 tok  ≈ $0.75
              text input across A+B                       ≈ $0.02
    Stage C   2 variants × 10s × $0.13/s                  ≈ $2.60
    ---------------------------------------------------------------
    full run                                              ≈ $3.75

Useful marginals: one extra video variant **+$1.30**; re-rolling only the four B2 stills
**+$0.75**; a single-variant run **≈ $2.45**.

**Cheap win:** set `quality: "medium"` on Stage A. The moodboard is disposable — you are
judging style direction, not detail — and medium cuts it from ~$0.19 to ~$0.05. Keep
`high` on the B2 stills, since those are the video's references and their detail is what
Stage C inherits.

Treat the image figures as ±20%: gpt-image-2 is alpha on fal and its per-size token counts
aren't published, so these are derived from the documented token *rate* using the
gpt-image-1 size table. Video is the firm number. The run lands in the **$3.2–4.5** band,
and the fixed $2.60 of video dominates.

Note the inversion: in highMD, video was ~95% of cost, which is what justified the cheap
gates. Here video is nearly free, so **the gates now exist purely for style control, not
economy** — but they still exist, because Omni Flash *requires* a reference image and its
output is only as art-directed as B2.

## 6. Known caveats

- **720p ceiling.** Below highMD's 1080p, and jewellery macro is exactly where resolution
  shows. Mitigations: shoot 9:16 so the pixel budget goes to the vertical, keep E02's
  subject large in frame, and plan an upscale pass if print/OOH is downstream.
- **Duration default is 8s** — set `duration: 10` explicitly or lose a panel.
- **No seed, no negative prompt.** Runs aren't reproducible and you can't steer away from
  something — keep good takes, and express HR-8's bans as positive direction instead.
- **gpt-image-2 is alpha on fal** and its per-size token counts aren't published, so the
  image half of the cost model is a ±20% estimate derived from the token rate. Video is firm.
- **The register block in §0 is tuned to bridal heritage.** For contemporary or
  mass-market pieces (plated metal, cubic zirconia, sub-₹1000) the kundan/polki/banarasi
  vocabulary is actively wrong and collides with HR-4 CRAFT-TRUTH — you'd be rendering
  costume jewellery as heirloom goldwork. Swap in a contemporary-minimal register
  (lime plaster and concrete, linen and cotton, flat daylight, honest CZ sparkle rather
  than uncut-stone depth) and keep every hard rule as-is.

  *Worked instance* — a ₹549 gold-plated brass set with synthetic ruby-red stones and faux
  pearls. Substituted grounds: lime plaster, chanderi and raw cotton, unglazed terracotta.
  Wardrobe: modern Indian, explicitly "not bridal costume". Stones described as
  "bright-cut", never "uncut". The prompt also has to *negate* the default: state "honest
  costume jewellery, NOT heirloom goldwork, NOT kundan, NOT uncut polki" outright, because
  the words "traditional" and "gold" in a product title pull hard toward the bridal
  register on their own. Check the price before picking a register — it is the fastest
  signal you have, and it takes one look at the PDP.

## 7. Character-led variant

Default editorial-flow is **product-led**: the piece is the subject and a body appears only
as a scale cue in E03. **Character-led** makes a person the through-line — they are in
every panel, and the reel is about someone wearing the piece rather than about the piece.
That is a different film, and it changes four things.

### Stage A must be shot character-led too

**Decide product-led vs character-led before Stage A, not after.** A product-led moodboard
is four still lifes. It carries ground, palette and light — and nothing else. Point a
character-led Stage B at it and it cannot tell you the wardrobe, the hair, the styling
register, or how the light falls on skin, which is most of what the quadrant anchor exists
to transfer.

Observed directly: a run that opened product-led and switched to character-led after Stage A
had to re-roll the board. The fix is a subject line with a person in it and an explicit
instruction that all four quadrants vary the *styling and lighting of a person wearing the
piece*, not the piece alone. At `medium` this costs ~$0.05, so re-roll without hesitation
the moment the flow changes — do not try to salvage a still-life board by describing the
person in prose downstream. That is exactly the "assert the style instead of discovering
it" failure the gate exists to prevent.

Corollary worth using deliberately: a character-led board can be written so its four
quadrants are the **four beats** of the intended film rather than four interchangeable
treatments. The board then doubles as a story check before any panel is generated, and it
costs the same.

### The risk moves

Product-led worries about the uncanny face, which HR-3b dodges by never showing one.
Character-led can't dodge it — so the risk becomes **face drift**: four independently
generated stills producing four subtly different people, which reads as uncanny even when
each frame is individually fine. Everything below exists to prevent drift.

| id | rule | replaces |
|---|---|---|
| HR-3c | **CHARACTER LOCK** — one identity across every panel and the video. Full face permitted and expected. Lock and restate age band, face shape, skin tone, hair length and texture, and brow/nose/jaw character in *every* panel's `content`; never let a panel describe the person only as "a woman". A dedicated character-sheet reference is mandatory, not optional. | HR-3b |

HR-7's imperfection quota does double duty here and is where the "feel real" actually
lands: visible skin texture and pores, a flyaway hair, natural facial asymmetry, an
unstyled hand. A flawless face is the single loudest AI tell.

### GATE — character source (stop here before generating any face)

Casting is the one decision in this pipeline that is expensive to reverse: once a face is
locked, the sheet, all four stills and the video inherit it, so a re-cast is a re-run of
everything downstream. **Never generate a face before asking where it should come from.**

Present these three and wait:

| Option | What happens | Cost effect |
|---|---|---|
| **A — User supplies the character** | The user uploads reference photo(s). No casting generation at all. | Sheet may be free, see below |
| **B — Pinterest reference scrape** | Scrape a reference set for the *look*, curate down to a small board, write the character brief from it, then generate the sheet. | Sheet as normal, ~$0.19 |
| **C — Generate in-flow** | Write the character brief from the product and register, generate the sheet cold. The default when nobody has a preference. | Sheet as normal, ~$0.19 |

**Uploads always win.** If the user supplies any usable reference, use it — do not cast a
face alongside it and do not offer an alternative. Two ways to consume an upload:

- *Usable as-is* (clear, front-ish, good light, **and wearing nothing that competes with
  the product**): pass it straight through as the identity anchor. The 3-shot sheet
  generation is **skipped entirely** — 5 images instead of 6.
- *Needs normalising* (odd crop, mixed light, only one angle, **or wearing jewellery**):
  spend one `gpt-image-2/edit` pass with the upload as input to render the standard 3-shot
  studio sheet from that face, stripped of all jewellery. Same 6-image count, and worth it
  — a consistent three-angle anchor locks better across four stills than a single candid,
  and it removes any competing product from the reference.

An upload showing someone wearing *other* jewellery is the commonest reason to normalise
rather than pass through. Whatever the person happens to be wearing in the photo will
otherwise turn up in your panels.

Whichever branch runs, **`persona-factory` stays out of it.** It is off-limits unless the
user asks for it by name, and an upload makes it irrelevant regardless.

Two checks to raise once at this gate, briefly, then move on:

- If the upload is a **real person**, confirm there's permission to use that likeness in
  advertising. This ends up in a paid ad, so it matters, and it's cheaper to ask now than
  after delivery.
- On the Pinterest branch, scrape for **archetype and styling** — age band, hair, styling
  register, mood — not to reproduce one identifiable individual. A synthetic face that
  reads as a specific real person is a liability in an ad, and it's also the branch where
  it happens by accident.

### The character sheet — one generation, three shots, studio ground

Hero and sheet are **a single generation**, not two. One image, three shots, laid out in a
plain studio environment:

    HERO          tight portrait, shoulders up — the face anchor
    FULL FRONT    head to toe, bare of product
    FULL BACK     head to toe from behind — nape, shoulder line, hair fall

**The sheet carries NO product. None.** Bare neck, bare ears, bare wrists, no jewellery of
any kind, plain neutral clothing. This is not a styling preference — it is what stops the
two anchors fighting. The sheet answers *who she is*; the product anchor answers *what the
piece is*. The moment the sheet also depicts the product, you have two references making
competing claims about the same object, and the panels split the difference or follow
whichever one the prompt wording favours.

That failure is not hypothetical — see §7b. A sheet generated wearing a wrong-looking
version of the piece is worse than no sheet at all, because it launders the error into
every downstream generation while looking authoritative.

Generate it at `landscape_16_9`, `quality: "high"`. Three shots share the frame width, so
each gets roughly a third — a portrait aspect would starve the hero shot of the pixels
that make a face anchor work. If the face reads soft in the panel stills later, re-roll the
sheet at a larger custom `image_size` rather than fighting it downstream.

**Studio ground is deliberate, and it does not violate HR-1.** The sheet is a *reference
input*, not a panel. Keeping it on neutral seamless with flat even light means the identity
travels cleanly into panels that impose the shoot's locked light, instead of dragging a
baked-in environment along and fighting it. HR-1's one-light lock governs E01–E04; the
sheet sits outside it.

The full-back shot earns its place because it gives Stage C real information for any beat
where she turns — nape, shoulder line, how the hair sits and falls. On a necklace run it
also fixes where a chain *would* land without depicting one; the panels put the product
there, the sheet just establishes the anatomy it has to sit on.

Budget 2–3 attempts. Casting a face you actually like is rarely a one-shot, and re-rolling
here at ~$0.19 is far cheaper than discovering drift after four stills exist.

Build the sheet **in-flow**, here. Do not route this to the `persona-factory` skill — it
overlaps on paper, but it is not reliable and is off-limits unless the user explicitly
asks for it by name. Even then, confirm before handing the identity step over.

### Drop the contact sheet on character-led runs

Product-led needs B1 (the 4-up grid) because drawing all four panels in one generation is
what keeps them consistent. Character-led doesn't, because it has something better:
`openai/gpt-image-2/edit` accepts **up to 16 input images**, so each of the four stills can
be generated with the same three anchors attached —

    [ moodboard quadrant , character sheet , real product photo ]

Coherence then comes from shared references rather than from shared pixels, which is
stronger: the grid gave four consistent panels at a quarter resolution each, while the refs
give four full-resolution panels locked to the same face, style and product.

Be clear-eyed about what this saves. It removes one generation and tightens the identity
lock, but `/edit` bills input image tokens ($8/1M), and three refs across four stills eats
most of the $0.19 the contact sheet cost. **The win is fewer steps and less drift, not
money.** You also lose the single-image approval artifact — review the four stills together
instead.

### The reference budget stops being tight

Omni Flash takes 10 refs and product-led only uses 4. Character-led should spend more:

    <IMAGE_REF_0..3>  the four B2 panel stills, in shot order
    <IMAGE_REF_4>     the character sheet  — identity anchor
    <IMAGE_REF_5>     a real product photo — product anchor

`<IMAGE_REF_5>` is worth calling out: feeding an actual listing photograph locks the piece
to the *real* product rather than a plausible invention of it, which is what HR-4
CRAFT-TRUTH is asking for anyway. Six of ten slots used, and both failure modes — wrong
face, wrong product — are anchored to something real.

### Panel rhythm, character-led

The product-led rhythm opens on still life and holds the body back until E03. Character-led
can't — an absent protagonist in E01 followed by a sudden person in E03 reads as two
different films spliced together.

| Panel | Function | Text? |
|---|---|---|
| E01 | **Character establish** — environmental portrait, piece present but not yet the subject | ✅ collection word |
| E02 | **Macro against skin** — the piece at the collarbone, material-behaviour beat, character still legible in frame | ❌ |
| E03 | **Gesture** — hand to the pendant, a turn, a settle; the one moving human beat | ✅ 2–4 words |
| E04 | **Final portrait** — character resolved and still, piece centered, hold into freeze | ❌ |

Camera vocabulary is unchanged, but `SKIN-GRAZE TRACK` and `BREATH HOLD` carry more weight
here, and `PARALLAX ORBIT (quarter-speed)` becomes usable on E04 in a way it isn't for a
static object.

### Cost, character-led single-variant

    Stage A   moodboard, medium, landscape_4_3       ≈ $0.05
    Sheet     3-shot studio sheet, high, 16:9        ≈ $0.19   (budget 2–3 tries: $0.38–0.57)
    Stage B   4 stills via /edit, high, portrait_16_9 ≈ $0.75
              input image tokens, 3 refs × 4 stills  ≈ $0.13
              text input                             ≈ $0.02
    Stage C   1 variant × 10s × $0.13/s              ≈ $1.30
    --------------------------------------------------------
    clean run: 6 images + 1 video                    ≈ $2.44
    realistic, with casting + drift re-rolls         ≈ $2.90–3.20

## 7a. When the cut comes back dead

The most common note on a technically clean editorial run is that it feels lifeless. That is
usually not a craft failure — every rule was followed — but the accumulated effect of three
defaults, all of which are fixable without leaving the flow.

**One person, doing nothing, is not a film.** Both panel rhythms put a single figure through
four beats of stillness. Restraint is the register, but restraint plus no event is just
absence. Give the reel something that *happens*: an object changing hands, a clasp closing,
a gesture completing. A four-beat arc with a turn in it reads as slow cinema; four beautiful
holds read as a screensaver.

**Add the second person as hands and forearm only.** This is the cheap way to put a
relationship on screen. Crop at the elbow, name the sleeve, and state explicitly that the
face is *never* in frame — not partly, not blurred in the background. HR-3c then still has
exactly one identity to lock, so you get a two-hander without a second character sheet and
without a second drift risk across four independent generations. It works, and it is far
safer than casting a second face for two beats.

**Check whether the light is doing it.** A cool single-window north daylight is austere by
construction — it is a museum light. If the brief wants warmth, move the light lock rather
than fighting it in the grade: a low late-afternoon sun from camera left with long soft leaf
shadows costs nothing, satisfies HR-1 identically (one named source, one ground), and
changes the temperature of the whole film. On a run that read cold, this was most of it.

**And let the face change.** An unsmiling subject across all four panels is a deliberate
editorial choice that reads as flat everywhere else. Write the expression arc into the
panels the same way you write the camera: what it starts as, what it becomes. "A smile
opening from closed" is a direction; "she smiles" is not.

Note the boundary: none of this makes an editorial reel into an ad creative. It fixes a
brand film that isn't landing. If the ask was for performance creative — a hook, a CTA, an
offer — the register is wrong at the root and the answer is `adcreative-flow.md`, not these
four fixes.

## 7b. Product fidelity — two rules learned the expensive way

**Describe construction, never a motif name.** On the trinity-pendant run, the prompt said
"three interlocking gold rings". That phrase names a *known motif* — flat circles
interlocked in one plane, the Cartier Trinity — and the model followed the words over the
attached reference photo in three of four panels, rendering flat hoops (and in the widest
shot, only two of them). The actual product was three chunky pavé-set bands threaded side
by side on the chain. Rewriting the description physically — "three short thick tubes,
roughly as deep as they are wide, threaded side by side, each pavé-set around its outer
circumference, NOT flat interlocking hoops" — fixed all three on the first retry.

The general rule: a reference image loses to a motif name the model already knows. Say what
the object *is made of and shaped like*, and explicitly negate the motif it will otherwise
reach for. This is HR-4 CRAFT-TRUTH's real failure mode, and it fails silently — every
frame looks like competent jewellery photography, just of the wrong necklace.

**One anchor per question.** The same run made the error worse by putting the product on
the character sheet as well, so two references disagreed about the piece and the panels
picked whichever the prompt wording favoured. Keep it one-to-one: the sheet owns identity
and shows no product at all, the product anchor owns the product. When a reference has to
carry both — an approved panel promoted per the rule below — say explicitly which parts of
it are authoritative.

**Promote the first correct panel to a reference.** Extreme macro renders the product
correctly most often, because at that scale the reference photo dominates. Once one panel
is right, attach it to the re-rolls of the others as an additional anchor described as
"a previously approved frame from this same shoot showing the product rendered correctly
in this exact lighting". It carries both the product *and* the scene's light, so it
transfers better than the flat listing photo alone.

Corollary for review: **zoom into the product before approving a panel.** At full-frame
scale a wrong pendant reads as fine. The error is only visible at 4–5× crop, and it is much
cheaper to catch at $0.19 a still than after the video is rendered.

## 7c. What Omni Flash will not do, no matter how you ask

Verified by measuring the output, not by trusting the prompt. Plan these as **post steps**
rather than spending re-renders trying to prompt them into existence — and remember there
is no seed, so a re-render is a different take, not a retry.

- **Tail freeze (HR-10).** Asking for "the last 1.3 seconds freeze completely" produced
  continuous motion right to the final frame — measured mean frame-to-frame delta stayed
  ~4–6 across the last 1.5s, i.e. no freeze at all. A later run measured 11–20 on the same
  instruction, so it does not degrade gracefully either. Do it in the edit: hold a chosen
  frame over the tail and keep the original audio bed. One ffmpeg concat, free.

  **Choose the hold frame, don't take the default.** Sample four candidates either side of
  the cut point and look at them together before picking. You are selecting the last thing
  the viewer sees — you want the fullest expression, the product unobstructed by a hand,
  and no mid-blink. Picking well is the whole reason this step is better done in post than
  prompted, and it costs one extra ffmpeg call.
- **On-screen text (HR-2).** Don't ask for it at 720p. Composite in the edit where you
  control cap-height.
- **Exact shot timings.** The four shots arrive in the right order with the right content,
  but the cut points drift from the 2.5s grid. If timing matters, cut the clip yourself.

What it *does* honour reliably: shot order and composition from per-shot references,
identity across shots when a character sheet is bound, product form when an anchor is
bound and described by construction, one consistent light, the audio brief including the
bans, **the frame-rate and shutter direction** (24fps / 180-degree shutter genuinely
suppresses the sped-up look), **per-shot lens and travel-distance specs**, **separately
written performer beats**, and **"a face never in frame"** for a cropped second person.

One liberty seen: on a macro beat it simplified a pearl-and-gold chain to a plain cable
link while rendering the pendant correctly. Anchoring and construction-description reduce
this but do not eliminate it at macro scale, and with no seed there is no retry — only a
different take.

**Check the tail before delivering.** Frame-delta over the last second is a two-line
script and catches this in seconds:

    ffmpeg -ss <t> -i reel.mp4 -frames:v 1 out.png   # sample a few, diff them

## 8. Run order

Three human gates, and none of them are optional — each sits immediately before the step
that would be expensive to undo.

**Product-led**

1. Stage A → 4 quadrants → **GATE 1: human picks the style.**
2. Write `style` (4 slots) + `palette_lock` (3 hexes) from the pick. Fix one light, one ground.
3. Stage B → contact sheet → **GATE 3: approve the board** → then the 4 standalone stills.
4. Stage C → 4 refs bound `<IMAGE_REF_0..3>`, `duration: 10`, 3 match cuts, audio brief.
5. Log response ids and actual billed cost.

**Character-led** — same spine, plus the casting gate and no contact sheet:

1. Stage A → 4 quadrants → **GATE 1: human picks the style.**
2. Write `style` + `palette_lock`. Fix one light, one ground.
3. **GATE 2: character source** — upload / Pinterest / in-flow (see §7). Nothing with a
   face in it gets generated before this is answered.
4. Character sheet (skipped if the upload is usable as-is) → **GATE 3: approve the face.**
   Re-roll here freely; it is the cheapest place in the pipeline to change your mind.
5. Four stills via `gpt-image-2/edit`, each against [quadrant, sheet, product photo] →
   review the four together.
6. Stage C → refs bound `<IMAGE_REF_0..5>`, `duration: 10`, 3 match cuts, audio brief.
7. Log response ids and actual billed cost.

The gates are ordered by cost of reversal, which is why casting comes before the sheet and
the sheet before the stills: a wrong style costs $0.05 to redo, a wrong face costs the
whole downstream run, and a wrong video costs $1.30 with no seed to get back to it.

Skeleton: `../assets/editorial-flow.template.json`.
