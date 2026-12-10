# Scorecard — Cold Supermoon (`reel.mp4`, 60.000 s, 1080×1920, 30 fps)

**Verdict: NOT SHIPPABLE yet.** The bar is every axis ≥ 8 with no blockers. Two axes are below 8 and two items need a person.

## 7-axis review
Independent reviewer (separate agent, ~65 frames of the cut before the last text fixes; audio not heard):

| Hook | Story | Motion | Voice | Mix | Polish | Realism |
|---|---|---|---|---|---|---|
| 7 | 8 | 6 | 7 | 8 | 7 | 6 |

Earlier review (an even earlier cut): 7 / 6 / 7 / 7 / 7 / 6 / 7. Voice and Mix are judged from the reports, not by ear.

## Blockers raised and what was done
1. **Night clip vs a morning instant (5–9 s):** added an on-screen note "यह तस्वीर रात की है, पर पल सुबह का है"; the viewing message is "23 या 24 की शाम" everywhere. Verified on frames of the delivered MP4 (not re-reviewed).
2. **Shot 9 close-up Moon (~25–27.6 s) labelled "AI VIDEO":** the clip handover calls it a 2015 "Super Full Moon" photo. The on-screen label now reads "ILLUSTRATIVE · FILE CLOSE-UP" and caption.md says so. **Still open: the creator must confirm the source and rights, or swap the clip.**

## Should-fix items, status
- Fixed: stray comma/odd Hindi in the shot-4 note, source line now says Space.com (matches sources.md), orbit labels redrawn, ribbon labels on dark pills, chart legend, shot-3 text clear of faces.
- Not fixed: hook shows the real answer (7.8%) only at ~26 s and the hook Moon is far larger than 7.8% (add "not to scale"); dashed placeholder boxes sit empty for seconds in a few scenes; orbit dots pass behind the "पेरिजी" label at ~36 s; one panel edge near x≈128 at ~43 s; small text ~15 px at 360 px wide.
- **Motion:** `qa/motion_audit.json` fails graphics shots 4, 6, 8, 10, 12, 14, 16 (min 0.25–0.71) only in the last 0.6–1.5 s after each scene settles (rings/stars still move). Treated as deliberate comprehension holds (2-second rule removed); not fixed with more motion.
- **Music bed:** voice over bed median 29.5 dB, minimum 14.4 dB, so the bed is very quiet under speech; the creator prefers an audible bed. Check by ear.

## Gates
- `tools/lint.mjs 0.25` (overlap, safe zone, caption band): 0 findings (195 samples).
- Delivered file: 1800 frames, 60.000 s, decode-clean, −14.0 LUFS, −1.3 dBTP, AAC 48 kHz stereo, faststart.
- Numbers: match `research/sources.md` and the script (356,740 / 384,400 / 27,660 km, 1.078, 7.8 %, 16 %, Jan 2018, 10 Feb 2028). Average-Moon baseline throughout; the 14 % / 30 % beat is labelled as the smallest-Moon baseline.
- Devanagari: 73 on-screen strings read through, no typos found by eye (not spell-checked by a native reader).

## Earshot verdict
`earshot measure` only: final mix noise floor −42.8 dBFS, voice track −68.5 dBFS, no clipping. `critique`/`timeline` need torch, which the sandbox proxy blocks, so there is **no earshot listening verdict and the audio has not been heard by a person.** Listen to g3 (the number phrase), g6 ("कोल्ड सुपरमून") and g11 (the CTA and the brand "नर्ड लॉजिक डॉट सी ओ").

## Before posting
Listen once; confirm shot 9's source/rights; re-check the numbers on 22 Dec (`research/moon_check.py`, Space.com, timeanddate, NASA); decide on the hook "not to scale" tag and the empty placeholder boxes.
