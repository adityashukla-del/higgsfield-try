# highMD-flow — prompting model (learned spec)

Reconstructed from `../assets/examples/highmd-keyboard-reel.json` (60% mechanical keyboard kinetic
reel, seedance_2_0, 15s). This is the **prompting model**, not just that one run: the
JSON is one instantiation of a fixed 3-stage pipeline with a fixed vocabulary.

---

## 0. Job envelope

Every highMD-flow run opens with a header that is decided **once** and then never
drifts across stages. Downstream prompts inherit it verbatim.

| Field | Role | Keyboard run |
|---|---|---|
| `workflow` | pipeline id | `highMD-flow` |
| `project` | subject, in product language | `60% mechanical keyboard kinetic reel` |
| `style` | the whole aesthetic in one comma string | `black/yellow brutalist, hyperkinetic, rock-shatter impact energy, graffiti typography` |
| `duration` | seconds, total | `15` |
| `aspect_ratio` / `resolution` | final delivery | `16:9` / `1080p` |
| `model` | video model | `seedance_2_0` |

`style` is the single most load-bearing string in the whole flow. Its grammar is
**4 slots, comma-separated**:

    <palette/design-school>, <energy register>, <signature physical gimmick>, <typography school>
    black/yellow brutalist,   hyperkinetic,      rock-shatter impact energy,   graffiti typography

The "signature physical gimmick" (here: shattering rock + yellow paint) is what makes
every panel feel like one film. Pick one and repeat it in every panel's `content`.

---

## 1. Stage A — Foundation moodboard

- tool `higgsfield_generate_image`, model `gpt_image_2`, `3:2`, `2k`, ~7 credits.
- Purpose: **generate 4 candidate styles, then a human picks one quadrant.** Style is
  discovered, not asserted, so the top-level `style` string above is really written
  *after* this stage.
- Prompt grammar — 4 sentences, in this order:

  1. **Provenance / era cue** — `behance / dribbble style design, 2026 motion design vibe.`
  2. **Grid instruction** — `4 DIFFERENT motion design styles in a 2x2 grid.`
  3. **Mode declaration** — `HIGH MOTION mode: CGI commercial register, kinetic energy, peak-action.`
  4. **Subject, escalating synonyms** — `Subject: 60% mechanical keyboard, tech accessory, premium desk gadget.`

  Sentence 4's pattern is `<exact product>, <category>, <aspirational category>` —
  three widening rings so the model gets both specificity and register.

- Output recorded as `picked_frame`, both position and description:
  `TOP-LEFT (black/yellow brutalist with shattered rock debris)`. Position alone is
  not enough — the prose is what Stage B actually reads.

## 2. Stage B — 6-panel storyboard

- tool `higgsfield_enhancer (flow: highMD-board)` → `higgsfield_generate_image`,
  `gpt_image_2`, ~7 credits for the whole board (one image, six panels).
- Carries `foundation_source: moodboard-pick` + `foundation_position: TOP-LEFT` —
  i.e. the enhancer is pointed at a **quadrant of the Stage A image**, which is how
  style transfers without re-describing it.
- `duration / 6` = 2.5s per panel. Panels are wall-clock contiguous, `0.0–2.5`,
  `2.5–5.0`, … `12.5–15.0`. No gaps, no overlap.
- Each panel is exactly 5 keys:

  ```
  id      P01..P06                     stable handle for the transition list
  time    "0.0–2.5s"                   en-dash, seconds suffix
  content "MOVE NAME: what happens"    prose, includes the signature gimmick
  text    "IMPACT MODE" | null         on-screen copy, or null for a silent panel
  camera  "MOVE A → MOVE B"            two named moves, arrow-joined
  ```

- `palette_lock`: exactly 3 hexes — `#0B0B0D` (near-black), `#E6D100` (accent),
  `#EDEDED` (off-white). Ink / accent / paper. Restated per-board so it survives
  the enhancer.

### Panel rhythm (the actual structure worth copying)

| Panel | Function | Text? |
|---|---|---|
| P01 | **Reveal** — product arrives by violence | ✅ mode label |
| P02 | **Anatomy** — underside / side profile, inside the gimmick | ❌ |
| P03 | **Extreme macro** — one hero detail (ESC key + switches) | ✅ imperative |
| P04 | **Plunge / scale** — top-down, product moving through debris | ❌ |
| P05 | **Hero 3/4** — the beauty shot, graphic overlay rings | ✅ tagline |
| P06 | **Final centered hero** — symmetric, framed by the gimmick | ❌ |

