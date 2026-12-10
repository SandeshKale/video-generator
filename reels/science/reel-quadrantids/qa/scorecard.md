# qa/scorecard.md — reel-quadrantids (10 Dec 2026)

**Shippable: NO.** Nobody has heard the voice or the mix (no audio playback in the build environment), the voice-over and mix axes are capped at 7 by that rule, and the last layout fixes (below) were not re-scored by a reviewer. All numbers on screen check out against `script.md`; the facts that are not first-hand are labelled.

## Final file
`reels/science/reel-quadrantids/reel.mp4` — 1080×1920, 30 fps, 1800 frames, exactly 60.000 s, H.264 CRF 18 yuv420p, AAC stereo 48 kHz, +faststart, decodes without errors, 52 MB.

## Independent 7-axis reviews (fresh agents, frames of the final MP4 incl. 44 frames inside the 11 cuts; no audio)
| Axis | Round 1 | Round 2 |
|---|---|---|
| Hook | 7 | 9 |
| Story / clarity | 8 | 8 |
| Motion | 8 | 7 |
| Voice (numbers only, cap 7) | 6 | 7 |
| Mix (numbers only, cap 7) | 7 | 7 |
| Polish / layout | 7 | 7 |
| Realism / honesty of labelling | 6 | 8 |
| Verdict | NOT CLEAN | NOT CLEAN (no blockers) |

Round 1 blockers, all fixed before round 2 and confirmed fixed on frames: Moon, forest-sky and end-scene AI clips had no on-screen tag; "IMO says moonlight is perfect" and a moonrise time were shown but not first-hand verified; a "re-check on 3 Jan" production note was visible; caveat labels were too small; the hook had no number in the first 3 s.

Round 2 remaining items, then **fixed after the review and not re-scored**: Dipper scene empty for ~2 s after the cut (schematic now appears 0.35 s after the cut, clip brighter); 12 km scene empty lower half (a particle-vs-airliner 12 km bar pair was added, ruler moved inside the safe zone); the 12 km footnote collided with the new bars (moved). Everest 8.8 km / airliner 11 km rulers are now in the ledger as approximate reference values.

## Automated checks (final render)
- `overlay-lint` (0.5 s step): 5 findings, all transient entrance/exit overshoots during scene transitions (1.5 s, 4.5 s, 40.0 s). Nothing sits outside x 150–918 / y 140–1536 or on the caption band while at rest.
- `change-cadence`: 0 stretches over 2 s (longest 1.00 s).
- Voice coverage (Whisper medium, gate 0.93–1.08): 9 of 10 breath groups pass; **g10 (the CTA) = 0.919, below the gate** (the brand name is transcribed differently each time; large-v3 drops the tail of that line). g5 = 0.939.
- Large-v3 proxy: "साढ़े तीन से पौने छह" was heard as "3.30 से 4.45" and "असल में कम" once as "कसल में कम"; Whisper-medium heard both correctly. A native listener must confirm these three.
- Mix: −14.2 LUFS, −1.5 dBTP; voice over music + SFX, measured on voiced 250 ms windows: median 25.1 dB, p10 21.6 dB, min 15.9 dB (targets ≥ 19 median, ≥ 13 min met).

## Earshot verdicts (numeric analyser, not a listen)
- **Final mix with the video:** launch-grade, 21 of 23 scored metrics in range, 0 critical and 0 major issues. Flags: realness p_real 0.69 (below the 0.77 bar, expected for a cloned voice; windows 12–16 s, 48–52 s and 56–60 s lowest), thin sub-bass, and 4 visual events with no sound at 17.5, 29.7, 43.9 and 45.6 s.
- **Narration alone:** needs work, only because it is un-mixed (−17.6 LUFS, 4.6 s of dead air at the end where the end card plays). Not a finding about the voice.

## Not validated / disclosed
- Voice and mix were not auditioned by ear. The voice is an OmniVoice clone of the creator's own recording, never sped up; the first listen should check g10, "शीतलहर"-style retroflex/conjunct words, "क्वाड्रैंटिड्स", "बूटीज़" and the sentence "साढ़े तीन से पौने छह".
- The IMO page and EarthSky could not be opened from the build sandbox (proxy refused; not worked around). Peak 03:25 UT = 08:55 IST is tier B (search snippets) and is shown as "IMO अनुमान ±2.5 घंटे". Re-check the peak time and the Moon figure (12 % vs 19 %) on the morning of 3 Jan.
- Instagram insights were not refreshed (no access here).
- All 12 sky/asteroid/clock/airliner/rooftop clips are AI-generated and labelled; the asteroid is not a photo of 2003 EH₁; the clock in shot 5 (reads ≈10:08) is hidden behind a drawn dial; the clip in shot 7 shows 6 stars, so the Big Dipper is a drawn schematic.
- Script changes from the brief: the plane time is "सवा घंटा" (77 min at the stated 900 km/h), not "about two hours"; the moonrise time and IMO moonlight line were left off screen.
