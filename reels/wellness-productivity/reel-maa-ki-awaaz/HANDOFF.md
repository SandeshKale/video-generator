# HANDOFF — Maa ki awaaz (Mother's Day, Sun 9 May 2027). DRAFT, build-only: nothing posted.

**State:** complete assembly with **PROXY visuals** (drawn chat bubbles, participant dot grids, brain diagrams, bar gauges, a calendar and a call timer). It is marked on screen ("DRAFT · PROXY VISUALS · क्लिप्स बाकी") and cannot be mistaken for finished footage. Voice, captions, mix, cover, caption/metadata are real and gated.

## Swapping proxies for clips (when the 12 Grok clips exist)
1. Put `maa-shot01.mp4 ... maa-shot12.mp4` in `clips/` (prompts: `SHOTS.md`).
2. Run the mandatory gate: `python3 tools/semantic_clip_qc.py clips/` then fill the review and re-run with `--review`. Only PASS clips continue (people: hands only, no faces).
3. `bash tools/prep_clips.sh` (VP9 webm, audio dropped) -> `site/v/sNN.webm`.
4. In `site/index.html` set `HAVE` (top of the scene section) to the clip names that exist; each scene then shows its clip behind the drawn objects with a paper wash. Remove the DRAFT tag (`#draft`) once every scene has a PASS clip.
5. Re-render: `REEL_FPS=30 bun scripts/render.mjs site out/page.mp4`, `python3 tools/finish.py out/page.mp4 reel.mp4`, run `tools/overlay-lint.mjs`, `tools/motion_gate.py`, earshot, and re-score.

## Publish-day checks
- Mother's Day in India = second Sunday of May = **9 May 2027** (computed; confirm, and confirm no other session published it).
- The voiced facts are the two studies only (see `script.md`); nothing time-sensitive besides the date.
- Voice not heard by a human (earshot/Whisper only, per the 23 Dec ruling).