Text lands on odd panels only (1, 3, 5) — a 2.5s-on / 2.5s-off cadence. Copy is
2 words or 2 clipped sentences max, all-caps, imperative or declarative:
`IMPACT MODE` / `PRESS. BREAK.` / `STAY SHARP.` Never a full sentence, never
lowercase, never a feature claim.

### Camera-move vocabulary (closed set — reuse, do not invent)

    CRASH-OUT REVEAL          product bursts into frame through a barrier
    VERTIGO PULL              dolly-zoom, background stretches
    DROP-DIVE PAST            top-down plunge past the subject
    HYPERKINETIC ORBITAL SWEEP  fast arc around the hero
    MATCH-FRAME SWING         swing that lands on a matching composition
    SHATTER PUSH-THROUGH      camera punches through breaking material
    WHIP-PAN SMEAR            motion-blurred lateral whip
    micro-stutter settle      final easing beat (P06 only)
    tail freeze               hold on the last frame (P06 only)

Recirculation rule: every panel's `camera` is `X → Y`, and the vocabulary is **reused
densely rather than spent once** — this reel uses 8 distinct moves across 12 slots, with
`CRASH-OUT REVEAL`, `VERTIGO PULL`, `HYPERKINETIC ORBITAL SWEEP` and `SHATTER PUSH-THROUGH`
each appearing twice. Two of the five seams are true handoffs, where a trailing move
returns as a later leading move: P02's `HYPERKINETIC ORBITAL SWEEP` leads P05, and P03's
`SHATTER PUSH-THROUGH` leads P06. The other three seams don't hand off and the reel still
reads continuous — so aim for two or three handoffs, not five. P06 is the only panel that
ends on non-moves (`micro-stutter settle, tail freeze`).

## 3. Stage C — video variants

- tool `higgsfield_enhancer (flow: highMD-clip)` → `higgsfield_generate_video`,
  `seedance_2_0`. `variant_count: 2`, **135 credits per variant**.
- `transitions`: exactly `panels - 1` = 5 entries, each
  `DRAMATIC <TYPE> (P0n→P0n+1)`. Closed type set, each used once:

      DRAMATIC COLLAPSE           P01→P02
      DRAMATIC LIGHT SWEEP        P02→P03
      DRAMATIC OBJECT MORPH       P03→P04
      DRAMATIC PARTICLE DISSOLVE  P04→P05
      DRAMATIC UNFURL             P05→P06

  All are *match cuts* — physical events, not editorial fades (see HR-6).
- `audio` is a **negative-constrained SFX brief**: a positive list, then explicit
  bans. `SFX-only: bass impacts, rock/glass clinks, whooshes, low rumble, particle
  hiss. No music, no voiceover.` The SFX list mirrors the gimmick (rock/glass because
  the gimmick is shattering rock).

---

## 4. Hard rules (HR-*) — global constraints, asserted at the end of the job

Recorded as `hard_rules_applied`, i.e. an audit trail rather than an input. Known ids:

| id | rule | enforced where |
|---|---|---|
| HR-2 | MIN-TEXT: all on-screen text ≥ headline cap-height | panel `text` |
| HR-3 | REALISM BAN: no photoreal humans | every `content` |
| HR-5 | Named camera moves per shot | panel `camera` |
| HR-6 | Match-cut morphs between shots (no cross-fades) | Stage C `transitions` |
| HR-9 | Strict 3-color palette lock | `palette_lock` |
| HR-10 | Tail freeze on final 1.3s | P06 `camera` |

Gaps at HR-1, 4, 7, 8 → the ruleset is larger than this run surfaced; only cite
rules a run actually applied.

## 5. Credit model

    Stage A  image           7
    Stage B  storyboard      7
    Stage C  2 × 135       270
    total                  284

Video is **95% of cost**. That is why A and B exist: two 7-credit gates and a human
pick before anything 135-credit renders. Never skip straight to Stage C.

`status` tracks the render (`rendering (Stage C in progress)`), and every stage keeps
its `job_id` / `job_ids` for retrieval.

---

## 6. How to run this for a new product

1. Stage A: swap only the `Subject:` sentence (product, category, aspirational
   category). Keep sentences 1–3 verbatim. Render, present 4 quadrants, **ask which**.
2. Write `style` as the 4-slot string from the picked quadrant; pull 3 hexes from it
   into `palette_lock`.
3. Stage B: fill the 6-panel rhythm table with the new product, reusing the camera
   vocabulary and chaining moves. Text on P01/P03/P05 only, ≤2 words or 2 clipped
   sentences.
4. Stage C: 5 `DRAMATIC` transitions, one per seam, each type used once. Audio =
   positive SFX list drawn from the gimmick + `No music, no voiceover.`
5. Render 2 variants. Log job ids and credits.

Skeleton to copy: `../assets/highmd-flow.template.json`.
