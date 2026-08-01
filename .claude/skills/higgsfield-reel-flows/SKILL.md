---
name: higgsfield-reel-flows
description: Run gated 3-stage AI product-reel pipelines on Higgsfield — moodboard → storyboard → video, with closed camera-move and transition vocabularies, palette locks, and hard rules. Three variants: highMD-flow for hyperkinetic product reels (Seedance, 15s, 6 panels), editorial-flow for Indian editorial jewellery (gpt_image_2 + Gemini Omni Flash reference-to-video, 10s, 4 panels), and adcreative-flow for performance ad creative (20s, 7 beats, hook-first, CTA, testable hook variants). Use this skill whenever the user wants a product reel, kinetic or editorial video, jewellery campaign film, Meta or performance ad creative, moodboard or storyboard for a video, or mentions highMD-flow, highMD-board, highMD-clip, editorial-flow, adcreative-flow, Seedance, omni flash, reference-to-video, palette_lock, DRAMATIC transitions, named camera moves, hook rate, CTA, safe zones, or a 4/6/7-panel storyboard — even if they only paste a product image and say "make a reel" or name a collection. Also use it when reviewing, costing, or debugging an existing run's JSON.
---

# Higgsfield reel flows

Three sibling pipelines that share one architecture: **spend a little to lock style, then
spend the rest to render it.** All three go moodboard → storyboard → video, with a human pick
in the middle. Everything below is the shared model; the per-flow grammar and vocabularies
live in `references/`.

## Pick the flow first

| Signals | Flow | Read |
|---|---|---|
| Kinetic/hype product reel, tech or gadget, impact energy, "make it pop", Seedance, 15s, 6 panels, `DRAMATIC` transitions | **highMD-flow** | `references/highmd-flow.md` |
| Jewellery, editorial, campaign stills, Indian/bridal, slow and quiet, omni flash, reference-to-video, 10s | **editorial-flow** | `references/editorial-flow.md` |
| Paid/performance ad creative, Meta or Reels ads, hook, CTA, offer or price on screen, A/B or variant testing, 20s, 7 beats | **adcreative-flow** | `references/adcreative-flow.md` |

**Register beats flow name.** If the ask says "ad creative", "performance", "Meta", "CTA" or
"hook", route to adcreative-flow even when the user names one of the other two — the sibling
flows open on restraint or on a build-up, and neither opening survives a feed. A brand film
and an ad creative are different deliverables, and only one of them asks for the sale. Say so
once and route accordingly rather than producing a beautiful reel that converts nothing.

Read the matching reference **before writing any prompt text.** All three flows depend on closed
vocabularies you cannot reconstruct from memory, and the two sets are mutually banned —
using highMD's `CRASH-OUT REVEAL` in an editorial jewellery reel is the single most common
way these runs come out wrong.

If the request is genuinely ambiguous (a product that could go either way, e.g. a watch),
ask which temperament they want rather than guessing. Kinetic and editorial produce
completely different films from the same object.

Editorial splits again into **product-led** (the piece is the subject, a body appears only
as a scale cue) and **character-led** (a person is in every panel and carries the film).
Character-led needs an identity lock and swaps HR-3b for HR-3c — see §7 of the editorial
reference. Ask which one if it isn't stated; "shoot" and "model" usually mean
character-led, "product reel" usually doesn't.

On character-led runs there is a **casting gate before any face is generated**: the user
may upload their own character reference, have one built from a Pinterest scrape, or let
the flow cast one cold. Uploads win outright and skip casting entirely. Never generate a
face before asking — a re-cast invalidates every generation downstream of it. Do not route
casting to the `persona-factory` skill unless the user names it.

## The shared architecture

### Stage A — moodboard, ~7 credits

`gpt_image_2`, 3:2, 2k. Generates **4 candidate styles in a 2×2 grid**, and a human picks
one quadrant.

This is the load-bearing insight of both pipelines: style is *discovered here*, not
asserted upfront. So the job's `style` string gets written **after** Stage A, from the
pick. Don't write it beforehand and don't skip the pick — present the quadrants and wait.
Record the pick as position **plus prose description**, because Stage B reads the prose.

The prompt is 4 fixed sentences and only the last one varies per job:
provenance/era cue → grid instruction → mode declaration → `Subject:` line. The subject
line always widens in three rings — `<exact product>, <category>, <aspirational category>`
— so the model gets specificity and register at once.

### Stage B — storyboard, ~7 credits (more if per-panel stills are needed)

`gpt_image_2`, pointed at the *picked quadrant* of the Stage A image. That's how style
transfers without re-describing it in prose, which is why the quadrant position is worth
recording.

Panels are wall-clock contiguous — `duration / panel_count` each, no gaps, no overlap —
and every panel carries exactly five keys:

