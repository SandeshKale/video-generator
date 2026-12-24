# Hook rescue: two alternative 0-3 s openings from existing PASS clips (24 Dec 2026)

Built with existing assets only (no new clips, no FAIL clips): code motion, typography, sound design and edit rhythm.
Scene timings, voice and captions are unchanged (voice-locked). Reviewer: **the builder (Claude), not an independent reviewer** (the user ruled out a new subagent this round); numbers below are objective metrics plus my own strict scoring.

| | Baseline R7 | A "Wave Slam" | B "Prism Burst" (chosen) |
|---|---|---|---|
| Opening picture | calm sea, headline | sea clip 01 from 2.0 s (wave push), white flash, rising spray, band sweep | prism clip 05 (0-0.48 s) hard-cut to fish clip 14, 7 spectrum rings 0-0.46 s, flash on the cut |
| Headline | fades in | word-synced slam: "समुद्र" / "नीला" (shake) / "क्यों?" on the spoken words | same |
| Sound design | single hit at 0.05 s | boom + splash at 0, ping at 0.48 s | glass at 0, whoosh 0.46, boom 0.48, ping 0.52 |
| Frame 0 | calm sea | bright sea, headline, flash | dark prism + rings: colour contrast, ring already expanding |
| Mean frame change 0-1.3 s | 15.9 | 17.6 | **31.2** |
| Mean frame change 1.3-3.9 s | 7.4 | 8.3 | 8.3 |
| Peak frame change | 64.4 | 68.1 | **84.3** |

Why B: the first second is the one that decides the swipe, and B is the only opening whose first frame is a different picture from the rest of the reel (dark, saturated spectrum against the pale slides that follow), pays off the spoken word "नीला" with the sea-blue fish shot at exactly 0.48 s, and links to the story (light splits into colours). A's calm-to-wave idea is kept in `tools/clipmap_A.json` + `variant.js` ('A') but not shipped.

## Also fixed in code
- **Mix:** earshot on the final mix **launch-grade, 0 critical, 0 major, 21 of 23 metrics in range** (was "close" with one major). Salient hit density 1.93 -> 1.85/s (ceiling 1.86), music presence 83 %, sub share -16.8 dB (ok), onset-on-visual-event sync 100 % (ref 45 %). The synthetic end chime was replaced by a real CC0 UI sample (`assets/sfx/uisfx/sounds/dreamy/achievement`), the Nobel moment by `reward`; SFX count cut; music onsets thinned; bass kept centred, highs spread. Two minors remain: realness p_real 0.69 vs 0.77 bar (the last 4 s still scored code-made), stereo side level -21.8 dB vs the -15.5 dB band.
- **Polish (lower third):** a 6-chapter story tracker (सवाल, 1921, प्रयोग, 1928, नोबेल, आज) with a spectrum progress line at y 1484, fully inside the safe zone and clear of the caption band; the old wipe is disabled for the variants. `lint.mjs 0.25`: **0 findings** over 205 samples.

## Final file checks (reel.mp4, variant B)
60.000 s, 1080x1920, 30 fps, decodes clean (`ffmpeg -xerror`), -14.0 LUFS, -1.4 dBFS peak, motion audit PASS, lint 0 findings, semantic QC of the two changed windows PASS (`qa/hook-windows/`), the rest of the cut uses only the 8 PASS clips.

## Self-scored (NOT independent)
| Axis | Score | Why |
|---|---|---|
| Hook | 7 | Frame 0 now moves and the headline lands on spoken words; still no human retention evidence, and the first 1.3 s is a title-over-effect, not a story beat |
| Story / Script | 8 | unchanged; the "Nobel for the sea-colour answer" ambiguity is still in the recorded take |
| Motion | 7 | opening, tracker and ring motion are new; scenes 5/9 diagrams remain light |
| Voice | 8 | unchanged; earshot voice-stem p_real 0.81; Whisper numbers only, no human listen |
| Mix | 8 | earshot launch-grade, 0 major; two minors above |
| Polish | 7 | lower third designed, lint 0; the middle of the reel is still slide-template layout |
| Physics | 8 | unchanged |
| Realism | 7 | 480p AI footage, soft at 1:1 |

**Not shippable by the all-8 rule.** Remaining blockers, in order: Hook 7 and Motion 7 (need a real re-layout of the diagram scenes plus a livelier live clip, see `qa/reroll-prompts.md` "Hook clip"), Polish 7 (slide template), Realism 7 (480p source; only a higher-res re-roll fixes it). No human has listened to the voice or the mix.
