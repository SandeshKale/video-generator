# Handoff — reel-newyear-26-hours-midnights (build-only, nothing posted)
- Slot: Thu 31 Dec 2026 (queue row appended to `tools/post-runway/seed.sql`, NOT applied to any database, flagged BUILD-ONLY).
- Deliverable: `reel.mp4` (1080×1920, 30 fps, 60.00 s), `cover.png`, `caption.md` (5 hashtags, FB caption 192 chars), `research/sources.md`.
- No blocker. v2 uses NASA public-domain night-lights video (Mixkit clips removed: Restricted licence). Self-scored all axes ≥ 8, Realism arguable (see qa/scorecard.md).
- Before posting: recheck offsets at timeanddate.com/counters/firstnewyear.html; have a person listen once to g2, g3, g11; do not publish commit efcd90c2 (contains Mixkit Restricted clips in history).
- Rebuild: `bash tools/render.sh && python3 tools/mix.py out/page.mp4 reel.mp4` (voice takes are in `audio/takes`, reassemble with `python3 voice/build_voice.py 1.0`).
