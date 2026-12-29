# Handoff — reel-newyear-26-hours-midnights (build-only, nothing posted)
- Slot: Thu 31 Dec 2026 (queue row appended to `tools/post-runway/seed.sql`, NOT applied to any database, flagged BUILD-ONLY).
- Deliverable: `reel.mp4` (1080×1920, 30 fps, 60.00 s), `cover.png`, `caption.md` (5 hashtags, FB caption 192 chars), `research/sources.md`.
- No blocker. v2 uses NASA public-domain night-lights video (Mixkit clips removed: Restricted licence). Self-scored all axes ≥ 8, Realism arguable (see qa/scorecard.md).
- Before posting: recheck offsets at timeanddate.com/counters/firstnewyear.html; have a person listen once to g2, g3, g11; do not restore the old branch or commit efcd90c2 (Mixkit Restricted clips).
- Rebuild: `bash tools/render.sh && python3 tools/mix.py out/page.mp4 reel.mp4` (voice takes are in `audio/takes`, reassemble with `python3 voice/build_voice.py 1.0`).

## 29 Dec 2026: moved to branch claude/reel-newyear-26h-clean
- Work from this branch: the same reel files in one fresh commit on main. It replaces claude/reel-newyear-26-hours-midnights, which must not be merged or restored (commit efcd90c2 held Mixkit Restricted, personal-use-only clips).
- Correction to qa/licence-audit.md: the voice reference (audio/takes/ref.wav) is a voice-design take from reel-quick-commerce-itna-jaldi, not a recording of the creator. Its "safest route" section has now been followed.
