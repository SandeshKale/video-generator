# Independent review v3 - reel-sona-gira (60.00 s, 1080x1920)

Audio was NOT listened to (nobody can). Voice and Mix are judged from qc3.json transcripts, mix-report.json and earshot only.
Method: own frames from the current reel.mp4 (contact sheet every 1.5 s, full frames at 0, 31 s and others). Arithmetic rechecked: 2,800/1,28,300 = 2.18 %; 280 x 11.66 = 3,265; 280 x 50 = 14,000; 1 kg = 2,80,000; tola at new price 1,25,500/10 x 11.66 = 1,46,333. All correct.

## Scores (ship needs every axis >= 8)
| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 8 |
| Motion | 5 |
| Voice (transcripts only) | 7 |
| Mix (measurements only) | 7 |
| Polish | 7 |
| Realism / honesty | 8 |

## Hook (8)
1. t=0: "4 Dec 2026 - Delhi ka bhaav" chip, "-Rs 2,800" and caption all on frame 0; voice starts at 0.00 s. Date now visible.
2. The big "-" and rupee glyph start at x ~144 (< 150 safe edge) in the hook headline (site/app.js hook scene); nudge 10 px right.
3. Stake line "aapke sone mein kitna ghata?" is still only at ~10 s (script.json s3).

## Story (8)
1. Clean chain: drop, per gram, tola, 50 g, 2.2 %, why, RBI, paper loss, send to family, CTA, echo. Arithmetic all consistent.
2. RBI scene (~37-41 s): small footnote "not the cause" is tiny (~20 px); voice (s9) says only "same day". Enlarge or speak it.
3. Echo line s13 ("kyonki agli baar bhi...") is understandable now as a callback, but still opens with "kyonki" after the CTA.
4. End card (~49.5-52.5 s): profile, nerdlogic.co, LIKE/SHARE/SUBSCRIBE all visible, >= 2.5 s. Passes.

## Motion (5) - BLOCKER
1. Three photos carry the film; bars photo appears at hook, 31-38 s and echo, bangles ~4-8 s, 15-22 s, 49 s+. Visibly repeated.
2. The blue DAS certificate plate (~10-14 s, 21-29 s, 33-36 s) is a cropped bank-brand plate with huge "DAS / CERTIFICATE / GOLD" lettering behind scale and notes. Reads as a glitch and shows a brand.
3. Cards at 11-14 s, 19-21 s, 26-28 s, 38-47 s leave the lower 45 % empty above the caption (RBI bar, calendar, note, plain maroon at ~46 s).
4. Scale never tilts, no bar-vs-weight object; the pie is the only real data object. Pie transient is fixed (thin wedge at 31 s).
5. Fix: Blender/drawn objects (gram-weight bars, tilting scale), fill lower halves; photos are exhausted (Wikimedia blocked), so replace the certificate plate with a plain ground.

## Voice (7, transcripts only)
1. qc3: no dropped words; low ratios are numeral/Latin spelling noise. g6 "kagach", g5 "yara" need a human ear.
2. g12 CTA heard "sher"/"NuddLogic": mandatory human listen.
3. g9 was re-recorded; transcript check only, listen to it.
4. Caption word highlight is evenly spread within a sentence, so it drifts in long lines.
5. Pauses: only some commas injected; delivery plausible but unheard.

## Mix (7, measured)
1. -14.2 LUFS, -2.2 dBTP OK. Voice over rest: median 20.0, p10 14.8, min 7.9 dB at 26.75 s (below the 13 dB min; creator prefers audible bed).
2. earshot: final moment 7.7 LU below the body (major); near-mono, thin sub; no sound on visual events at 9.83, 28.43, 34.20, 52.73 s.
3. Fix: end sting at ~52.7 s, stereo bed, duck 26.75 s region.

## Polish (7)
1. Captions present on every sampled spoken second, plain, not touching components. No Devanagari typos seen vs script.json cap.
2. Photo credit now only shows under visible photos (not seen over the plain maroon or pie scene). Credit text ~16 px: tiny at feed size.
3. Caption chunks break mid-phrase ("4 disambar ko dilli mein, 10" / "gram..."; "kitna" / "ghata?").
4. Footnotes (22 K note, "1 tola = 1,46,333", "2,800 / 1,28,300 = 2.18 %") are ~16-20 px: illegible on a phone.
5. Safe zone otherwise respected (x 150-918, y 140-1536); loop echo works (gold bars at start and end).

## Realism / honesty (8)
1. Dated everywhere (hook chip, first comment, caption line 1). Price/reasons tier B, RBI 6.00 % multi-outlet B; labelled, with "verify" TODOs for primary sources.
2. caption.md: exactly 5 hashtags, dated line, first comment, alt text ~795 chars (<= 1000), photo credits incl. CC BY-SA. 
3. Bangle photo (CC BY-SA) is graded/blurred for ~20 s: an adaptation; caption says "Remixing On" correctly; "No generated images" is true.
4. Voice "chaudah hazaar kam" for 50 g is of 99.9 %; 22 K caveat only in tiny footnote and caption.
5. Open: RBI MPC page and PTI pages never opened first-hand; open before posting.

## Prioritised fixes
1. Motion: remove certificate plate, add bespoke animated objects, fill empty lower halves, reduce photo repeats.
2. Human listen to g12, g9, g5, g6; retake if wrong.
3. Enlarge footnotes/credits >= 26 px; speak the RBI non-cause and 22 K caveat.
4. End sting at ~52.7 s, stereo bed, lift 26.75 s dip to >= 13 dB.
5. Nudge hook headline inside x >= 150; fix caption chunking.

## Verdict: DO NOT SHIP
