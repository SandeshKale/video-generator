# HANDOFF — Maa ki awaaz (Mother's Day, Sun 9 May 2027). Build-only: nothing posted.

**Decision (user, 25 Dec): ship as-is with Realism 7; do not regenerate the clips. Muse schedules the post; nothing was posted from this session.**

**State (25 Dec, v4):** footage in 9 of 10 content scenes (Drive folder "Mothers Day - 19710 baar khana", semantic gate PASS-only; plus three earlier PASS clips). g5 is a drawn grid. Scores in `qa/scorecard.md` (Realism 7 is the single blocker). Clip verdicts: `qa/semantic-qc.md`.

## Re-rolling or swapping a clip
1. Put `mday-shotNN.mp4` in `clips/`; run `python3 tools/semantic_clip_qc.py clips/ --out qa/semantic-mday --review qa/semantic-review-mday.json` and review the new file's contact sheet (only PASS continues).
2. `bash tools/prep_mday.sh NN` → `site/v/mNN.webm` (crops the Grok mark, VP9, audio dropped).
3. Change the `FOOT` list in `site/index.html` (`['g4','m04']` = scene id + file stem under `site/v/`); if a clip is 1080p, lower the wash gradient next to `FL.push`.
4. `REEL_FPS=30 bun scripts/render.mjs site out/page.mp4` (≈25 min), `python3 tools/finish.py out/page.mp4 reel.mp4`, overlay lint (`bun tools/overlay-lint.mjs site 0.25`), `python3 tools/motion_gate.py reel.mp4`, `earshot critique reel.mp4 --video reel.mp4`.

## Publish-day checks
9 May 2027 = Mother's Day in India (second Sunday of May; computed, confirm). Two small studies only, about children/girls. Audio not heard by a human. The Drive folder "Mothers Day - 19710 baar khana" holds a competing script for the same date.