```
id       P01../E01..              stable handle the transition list refers to
time     "0.0–2.5s"               en-dash, seconds suffix
content  "MOVE NAME: what happens"  prose; must contain the signature gimmick
text     "COPY" | null            on-screen copy, or null for a silent panel
camera   "MOVE A → MOVE B"        two named moves from the closed set, arrow-joined
```

`palette_lock` is exactly **3 hexes** — ink / accent / paper. Three is not a stylistic
preference; it's what keeps six independently-generated panels looking like one film.

### Stage C — video

Enhancer → video model. Transitions are always **`panel_count − 1`**, one per seam, each
type used once, and always *match cuts on a physical event* — never cross-fades. Audio is
briefed as a **positive list followed by explicit bans**, because these models will
otherwise reach for stock music.

Render **2 variants** so there's something to choose between — or **1** when the board is
already approved and you're rendering a known-good storyboard rather than exploring. Where
the model has no seed, a second variant is a different take, not a safety net, so the case
for two is choice rather than insurance.

**Text, logo, CTA and price are never baked into a generation.** They change per market and
per test while the render does not, and these models render type badly at delivery
resolution. Carry them as panel `text` values and composite in post.

## Rules that hold across both flows

**Camera moves and transition types are closed sets.** Reuse the listed names verbatim.
Inventing a new move name gets you a generic interpretation — the named moves work because
they're consistent enough to have become reliable handles.

**Recirculate the camera moves.** Every panel is `X → Y`, and the same small set of moves
is reused across the reel rather than spending a fresh name on every slot — the keyboard
example uses **8 distinct moves across 12 slots**, with four of them appearing twice.
On top of that, aim for **two or three seams that are true handoffs**, where a panel's
trailing move returns as a later panel's leading move (in the example: `HYPERKINETIC
ORBITAL SWEEP` from P02 leads P05, `SHATTER PUSH-THROUGH` from P03 leads P06). Reuse plus
a couple of handoffs is what makes cut-together shots read as one continuous camera. Don't
force every seam to hand off — the source reel doesn't, and it reads fine. The final panel
is the only one allowed to end on non-moves (a settle and a `tail freeze`).

**Slot 3 of the `style` string carries the film.** The 4-slot grammar is
`<palette/design-school>, <energy register>, <signature behaviour>, <typography school>`.
Slot 3 — shattering rock, or light crawling across a polki facet — is the one thing
repeated in every panel's `content`. Without it the panels drift apart.

**Text cadence is on/off, and copy is short.** On-screen text lands on alternating panels
only (P01/P03/P05 at six panels, E01/E03 at four), so the reel breathes. Copy is a couple
of words or two clipped sentences, all-caps. Never a full sentence, never a feature claim,
never a price.

**Spend cheaply on the disposable stages.** Moodboards and contact sheets are judgement
artifacts — you are reading style and composition, not detail — so run them at `medium` and
keep `high` for the stills the video actually inherits. And generate independent stills in
**parallel**: they share anchors and a preamble but nothing else, so coherence comes from
the shared references rather than from generation order.

**Decide the flow variant before Stage A, not after.** The moodboard is the style anchor
every later stage reads, so it has to be shot for the film you're actually making — a
still-life board cannot carry wardrobe, styling or how light falls on skin, and pointing a
character-led Stage B at one means re-rolling. At `medium` a re-roll is trivial; salvaging
by describing the missing half in prose downstream is exactly the "assert the style instead
of discovering it" failure the gate exists to prevent.

**Name the move, then specify it.** A move name gets you the shape of the camera and
nothing else. Attach a lens, a mount and a travel distance to every named move, state a
global standard once (frame rate, shutter, mount discipline, maximum travel per shot), and
write the **performer's** beat as a separate sentence from the camera's. Collapsing the two
reliably produces a camera that performs and a subject who drifts.

**Log the hard rules you actually applied.** `hard_rules_applied` is an audit trail written
at the end of a run, not an input. Cite only rules the run really enforced — the HR set
differs between the two flows, and editorial-flow authors several of its own.

**Never skip A and B to get to C.** In highMD the reason is economic (video is ~95% of
spend). In editorial-flow video is nearly free, but Omni Flash *requires* a reference image
and its output is only as art-directed as the stills you feed it. Different reason, same
rule.

## Producing the run

Fill the matching skeleton in `assets/` rather than writing JSON from scratch — the
skeletons already encode the panel counts, the transition lists, and the HR audit strings:

- `assets/highmd-flow.template.json`
- `assets/editorial-flow.template.json`
- `assets/adcreative-flow.template.json`
- `assets/examples/highmd-keyboard-reel.json` — a real completed highMD run, useful for
  seeing how filled-in `content` and `camera` values actually read.

Keep every `job_id` / response id and the real billed cost in the JSON as you go. These
runs get revisited, and a reel you can't trace back to its moodboard can't be iterated on.

Where the tooling is uncertain — an endpoint's exact parameter names, a live price — say so
and check before spending, rather than filling in a plausible value. Both references carry
a caveats section noting what is verified and what isn't.
