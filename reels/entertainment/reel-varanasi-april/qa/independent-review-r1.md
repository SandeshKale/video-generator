# Independent review r1 - reel-varanasi-april / reel.mp4 (proxy cut, 47.0 s)

Reviewer: independent, did not build it. No repo score was used. Nothing was edited, rendered, committed or posted.
Method: frames pulled from the delivered `reel.mp4` with ffmpeg (22 full-size frames, 188 frames at 4 fps for pixel checks, 10 fps over 26-30 s for motion, a 360 px phone-width sheet) and viewed with the Read tool; every string read from `site/index.html`, `script.json`, `caption.md`; audio judged from measurements only. **Nobody has listened to this reel, including me.**

## Verdict: NOT SHIPPABLE (needs all axes >= 8; none reaches 8)

| Axis | Score | One-line reason |
|---|---|---|
| Hook | 5 | Question is spoken at 3.1-4.4 s, frame 0 calendar is clipped off the top, no stake or number in the first 3 s |
| Story | 6 | Honest but/therefore on the date, but thin stakes, a 4 s "we won't say the budget" beat, and no consequence for the poll |
| Motion | 4 | Hero objects hold still for 2-5 s; only a 7% push, a light sweep, diyas and a ticker move |
| Voice | 5 | Gates pass, but "Varanasi" and the names are unheard and Whisper repeatedly mishears them (cap is 7 while unheard) |
| Mix | 6 | Loud and clean, but mono, music bed ~32 dB under voice (likely inaudible), 9 of 41 visual events silent |
| Polish | 4 | **No captions and no "code-drawn" label appear in the MP4**, a cast plate is struck through by the ticker, the month strip leaves the safe zone, the ring label collides with the ring |
| Realism | 2 | Zero photoreal or live-action pixels; flat drawn calendar and icons |

## 1. Layout, frames, phone size

Boundaries used (group start - 0.12 s): 0.00, 4.65, 8.29, 12.97, 18.47, 25.20, 30.65, 34.98, 39.57 (end card). Frames viewed at 0.0, 1.5, 3.0 / 5.5, 7.4, 8.0 / 9.5, 11.8, 12.4 / 14.0, 17.0 / 19.5, 21.0, 22.5 / 24.6, 26.5, 29.0 / 31.5, 33.8 / 36.0, 38.0, 39.4 / 40.5, 41.0, 42.0, 44.5, 46.8.

**Blocking defects (found on the delivered file):**
- **B1. Captions never appear.** `#cap` (y 1344-1476) is empty at every sampled time. Pixel scan of the caption band at 4 fps over the whole file finds only the trident tag (13-18 s), no caption text anywhere. The story is carried only by voice plus a few plates.
- **B2. The honesty label never appears.** `#lab` ("कोड से बना चित्र · असली फ़िल्म-फ़ुटेज नहीं", left 150, top 156) is absent at every time. `qa/NOTES.md` and `script.md` say it is on screen; it is not. Both `#cap` and `#lab` use font family `ND` (noto-sans-devanagari-700, `font-display:block`); every visible Devanagari string uses `BD`. The font file is a valid woff2, so the cause is unconfirmed (my guess: `ND` never becomes usable and block-period text stays invisible). The `overlay-lint` 0 findings and the "22 frames viewed" claim could not have caught this.
- **B3. Cast scene (8.3-13 s, final 12.4 s frame):** the third plate (पृथ्वीराज सुकुमारन / कुंभा, top ~1190) sits under the ticker strip (y 1204-1260); the ticker text strikes through the name. The three role circles are empty rings (no portrait, no initial) and extend to x ~50, outside the 150-918 safe zone.
- **B4. Scene 2 (4.65-8.3 s):** the label "DAYS · 30 JAN 2026 → 7 APR 2027" runs through the ring stroke ("DAY…APR…027" at 8.0 s). The month strip (JAN...AUG) spans x 0-1045, outside the safe zone, and its amber highlight is a decorative sweep unrelated to the counter (JUL lit at "386", AUG lit at "432"), while the "7 APRIL 2027" chip floats at x 290-660 over MAR-MAY, not over APR. A faint "2026 → 2027" label bleeds through the ticker at ~1232.

