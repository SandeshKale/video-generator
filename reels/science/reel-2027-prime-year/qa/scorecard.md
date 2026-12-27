# Scorecard: 2027 prime-year reel, fifth fix pass (27 Dec 2026)

**Not shippable.** Motion and Mix reach 8 in the independent review; the other five are 7. The scores are for the committed reel.mp4.

| Axis | 4th pass | 5th pass |
|---|---|---|
| Hook | 7 | 7 |
| Story/Script | 7 | 7 |
| Motion | 8 | 8 |
| Voice | 7 | 7 |
| Mix | 7 | 8 |
| Polish | 6 | 7 |
| Realism | 7 | 7 |

The reviewer could not listen. Voice and Mix are judged from measurements. Mix: voice over music + SFX 19.2 dB median, 13.6 dB min; -14.0 LUFS; earshot launch-grade, 0 critical / 0 major.

## Open defects and one fix per axis
- Hook: the question omits "besides 1 and itself", so "1" answers it; two cubes hidden by the caption at 0.7-1.2 s.
- Story: 14 primes are named before the limit of 45 is introduced; the proof never closes ("so one factor is 45 or less, and all of those were tried").
- Voice: recogniser misses in g2, g4b, g7; needs re-takes and one listen by a Hindi speaker.
- Polish: 11-43 chart and labels too small at 360 px; long fades leave ghost text; seam in the end-card slide at 56.4 s; SUBSCRIBE at the edge of x=918.
- Realism: far rows of the square wash out (0-5 s, 33-40 s), probably the page's headline backing over the video rather than scene fog (not tested); orange glow weakens the two cubes' contact.
- Also: four visual events (16.3, 18.1, 40.0, 45.6 s) have no sound; re-arranging cube clouds are unlabelled.

---
# Earlier passes
# Scorecard: 2027 prime-year reel, fourth fix pass (26 Dec 2026)

**Not shippable.** Only Motion reached 8 in the independent review.

| Axis | 3rd pass | 4th pass (independent) |
|---|---|---|
| Hook | 7 | 7 |
| Story/Script | 7 | 7 |
| Motion | 6 | 8 |
| Voice | 6 | 7 |
| Mix | 8 | 7 |
| Polish | 7 | 6 |
| Realism | 6 | 7 |

The reviewer could not listen. Voice and Mix were judged from measurements. Mix dropped partly because the reviewer applied the repo's 19 dB voice-over-bed median (measured 18.6 dB, min 13.9).

## Fixed after that review (not re-scored)
- "43"/"6" tags on the wrong tower at about 30 s (towers drifted past x=918): 11 s of footage re-rendered with the camera further back; 3 segments PASS the clip gate.
- Hidden subtitle behind the equation card removed.
- "बाक़ी नंबर" headline now says "45 तक के बाक़ी नंबर". The voice line is unchanged.
- End-card buttons come in about 1 s earlier.
- Caption highlight shifted 0.15 s later.
- Cover logo ring moved inside the safe zone.

## Still open (reviewer)
- Hook: the answer is given at once and the headline holds about 5 s; open on a question.
- Story: "why stop at 45" is asserted, not shown (show the factor pair); the voice line "बाक़ी नंबर इन्हीं से बनते हैं" can be read as all numbers; 365 = 5 x 73 is a tangent.
- Voice: no breathing pauses around the reveal (0.04-0.12 s gaps); needs a shorter script and a human listen.
- Mix: median 19 dB or more; nearly mono; thin low end.
- Polish: small faint ledger heading and equation icons.
- Realism: haze on the far half of the square; weak contact shadows under the two cubes.

---
# Earlier passes
# Scorecard: third fix pass (current). Verdict: DO NOT SHIP

Independent reviewer on the final cut (could not listen): Hook 7, Story 7, Motion 6, Voice 6, Mix 8, Polish 7, Realism 6. Bar is all >= 8; only Mix passes.

Gates on the final cut: earshot launch-grade 22/23, 0 critical, 0 major (nobody has listened); -14.0 LUFS, -1.4 dBFS peak; voice over the rest 19.0 dB median, 13.3 dB min; 60.00 s, 1080x1920, 30 fps, stereo.

Fixed in this pass: caption timing (every caption had ended at about 64% of its speech; now taken from recogniser word times), story line on primes, countable 14-prime towers, five countable calendar blocks, re-recorded lines, end-card slide, ledger overlap, label overlaps, empty caption bar, bottom label, false cover claim.

## Open defects and remaining fix
1. Realism 6: the settled 45x45 square is wavy and reads as cloth. Flatten it in blender/scene.py, keep life with camera motion, re-render.
2. Motion 6: 10-15 s, 25-30 s, 42-46.7 s are near-static. Continuous Blender camera moves; push in on the two cubes at 2-4 s.
3. Voice 6: pauses of 1.27 s (16.66-17.92), 0.85 s (20.58-21.43), 0.76 s (53 s); g4b take ratio 80 against gate 90. Re-take g4a/g4b, re-time, and a Hindi speaker listens once.
4. Story 7: g2 never says one box is one unit ("2027 साल, 2027 डिब्बे"); twin-prime headline arrives about 5 s before the voice.
5. Hook 7: same headline and square for about 5 s; leftover cubes tiny after 2 s.
6. Polish 7: year pillars not to scale; small text tiny at 360 px; empty lower band; cover ring overlaps the box and art passes x 918; thin-streak frame at 39.0 s; bottom label changes back at about 52 s while calendar blocks are still up.

