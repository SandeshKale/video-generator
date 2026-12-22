# Independent review 3 — RAPP-8 "पूरा साल, 7 सेकंड" (frozen copy `reel_v1.mp4`, byte-identical to `reel.mp4`)

Reviewer did not build this reel. Audio was NOT heard. "VERIFIED" = seen on pixels or measured on the file with ffmpeg/python; "PROXY" = inferred from qc3.json / timeline.json / mix-report.json / earshot-final.txt.

## Score table (>= 8 required)

| Axis | Score | >= 8? | Basis |
|---|---|---|---|
| Hook | 6 | NO | frame 0 and the 0-1.9 s background are a blurry, noisy, muddy bulb photo (VERIFIED); "7 सेकंड" is voiced at 3.48-3.96 s and slammed on screen about 3.4 s, so the payoff is after 3 s (VERIFIED from timeline + frames); a 0.89 s dead gap follows the first question (1.77 -> 2.66 s) |
| Story | 8 | yes | one cause chain (name -> status -> power -> question -> why 80% -> multiply -> per-home -> homes -> caveat -> CTA); the 7 s hook is paid off by the end ring (6.9) |
| Motion | 6 | NO | big empty bands between about y 800 and y 1400 at the start and middle of 8 scenes; two 3-4 s holds where only the ambient scan band and the top meter move (VERIFIED) |
| Voice | 6 (proxy) | NO | the calculation takes score lowest (g6 55.9, g8 51.8) and the key words are mis-heard by Whisper; not unproven-good, just unproven |
| Mix | 7 (proxy) | NO | -14.0 LUFS and -1.2 dB peak VERIFIED; voice-over-rest minimum 12.7 dB is below the 13 target; earshot "needs work" |
| Polish | 7 | NO | tiny credit/label type, credit wrap orphan, label over busy photo edge, awkward caption breaks, empty end-card lower half |
| Realism / honesty | 8 | yes | hypothetical framing is solid; arithmetic checked; photo identities labelled (small) |

Overall: NOT SHIPPABLE. Hook, Motion, Voice, Mix and Polish are all under 8.

## Arithmetic (VERIFIED by hand)
- 630,000 kW x 8,760 h = 5,518,800,000; x 0.8 = 4,415,040,000 kWh = 441.5 crore. Voiced as "करीब 440 करोड़": a 0.3% rounding, acceptable and disclosed in the on-screen note ("441.5 को गोल: करीब 440 करोड़").
- 4,415,040,000 / 1,200 = 3,679,200 = 36.8 lakh -> "37 लाख" correct. 440 crore / 1,200 = 36.7 lakh, also rounds to 37.
- 1,200 kWh / 630,000 kW = 0.0019048 h = 6.857 s -> "7 सेकंड", ring ends at 6.9. Correct, and consistent between hook, ring, recap and end card.
- 8,760 x 0.8 = 7,008 h: matches the stack row. "4,41,50,40,000 kWh" uses correct Indian grouping.
- Top meter: "N घर" tracks t / 6.86 (1 at about 10 s, 6 at about 43 s, 7 at about 48 s). Consistent.
- Nit: the "7 सेकंड" holds at 100% power, while the 37 lakh figure uses 80% (that would be about 8.6 s per home). The ring is labelled "पूरी ताकत पर", so this is not wrong, but it is never stated.

## Hook (6) — details
- VERIFIED frame 0: huge blurry bulb, speckled noise, a smeared white band behind the headline, dark muddy lower half. Not crisp. The headline, top meter and caption are fine; the picture is not a grabber.
- VERIFIED timing: the voice starts at 0.0 s (good). "बिजली?" ends 1.77 s, then silence until "ये" at 2.66 s (0.89 s gap, from word times). At 1.89 s the picture cuts to the Kakrapar site with an empty ring (2.0) and a headline that only says "ये रिएक्टर: सिर्फ़". "7 सेकंड" appears about 3.4 s and is voiced 3.48-3.96 s. So the first 3 s contain a question, a dead beat and a half-finished sentence; the payoff lands at 3.5 s.
- The 1,200-unit plate (1.0 s) is a good hook object, but it sits over a muddy photo.
- Hook is hypothetical ("सकेगा", chip "अगर पूरे 630 MW पर चले / अभी ग्रिड से नहीं जुड़ा" from frame 0). Good.