**Other layout notes:**
- Frame 0: the calendar page is clipped at the top (header "APRIL 2027" half cut, y < 140), the hook frame's main object.
- Hook: yellow "राजामौली की अगली फ़िल्म" tape touches the ticker (tape bottom ~1225, ticker top 1204).
- Scene 6 (25.2-30.65 s): the NO OFFICIAL CHANGE stamp covers the "7", i.e. the date the line says stands.
- Scene 4 (12.97-18.47 s): label says "बैल + त्रिशूल" but only a trident is drawn; no bull.
- Scene 7 (30.65-34.98 s): three bars with "?" imply a ranking (teal tallest) although the line says no figure is known.
- Poll: card B's text appears only at ~38.2 s (word "पक्की"), after card A has been empty-labelled for 2 s; labels sit low on the cards.
- End card (39.57 s+): circular nerdlogic logo with lime ring, `nerdlogic.co`, LIKE / SHARE / SUBSCRIBE landing on their spoken words (40.7, 41.1, 41.4 s). Correct and legible; it sits in the upper half and the lower 55% is empty river. No captions here either.
- Text at 360 px wide: headline/plates/month names readable; "ROLE · REPORTED", "ANNOUNCED 30 JAN 2026 · DIRECTOR'S POST", "NO FIGURE STATED · SOURCES CONFLICT" and the ticker are 6-10 px, effectively unreadable. The ticker is English-only in a Hindi reel.

## 2. Proofreading and facts

On-screen strings read exactly as rendered, no spelling errors found: "वाराणसी", "राजामौली की अगली फ़िल्म", "तारीख़ ख़ुद राजामौली ने बताई" (plate drops "थी" and the date; fine), "ANNOUNCED 30 JAN 2026 · DIRECTOR'S POST", "7 APRIL 2027", "ROLE · REPORTED", "महेश बाबू / रुद्र", "प्रियंका चोपड़ा जोनस / मंदाकिनी", "पृथ्वीराज सुकुमारन / कुंभा", "पहली झलक · 15 नवंबर 2025", "GLOBE TROTTER EVENT · HYDERABAD · AS REPORTED", "बैल + त्रिशूल · रिपोर्ट के मुताबिक़", "REPORTED · अटकलें", "7 APR → AUG?", "5 AUG ? 12 AUG ?", "NO OFFICIAL CHANGE", "आधिकारिक बदलाव की घोषणा नहीं", "बजट: रिपोर्ट्स आपस में मेल नहीं खातीं", "A पहले दिन देखोगे", "B तारीख़ पक्की होने पर", ticker "VARANASI · 7 APR 2027 · DATE OFFICIAL · AUGUST = TRADE REPORTS · MAKERS: NO CHANGE ANNOUNCED". Captions cannot be proofread because they are not rendered.

Arithmetic and calendar are right: 30 Jan 2026 to 7 Apr 2027 = 432 days; 7 Apr 2027 is a Wednesday.

**Claim checks against the ledger (all read via search summaries on 24 Dec, none opened):**
- Date: the ledger tiers it "A/B", but the director's X post itself was not opened (relayed by IANS/Deccan Herald/Hans India). The screen says "DIRECTOR'S POST" as first-hand fact. Say "as reported" or open the post.
- Cast: voice g3 says "रुद्र बने हैं..." with no hedge; only the plates say REPORTED. Ledger tier B. Overstated in audio, hedged on screen.
- Glimpse: spoken "झलक 15 नवंबर को हैदराबाद में दिखी" omits the year; heard on 24 Dec 2026 it reads as last month. The plate says 2025 but only for 5 s.
- August move: hedged correctly ("सकती है", "अटकलें", REPORTED tape, ticker). Note the `sources-alt.md` URL slugs ("...-to-miss-april-2027-release...", "varanasi-postponed-to-august-2027-heres-what-we-know") are firmer than "may"; re-open them to see whether any outlet now says makers confirmed.
- "NO OFFICIAL CHANGE" / "मेकर्स ने घोषणा नहीं की": an absence claim from search results on one day. No "as of 24 Dec" anywhere on screen or in the voice, so it will be wrong the day the makers announce.
- Budget: no figure stated anywhere; good. The three unequal bars hint at a ranking; use equal bars or "?" only.
- The "432 days" ring counts the past (announcement to release), not time left to the release; it will confuse viewers expecting a countdown.

## 3. Honesty

- The pictures are plainly cartoon/code-drawn; no viewer could take them for film footage. But the on-screen "code-drawn" label required by the notes is **absent** (B2), so the only disclosure is in `caption.md`. Nothing in the reel claims the trade reports are confirmed; the REPORTED tape, ticker and stamp keep it hedged. The weakness is the missing "as of" date and the director's-post phrasing above.
- The trident is Shiva iconography presented as "the glimpse"; with no label that it is a generic symbol, it can read as a still from the film. Add "प्रतीकात्मक चित्र".

## 4. Story and length

