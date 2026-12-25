# Scorecard v3.2 (27 Dec: end card now ONE continuous clip, Grok credit line in caption.md, Drive re-checked: no new clips; earshot 0.919 again)
# Scorecard v3.1 (gauge moved off the batter's face, re-rendered; earshot re-run launch-grade 0.919)
# Scorecard v3 — IPL ball swing (May 2027 sports slot) — 26 Dec 2026
`reel.mp4`: 1080×1920, 30 fps, **60.000 s**, stereo, −14.1 LUFS / −1.6 dBTP, decodes clean. **Nothing posted.** Self-scored (no new subagent); voice/mix measured by earshot, not heard by a person.

## Footage and semantic QC (PASS-only)
Two Drive sets were used. Set A = "Bumrah ki ball - April clips" (6 clips; QC in `qa/semantic-qc/`): PASS 01, 03, 05, 06 (from 2.6 s); RE-ROLL 02 (hovering ball), 04 (goalposts). Set B = "IPL Final - 240 gendein" (12 clips; QC in `qa/semantic-qc-240/`): **PASS 01, 02, 03, 04, 05 (0–2.4 s only: crowd jersey logo later), 07, 10; RE-ROLL 06 (fused/duplicated fists), 08 (static legs, not a scoreboard), 09 (rugby kit, wrong sport), 11 (rugby shirts with badges), 12 (duplicated crowd bodies).** Only PASS clips are in the assembly.
Assembly (video in ~49 s of 60 s): g1 A01 · g2/g3 airflow diagrams (simulation, ~9 s) · g4 A03 · g5 A05 + speed gauge · g5b B04 · g6 B07 + dew drops · g6b B03 + 20-over bar · g7 B02 + calendar · g7b A06 · end card over B01 → B10 → B05. Watermark cropped (bottom 46 px); 416×736 sources upscaled 2.6× (soft). Every frame is tagged "AI VIDEO + SIMULATION · NOT MATCH FOOTAGE"; no real player is shown or named.

## earshot (final `reel.mp4`): launch-grade 0.919, 0 critical, 0 major
Voice over music+SFX: median 24.4 / p10 18.7 / min 14.0 dB (≥ 13). Music presence 67 %. Minors: thin sub-bass, ending +1.9 LU. Cut onsets added on every picture cut (earlier run flagged `cuts_with_sound`). Voice: OmniVoice clone, speed 1.0, 3.0–3.54 words/s, large-v3 read-back clean after re-takes; stem p_real 0.65 (< 0.77, minor).

## Axes (all ≥ 8 required)
| Axis | Score | Note |
|---|---|---|
| Hook | 8 | real bowler video from frame 0, jolt, voice at 0.0 s |
| Story | 8 | But/Therefore chain, loop to "which side is polished?" |
| Motion | 8 | video in ~81 % of runtime, streamlines/particles in the rest |
| Voice | 7 | earshot trusted per ruling, but stem realness 0.65 < 0.77 |
| Mix | 8 | launch-grade 0.919, margin 14.0 dB |
| Polish | 8 | gauge now in the lower half, face clear (fixed); clips still soft at 416 px; end card is one clip now (fixed); remaining softness is source resolution |
| Realism | 7 | AI video, 416 px sources, two physics scenes still drawn |

**Shippable: NO.** Axes below 8: Voice 7, Realism 7 (Polish lifted to 8 by self-score). Single blocker: footage resolution and the two diagram scenes — native-1080 re-rolls of the clips plus two airflow shots (prompts in `qa/reroll-prompts.md`), and a voice take with higher realness.
