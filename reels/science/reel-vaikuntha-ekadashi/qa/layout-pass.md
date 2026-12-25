# Layout pass, 25 Dec 2026 (self-checked, not an independent review)
Picture changes only; timeline, voice, music and every clip are unchanged (`audio/final.wav` re-muxed, `site/timing.js` untouched, 12 clips as before, none added).

## What changed in `site/index.html`
| Item | Before | After |
|---|---|---|
| `.tag` micro-tags (TTD e-DIP, 4.8 % legend, TTD-plan note) | 22 px | 26 px, tracking .12em to .10em |
| Scene D assumption tag ("हर आवेदन = एक नाम माना") | 30 px | 32 px |
| Scene D dot legend ("1 बिंदु = 1,000 नाम") | 27 px | 30 px |
| Scene E card captions ("नाम लिखवाने वाले", "टोकन") | 20 px | 24 px |
| Scene D slips (TTD ऐप / वेबसाइट / WhatsApp) | label and value top-aligned separately, so the label sat higher; 94 px pitch, the third slip reached y 1166 next to the diya glow | label and value centred on the same line, 86 px pitch, 74 px high: slips end at y 1144 |
| Marigold token dots (159 of 3,300) | radius 3.1 px, no outline | radius 4.2 px, dark halo behind each so they separate from the cream dots |
| 4.8 % tag | y 1236 | y 1226 (clears the credit line at y 1280 after the larger type) |

## Lint (`bun check.mjs 0.25`)
0 SAFE-X / SAFE-Y / CAPBAND / OVERFLOW findings before and after. 55 OVERLAP findings before and after. I opened the frames at 1.5, 12.5, 16.0, 19.0 and 20.5 s (and 16.0, 28.5, 40.5, 44.5 s earlier) and none shows two items touching. They fall in four groups, all false positives from line boxes:
1. A big number against its own label ("33 लाख" / "1.59 लाख" over "लोगों ने नाम लिखवाया", the rolling counters over "भक्तों ने नाम लिखवाया" and "भक्तों के दर्शन की योजना"): the number's line box (line-height 1.3) reaches into the label's box; the glyphs do not.
2. Calendar day cards: the date number's box against its own "टोकन नहीं" / "लॉटरी" / weekday / "DEC" sub-label, inside one card.
3. "=" against the rolling result "20.75": the operator's 80 px box against the number's box at the 18.0-21.0 s entrance; glyphs are 40 px apart in the frame at 19.0 s.
4. Small pairs inside one chip: "3 PM" / "IST", "22–29 दिसंबर" / "सर्व दर्शन की कतार", card title mono labels over their numbers.
Occupancy below 30 % at the dark cuts and the end card hold is by design (crossfade, then the CTA).

## Not changed (needs a re-layout, not a patch)
Compositions are top-weighted; the band between the diya row (y ~1200) and the credit line is empty in scenes B and C, and the whole region below y 1536 is the reserved Instagram zone.

## Gates on the new `reel.mp4`
60.000 s, 1080x1920, 30 fps, H.264 + AAC, decodes clean (`ffmpeg -xerror`), 34.0 MB, -14.0 LUFS, -1.4 dBFS peak. earshot (`scripts/earshot_gate.py reel.mp4 --video reel.mp4`): PASS launch-grade, 22/23 in range, 0 critical, 0 major, 0 minor (`qa/earshot-layout-pass.json`). End card checked by eye on a frame at 56.5 s: nerdlogic atom-bracket logo ring, `nerdlogic.co`, LIKE / SHARE / SUBSCRIBE; no personal photo. Clip QC: the 12 clips are the same files as in the 24 Dec sweep (12 PASS); no clip was added or changed.