## Motion (6) — details (all VERIFIED on frames)
Scene starts and mids with a large empty band in the y 800-1400 region (above the caption):
- 0-1.9 s hook (lower half is dark photo only).
- 12.75-17.3 s (14 s frame): model photo, then about 35% of the frame is blurred background with nothing on it (y 1100-1400). 16.5 s: bars end at y 1100, so y 1100-1400 is empty.
- 21-25 s: 365-day grid holds in the upper 45%; the legend and "illustration" label only appear after about 24 s, so for about 3 s the lower half is empty (22, 23.5 s frames).
- 25-29.5 s: gauge scene is the best-filled of these.
- 29.45-32.75 s multiplication stack: rows appear at about 29.9 (630), about 31 (8,760), about 32.5 (80%), so from 29.5 to 31 only one row is on screen and 31-32.5 two rows; the lower 55% is empty for about 3 s (30.5, 31.5, 32.2 s frames).
- 32.75-36.9 s odometer: a "0 -> 440" number in the middle with nothing below until the exact-kWh box appears at about 35.8 s (about 3 s of empty lower half).
- 44.5-47.5 s power line: lower 35% empty.
- 47.5-50.9 s recap card: appears row by row; rows 3-6 are missing at 48 s.
- 50.9-60 s end card: one static layout for 9.1 s; the lower 45% (y 1150-1536) is empty. Voice ends at 55.0 s; the last 5 s is only the ring and the house row changing.
Positive: 15 cuts in 51 s, dive/blur crossfades with no double-exposed text in the cut pairs I checked at +-0.1 s (VERIFIED, 15 cut pairs); a different bespoke object in each scene; ambient scan band keeps the cadence rule satisfied. But the user's standing complaint is empty frames, and about half of the scenes still start or sit airy.

## Voice (6, PROXY)
- qc3: g1 92.8, g2 99.3, g3 84.8 (terms 65), g4 102.6, g5 89.7, g6 55.9, g7 89.0, g8 51.8, g9 100.3, g10 88.1. The two calculation groups (g6, g8) are the reel's core and score lowest.
- Whisper hears the hook's and the CTA's "सात" as "साथ" (timeline words at 3.48 and 54.35), "आठ" as "आथ", "बारह सौ" as "बारासो", "लाख" as "लाग", the brand as "नडलोजिक डौट सियो". Hindi Whisper is unreliable on this clone, so this may be recognizer error, but the numbers that carry the whole reel ("सात", "बारह सौ", "सैंतीस लाख") are unproven. A native listen is mandatory.
- Flow proxies are good: longest internal silence 0.35 s, f0 about 125-152 Hz, similarity 0.94-0.98, no tempo stretch.
- Pause design (from word times): 0.89 s gap in the hook is too long; 0.9-0.95 s after the question and the calculation are deliberate; the reel is quick between 32.99 and 33.97 s (a "जवाब" beat then a 0.44 s gap) but fine.

## Mix (7, PROXY except loudness)
- VERIFIED with ffmpeg ebur128: integrated -14.0 LUFS, LRA 2.4 LU; max sample -1.2 dB.
- PROXY (mix-report): voice over rest median 25.6 dB, p10 20.8, min 12.7 dB (target >= 13), worst windows 47.4, 44.4, 7.6, 46.3, 10.9 s.
- PROXY (earshot): "needs work", 19/22 in range; critical realness 0.49 (synthesized score; last 4 s lowest 0.09); minor: nearly mono (side -21.6 dB), thin sub (-22.5 dB). Cuts-with-sound not measured.
- Not auditioned by anyone.

## Polish (7) — defects found
1. Hook photo credit line wraps and orphans "ककरापार" on a second line (y about 1350, 2.0-5.3 s); the three small lines (formula, identity, credit) are 22-26 px and stack with tight spacing. At phone width the type is about 7 px (illegible).
2. 16.5 s: identity label "इसी डिज़ाइन की यूनिट · ककरापार (गुजरात)" sits on the bottom edge of the photo over busy imagery; the credit line is below it. The only on-screen statement that the photo is a different plant reads as photo texture. (The hook version also says "RAPP-8 नहीं"; this one drops it.)
3. Top meter text ("अगर पूरे 630 MW पर चले: इतने घरों का साल · अभी ग्रिड पर नहीं") is about 22 px, about 7 px at 360 wide, and sits at y 150-240 (just at the top limit). This is the key honesty chip and it is unreadable in the feed.
4. Month letters in the 12-bar chart (38.9-40.4 s) and the credit lines (22 px mono, grey) are illegible at phone size.
5. Caption breaks: "630 मेगावॉट × साल / के 8,760 घंटे × 80%" splits "साल के" (29.5-32.7 s); "ये गिनती ग्रिड के नुकसान से पहले की / है, फिर भी लाखों घर।" splits mid-clause (44.5-47.5 s); "· nerdlogic.co" starts a line with a stray dot (51-55 s).
6. Odometer shows 439 at 34.8 s mid-count and settles at 440 (fine), but the exact-value box prints 441.5 crore while the voice says 440; explained in a 20 px line, which is unreadable on a phone.
7. End card: only "nerdlogic.co" and an atom mark; no @handle. Matches the script and the Hindi/YouTube rule (LIKE / SHARE / SUBSCRIBE shown). Confirm intent. The 12-house row on the end card (7 lit at the last frame) has no stated meaning.
8. Safe zone: content is inside x 150-918 and above y 1536 everywhere I checked (photo bands and backgrounds run full-bleed, acceptable). Caption sits at y about 1415-1500: OK.
9. No spelling errors found in the Hindi or English strings I could read at full size (ककरापार, रावतभाटा, चित्रण, परमाणु, मरम्मत all correct). The small type I could not read at full size was not checked.

