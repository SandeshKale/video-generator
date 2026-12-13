# Samvidhan reel: clip gate (13 Dec 2026, staging session)

All 12 Grok clips came from the Drive folder "Samvidhan haath se likha" (under "grok clips"). Byte sizes match Drive. Each is 480×854, 24 fps, 6.04 s. `tools/prep_clips.sh` turned them into `site/v/sNN.webm` (VP9, 1080×1920, 30 fps, 6.07 s).

## Method
- Frame-difference scan of every frame (mean abs luma diff, 0–255) to find hard cuts and brightness jumps.
- Contact sheets checked by eye every 0.25 s, and the flagged moments checked frame by frame. The page has never been rendered, so the page as a whole has not been eye-checked.

## Frame-difference scan
No hard cuts and no sudden brightness jumps in any clip. The highest values are fast pen or pour motion, not cuts.

| Clip | Median | Max (at s) | Used in slots | Window used | Notes |
|---|---|---|---|---|---|
| s01 | 2.30 | 5.8 @1.54 | 0, 23 | 0–2.0 (rate .8), 0.3–2.3 | **Preamble words are AI-garbled from frame 0** ("Indin", "amang"). Page blurs it (soft 11, slot 23 blur 18). Never flip. |
| s02 | 4.84 | 7.4 @3.92 | 2, 15 | 0.3–2.8, 3.0–5.5 | Yellow sign bottom-right, cropped out by sc1.12–1.16 with origin top-left. |
| s03 | 3.85 | 12.5 @4.17 | 1, 6 | 0.6–3.1, 1.9–4.4 | Generic hand, **not Raizada**; tagged "प्रतीकात्मक AI दृश्य". Partial face at 0.0 s and an odd grip near 4.5 s, both outside the windows. |
| s05 | 4.98 | 7.8 @3.54 | 4, 8, 13 | 0–2.5, 3.0–5.5, 1.6–4.1 | Clean. |
| s07 | 1.96 | 3.1 | 5, 9 | 3.4–5.9, 1.6–4.1 | Glass inkwell morphs into a blob at 0–1.0 s, so windows start at 1.6 s or later. |
| s09 | 14.90 | 28.5 @1.92 | 14 | 0.5–3.0 | **Known re-roll (zebu artwork).** Built swappable: `USE_ALT_14` in `site/index.html`. |
| s12 | 15.13 | 23.6 @2.92 | 7, 12 | 3.0–5.5, 1.5–4.0 | Fast pen motion, no cut. |
| s14 | 7.11 | 9.2 @4.58 | 3, 11, 16 | 0.3–2.8, 2.4–4.9, 1.4–3.9 | Generic glass case, **never captioned as the real Parliament Library case**; tagged "AI दृश्य · असली किताब नहीं" / "असली केस नहीं". Used up to about 5.0 s only. |
| s15 | 2.42 | 3.4 | 10, 17, 19 | 0–2.5, 1.2–3.7, 3.0–5.5 | Shows "INDIA", so never flipped. |
| s17 | 4.69 | 12.3 @0.04 | 18, 22 | 2.0–4.5, 3.4–5.9 | The 0.04 s peak is the first frame settling, outside the windows. Never flip. |
| s20 | 5.88 | 14.9 @5.67 | 20 | 0.6–3.1 | **Chai leaks out of the cup bottom (about 1.0–5.0 s)**, the pot morphs near 5.3 s, and there's a matchbox bottom-left. The page crops to the top at sc1.42 (origin 50% 0%), which hides the cup bottom; preview checked. Re-check on the rendered frames. |
| s22 | 10.55 | 13.0 @1.08 | 21 (and the s09 alt) | 0–2.0, alt 0.2–2.2 (rate .8) | Same garbled Preamble text as s01; page blur soft 11. Never flip. |

## New findings that differ from `docs/clip-verification.md`
- s01 and s22: the earlier check called the Preamble wording correct. Frame by frame, it's AI-garbled from frame 0 and the pseudo-handwriting grows over about 2–3 s. A 5 px blur still left "Indin" and "amang" readable; at blur sigma 10 it's unreadable, so the page uses soft 11 on both.
- s20: the leak and pot morph above weren't in the earlier check.
- s07: the inkwell morph at 0–1.0 s.
- s03: the partial face at 0.0 s and the grip near 4.5 s.

## Still to do on the rendered file
`tools/motion_gate.py` on the delivered MP4, one frame per slot (`tools/shots.mjs`), and an eye-check that the s01/s22 text stays unreadable and that the s20 crop hides the leak.
