# adcreative-flow — performance ad creative, prompting model

Third sibling. Derived from `highmd-flow.md` by keeping the architecture and replacing
the grammar. Read this **and** the register sibling you are borrowing from (see §2).

Brief that governs every choice below: **the first 1.5 seconds decide whether the other
18 exist.** Everything else is downstream of the hook.

The other two flows optimise for a film someone chose to watch. This one optimises for a
film someone is trying to scroll past.

---

## 0. Job envelope

| Field | Value | Why |
|---|---|---|
| `workflow` | `adcreative-flow` | |
| `objective` | `conversions` / `traffic` / `awareness` | changes what A07 asks for |
| `funnel_stage` | `cold` / `warm` / `retargeting` | cold needs more A02, retargeting needs almost none |
| `duration` | **20**, or **10** | 20s runs 7 beats; 10s runs the 4-beat cut in §1 |
| `panels` | **7 or 4, non-uniform** | see §1 — never uniform at either length |
| `aspect_ratio` | **9:16** master | crop to 4:5 and 1:1, never letterbox |
| `resolution` | 1080p where the model allows | 720p is survivable in-feed, marginal for macro proof |

**Duration is the first thing to check against your video model,** because it picks the beat
structure. Omni Flash caps at 10s, so a run on it takes the 4-beat cut. A 20s-capable model
takes the 7-beat one. A third option, when 20s is wanted but unavailable, is to render two
passes and cut them together in post — viable, but it costs two renders and a seam you have
to hide, so take the 4-beat cut unless the arc is genuinely required.

What you must not do is silently compress seven beats into ten seconds. You will lose the
CTA, which is the only beat that asks for the sale.

## 1. The seven beats — closed set, fixed order, non-uniform

| id | time | function | text? |
|---|---|---|---|
| A01 | 0.0–1.5s | **HOOK** — the scroll-stopper, in frame one | ✅ hook line |
| A02 | 1.5–4.0s | **CONTEXT / TENSION** — the occasion, need, or objection surfaced | ✅ setup |
| A03 | 4.0–7.0s | **PRODUCT REVEAL** — first clear, unambiguous look | ❌ |
| A04 | 7.0–10.5s | **PROOF / DETAIL** — the macro that answers the objection | ✅ proof |
| A05 | 10.5–14.0s | **IN-USE** — the product doing its job, on a real person | ❌ |
| A06 | 14.0–17.5s | **PAYOFF** — the emotional resolve | ✅ payoff |
| A07 | 17.5–20.0s | **CTA / END CARD** — action and offer | ✅ cta |

**Do not equalise these.** highMD's `duration / panel_count` grid is the wrong instinct
here: 20/7 is 2.86s each, which starves the hook of urgency and gives the CTA more time
than it can hold attention for. The hook is short because it must be; the CTA is 2.5s
because that is how long a price and a button take to read.

Text lands on **A01, A02, A04, A06, A07** — a denser cadence than either sibling flow,
because ad text is functional rather than rhythmic. A03 and A05 stay silent so the product
and the person get a clean frame each.

`palette_lock` is still exactly 3 hexes, same reason as the siblings.

### The 10-second cut — four beats, each doing two jobs

Sometimes 20s isn't available: the video model caps at 10 (Omni Flash does), the placement
is a pre-roll or a Stories slot, or the brief simply says ten. **Do not compress seven beats
into ten seconds.** 10/7 is 1.43s a beat, which is below the read time of the CTA and below
the dwell time the proof beat needs to actually prove anything. You get seven beats that
each fail.

Cut to four instead, and let each survivor carry two functions:

| id | time | function | carries | text? |
|---|---|---|---|---|
| A01 | 0.0–1.5s | **HOOK** | hook | ✅ hook line |
| A02 | 1.5–4.5s | **REVEAL** | context + product reveal | ❌ |
| A03 | 4.5–7.5s | **PROOF-IN-USE** | proof + in-use + payoff | ✅ proof |
| A04 | 7.5–10.0s | **CTA** | payoff resolve + offer | ✅ cta |

The two fixed points survive untouched: the hook still gets 1.5s and the **CTA still gets
2.5s**, because those durations are set by human read speed, not by the beat count. All the
compression is absorbed by the middle two, which go to 3s each.

**Be clear-eyed about what you lose.** The seven-beat cut has an arc — tension, then
resolve. The four-beat cut does not; it is a direct-response asset that shows, proves and
asks. Emotional narrative is the first casualty of a 10-second runtime and no amount of
craft recovers it. If the campaign needs the story, the 10s cut is the wrong deliverable and
the answer is a longer runtime or a different model, not a tighter edit.

