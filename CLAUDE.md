# higgsfield-try

Memory for Higgsfield motion-design workflows.

## highMD-flow

A 3-stage kinetic product-reel pipeline (moodboard → 6-panel storyboard → Seedance
video variants). Whenever a request involves highMD-flow, highMD-board, highMD-clip,
a 6-panel storyboard, named camera moves, `DRAMATIC` transitions, or `palette_lock`,
read the full spec first:

- **`.claude/memory/highmd-flow.md`** — the prompting model: stage-by-stage prompt
  grammar, the closed camera-move and transition vocabularies, panel rhythm, text
  cadence, hard rules (HR-*), and the credit model.
- **`.claude/memory/templates/highmd-flow.template.json`** — copy-and-fill skeleton.
- **`.claude/memory/examples/highmd-keyboard-reel.json`** — the reference run
  (60% mechanical keyboard, black/yellow brutalist, 284 credits).

Non-negotiables when running it:

- Camera moves and transition types are **closed sets**. Reuse the listed names; do
  not invent new ones.
- Stage A and Stage B are 7-credit gates before a 135-credit/variant render. Always
  run them, and get a human pick on the Stage A quadrant before proceeding.
- Exactly 3 palette hexes, 6 panels, `panels - 1` transitions, on-screen text on
  P01/P03/P05 only.
- SFX-only audio, stated as a positive list plus `No music, no voiceover.`

## editorial-flow

Sibling pipeline for **Indian editorial jewellery** reels — `gpt_image_2` for the moodboard
and board, **Gemini Omni Flash reference-to-video** for the clip. Same 3-stage gate
architecture as highMD-flow, inverted temperament, different Stage C contract. Read
**`.claude/memory/editorial-flow.md`** (+ `templates/editorial-flow.template.json`) whenever
a request involves editorial jewellery, omni flash, reference-to-video, or Indian
campaign-stills styling.

Non-negotiables:

- **10s / 4 panels × 2.5s / 3 transitions.** Omni Flash caps at 10s; 6 panels would mean
  1.67s holds, which kills the slow-cinema read.
- Stage B emits **individual per-panel stills**, not just a 4-up grid — those stills *are*
  Stage C's role-tagged references. Omni Flash requires ≥1 reference and cannot read a grid
  as four shots.
- Set `duration: 10` explicitly; the endpoint defaults to 8s.
- 720p and 9:16/16:9 only. Audio is generated natively — no separate audio pass.
- Editorial camera vocabulary only; the highMD kinetic set (`CRASH-OUT REVEAL`,
  `SHATTER PUSH-THROUGH`, …) is banned here.
- Cost inverts: video is ~$2.60, not 95% of budget. Gates exist for style control, not economy.
