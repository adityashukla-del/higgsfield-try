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

Completed runs live in `runs/`.
