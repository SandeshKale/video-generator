# Golmaal 5 reel — scorecard (13 Dec 2026)

**Not scored yet.** An independent 7-axis score needs the rendered MP4, and none exists: this session can't reach huggingface.co (voice models) or Playwright's Chromium download (the page renderer). Scoring a reel nobody has watched would be made up, so every axis stays open until the render.

| Axis | Score | State |
|---|---|---|
| Hook | – | page built (ticket headline + marquee on the bike clip from 0.1 s), not seen rendered |
| Story | – | script final draft, 163 words, facts ledger in `script.md` |
| Motion | – | footage under all 24 slots; clip motion verified per clip (src/clip-verification.md); delivered-file motion gate (`tools/motion_gate.py`) not run |
| Voice | – | blocked: OmniVoice / Whisper / WavLM weights unreachable |
| Mix | – | score + SFX bank mixed without voice: -14.4 LUFS, -1.1 dBTP (music only, not final) |
| Polish | – | Devanagari strings proofread in source; glyph shaping not seen rendered |
| Realism | – | 12 Grok clips pass physics/contact eye-check; shot01/22 limited to 0–2.5 s windows |

## Checks done before render
- Clips: 12/12 sizes match Drive, 480×854, 24 fps, 6.04 s; converted to 1080×1920 30 fps VP9.
- Scene change every 2.5 s (24 slots), no slot repeats the clip before it except slot 12 (mirrored 1.32× punch-in on the same placeholder).
- Safe zones: all overlays inside x 150–930, y 150–1480; captions at y 1344–1476.
- Text proofread: every Devanagari string in `site/index.html` and `cover.html` read through; no Bala Bhau, no Tripti Dimri, no budget figures; Akshay's role only as "रिपोर्ट्स के मुताबिक".
- End card uses `site/nerdlogic-logo.jpg` (the nerdlogic atom logo), not a personal photo. Still to verify by eye on a frame of the delivered file.

## Still to do once unblocked
Record voice → coverage gate 0.93–1.08 and pronunciation gate → make_timing → render → finish.py (60.00 s, 30 fps, stereo -14 LUFS, faststart) → motion gate, frame review (incl. end card), cover render → independent score.