Two things stay non-negotiable at any runtime: AR-1 (hook in frame one) and AR-7 (an
explicit CTA). A 10s creative that drops either is a brand film that happens to be short.

At four beats the recirculation target drops to ~5–6 distinct moves across 8 slots with at
least one true handoff — the same discipline editorial-flow §2 uses, since it is the same
panel count.

## 2. Camera vocabulary — inherited, not invented

**This flow does not define its own camera set.** It borrows one:

| Product register | Borrow from | Set |
|---|---|---|
| gadget, tech, sportswear, energy, impact | `highmd-flow.md` | `CRASH-OUT REVEAL`, `SHATTER PUSH-THROUGH`, `WHIP-PAN SMEAR`, … |
| jewellery, beauty, apparel, home, food | `editorial-flow.md` | `SLOW PUSH-IN`, `CREEPING MACRO DRIFT`, `SKIN-GRAZE TRACK`, … |

A third mutually-banned vocabulary would be a third way to get it wrong for no gain. Pick
the sibling whose temperament fits the product, use its set verbatim, and **stay inside
it** — the two remain mutually banned, and the ban is exactly as load-bearing here.

Recirculation discipline is inherited too: 14 slots at seven beats, so target ~7–9 distinct
moves with two or three true handoffs. A07 ends on a settle and a `tail freeze`.

Every move also carries a **lens / mount / travel** spec (AR-5). Naming the move gets you
the shape; specifying the glass and the distance gets you the craft. State a global standard
once — frame rate, shutter, mount discipline, maximum travel per shot — then a per-shot
lens and distance. Without it, generators default to a drifting handheld wobble that reads
as stock.

## 3. Hook grammar — the one section worth re-reading

The hook is not an introduction. It is not a title card, it is not an establishing shot,
and it is not the product logo. It is the frame that makes a thumb stop, and it has to work
in **frame one** — not build to something by second three.

Four hook types that work, roughly in order of reliability:

1. **Face + reaction.** A human face in frame one, mid-emotion. The most reliable hook
   available, and the reason highMD's HR-3 REALISM BAN is inverted here (AR-13).
2. **Problem, stated visually.** The buyer's actual frustration, shown not narrated.
3. **Pattern interrupt.** Something the feed does not contain — an unexpected motion, a
   hard cut into a close-up, an object doing something objects do not do.
4. **Offer, stated flat.** Price or promise as the first thing on screen. Weakest for cold,
   strongest for retargeting where the product is already known.

What does not work as a hook: a slow reveal, a logo, an establishing wide, a mood shot, or
anything that requires patience. Both sibling flows open on exactly these — editorial opens
on negative space and restraint, highMD builds to its impact. **Neither opening is usable
here.** This is the single largest difference between the three flows, and the most common
way a beautiful reel converts nothing.

## 4. Sound-off discipline (AR-2)

Assume the audio never plays. Every beat carries a `sound_off_read` field stating what it
communicates muted; if that field is hard to fill for a beat, the beat is not working.

Consequences: the meaning lives in image and overlay, audio only enhances; no beat may
depend on a voiceover line; and the CTA card must state the whole offer in text, because
for most of the audience it is the only part they will "hear."

Brief audio the sibling way — positive list, then explicit bans — but brief it as
*enhancement*, never as load-bearing.

## 5. Safe zones and ratios (AR-3)

Keep the top **14%** and bottom **20%** clear of anything load-bearing — product, face,
copy. That band is platform chrome: profile row, caption, CTA button. It is the cheapest
mistake to avoid and the most common one to ship.

Master at 9:16, then reframe to 4:5 and 1:1. **Reframe, do not letterbox** — a pillarboxed
9:16 in a 1:1 slot reads as a repurposed asset and performs like one. Check the safe zones
again after each crop; they move.

## 6. Text, logo, price — post only

Never baked into generation, for three reasons: generators render type badly at delivery
resolution, copy changes per market and per test while the render does not, and price and
offer change without warning. Composite in post where cap-height, safe zones and legibility
are under your control.

Copy is short and functional. Hook ≤5 words, body ≤6, CTA is the action plus the offer.
AR-4 holds throughout: **one claim per creative.** A feature list converts nothing.

## 7. The variant axis (AR-10)

