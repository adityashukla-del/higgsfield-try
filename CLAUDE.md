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
