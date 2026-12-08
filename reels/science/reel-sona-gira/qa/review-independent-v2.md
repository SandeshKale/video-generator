# Independent review v2 - reel-sona-gira (60.00 s, 1080x1920)

Audio was NOT listened to (nobody can); Voice and Mix are judged from transcripts and measurements only.
Method: my own frames from reel.mp4 (contact sheet every 1.5 s, full-size frames at 0.1, 9, 25, 51 s). The earlier "captions hidden" blocker is FIXED: a caption is visible on every sampled frame, including 21-56 s and the plain-ground scenes.

## Scores (ship needs every axis >= 8)
| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 7 |
| Motion | 5 |
| Voice (transcripts only) | 7 |
| Mix (measurements only) | 7 |
| Polish | 6 |
| Realism / honesty | 7 |

## Hook (8)
1. t=0.1: full-frame gold-bar photo, date chip, big red "-Rs 2,800", caption already on screen; voice at 0.00 s. Good.
2. The stake line "aapke sone mein kitna ghata?" still lands at ~10-13 s (script.json s3); first ~10 s are price statement only.
3. A dip cut near 1.0 s and again near 3.0 s: the hook headline is held ~1 s.

## Story (7)
1. One clear chain: drop, per gram, tola, 50 g, 2.2 %, why, paper loss, send to mom, CTA, echo.
2. RBI scene (~37-41 s) sits right after "why it fell" with no spoken "this is not the cause"; the on-screen disclaimer is tiny (script.json s9, site/app.js RBI scene).
3. Echo line (script.json s13) starts "kyonki ..." with nothing before it; reword.
4. The end card is held about 3 s (about 49.5-52.5 s): profile, nerdlogic.co, LIKE/SHARE/SUBSCRIBE all visible. Passes the 2.5 s rule.

## Motion (5) - BLOCKER AREA
1. Only 3 real photos. The bangle photo (blurred) carries about 20 s, gold bars about 17 s, chip-gold/certificate about 12 s. The same two photos repeat in the hook, 50 g, reasons and echo scenes.
2. Card scenes (about 10-18 s, 24-34 s, 42-47 s) leave the lower 40-50 % of the frame empty above the caption: ruled-note cards with one number, RBI bar, calendar.
3. The certificate plate shows an upscaled grey strip and "DAS / GOLD / CERTIFICATE" lettering behind the scale and notes for ~12 s: it reads as a glitch.
4. Pie chart (~29-30 s) starts as a ~13 % wedge and shrinks to 2.2 %, while labelled 2.18 %: misleading transient (site/app.js ~197).
5. Scale never tilts; nothing shows bar vs 11.66 g weight.

## Voice (7, not auditioned)
1. qc3.json: no dropped words found; low ratios are numeral/Latin spellings.
2. g12 CTA heard "sher"/"NuddLogic": human listen mandatory.
3. g5 "gyarah" heard "yara"; g6 "kagaz" heard "kagach"; g9 "reserve" heard "risarv". Re-take if wrong by ear.
4. Caption word highlights use evenly spread word times, so highlights drift inside long sentences.

## Mix (7, measured only)
1. -14.2 LUFS, -2.2 dBTP: ok. Voice over rest: median 17.2 dB, p10 12.4, min 7.1 dB at 26.75 s; below the 13 dB min target (creator prefers audible bed).
2. earshot: final moment 8.6 LU below body (major); salient hits 1.90/s vs max 1.86 (major); near-mono, thin sub; no sound on visual events at 9.83 and 28.43 s.
3. Fix: end sting at 52.5 s, soften hits 3-6 dB, stereo bed.

## Polish (6)
1. Stale credit: "Photo: A S M Jobaer" is still drawn over plain maroon scenes (bar scene ~9-10 s, bar-fade frame, blank maroon frame ~48 s) where no bangle photo is visible. Drive credit from the visible photo only (site/app.js ~366).
2. Bar scene (t=9 s): label "Rs 1,25,500" straddles the right bar's edge, overlapping the red band and bar body; the scale note beneath is ~22 px and touches the credit.
3. Credits and notes are ~20 px (10 px at feed size); the 22-carat footnote is now 30 px, better but still small.
4. Caption chunking breaks mid-phrase ("4 dis. ko dilli mein, 10" / "gram ..."; "kitna" / "ghata?").
5. Safe zones: all content inside x 150-918, y 140-1536 in my frames. No Devanagari typos found in frames vs script.json cap.
6. Cover: yellow palette differs from the reel; bottom empty (not re-checked this pass).

## Realism / honesty (7)
1. Price is tier B (summaries only; PTI/DT Next pages never opened). Dated 4 Dec everywhere; good.
2. 22 K footnote now says about Rs 12,800 but the voice still says "chaudah hazaar kam" with no spoken caveat. Say "lagbhag 13-14 hazaar".
3. Bar photo tag "10 gram - tasveer sankeitik" is better, but the certificate shows a visible brand and a different weight.
4. Bangle photo is CC BY-SA 4.0, shown graded/blurred (an adaptation) for ~20 s; caption.md says Remixing Off and "No generated images" while the bullion image looks stylised; resolve licence and "photo" claim.
5. RBI 5.50 to 6.00 % is press-summary tier; shown beside the price drop without a spoken non-cause note.

## Prioritised fix list
1. Fill empty lower halves / replace repeated photos (need more photos, or Blender/data objects: gram bars, tilting scale, bar sticks).
2. Credit only while its photo is visible; fix the 1,25,500 label overlap.
3. Human listen: g12, g5, g6, g9; re-take bad ones.
4. Spoken 22 K caveat; spoken or enlarged RBI "not the cause" note.
5. Fix pie transient; echo line wording; caption chunking.
6. End sting at 52.5 s; soften hits; raise voice-over-rest min to >= 13 dB.

## Verdict: DO NOT SHIP
