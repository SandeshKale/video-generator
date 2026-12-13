# Samvidhan reel: scorecard (13 Dec 2026)

**Not scored yet.** An independent 7-axis score needs the rendered MP4, and none exists. This session couldn't reach huggingface.co (voice models) and had no Chromium to render the page. Scoring a reel nobody has watched would be made up, so every axis stays open until the render.

| Axis | Score | State |
|---|---|---|
| Hook | – | page built ("हमारा असली संविधान / छपा नहीं था!" on the blurred page from 0.1 s), not seen rendered |
| Story | – | script final draft, 158 words, 9 groups, facts ledger in `script.md` |
| Motion | – | footage under all 24 slots, scene change every 2.5 s; clip gate in `qa/clip-gate.md`; delivered-file motion gate not run |
| Voice | – | blocked: OmniVoice, Whisper and WavLM weights unreachable |
| Mix | – | music and SFX mixed without voice: -14.9 LUFS, -1.0 dBTP (test only, not final) |
| Polish | – | Devanagari proofread in source; text widths measured with HarfBuzz on the real fonts (all fit 780 px); shaping not seen rendered |
| Realism | – | 4 clip flaws found and worked around (s01/s22 text, s20 leak, s07 inkwell, s03 face/grip); s09 is a known re-roll |

## Checks done before render
- Clips: 12/12 byte sizes match Drive (480×854, 24 fps, 6.04 s), converted to 1080×1920 30 fps VP9.
- Frame-difference scan of every frame: no hard cuts or brightness jumps (`qa/clip-gate.md`).
- Page logic: seeked every 0.1 s from 0 to 60 s in jsdom with no errors. The word counter reaches 1,45,000 and the article counter 395. Captions and AI tags appear where they should.
- Safe zones: overlays inside x 150–930 and y 150–1480; captions at y 1344–1476 (by layout; not pixel-checked).
- Text: every Devanagari string in `site/index.html`, `cover.html` and `caption.md` read through. No weight, case gas, nib count, exact page count, signing date or chief guest. 800/day always "औसतन … करीब". s03 never labelled Raizada; s14 never captioned as the real case.
- Captions: Instagram exactly 5 hashtags; Facebook 191 characters including hashtags. Cover is 4 words.
- End card uses `site/nerdlogic-logo.jpg` (the nerdlogic atom logo), not a personal photo. Still to check by eye on a frame of the delivered file.

## Still to do once unblocked
Voice → coverage gate (0.93–1.08) and pronunciation gate → make_timing → render → finish.py (60.00 s, 30 fps, stereo, -14 LUFS, faststart) → lint, pixel-safe, text audit, motion gate, one frame per slot (end card included), cover render → independent score.
