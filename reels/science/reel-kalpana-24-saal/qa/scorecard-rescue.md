# Kalpana: Realism rescue by honest redesign (24 Dec 2026, branch `claude/kalpana-realism-rescue`)

**Not an independent review.** This session was told not to start subagents or new sessions, so the scores below are my own strict self-assessment of the delivered file, and say so. Round 4's independent review (commit `b46200bb`, scores H8 S8 M8 V8 Mix8 P8 R6) is the last independent one.

## What changed (32.5-40 s only)
| Before | After |
|---|---|
| Foam beat: an airliner-wing clip (also used at 5-10 s) with a 40 px hexagon standing in for foam | A labelled **reconstruction diagram** ("पुनर्निर्माण · चित्र प्रतीकात्मक · असली फ़ुटेज नहीं"): launch stack with the tank's foam layer boxed, a foam chip following a dashed path to the orbiter's left wing (plan view), impact ring on the word "टकराया", ascent ticks moving, route dashes marching |
| Contact-lost beat: the third use of the Earth-from-orbit clip | A **schematic re-entry track**: gold dot travelling the arc, plasma rings, scan band, the track stops on "संपर्क" with a red ring and "यहाँ संपर्क टूटा"; "मार्ग प्रतीकात्मक" label |
| Hexagon "foam", mirrored wing, third Earth | none of them: no footage in 32.5-40 s, no repeats there |

The date plate and seven lights from 1 Feb 2003 are unchanged. No still image stands in for footage; both beats are drawn, labelled and moving (grid scroll, ticks, dashes, plasma rings, chip, counters).

## Gates re-run on the delivered `reel.mp4`
60.000 s, 1080x1920, 30 fps, stereo, 43.7 MB, clean decode; -14.1 LUFS, LRA 4.4, true peak -1.5 dBFS; earshot launch-grade (20/23, 0 critical, 0 major; music 83%, sync 95%); motion gate min 1.77 / median 8.30, 0 windows below 1.5; overlay lint 0 findings. Semantic QC of the changed window: no footage there, so the clip checklist (face/hands/feet/contact/physics) is not applicable; frame strips every 0.2 s at 34.6-37 s and every 0.5 s at 32-41 s were checked by eye for overlaps, hand-off gaps (one 0.5 s empty gap was found and fixed with a slice re-render), legibility and the "not footage" labels. Mean frame difference in the diagram window is ~1.0 (footage ~8): it is alive but calmer, by design.

## Self-scores (not independent)
| Axis | R4 independent | Self now | Why |
|---|---|---|---|
| Hook | 8 | 8 | unchanged |
| Story | 8 | 8 | the foam beat now carries its own labelled explanation; spoken claims unchanged |
| Motion | 8 | 8 | diagram window is calmer (diff ~1.0) but never static; gate passes |
| Voice | 8 | 8 | unchanged, earshot trusted per ruling |
| Mix | 8 | 8 | unchanged |
| Polish | 8 | 8 | one transition gap found and fixed |
| Realism | 6 | **7** | no false-footage beat remains and the wing/Earth repeats in that window are gone; remaining: Earth 2x (8-10 s, 30 s), lantern 3x, 480p AI source, honest diagrams are not "ultrarealistic video" (an accepted trade, flagged) |

**Verdict: still not shippable against "every axis ≥ 8"** (Realism 7, self-scored). Kept because it is genuinely better than the misrepresenting footage it replaced. To reach 8 the remaining footage repeats need new clips (see `qa/reroll-prompts.md`: shot 12 station, optional plume) and an independent re-score.
