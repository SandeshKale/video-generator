# qa/scorecard.md — reel-quadrantids (updated 17 Dec 2026)

## Update 17 Dec 2026 — final status: NOT shippable, one blocker
- **Blocker (voice gate): g3 is spoken at 3.91 words/s, over the ≤ 3.6 gate** ("पीक सुबह नौ बजे के आसपास है — सूरज निकल चुका होगा। देखना है, तो साढ़े तीन से पौने छह जागिए।", 20 words, ≈ 12.6–18 s; confirmed from `timing.js` and `qc3.json`). Other groups: g1 3.52, g2 3.20, g4 2.85, g5 3.33, g6 2.90, g7 3.41, g8 2.96, g9 2.72, g10 2.64. Coverage (0.93–1.08) passes on all 10. This was not caught by earlier rounds. Fixing it needs a new g3 take and a re-time, re-mix and full re-render; I did not do that in this pass.
- **Exact re-roll for g3:** OmniVoice clone of `audio/takes/ref.wav`, speed 1.0, 4 seeds, text split into two breath groups with a comma pause: "पीक सुबह नौ बजे के आसपास है, सूरज निकल चुका होगा। ... देखना है तो, साढ़े तीन से पौने छह जागिए।" (or drop "के आसपास" to get 18 words). Accept only a take with 3.6 words/s or less, coverage 0.93–1.08 and no internal pause over 0.55 s; then `tools/make_timing.py`, `tools/finish.py`, re-render, re-lint.
- **Also open:** Voice and Mix are capped at 7 until a person listens (nobody has heard either). Listen to g3, g10 (CTA "नर्डलॉजिक डॉट को") and "साढ़े तीन से पौने छह".
- **Done this pass:** end-card logo fix confirmed in this branch's history (`8a5472cf`) and on frames; old handle "@sandesh_explains" removed from the end card (now `nerdlogic.co`); `reel.mp4` re-rendered, exactly 60.000 s, 1080×1920, 30 fps, AAC stereo, −14.0 LUFS, −1.4 dBFS, 52.6 MB, decodes clean, audio bit-identical (MD5 equal); cover rebuilt with the nerdlogic logo and 3 words ("80", "टूटते तारे"), no creator photo (the stale cover note below is superseded); caption.md alt text, sources line, ZHR/Moon wording fixed; 5 hashtags, FB caption 212 characters.
- **Independent review (fresh agent, frames of the final MP4, no audio):** Hook 9, Story 8, Motion 8, Voice 6 (cap 7 and g3 gate), Mix 7 (cap), Polish 8, Realism 8. Lint: 1 new finding, a 0.5 s entrance overshoot of the logo ring toward the handle at 53.5 s (no collision on frames). Reviewer did not frame-check inside every cut or proofread Devanagari against `script.json`; the on-screen text dump (`qa/onscreen-text.txt`) matches the script words.
- **Note:** the request mentioned g14/g16 re-rolls; this branch only has groups g1–g10, so none exist here.

# (earlier) qa/scorecard.md — 10 Dec 2026

**Shippable: NO — one reason only: nobody has heard the voice or the mix** (no audio playback in the build environment), so Voice and Mix are capped at 7 by rule. Every other axis is ≥ 8 and the round-5 independent review (below) found no blockers. The g10 coverage gate now passes (0.946; was 0.919). Publish-morning re-checks (3 Jan): IMO peak time and Moon illumination (12 % vs 19 %).

## Final file
`reels/science/reel-quadrantids/reel.mp4` — 1080×1920, 30 fps, 1800 frames, exactly 60.000 s, H.264 CRF 18 yuv420p, AAC stereo 48 kHz, +faststart, decodes without errors, 55 MB (final re-render, 11 Dec 2026).

## Independent 7-axis reviews (fresh agents, frames of the final MP4 incl. 44 frames inside the 11 cuts; no audio)
| Axis | Round 1 | Round 2 | Round 3 (11 Dec, after fixes) | Round 4 | Round 5 (final render) |
|---|---|---|---|---|---|
| Hook | 7 | 9 | 9 | 9 | 9 |
| Story / clarity | 8 | 8 | 8 | 8 | 8 |
| Motion | 8 | 7 | 8 | 8 | 8 |
| Voice (numbers only, cap 7) | 6 | 7 | 7 | 7 | 7 |
| Mix (numbers only, cap 7) | 7 | 7 | 7 | 7 | 7 |
| Polish / layout | 7 | 7 | 7 | 7 | **8** |
| Realism / honesty of labelling | 6 | 8 | 7 | 7 | **8** |
| Verdict | NOT CLEAN | NOT CLEAN (no blockers) | NOT CLEAN (3 blockers) | NOT CLEAN (2 blockers) | CLEAN apart from the unheard voice/mix cap |

Round 1 blockers, all fixed before round 2 and confirmed fixed on frames: Moon, forest-sky and end-scene AI clips had no on-screen tag; "IMO says moonlight is perfect" and a moonrise time were shown but not first-hand verified; a "re-check on 3 Jan" production note was visible; caveat labels were too small; the hook had no number in the first 3 s.

