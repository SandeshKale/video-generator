# Azad earshot music rescue (24 Dec 2026) — candidate table

Goal: earshot music presence >= 62 % of 5 s windows AND voice over music min >= 13 dB AND ending within ~1 LU of body. Picture unchanged (semantic QC 12/12 PASS stands) except the end-card logo pulse at 57.3 s.
Measured by earshot, not heard by a person. Finale uses an own-synth arrangement (`tools/arrange.py`): soft kick, off-beat hats, minor bass, pad, pluck, sub. No recorded music is in the final (CC0 beds in `audio/ov/` were tested and rejected, see CREDITS.md).

| Cand | Bed | Voice over music min / median (dB) | music_frac | earshot | Majors | Notes |
|---|---|---|---|---|---|---|
| prev (23 Dec) | pad + marimba | 14.0 / 24.4 | 0.42 | needs work 0.838 | critical music_frac, final_lu | baseline |
| A/B | CC0 monk choir + tanpura | 17.1 / 13.5 | 0.08 | - | - | recorded bed not read as Music under speech |
| C | CC0 action loop | 11.0 | 0.25 | - | - | voice margin fails |
| E | arranged pulse bed, sting 55.55 s | 16.4 / 25.8 | 1.00 | close 0.865 | final_lu -9.7 | sting too early |
| F | sting 57.3 s, loud | 14.1 | 1.00 | close 0.811 | crest +6.3, final_lu +11.1 | sting too loud |
| G | softer sting, tail 1.8 s | 14.1 / 24.1 | 1.00 | close 0.811 | crest +5.9, final_lu +11.6 | tail swell too long |
| H | tail .3 s, sting 1.0 | 14.1 / 24.1 | 1.00 | launch-grade 0.919 | 0 | final_lu +7.0, end_lu +2.3 (minor) |
| **I/J (final)** | sting gains .65/.55/.65 | **14.1 / 24.1** (p10 19.3) | **1.00** | **launch-grade 0.914** | **0 critical, 0 major** | final_lu +7.0 LU, end_lu +2.2 LU, crest 3.5; `qa/earshot-I.json` |

| **K (final)** | I + music tail swell x0.45 | **14.1 / 24.1** | **1.00** | **launch-grade 0.914** (`qa/earshot-K.json`) | 0 | crest 2.8, **final_lu +5.1 LU (in refs)**, end_lu +1.8 LU (minor) |

Master: -14.0 LUFS, -1.2 dBTP. Remaining minors: p_real 0.65 (cloned voice; < 0.77), band_sub -22.9 dB (thin bottom), ending +2.2 LU above the body (the user's "within ~1 LU" aim is NOT met: the logo sting is a deliberate accent; lowering it further made the sting vanish).
Gate status: music presence PASS (100 %), voice margin PASS (14.1 >= 13), ending: final hit now +5.1 LU (inside earshot refs), ending window +1.8 LU vs the ~1 LU aim: **near-miss**. The ring-out tail swell, not the sting, had set final_lu.