highMD renders two variants of the same board. That is untestable — two reels differing in
several ways at once cannot tell you which difference won, so the next run learns nothing.

Instead: **one body, N hooks.** A01 varies, A02–A07 are byte-identical, and the winning
hook is attributable to exactly one named variable. Three hooks from three different types
in §3 is a good default; more than four is usually spend without insight.

Hold constant and say so in `variant_axis.held_constant`. When the axis has to be something
other than the hook — offer framing, CTA wording, the proof beat — that is fine, but change
one thing, name it, and write what it proved into `performance.learning`.

## 8. Cost model

Cost is dominated by beat count, not by variants, because the hook-only axis is cheap:

    Stage A   moodboard, medium                          ~1 image
    Sheet     character sheet, high (if a person recurs) ~1 image
    Stage B   7 beat stills, high                        ~7 images
              + (N-1) extra hook stills                  ~2 images at N=3
    Stage C   N renders x 20s                            the bulk of it

Two economies worth taking: generate the hook stills as a batch against the same anchors
(they differ only in framing and expression), and reuse a locked character sheet across
every creative for that persona — casting is a one-time cost amortised over a campaign, not
a per-creative one.

## 9. Hard rules

Numbered **AR-** to keep them distinct from the sibling HR sets. AR-5, AR-6, AR-9 are
carried from highMD; AR-11 and AR-12 from editorial (§7b and §7c respectively, both learned
expensively); the rest are authored for this flow.

| id | rule |
|---|---|
| AR-1 | **HOOK-IN-1.5** — the scroll-stopper lands in frame one, not built up to |
| AR-2 | **SOUND-OFF LEGIBLE** — every beat readable muted; audio enhances, never carries |
| AR-3 | **SAFE ZONES** — nothing load-bearing in the top 14% or bottom 20%, in any ratio |
| AR-4 | **ONE CLAIM** — one message per creative |
| AR-5 | Named camera moves per shot, plus a lens / mount / travel spec |
| AR-6 | Match cuts between beats, no cross-fades |
| AR-7 | **CTA PRESENT** — explicit end card with action and offer |
| AR-8 | **CLAIM TRUTH** — every claim substantiable; price and offer match the live PDP |
| AR-9 | Strict 3-colour palette lock |
| AR-10 | **TESTABLE AXIS** — variants differ on exactly one named variable |
| AR-11 | **PRODUCT-CORRECT** — described by construction, bound to a real listing photo, motif names explicitly negated |
| AR-12 | **IDENTITY LOCK** — where a person recurs, one identity, anchored to a product-free character sheet |
| AR-13 | **REALISM PERMITTED** — highMD's HR-3 REALISM BAN is inverted; photoreal people are usually required |

AR-1, AR-2 and AR-10 are the three doing the work that separates this from a brand film.

## 10. Run order

1. Write `offer` and `audience` **first**, before any generation. The objection in
   `audience` determines what A04 has to prove, and the hook cannot be written without it.
2. Stage A → 4 quadrants → **GATE 1: human picks the style.**
3. Write `style`, `palette_lock`, and pick the camera vocabulary sibling (§2).
4. Character sheet if a person recurs → **GATE 2: approve the face.** Reuse across the
   campaign rather than re-casting per creative.
5. Stage B → 7 beat stills against [quadrant, sheet, product photo] → **GATE 3: review the
   beats together**, zoom-checking the product per AR-11.
6. Write the hook variants → generate the extra A01 stills.
7. Stage C → N renders, body identical → post: overlays, logo, end card, ratio crops.
8. Fill `compliance` before launch, `performance` after.

## 11. Known caveats

- **Duration vs model.** Verify the model's ceiling before planning beats — it decides
  whether you are writing seven beats or four, and rewriting a beat map after the stills
  exist wastes the stills.
- **The hook is the weakest thing to generate and the most important thing to get right.**
  Budget re-rolls here, not on the body beats. A perfect A03 with a dead A01 is a dead
  creative.
- **This flow is not verified end-to-end.** The architecture is inherited from two flows
  that are, and AR-11/AR-12 come from a real run's failures — but the beat timings, the
  hook taxonomy in §3 and the cost model are authored, not measured. Treat the first
  campaign as calibration and write what you learn into `performance.learning`.
- **Platform policy changes faster than this document.** Check current safe-zone
  percentages, disclosure requirements and claim rules before a launch; do not trust §5's
  numbers indefinitely.

Skeleton: `../assets/adcreative-flow.template.json`.
