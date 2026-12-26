# Handoff — reel-newyear-26-hours-midnights (build-only, nothing posted)
- Slot: Thu 31 Dec 2026 (queue row appended to `tools/post-runway/seed.sql`, NOT applied to any database, flagged BUILD-ONLY).
- Deliverable: `reel.mp4` (1080×1920, 30 fps, 60.00 s), `cover.png`, `caption.md` (5 hashtags, FB caption 192 chars), `research/sources.md`.
- Blocker: Realism 7 (generic stock footage). Clip prompts: `qa/reroll-prompts.md`. See `qa/scorecard.md`.
- Before posting: open Mixkit licence pages for clips 48636, 14116, 12026, 11816, 12028, 12022; recheck offsets at timeanddate.com/counters/firstnewyear.html; have a person listen once to g2, g3, g11 (Whisper garbles Hindi names/numbers).
- Rebuild: `bash tools/render.sh && python3 tools/mix.py out/page.mp4 reel.mp4` (voice takes are in `audio/takes`, reassemble with `python3 voice/build_voice.py 1.0`).
