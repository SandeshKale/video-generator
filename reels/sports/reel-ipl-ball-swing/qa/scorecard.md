# Scorecard v2 (with clips) — IPL ball swing, 25 Dec 2026
`reel.mp4`: 1080×1920, 30 fps, **60.000 s**, stereo, 26.1 MB, −14.1 LUFS / −1.6 dBTP, decodes clean. **Nothing posted.** Self-scored (no new subagent allowed); voice/mix measured by earshot, not heard by a person.

## Clips (from the Drive folder, 6/6 received) — semantic QC, PASS-only
| Clip | Verdict | Used |
|---|---|---|
| shot01 bowler delivery | PASS | hook, g1 (0–4.4 s) |
| shot02 ball over hand | **RE-ROLL** (ball hovers 6 s, no support/shadow) | not used |
| shot03 ball pitches, stumps rattle | PASS | g4 |
| shot04 crowd + blurred screen | **RE-ROLL** (yellow goalposts = wrong sport, invented emblem) | not used |
| shot05 batter ducks bouncer | PASS | g5 (behind speed gauge) |
| shot06 celebration | PASS from 2.6 s (earlier faces are warped) | g7b |
Watermark cropped (bottom 46 px), upscaled 416×736 → 1080×1920 (soft). Real video covers ~18 s of 60 s; the rest stays the labelled simulation (diagrams of airflow, dew, over bar, calendar) and the end card. Tag in every frame: "AI VIDEO + SIMULATION · NOT MATCH FOOTAGE".

## earshot (final `reel.mp4`): launch-grade 0.919, 0 critical, 0 major
First picture-aware run found a major `cuts_with_sound` (10 of 16 cuts had no sound onset); fixed by a tap + kick on every cut (lightly ducked). Remaining minors: thin sub-bass, ending +1.9 LU. Voice over music+SFX: median 24.4 / p10 18.7 / min 14.0 dB. Voice: clone at speed 1.0, 3.0–3.54 words/s, large-v3 read-back clean after two re-takes; stem p_real 0.65 (< 0.77, minor).

## Axes
| Axis | Score |
|---|---|
| Hook | 8 (real bowler video from frame 0 + jolt + voice at 0.0 s) |
| Story | 8 |
| Motion | 7 (video + streamlines/particles; diagram scenes are held ~5 s) |
| Voice | 7 |
| Mix | 8 |
| Polish | 7 (clips soft at 416 px; gauge over the helmet clip is busy) |
| Realism | **6** (4 PASS clips ≈ 31 % of runtime; remaining 69 % is a drawn simulation) |

**Shippable: NO.** Axes below 8: Motion 7, Voice 7, Polish 7, Realism 6. Single biggest blocker: Realism (needs real footage for the diagram scenes g2/g3/g5b/g6/g6b/g7 and the end-card hold, plus two re-rolls). Exact prompts: `qa/reroll-prompts.md`.
