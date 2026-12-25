# QA scorecard — Govardhan कितना भारी? (round 10, 25 Dec 2026: the AI clips are in)

**Self-scored from measurements and frames of the delivered `reel.mp4`; no independent reviewer agent was used (this assignment said no subagents). Voice and mix are measured, not heard (earshot stands in per the 23 Dec ruling).**

## Measured on the delivered file
| Check | Result |
|---|---|
| Format | 1080x1920, 30 fps, **60.000 s**, h264 + AAC stereo, 31.8 MB, faststart |
| Loudness | **-14.0 LUFS**, true peak -1.8 dBFS; voice over bed: median 21.6 dB, min 13.9 dB (house rule >= 13) |
| Decode | clean (`ffmpeg -xerror`, video + audio) |
| Motion gate | 0 windows with a 0.4 s pixel diff below 1.5 (min 2.13, median 7.3) |
| Earshot | **launch-grade**, 21 of 23 in range, 0 critical, 0 major (`qa/earshot-clips.txt`); minors: realness 0.68 (< 0.77 line, nothing synthetic found), thin sub band |
| Text audit | 145 strings, 0 breaches (`qa/text-audit-clips.txt`) |
| Semantic clip QC | 8/8 PASS; 7 used, shot01 unused (`qa/clip-gates.md`, `qa/semantic-qc/`) |
| Voice gates (unchanged takes) | coverage 13/13 in 0.93-1.03 (`qa/coverage.json`); Whisper heard "सात" as "साथ" in g1, g3, g10, flagged for a person |
| Cover | `cover.png`: 5 words ("पहाड़ कितना भारी? 13 करोड़ टन"), AI-image tag, logo chip |
| Caption | Hindi + English, 5 hashtags, Facebook 204 chars, alt 925 chars, YouTube sheet says AI voice + AI video (`caption.md`, `qa/caption-check.txt`) |
| End card | nerdlogic logo ring, nerdlogic.co, लाइक / शेयर / सब्सक्राइब, over the hill silhouette (viewed on frames at 52-60 s) |

## What changed this round
Every painting/photo background was replaced by video: the hook is the hill-on-one-hand clip from frame 0 (slowed 0.78x so it fills its 8 s); the storm, rain run and cattle-under-rock clips carry the "seven days of rain" beats; the pilgrim clip carries "the real hill"; dimmed, mirrored clip windows sit behind the data scenes; the Eiffel photo is a translucent overlay on clearing storm clouds; a sunlit offering clip carries faith-vs-calculation; the hill silhouette returns under the send/CTA card. Cards were moved off faces (the faith/calculation cards sit under the faces, on the plate). The rain overlay was cut back to a light touch. A small AI tag shows on every clip scene. Clips get a light unsharp + fine temporal grain at prep (`tools/prep_clips.sh`, `site/clips/` is regenerated, not committed) so the soft 416x736 sources read as one photographed look.

## Scores (strict)
| Axis | R10 | Prior | Why |
|---|---|---|---|
| Hook | 8 | 6 | frame 0 is already the hill on one hand, headline + chips, voice from 0.00 s |
| Story / clarity | 8 | 8 | unchanged cause chain; the picture now matches each line (mute test passes) |
| Motion | 8 | 4 | real video behind every scene; gate min 2.04; data scenes keep ambient clip motion |
| Voice | 8 | - | gates pass (coverage, pace) and earshot launch-grade; "सात"/"साथ" flag open |
| Mix | 8 | 7 | -14.0 LUFS, min 13.9 dB, earshot 0 major |
| Polish | 8 | 7 | 0 text breaches, safe zones hold, cards off faces; credit and AI tag lines clean |
| Realism | **7** | 3 | clips are AI video at 416x736 upscaled 2.6x (soft), the hero is a silhouette adult for "7 साल", the Eiffel is a photo overlay, the pilgrim hill is AI-made and labelled |

**NOT SHIPPABLE by the all-axes-8 bar: single blocker is Realism 7.** Everything else is at 8. Exact fix: re-roll shot05 at higher resolution as the child (blue skin, yellow dhoti, peacock feather, hero-lock line in `script.md`) plus a real-looking Govardhan hill/Vraj sequence (shot02 as an actual low rocky ridge, not a grassy hill); prompts are in the Drive folder's `GROK-PROMPTS.md` — keep the same filenames and the page swaps them in (`site/clips/sNN.webm`, windows in `WIN` in `site/index.html`).

## Open items
- A person should hear "सात" in g1, g3, g10.
- Tier-A: Bhagavata Purana is read from vedabase; the 25 m height and 8 km length are Wikipedia (tier B), the 500 m width is our assumption, said on screen.
- AI-video disclosure is on screen, in the caption and in the YouTube altered-content answer.

---
# (earlier rounds follow)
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
