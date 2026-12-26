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