---
Earlier scorecards follow.

# Scorecard — second fix pass (26 Dec 2026). VERDICT: DO NOT SHIP

Independent reviewer (read-only subagent, scored the final file; did not listen - Voice/Mix judged from reports).

| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 7 |
| Motion | 6 |
| Voice | 6 |
| Mix | 8 |
| Polish | 7 |
| Realism | 6 |

Reviewer's words on Realism: "The animation label is honest, but the pictures are the same hazy data-viz." It did not cap Realism merely for being animation.

## Open defects and the fix for each axis below 8
1. Story: never says why only primes are tried. Add in g5/g6 and on screen: "बाक़ी नंबर इन्हीं से बनते हैं".
2. Motion/Realism: 11-43 sweep (23.8-26.6 s) churns as clouds, leftovers crowd; re-render so cubes snap into separated grounded groups and hold, with contact shadows, less haze on far rows.
3. Motion: rotate-only slab, near-static pillars (41-44.6 s), near-blank 37.3-38.5 s, 73 columns not countable (46-49 s).
4. Voice: Whisper garbles - सबाज्य (अभाज्य, 34.6 s), गिब्बा (17.3 s), बज गए (12.8 s), जुदमा (42.3 s), चौड़ा (26.4 s). Re-take g8 first; a Hindi speaker should listen once.
5. Polish: the '7' caption appears ~22.0 s while the screen shows 5 x 405; end-card cross-fade double exposure (54.0-54.8 s); weak dim-word captions and orphan line; 2027/2029 tags offset from pillars; ledger 13/14 while voice says none worked (26.0 s).

---
(earlier records below)

# Scorecard — reel-2027-prime-year (build-only, nothing posted)
## Fix pass + fresh independent re-review (26 Dec, final cut; voice and mix not listened to)
| Axis | First review | Re-review |
|---|---|---|
| Hook | 8 | 7 |
| Story | 8 | 7 |
| Motion | 7 | 7 |
| Voice | 7 | 7 |
| Mix | 7.5 | 8 |
| Polish | 6 | 6 |
| Realism | 7 | 7 |
**DO NOT SHIP.** Reviewer: "Realism is NOT capped purely because it is animation rather than footage. The shortfall is fixable render craft."
Fixed after the re-review (text only): false English caption sentence about 45 x 45 passing 2027; "rows" -> "groups" in caption/alt text.

### Open defects from the re-review (not fixed)
1. "14 अभाज्य अंक" (spoken g6 + headline 25-27 s): should be "संख्याएँ" (re-take g6).
2. 45 is never properly justified on screen/voice; say 46 x 46 is already bigger than 2027 (re-take g7). Hook claim "no number divides it" needs "except 1 and itself".
3. "45 x 45" tags cover the two leftover cubes (7-10 s, 32 s).
4. Captions split across sentences; unspoken words are thin grey.
5. Safe zone: "पिछला साल ... 2025" headline about x144-936; leftover cubes reach x90-1060 at 24 s.
6. Data shots: 1 x 2027 line faint and unlabelled, 73 columns not countable, groups read as stripes, 2027/2029 tags still offset from pillars.
7. Leftover cubes intersect each other (22.9 s, 24.5 s).
8. Motion: static tail 53-60 s, calendar hold 44.6-47.7 s.
9. ASR residuals in g1/g8/g9 (साल, ख़ुद, उनतीस); have a person listen or re-take.
10. script.md still shows the old पंक्तियाँ g4 lines; qa/voice-gates.md shows the old g8 transcript.

## Earlier record (first review)
Independent reviewer (read-only subagent, 26 Dec, before the caption-scrim pass), judged from sheets/frames/reports; nobody listened.
| Axis | Reviewer | After my page-only fix (not re-reviewed) |
|---|---|---|
| Hook | 8 | 8 |
| Story | 8 | 8 |
| Motion | 7 | 7 |
| Voice | 7 | 7 (unlistened; Whisper garbles the Hindi numerals/"अभाज्य", earshot realness 0.65) |
| Mix | 7.5 | 7.5 (voice-over-bed min 10.7 dB vs the 13 dB standing floor; median 19.6) |
| Polish | 6 | ~7 (caption now centred on a dark scrim, SUBSCRIBE fits; year tags not aligned to pillars) |
| Realism | 7 | 7 (honest lit-3D data animation, labelled; no footage) |
**Shippable: NO.** Verdict: DO NOT SHIP (Motion, Voice, Mix, Polish, Realism < 8).
Gates: facts recomputed (research/verify.py); earshot on the final cut launch-grade; semantic QC (qa/semantic-qc.md) PASS for every segment; change-cadence 0 stretches >2 s earlier; overlay-lint 26 findings, all full-width container boxes (0-1080) = false positives for centred text, plus "45 × 45" vs "+2" label touch at 10.5 s.
Open defects (not fixed, per the wrap-up instruction not to loop): thin pillar scene and edge-on calendar block (4 and 5 of the reviewer list), static slab 3.5-10 s, year tags beside rather than over pillars, music-bed floor in 3 windows.
Next steps: (1) Blender: slow camera move on the opening slab, tilt the 73x5 calendar to show 5 rows, thicker pillars with visible trail; (2) mix: extra duck at 10.7 dB window (33.75 s, 54.75 s); (3) re-listen to g1/g8/g9/g11.
