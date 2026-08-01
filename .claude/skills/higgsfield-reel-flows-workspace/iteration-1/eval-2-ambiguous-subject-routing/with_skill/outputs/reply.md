# Handmade brass watch reel — need one routing decision before I start

A watch is the textbook ambiguous case for these pipelines, and your brief pulls in two
directions at once, so I don't want to guess. Kinetic and editorial produce *completely
different films* from the same object, and the two camera-move / transition vocabularies are
mutually banned — picking wrong isn't a tweak, it's a re-run of all three stages.

Where the tension is:

- **"6 panels"** only exists in **highMD-flow** (15s, 6 × 2.5s panels, Seedance).
  **editorial-flow** is hard-capped at 10s / 4 panels × 2.5s by Omni Flash — 6 panels there
  would mean 1.67s holds, which kills the slow read the flow exists for.
- **"make it look premium"** is ambiguous between the two temperaments. highMD reads
  "premium" as hype-premium: rock-shatter impact energy, crash-outs, graffiti type. Editorial
  reads it as quiet-premium: single-window light crawling across a brushed brass case, slow
  cinema, thin didone type. A *handmade* brass watch — artisanal, material-forward — leans
  editorial to my ear, but 6 panels leans highMD, so the brief is genuinely split.

## What I need from you

1. **Which temperament — kinetic or editorial?**
   - **highMD-flow** — hyperkinetic, 15s, 16:9 or 9:16, 1080p, 6 panels, `DRAMATIC`-class
     match cuts, on-screen text on P01/P03/P05, SFX-only audio. Costs ~284 credits
     (7 + 7 gates, then ~135/variant × 2 variants).
   - **editorial-flow** — slow-cinema, 10s, 9:16, 720p, **4 panels** (not 6), per-panel
     stills feeding Gemini Omni Flash reference-to-video, native audio. Video is ~$2.60,
     so the gates exist for style control rather than economy.

2. **If you want editorial, do you accept 4 panels instead of 6?** I can't do 6 there.
   If 6 panels is non-negotiable, we're on highMD-flow by definition — confirm that's the
   energy you want for a handmade piece.

3. **Do you have a product image or reference shots of the actual watch?** None were
   attached. Stage A can work from description alone, but Stage B/C fidelity to *your* watch
   (case finish, dial, strap, patina) is much better with a reference — and for
   editorial-flow, Stage C literally requires reference stills.

4. **Nice-to-have detail** that materially changes Stage A's `Subject:` line and the
   moodboard candidates:
   - Aspect ratio / where it's running (IG Reels 9:16 vs YouTube 16:9)?
   - Any brand palette to seed, or should the 3-hex `palette_lock` come out of the
     moodboard pick? (Brass suggests an antique-gold accent either way.)
   - The one **signature behaviour** for slot 3 of the `style` string — e.g. light crawling
     across a hand-brushed brass case and raking over the crown knurling, vs. brass filings
     and sparks flying off a lathe. Slot 3 gets repeated in every panel, so it's the choice
     that most determines what the reel feels like.

## What happens once you answer

I'll read the matching reference, then run **Stage A** — `gpt_image_2`, 3:2, 2k, a 2×2 grid
of 4 candidate styles, ~7 credits — and come back with the quadrants for you to pick one.
The `style` string gets written *from your pick*, not before it. Then Stage B (~7 credits,
storyboard; plus per-panel stills if editorial), then 2 video variants at Stage C.

Two notes on this run:

- **The Higgsfield MCP isn't connected right now**, so I can't actually submit Stage A even
  once you've picked a flow. I can have the full run JSON drafted and ready to fire, but the
  tool connection needs restoring before anything bills.
- I'll confirm live per-render credit pricing before spending rather than assuming the
  ~135/variant figure from the reference run.
