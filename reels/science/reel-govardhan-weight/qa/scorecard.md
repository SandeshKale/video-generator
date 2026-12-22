# Scorecard — reel-govardhan-weight

## Rounds 4–9 (5–6 Dec 2026): fresh independent reviewer each round, audio judged from earshot only (not auditioned)

| Round | Hook | Clarity | Visual | Motion | Accuracy | Audio | Text | Verdict |
|---|---|---|---|---|---|---|---|---|
| 4 | 8 | 8 | 7 | 7 | 9 | 8 | 7 | not shippable |
| 5 | 7 | 9 | 8 | 7 | 9 | 8 | 8 | not shippable |
| 6 | 7 | 8 | 7 | 7 | 8 | 8 | 7 | not shippable |
| 7 | 6 | 8 | 7 | 6 | 8 | 7 | 7 | not shippable |
| 8 | 7 | 8 | 7 | 7 | 8 | 8 | 7 | not shippable |
| 9 (final, commit eee7af6f) | 7 | 9 | 8 | 7 | 9 | 8 | 7 | **not shippable** (Hook, Motion, Text at 7) |

Round 9 open defects: the hook picture shows no lifted mountain at frame 0 (the hill is the pink mass; no hero video exists); 0–6 s and 8–14 s holds move only by rain, slow push and caption highlight; credit lines (~30 px) are small at phone width; the caption over the Eiffel lattice has no scrim; audio minors (realness p 0.67, thin sub-bass, hit density 1.75/s vs 1.6 target).
Gates at the final render: text-audit 0 safe-zone breaches, change-cadence 0 stretches over 2 s (longest 1.25 s), earshot launch-grade (0 critical, 0 major), -14.0 LUFS, -1.8 dBTP, voice over rest median 21.6 dB / min 13.9 dB (measured, not auditioned).

## Round 3 (5 Dec 2026): re-render with openly licensed paintings and photos — fresh independent reviewer
Reviewer: a fresh agent that didn't build the reel. It extracted frames (every 1 s plus 9 cut points), viewed contact sheets at full and phone size, and ran a frame-diff. Audio was judged from the earshot report only (not auditioned).

| Axis | Score | Evidence (short) |
|---|---|---|
| 1. Hook (first 3 s) | 7 | Painting, headline and voice from frame 0, but the miniature is busy and small at phone size; only rain moves until ~4 s |
| 2. Clarity / story flow | 8 | Clean cause chain; mute test passes; every number on screen |
| 3. Visual design & realism | 6 | Paintings and photos help, but the data scenes are small vectors in large dead areas (20–22 s, 26 s, 33 s, 53–60 s); no hero video yet |
| 4. Motion | 6 | Near-static holds at 14–17 s and 53.5–60 s; no camera move carries across a cut |
| 5. Accuracy & honesty | 9 | Math checks; "मानी" flag; सांकेतिक label; on-screen credits; art reads as art |
| 6. Audio (not auditioned) | 7 | earshot launch-grade 22/23, 0 major, −14.0 LUFS; but voice over rest min 4.5 dB (house rule ≥ 13) and a thin sub band |
| 7. Text & layout | 7 | Devanagari correct, safe zones hold; secondary grey labels and credits too small at phone size; mushroom label crowds the Miskin card |

**Verdict: NOT SHIPPABLE** (5 axes below 8).
Ranked fixes:
1. Make each data scene a hero object that fills y 300–1200, plus an end-card pulse/loop silhouette.
2. Hook: push into the Krishna-and-hill area of the 1640 painting from frame 0, with the mushroom morph in the first 2 s.
3. Re-duck the 4.5 dB word to ≥ 13 dB; add a sub layer under the reveals.
4. Secondary labels ≥ 26 px in off-white; one exaggeration factor per drawing.
5. Break the 14–17 s hold; add carry-over moves across cuts.
The Grok hero clips (pending) are expected to address part of 1, 2 and 4.

# QA scorecard — Govardhan कितना भारी? (round 2, final cut `reel.mp4`)

**VERDICT: NOT SHIPPABLE.** Four axes are below 8. Two of them (Realism, and the Hook's hero picture) can't be fixed without the Grok clips, which have not arrived. An independent reviewer agent (frames only, two rounds) said DO NOT SHIP both times.

| Axis | R1 | R2 | Blocking 8 |
|---|---|---|---|
| Hook | 5 | **6** | The question is on screen from frame 0 now. The hero is still an abstract hill on a pillar of light: no Krishna, no hand, no scale. **Needs the hero clip.** |
| Story / clarity | 7 | **8** | The 13,119 maths matches, the block grid reads, "कितना पत्थर?" works. Minor: the "25 मीटर" prism label has no dimension line. |
| Motion | 4 | **4** | Static vector scenes with fade-ins. Empty areas at 28 / 33.5 / 40.5 / 53.5 s; 46–48 s repeats the opening shot; no camera moves. |
| Voice | – | **unscored** | Nobody can listen here. Whisper coverage passes on all 13 takes (0.93–1.03). Whisper heard **"सात" as "साथ"** in g1, g3 and g10: a person must check. |
| Mix | 7 | **7** | Judged from the numbers: earshot launch-grade (21/22, 0 major), −14.0 LUFS, −1.8 dBTP, voice over the bed median 20.9 dB (min 4.5 dB at a word tail). Not auditioned. |
| Polish | 6 | **7** | Safe zones are clean (text audit 0 breaches at 0.1 s steps) and the CTA card is clean. The empty frames read as unfinished. |
| Realism | 3 | **3** | There is no image of the real hill, of Vraj or of Krishna. Photo and clip sources (Wikimedia, Openverse) are blocked from this sandbox. |

## Gates
- Coverage (`qa/coverage.json`): 13/13 takes within 0.93–1.08. Digits and the Latin "Eiffel Tower" are mapped back to the spoken Devanagari before the comparison.
- Pause injection: 21 pauses with ±12% jitter, filled with room tone. Comma pauses are 0.26 s, sentence pauses 0.55 s, the question pause 0.90 s, and the reveal (g8) 0.95 s.
- Speech-only duration: 49.7 s (the takes ran faster than 3.18 words/s at speed 1.0). Total with gaps: 60.0 s; the last word ends at 59.1 s.
- earshot (`qa/earshot-final.txt`): **launch-grade**, 21/22 metrics in range, 0 critical, 0 major. One minor: thin sub-bass. Realness p_real 0.81.
- change-cadence: 0 stretches over 2 s (longest 1.5 s).
- Devanagari gate: `qa/onscreen-text.txt` (every on-screen string). Proofread fixes made: माना → मानी, मान्यता → अनुमान, the chapter reference as स्कंध 10, अध्याय 25, and two emoji/▲ glyphs removed. "व्रज" is kept to match the voice ("ब्रज" was suggested).
- Clip physics and realism gates: **not run, no clips received** (`qa/clip-gates.md`).
