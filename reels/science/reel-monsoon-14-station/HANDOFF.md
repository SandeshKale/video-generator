# HANDOFF: reel-monsoon-14-station (May 2027 slot 8) - DRAFT, nothing posted
Clips: the creator's 8 Grok clips arrived 25 Dec (El Nino/monsoon scenes, Drive folder 1_wulNyczD4FpB041s-RhTxs1ze6UgYDV). QC in `qa/semantic-qc.json` (6 PASS, shot05 and shot07 RE-ROLL, prompts in `qa/reroll-prompts.md`). When a re-roll passes, add it to `site/v/` (same ffmpeg recipe) and a `PLATES` row.
Branch `claude/reel-monsoon-14-station`. Publish target Sat 29 May 2027 (floats with IMD's mid-May forecast; see script.md "Publish-day checklist").
## What is here
- `reel.mp4`: 1080x1920, 30 fps, exactly 60.000 s, stereo AAC, -14.0 LUFS, ink graphics over 6 PASS AI video plates (`site/v/*.webm`, made from `source/clips_raw/` by cropping the bottom 48 px 'Grok' mark, dropping audio, scaling to 1080x1920 VP9). Plates are drawn into the canvas with multiply by `drawPlates()`; `PLATES` in `site/index.html` sets slot, opacity and clip window (shot08 must stay <=4.4 s).
- `script.md` (story, style record, facts, uncertainty, shot table, publish checklist), `script.json` (spoken text B / captions cap), `sources.md`, `clip-prompts.md` (+ `qa/reroll-prompts.md`), `caption.md` (draft metadata only), `cover.png` (+ `cover/`), `qa/` (scorecard, coverage, earshot, proofread, motion, semantic-qc n/a).
## Rebuild
`python3 voice/build_voice.py 1.0` (RETRY=gN to re-roll; OmniVoice clone of audio/takes/ref.wav) -> copy a re-rolled take into `audio/takes_raw` and its qc entry into `audio/qc3_raw.json` -> `python3 tools/pause_inject.py .` -> `python3 voice/build_voice.py 1.0` -> `python3 tools/make_timing.py` (then clamp negative word starts to 0) -> `voice/coverage_gate.py` -> two parallel `REEL_FPS=30 REEL_CRF=18 REEL_START=0 REEL_END=30` and `30..60` `bun scripts/render.mjs reels/science/reel-monsoon-14-station/site out/slice_{a,b}.mp4` -> concat -> `python3 tools/finish.py out/page.mp4 reel.mp4`.
## Watch-outs
- `pause_inject.py` starts from `takes_raw`; a re-rolled take that is not copied there is silently replaced by the old one (this cost one 8-minute re-roll).
- `script.json` has `pause_mid` (deliberate longer stop at an inner break) to keep every group <=3.6 words/s.
- "पिछले साल" = 2026 holds only when posted in 2027. If IMD has already declared 2027 onset by posting day, change the hook to the past tense and swap g9.
- Do NOT forecast 2027 or the ENSO state in May 2027 unless re-verified (CPC 10 Dec 2026 says the El Nino weakens through spring).
- No Mixkit/stock scraping was done for this reel (not allowed after the 429/denial earlier); every picture is code-drawn.
- Nothing has been posted, scheduled or uploaded anywhere.