Round 2 remaining items, then **fixed after the review and not re-scored**: Dipper scene empty for ~2 s after the cut (schematic now appears 0.35 s after the cut, clip brighter); 12 km scene empty lower half (a particle-vs-airliner 12 km bar pair was added, ruler moved inside the safe zone); the 12 km footnote collided with the new bars (moved). Everest 8.8 km / airliner 11 km rulers are now in the ledger as approximate reference values.

Rounds 3–4 blockers, all fixed and confirmed on frames in round 5: radiant-altitude footnote ran past x 918 (now wrapped, ends ≈ 914); the 12 km bars were unequal while both labelled 12 km (labels now "कण · 0.3 सेकंड में 12 km" / "जहाज़ · ≈ 48 सेकंड में 12 km", both bars equal by ≈ 44.8 s); AI clips lacked a tag during the first ≈ 1 s of scenes (tags now appear at scene start) and the forest-sky Dipper clip had none (added); the asteroid orbit phase and alarm-clock clip now carry explicit AI tags. Round 5 nits left (not blockers): digital "8:55" shows before the dial hands arrive (≈ 14 s); two caption orphans ("बाद,", "वन"); horizontal and vertical 12 km bars use different scales; 22.8 s AI tag is dim; source labels are small at phone size.

## Automated checks (final render)
- `overlay-lint` (0.5 s step; 0.25 s step gives 16 hits, all at t = 1.5/1.75/4.5/10.25/16.25/23.25/40.0 s, i.e. the cut transients): 5 findings, all transient entrance/exit overshoots during scene transitions (1.5 s, 4.5 s, 40.0 s). Nothing sits outside x 150–918 / y 140–1536 or on the caption band while at rest.
- `change-cadence`: 0 stretches over 2 s (longest 1.00 s).
- Voice coverage (Whisper medium, gate 0.93–1.08): **all 10 breath groups pass** — g1 .949, g2 .984, g3 .952, g4 .956, g5 .939 (thin margin, kept; a re-roll risked a worse take), g6 1.0, g7 .971, g8 .977, g9 1.0, **g10 .946** (re-rolled with a different seed: 6 candidates, 3 passed; the best by timbre/pitch/coverage was kept; the old take was 0.919). Method note: Whisper drops short tails that end at the file end, so the take is transcribed with 1 s of room tone appended (`voice/build_voice.py`); on the old take the pad also recovered the CTA tail (not scored numerically), so part of the gain is the measurement fix, part the new take. Large-v3 (unpadded, `qa/asr_large_v3.json`) still drops the CTA tail of g10 — a native listener must confirm "लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को".
- Large-v3 proxy: "साढ़े तीन से पौने छह" was heard as "3.30 से 4.45" and "असल में कम" once as "कसल में कम"; Whisper-medium heard both correctly. A native listener must confirm these three.
- Mix: −14.0 LUFS, −1.4 dBTP; voice over music + SFX, measured on voiced 250 ms windows: median 25.2 dB, p10 21.3 dB, min 15.9 dB (targets ≥ 19 median, ≥ 13 min met).

## Earshot verdicts (numeric analyser, not a listen)
- **Final mix with the video:** launch-grade, 21 of 23 scored metrics in range, 0 critical and 0 major issues. Flags: realness p_real 0.69 (below the 0.77 bar, expected for a cloned voice; windows 12–16 s, 48–52 s and 56–60 s lowest), thin sub-bass, and 4 visual events with no sound at 17.5, 29.7, 43.9 and 45.6 s.
- **Narration alone:** needs work, only because it is un-mixed (−17.6 LUFS, 4.6 s of dead air at the end where the end card plays). Not a finding about the voice.

## Not validated / disclosed
- Voice and mix were not auditioned by ear. The voice is an OmniVoice clone of the creator's own recording, never sped up; the first listen should check g10, "शीतलहर"-style retroflex/conjunct words, "क्वाड्रैंटिड्स", "बूटीज़" and the sentence "साढ़े तीन से पौने छह".
- The IMO page and EarthSky could not be opened from the build sandbox (proxy refused; not worked around). Peak 03:25 UT = 08:55 IST is tier B (search snippets) and is shown as "IMO अनुमान ±2.5 घंटे". Re-check the peak time and the Moon figure (12 % vs 19 %) on the morning of 3 Jan.
- Instagram insights were not refreshed (no access here).
- All 12 sky/asteroid/clock/airliner/rooftop clips are AI-generated and labelled; the asteroid is not a photo of 2003 EH₁; the clock in shot 5 (reads ≈10:08) is hidden behind a drawn dial; the clip in shot 7 shows 6 stars, so the Big Dipper is a drawn schematic.
- Script changes from the brief: the plane time is "सवा घंटा" (77 min at the stated 900 km/h), not "about two hours"; the moonrise time and IMO moonlight line were left off screen.

## Update 12 Dec 2026 — end card picture
The end card showed the creator's personal photo; it now shows the nerdlogic profile picture (green atom in code brackets, `site/profile.jpg`). Only the page's end-card image changed; the audio track is bit-identical (decoded MD5 equal to the previous file) and frames at 10, 30 and 50 s are bit-identical. Re-rendered exactly 60.000 s / 1800 frames, −14.0 LUFS, −1.4 dBFS, decodes clean; end frames checked by eye on the delivered MP4 at 54.5, 56, 57.5 and 59.9 s. Voice and Mix caps (7) are unchanged and wait on a human listen. The cover (`cover.png`) still uses the creator chip photo; it was not part of this fix.
