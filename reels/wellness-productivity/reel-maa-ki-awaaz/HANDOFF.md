# HANDOFF — Maa ki awaaz (Mother's Day, Sun 9 May 2027). DRAFT, build-only: nothing posted.

**State (25 Dec):** real clips integrated for 6 of 10 content scenes (g1, g3, g7, g8, g9, g10); g2/g4/g5/g6 are drawn diagrams. Marked on screen "DRAFT · PROXY + PARTIAL CLIPS" and "AI VIDEO · जेनेरिक दृश्य". See `qa/scorecard.md`, `qa/semantic-qc.md`, `qa/reroll-prompts.md`.

## Adding the missing clips
1. Put `maa-shotNN.mp4` in `clips/` (prompts: `SHOTS.md`, rows 3-7).
2. `python3 tools/semantic_clip_qc.py clips/ --out qa/semantic --review qa/semantic/review.json` (re-review the new files; only PASS continues).
3. `bash tools/prep_clips.sh NN` (crops the Grok mark, VP9, audio dropped) → `site/v/sNN.webm`.
4. Add `['gN', 'NN']` to `FOOT` in `site/index.html`; remove the DRAFT tag once every scene has footage.
5. `REEL_FPS=30 bun scripts/render.mjs site out/page.mp4`, `python3 tools/finish.py out/page.mp4 reel.mp4`, then overlay-lint, motion gate, earshot, re-score.

## Publish-day checks
Mother's Day in India = second Sunday of May = **9 May 2027** (computed; confirm). Two small studies only. Voice/mix never heard by a human.
