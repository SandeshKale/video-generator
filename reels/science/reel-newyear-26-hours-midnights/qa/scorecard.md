# Scorecard — "बारह बजने में 26 घंटे" (New Year, 31 Dec 2026 slot) — v2, SELF-SCORED, strict

No independent reviewer exists in the repo pipeline for this build and none was run; these are my own scores from the final MP4 frames and the gates in `qa/`.
Voice was not heard by a person; per the 23 Dec ruling earshot launch-grade counts as the voice gate.

## What changed from v1 (Motion 7 / Realism 7)
1. **Licence finding (blocking, fixed):** all six Mixkit stock clips used in v1 (48636, 14116, 12026, 11816, 12028, 12022) are **Mixkit Restricted License: "free 720p download for personal use only"** (read on each clip page, 26 Dec). They cannot go in a monetised channel reel. All six were removed from the page and the tree. (The v1 commit `efcd90c2` still contains their transcodes in history; the branch cannot be force-pushed, so treat that commit as not publishable.)
2. **Footage replaced with NASA public-domain video:** four subtitle-free intervals of NASA Goddard's "Lights of Human Activity Shine in NASA's Image of Earth at Night" (Black Marble, VIIRS; `GSFC_20170412_Lights_m12573_EarthAtNight`), cropped to drop the NASA logo and the burned-in subtitles (intervals found by pixel detection). Labelled on screen "NASA · असली सैटेलाइट डेटा (लाइव नहीं)" / "composite, not live". No place is implied.
3. **Globe:** real NASA cloud layer drifting over the night-lights globe, three travelling pulse rings from the current stop, a light scan band, a gentle camera rock; midnight band across the grid; a livelier end card.

## Motion gate (`tools/motion_gate.py`, 10 fps, mean abs diff over 0.4 s, threshold 1.5)
| | slow windows | median | min | longest slow run |
|---|---|---|---|---|
| v1 | 203 | 1.94 | 0.40 | 5.2 s (4.2–9.4) |
| v2 | 66 | 2.65 | 0.73 | 1.3 s (30.5–31.8) |

## Scores
| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 has the 26-hour headline, a live 0→26:00 counter and real night-lights footage; voice starts at 0.00 s. |
| Story | 8 | One chain: Kiritimati (+14) → India at +8:30 → last inhabited stop +25 h → uninhabited Baker/Howland +26 h → 1 Jan lasts 50 h somewhere (our arithmetic, labelled) → comment CTA. Facts tiered in `research/sources.md`. |
| Motion | 8 | Longest slow stretch is 1.3 s (was 5.2 s); median diff 2.65; wave, clouds, rings, scan band, clock, bar and NASA fly-over all move. 66 sub-threshold 0.1 s windows remain (all ≥ 0.73), mostly the dark Pacific globe at 4–5 s. |
| Voice | 8 | OmniVoice clone of the liked take, per-group speed 0.88–0.90 (slower only), Whisper coverage 0.95–1.03, ≤ 3.52 words/s; earshot launch-grade. Not heard by a person. |
| Mix | 8 | Earshot launch-grade (92 %, 0 critical / 0 major); −14.1 LUFS, −1.4 dBFS peak after AAC; voice over bed median 20.4 dB, p10 12.9, min −0.8 dB on soft word onsets. |
| Polish | 8 | Plain 40 px captions, source line no longer wraps into the caption, nerdlogic atom-bracket end card seen on the final MP4, cover ≤ 5 words, overlay lint 6 small adjacency findings checked on frames. |
| Realism | 8 (arguable) | Every picture is now real NASA satellite data (night-lights video, Black/Blue Marble textures, cloud map) with honest labels; nothing generic is presented as a place and no licence issue remains. It is a data-visual reel, not filmed footage; a reviewer who wants live celebration footage would hold it at 7. |

## Gates
- Semantic QC (PASS-only): 4 / 4 NASA windows PASS (`qa/semantic-qc/`); no people/objects, logo and subtitles cropped out. Earlier 6 / 6 PASS for the Mixkit clips is void (licence).
- Earshot on the final audio (re-run 29 Dec): launch-grade, 0 critical / 0 major (`qa/earshot-critique.txt`).
- Licence audit 29 Dec: `qa/licence-audit.md` — no Mixkit video or audio in the tip or the final MP4 (history `efcd90c2` only); music and SFX are code-synthesised.
- Final file: 1080×1920, 30 fps, exactly 60.000 s, stereo AAC, 21 MB.
- **Drive-clips blocker:** no longer required. Optional place-specific clips (`qa/reroll-prompts.md`) would only lift Realism further.
- Still open before posting: recheck offsets at timeanddate.com; a person should hear g2, g3, g11 once; NASA credit goes in the caption (done).