- Hook: voice starts at 0.04 s, but the question "क्या यह 7 अप्रैल को आएगी?" ends at 4.4 s; the first 3 s say only "Varanasi, Rajamouli's next film". The calendar with "?" (1.1 s) carries the hook visually.
- But/therefore: 7 Apr official (4.8-8 s) -> cast (8.4-12.7 s, pure info) -> glimpse (13-18 s) -> BUT August reports (18.6 s, 40% in) -> therefore the date stands until makers say otherwise (25-30 s). Honest and clear. Weak points: no reason the viewer should care which month (competing releases are in the ledger: Lag Jaa Gale, Fauzi), a budget beat that is a refusal (4 s), and the poll is not a consequence of anything.
- Loop: the script promises the last frame returns to the 7 APR page; the delivered file ends on the end card, so there is no loop.
- Length 47 s is fine for this content; the first 18 s are setup, so the But arrives late. A 40 s cut that moves the August reports to ~12 s would be stronger.

## 5. Audio (measurements only; unheard)

- `ffmpeg ebur128` on `reel.mp4`: -13.9 LUFS, LRA 4.5 LU, true peak -2.0 dBFS; decodes clean, 30 fps, 47.000 s.
- `qa/earshot/final-reel.txt`: "launch-grade, 20 of 23, 92%", but minors it understates: **stereo width -36.1 dB and L/R correlation 1.00 (the stems I measured are single-channel: the mix is mono)**, sub share -40.8 dB (refs -16 to -4), realness p_real 0.75 below the 0.77 line, **9 of 41 visual events have no sound** (0:04.67, 8.30, 13.00, 18.50, 30.67, 34.67, 35.00, 36.00 and one more).
- Stem check (`qa/mix-stem-check.json`, and my own 250 ms recompute from `out/stem_voice.wav` / `stem_rest.wav`): voice over everything else median 32-34 dB, p10 ~26-28 dB, min 8.9 dB (author's min 24.8 differs from mine at one window); music/SFX bed averages about -42 dBFS against voice -20 dBFS. The repo's creator preference is a clearly audible bed (median ~16 dB); at 32 dB the bed is almost certainly inaudible under speech. Nobody has listened.
- Voice evidence (`qa/pron_en.json`, `qa/coverage.json`): English Whisper heard g1 as "Warranty, Raja Mauli ki agli film" (वाराणसी -> "Warranty"), g2 "Tariq", g4 "Jalak" (झलक), g6 "Maekars"; Hindi Whisper heard "वारान्सी", "भेश बाबु" (महेश), "प्रित्वीराज", "कुम्भा", "तारिक" for तारीख़ in g2, g6 and g8, "गोश्णा" for घोषणा, "बज़ड" for बजट, "शेर" for शेयर and "NurdLosic .सी ओ" for the brand. Some is Whisper spelling noise, but "Warranty" for the very first word and "तारिक" (a man's name) three times are not proven harmless. `coverage.json` marks g5 `ok:false` (cov 1.1) while `NOTES.md` says all nine pass. Names that must be heard by a Hindi speaker before Voice can exceed 7: Varanasi/वाराणसी, Rajamouli, Mahesh Babu, Priyanka Chopra Jonas, Mandakini, Prithviraj Sukumaran, Kumbha, तारीख़, and "नर्डलॉजिक डॉट सी ओ". Voice stays NOT SHIPPABLE on that gate.

## 6. Scores with evidence

**Hook 5.** (1) Question complete only at 4.4 s; the stake is not in the first 3 s. (2) Frame 0 calendar clipped at the top, tape touching the ticker. (3) Positive: calendar + red "?" + voice from 0.04 s, a clear single idea.

**Story 6.** (1) Clean date/But/resolution chain with honest hedges. (2) But arrives at 18.5 s (39%); no stakes for April vs August. (3) Budget beat is a refusal; poll does not follow from the story; no loop frame as scripted.

**Motion 4.** (1) 10 fps analysis of 26-30 s: frame diff 1.6-1.9 (slow zoom, sweep, diyas) except two ~12 spikes; the hero calendar is essentially frozen for ~5 s (see 4 s contact sheet). (2) All entrances are simple fades/scales; month strip and countdown are a decorative sweep. (3) Mean hero-region diff never falls under 0.8 so nothing is frozen to zero, but "alive" here means ambient only.

**Voice 5.** (1) All names unheard; Whisper hears "Warranty" for Varanasi. (2) Gates are real (coverage 0.97-1.03, designed pauses, no tempo change). (3) "15 नवंबर" without a year is misleading in December 2026.

**Mix 6.** (1) -13.9 LUFS / -2.0 dBTP, clean decode. (2) Mono, thin low end, 9 silent events, bed ~32 dB under speech (probably inaudible). (3) Not auditioned.

**Polish 4.** (1) Captions and disclosure label missing (B1, B2). (2) Plate-vs-ticker collision, safe-zone breaches, label through the ring (B3, B4). (3) Empty rings, empty lower third, 6-10 px text at phone width; the author's "lint 0" was not reliable.

**Realism 2.** (1) No photographic or live-action picture at all. (2) Drawn icons stand in for the bull, the cast and the glimpse. (3) Honest, but a 2 is the right number until clips exist.

## 7. Fix list

### (a) Fixable in code / page / mix, no new clips
1. **Restore captions and label (all of 0.0-43.4 s; label 0-39.5 s).** In `site/index.html` change `#cap` and `#lab` font to `BD,ND,sans-serif` (or confirm why `ND` fails and fix the font load), then check one frame from the MP4 at 1.5 s and 20 s for text in y 1344-1476 and at y 156. Add a pixel check to QA (non-background pixels in the caption band during speech) because `overlay-lint` did not see this.
2. **Scene 3 (8.29-12.97 s):** the plates are at ~430 / 810 / 1190. Re-space the three rows so the last plate bottom <= 1190, e.g. start y 380, step 300 (plates ~ 480 / 780 / 1080), or hide `#tkw` during this scene. Pull rings inside x >= 150 (ring centre x >= 250) or drop them and put each name on a coloured chip.
3. **Scene 2 (4.65-8.3 s):** move the "DAYS" label under the ring (css y >= ring bottom + 20, ~760), or shrink to 14 px inside the ring. Constrain the month strip to x 150-918 (8 cells of 96 px), light the month from the counter (30 Jan 2026 + n days), and move the "7 APRIL 2027" chip to sit on APR with a pointer. Preferred: replace the elapsed counter by "days left" computed for the post date.
4. **Frame 0:** start the calendar at its final y (>=170 css) with a scale/rotate entrance so APRIL 2027 is never above y 140; shift the yellow tape up 40 px so it clears the ticker; add on-screen "7 अप्रैल को?" text at 0.0 s because the voice question lands at 3.1-4.4 s.
5. **Scene 6 stamp (25.3-30.65 s):** move the stamp to the lower right of the page so "7" stays readable; add "24 दिसंबर तक" (as-of date) to the stamp and the ticker.
6. **Scene 4 (12.97-18.47 s):** either draw a bull silhouette under the trident or change the tape to "त्रिशूल · प्रतीकात्मक चित्र".
7. **Scene 7 (30.65-34.98 s):** equal-height bars or bars with "?" only, no ranking.
8. **Scene 8 poll (34.98-39.57 s):** show A at 35.7 and B at 37.9 (on "तारीख़"), centre the labels vertically in the cards.
9. **Motion:** between 25.3 and 30.65 s and 4.65-8.3 s add moving parts to the hero (page tear/flip to August on the 5 s hold, month cells sliding, stamp pulse, parallax between calendar and river). Keep the 2 s rule retired; just do not leave a hero frozen.
10. **Honesty/copy:** screen "DIRECTOR'S POST" -> "DIRECTOR'S ANNOUNCEMENT · AS REPORTED" unless the post is opened first; add the year to the spoken or on-screen glimpse date for the full 5 s; enlarge the 20-22 px mono micro labels to >= 26 px.
11. **Mix:** raise the bed so voice-over-music median is ~16-20 dB, minimum >= 13 dB (measure on voiced windows); widen the music to stereo; add a sub layer on the stamp and calendar hits; place SFX on the unmatched events 4.67, 8.30, 13.00, 18.50, 30.67, 34.67, 35.00, 36.00 s. Re-run earshot and report "not auditioned".
12. **End card:** lower half is empty; centre the stack vertically (logo at y ~700) or add the poll A/B recap.
13. **Housekeeping:** `script.md` and `qa/NOTES.md` currently say the on-screen label exists and the final frame loops to the hook; correct both. Reconcile `coverage.json` (g5 `ok:false`) with the NOTES text.

### (b) Needs clips (or a new voice take)
1. The six clips in `clip-prompts.md` (Realism cannot exceed ~3 without them; semantic QC before they enter).
2. A native-speaker listen of the voice for the names, तारीख़ and the CTA brand; regenerate takes if "वाराणसी" or "तारीख़" are wrong. Optional new take: put the stake in the first sentence ("क्या वाराणसी 7 अप्रैल को आएगी?") and add the year to "15 नवंबर 2025".
3. Re-open the primary sources (director's post, the three trade pieces) on the posting day and update the stamp/ticker if the makers have spoken.
