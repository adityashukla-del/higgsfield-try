# higgsfield-try

Higgsfield motion-design workflows, packaged as a skill.

## higgsfield-reel-flows

All three reel pipelines live in **`.claude/skills/higgsfield-reel-flows/`** and load
automatically when a request matches. Invoke explicitly with
`/higgsfield-reel-flows` if it doesn't trigger on its own.

- `SKILL.md` — flow router + the shared 3-stage architecture (moodboard → storyboard
  → video, human pick in the middle, closed vocabularies, palette lock, text cadence).
- `references/highmd-flow.md` — hyperkinetic product reels. Seedance, 15s, 6 panels,
  `DRAMATIC` transitions, ~284 credits.
- `references/editorial-flow.md` — Indian editorial jewellery. `gpt_image_2` +
  Gemini Omni Flash reference-to-video, 10s, 4 panels, ~42 credits + ~$2.60.
- `references/adcreative-flow.md` — performance ad creative. 20s, 7 non-uniform beats,
  hook-first, CTA end card, one body × N hook variants. Borrows a camera vocabulary from
  whichever sibling fits the product rather than defining a third.
- `assets/` — fill-in skeletons for all three flows, plus the keyboard reel as a worked example.

The two camera-move vocabularies are **mutually banned** — kinetic moves in an editorial
jewellery reel (or vice versa) is the main failure mode. Read the matching reference
before writing prompt text.

**Register beats flow name when routing.** "Ad creative", "Meta", "performance", "hook" or
"CTA" means adcreative-flow even if the user names a sibling. highMD and editorial both
produce brand films; neither asks for the sale, and neither opening survives a feed.

## Recording what runs teach

Every run folds its learnings back into the skill before it is considered done. A run that
discovered something and left it in its own `run.json` has taught nobody — the next run
repeats it. When a run establishes a technique, hits a model limitation, applies a caveat
for the first time, or fixes a note like "this feels dead", write it into the matching
`references/*.md` (or `SKILL.md` when it spans flows) in the same session, with the observed
evidence rather than the conclusion alone.

Overrides the user supplies at the start of a run are the clearest signal of all: they are
the committed doc being wrong. Treat each one as a documentation bug and fix it in the same
pass.

Completed runs live in `runs/`.