## Realism / honesty (8)
- Good: "अगर पूरे 630 MW पर चले / अभी ग्रिड से नहीं जुड़ा" on every frame; "परीक्षण जारी" voiced and shown; future tense "सकेगा"; illustrations labelled ("चित्रण", "प्रतीकात्मक शहर", "दिन असली शेड्यूल नहीं"); dam photo "रिएक्टर नहीं"; model photo "असली प्लांट नहीं"; grid-loss caveat voiced, boxed in red and repeated in the recap; sensitivity range only in caption.
- Weak: the Kakrapar photo is the full-screen hook background and the "different plant, under construction" line is tiny, so a viewer will read it as RAPP-8 (the very label that fixes it is the 7 px one). All facts are tier B and the NPCIL/PIB/WNN primary pages were never opened. The chain-reaction tree doubles each generation; labelled "औसतन 1 से 1" in 22 px mono, but the dominant picture still shows doubling (physicist objection).
- Photo credits are on screen and in the caption for dam, model, Kakrapar, meter, NASA; Unsplash entries have "फ़ोटो: Unsplash".

## Remaining defects, ranked (timestamp -> fix)
1. 0-1.9 s hook background -> replace the blurry bulb with a crisp image (the reactor-site photo itself, or a sharp bulb/meter image) and add a clear object in the lower half; the first frame must be crisp.
2. 1.77-2.66 s silence and 3.5 s payoff -> re-time or re-take so "7 सेकंड" is voiced and shown by 3.0 s (cut the 0.89 s gap), and show the "7 सेकंड" word on the cut at 1.9 s, not only "सिर्फ़".
3. Voice at 3.5 s, 29.5-36 s, 40.8-43.6 s, 54.4 s -> a native Hindi listen to "सात", "बारह सौ", "सैंतीस लाख", "आठ"; regenerate g6/g8 if any is unclear (qc3 55.9 / 51.8).
4. Top meter chip (all scenes) and photo identity/credit lines (2-5.3 s, 12.75-17.3 s) -> raise to >= 30 px / bold, move the identity line off busy photo (solid backing), and give it a larger standalone line; fix the orphan wrap.
5. Empty lower halves at 12.75-17.3, 21-25, 29.5-32.75, 32.75-36.9, 44.5-47.5, 50.9-60 s -> bring the next rows/labels in within 0.5 s of scene start (stack rows, legend, exact-kWh box), enlarge hero objects, fill the end card's lower half.
6. Mix: raise the minimum above 13 dB at 44.4, 46.3, 47.4, 7.6, 10.9 s; add one real recorded layer for the last 4 s (earshot critical); widen stereo slightly.
7. Caption line breaks (29.5-32.7 s, 44.5-47.5 s, 51-55 s) -> break on phrase boundaries; remove the leading "·".
8. Month labels and 20 px mono notes (38.9-40.4 s, 35.8-36.9 s) -> larger or removed.
9. Unexplained 12-house row on the end card and the 80%-vs-100% basis of "7 सेकंड" -> add a 4-word label or remove; optionally say "पूरी ताकत पर" once in the voice.
10. Before posting: open NPCIL / WNN / PIB primaries once (tier B -> A).

## Top fixes
1. Hook: crisp frame 0, "7 सेकंड" by 3.0 s, no 0.9 s dead gap.
2. Listen to the voice and re-take the calculation groups if unclear.
3. Make the honesty/identity chips and credits legible at 360 px.
4. Fill the empty lower halves at scene starts (stack, odometer, power line, end card).
5. Lift the mix minimum over 13 dB and add a real recorded layer to the last 4 s.

## Verdict: NOT SHIPPABLE
Five of seven axes are below 8 (Hook 6, Motion 6, Voice 6 proxy, Mix 7 proxy, Polish 7). Story (8) and Realism (8) pass and the arithmetic is right everywhere. Nothing was heard; voice quality and mix balance remain unverified by ear.
