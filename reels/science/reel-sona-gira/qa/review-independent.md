# Independent review — reel-sona-gira (Hindi, 60.00 s, 1080x1920)

Reviewer note: audio was NOT listened to (nobody can here); Mix/Voice are judged from mix-report.json, earshot text and Whisper transcripts only.
Method note: qa/frames/f01..f30 are NOT exactly at t=0,2,4...: matched against reel.mp4 they sit about 0.75-1.0 s later (f12 = mp4 23.0 s, f14 = 27.0 s, f30 = 55.75 s), and f01 is mid-dip. I therefore also pulled frames directly from reel.mp4 (t = 0, 0.5, 1, 1.5, 2, 3, 22-28, 32-40, 46-59.9) and measured caption presence at 5 fps against voice.wav activity. Findings below come from reel.mp4 itself.

## Scores (ship needs every axis >= 8)
| Axis | Score |
|---|---|
| Hook (first 3 s) | 7 |
| Story | 7 |
| Motion | 5 |
| Voice (from transcripts) | 7 |
| Mix (from measurements) | 7 |
| Polish | 3 |
| Realism / honesty | 7 |

## Arithmetic (recomputed)
- 2,800 / 1,28,300 = 2.182 % -> "2.2 %" correct; 1,28,300 - 1,25,500 = 2,800 correct; per gram 2,800/10 = 280 correct.
- 280 x 11.66 = 3,264.8 -> "≈ ₹3,265" correct (with the exact tola 11.6638 g it is 3,265.9, still "करीब").
- 280 x 50 = 14,000 correct for the 99.9 % bullion rate. For 22 K jewellery (91.6 %) it is about 257 x 50 = ₹12,850, i.e. the spoken "चौदह हजार कम" is ~9 % too high for real jewellery (see Honesty).
- 280 x 1,000 = 2,80,000 correct. 12,550 x 11.66 = 1,46,333 correct.
- 5 x 500 + 3 x 100 = 2,800 (alt text) is arithmetically right; on screen the note stack shows ₹100 faces only (f08), so the composition is not verifiable.

## Hook (7)
1. reel.mp4 t=0-0.5 is strong: bright gold-bar photo, big red "−₹2,800", date chip "4 दिसंबर 2026 · दिल्ली", voice starts at 0.00 s. Good.
2. The hook headline is held only ~1 s: a dip-through-maroon cut at ~1.0 s (h_001.0), chart at 1.5-2.9 s, another dip at ~3.0 s. The qa frame f01 that the builder will look at is that dim dip, not the real frame 0 (re-extract frames before judging).
3. Stakes ("आपके सोने में कितना घटा?", "गाँव में सोना ही बचत खाता") arrive only at 10-13 s. First 10 s are pure price statement; "सस्ता हो गया" reads as good news for a buyer, and the loss framing for the holder comes too late. Consider moving the "आपके सोने में, कितना घटा?" line (s3) to second 3-5, or make the hook "आपके सोने में ₹2,800 घट गए".
4. The chart in f02/t=2.75 puts the red line and "₹1,25,500" label over the busiest part of the bar photo; the low point label is red on gold (low contrast).

## Story (7)
1. Chain: price drop -> per gram -> tola -> 50 g -> 2.2 % for all -> why -> RBI -> "paper loss" -> send to mom/dadi -> CTA -> loop echo. Clear, one thread, the "paper loss only" payoff and the mum/dadi send prompt are the best beats.
2. The RBI scene (37.9-41 s, ~7 s with 2 near-empty frames) sits right after "why it fell" and the voice says "उसी दिन ... रेपो रेट छह परसेंट कर दिया" with no connector. Placement implies a cause; the on-screen disclaimer "यहाँ वजह नहीं जोड़ी गई" is tiny (~24 px) and not spoken. Either cut the scene (it is tier B and RBI's own page was never opened) or voice the disclaimer ("ये वजह नहीं है, बस उसी दिन की दूसरी खबर").
3. Loop echo (g13) starts "क्योंकि अगली बार भी, सवाल यही होगा" – "क्योंकि" has nothing before it (it follows the CTA), so it reads as a dangling clause. Rephrase: "अगली बार भी सवाल यही होगा: एक दिन में कितना गिरा?" (script.json s13 B and cap).
4. CTA comes before the echo, so the video ends on a static question rather than on the follow ask; fine for loop, but the end card is only ~3.0 s (49.4-52.5) and then 7.5 s of echo at low audio level.
5. Scene "आपके सोने में, कितना घटा?" (s3) is spoken at 10-13 s but at f07 (mp4 ~13 s) the caption shows only "घटा?" – chunking splits lines badly (see Polish).

## Motion (5)
1. Only three real photos are used: gold bars (mp4 ~0-3, 10-12, 34-37, 52-60: about 17 s), bangles (4-9, 12-14, 24-30, 43-49: about 20 s), chip-gold bar/certificate (14-24, 30-34: about 12 s). Plain maroon ground is used for the rest (~12 s). The photos are always darkened/blurred texture; they never illustrate the specific claim (the "10 ग्राम" bar is a branded "chip gold/Goldas" 1-5 g card, f08).
2. The chip-gold bar plate is heavily up-scaled and shows a grey scan-edge strip with repeated "GOLDAS" micro-text down the right side in 6 scenes (f08-f12, f17): it looks like a rendering glitch.
3. Many scenes are one static card with a typed number and an empty lower half: f09 (₹2,800 ÷ 10; the 1 g tile is a crop of the blue certificate), f12, f14, f15/f16 (pie), f17, f20/f21 (RBI), f22, f23, f25. Brief says no empty regions; measured on reel.mp4 roughly 40-60 % of the frame is blank in about 25 s of the 60.
4. Pie chart (f15 at ~29-30 s) animates from a ~12 % wedge down to 2.2 % while the label already says 2.18 %: the transient is misleading. Animate 0 -> 2.2 % instead.
5. The scale (f10/f11, 18-21 s) is a static drawing; the beam does not tilt and nothing shows that a tola = 11.66 g (bar vs weight). The 50 g scene (f13) has only text over a photo for ~2 s.
6. Scene cadence is mostly 2-4 s, fine; dips-to-maroon at cuts are consistent. No empty frame is fully blank but 48.5-49.0 s is a plain maroon frame with only a caption.

## Voice (7, from transcripts; not auditioned)
1. audio/qc3.json: every take's Whisper text carries the script words; low "ratio" values are numeral/Latin spellings (g2, g12). No dropped words found.
2. g12 (CTA) Whisper heard "शेर" for "शेयर" and "NuddLogic .co" (ratio 59.3, terms 72.2): the brand/"share" pronunciation is unverified. One human listen is mandatory before posting (also 'sub-script-क्राइब').
3. g5 heard "लगभाग यारा दश्मलव": "ग्यारह" came out as "यारा" (possible dropped "ग्"); g6 heard "कागच" (take score 60.5) while g10 heard "कागज" correctly; g9 (score 50.6) heard "रिसर्व बैंक". Check these three by ear; re-take g6/g9 if the "ज" / "ज़" sounds like "च".
4. Pauses are designed (0.4-1.0 s) and the narration-only file has no gap over 1.06 s; the take set looks natural on paper. The synthetic-voice "realness" of the narration track is 0.59 (earshot), expected for a clone.
5. The caption word highlights use evenly spread word times inside each group (timing.js words are a uniform split), so highlight timing is approximate and drifts inside long sentences (g5 about 0.8 s).

## Mix (7, from measurements; not auditioned)
1. Final: -14.2 LUFS, true peak -2.2 dBTP: good. Voice-over-rest: median 17.2 dB, p10 12.4 dB, min 7.1 dB at 26.75 s (also 28.6, 43.75, 1.88, 29.9, 32.5 s at 9-10 dB). The old repo target (>=19 median, >=13 min) is missed; the creator prefers an audible bed but the min is low and a few word starts are likely masked.
2. earshot-final: the ending is the weakest part: final moment 8.6 LU below the body (major) and the loudness arc ends at -15.3 LU. Voice ends at 56.4 s, so the last ~3.6 s are a static picture with a fading bed. Add a final sting/hit on the last visual event or hold the bed.
3. Salient-hit density 1.90/s vs ref max 1.86 (major: too many hits); two visual events have no sound (9.83 s, 28.43 s); mix is almost mono (-17.9 dB side) and thin below 60 Hz.
4. Narration-only file (earshot-narration) is -18.1 LUFS / -0.8 dBTP: fine, it is not the shipped mix.

## Polish (3) — BLOCKER AREA
1. **Captions are missing for about half of the speech.** Measured on reel.mp4 at 5 fps: 107 of 233 voiced 0.2 s windows have no caption (30.2 s of caption in a 60 s reel). Missing runs: 21.8-23.6, 24.4-28.0, 31.6-33.8, 34.4-41.0, 46.0-48.6 and 52.8-56.4 s. Cause (site/index.html line 25 vs site/app.js line 360): `#cap` has `z-index:9` but every scene gets `style.zIndex = i + 1`, so from about the 9th scene onward (from ~21 s) opaque scenes cover the caption. The page logic (timing.js pages) would show captions continuously. Fix: `#cap{z-index:100}`, `#credit{z-index:99}`, `#flash{z-index:101}` (or cap zIndex > SH.length+1), then re-run frame check on every second.
2. **Stale photo credits** are drawn over plain maroon scenes (e.g. "Photo: A S M Jobaer ..." at 24-28 s and 48-49 s, "Photo: Kjmonkey" at ~32 s) because `phName` (app.js ~line 366) is the last visible scene's `ph` even when that scene has no photo. Only show a credit while its photo is on screen. Credits are also tiny (~20 px, 10 px at feed size) and sit directly above the caption band.
3. Small text legibility on phone: source line "PTI · All India Sarafa Association · 4 Dec 2026" over the busy bangle photo (f03/f04, ~22 px, low contrast, partly unreadable), "हर एक ग्राम पर" in pale grey on cream (f09, illegible), "ऊँचाई पैमाने पर · ₹2,800 = पूरे भाव का 2.2%" (f05) almost touching the photo credit, "2,800 ÷ 1,28,300 = 2.18 %" (f15/f16), "red band drawn 3x taller for visibility" (f17), the 22-carat assumption chip (f14) and the RBI disclaimer (f20/f21): all about 22-26 px, below a comfortable ~32 px for a feed video.
4. Overlaps/crowding: f05 the "₹1,25,500" label straddles the bar edge and sits under the red "−₹2,800" tab; f10 the "1 तोला" heading is printed over the certificate lettering "ZER...AT"; f08 the notes stack overlaps the "=" and the photo card; the 1 g blue tile in f09 sits against the grey text. Caption chunking breaks mid-phrase: "4 दिसंबर को दिल्ली में, 10" / "ग्राम सोना ..." (f03/f04), "है। तो आपके सोने में, कितना" / "घटा?" alone (f07).
5. Safe zones: content stays inside x 150-918 and y > 140 (the share-UI card in f24 reaches x = 916, just inside); captions at y ~1330-1400 are inside. No issue found there. Devanagari renders correctly in all 30 frames (matras, conjuncts, ₹, nukta forms checked); no typos found in on-screen strings vs script.json cap.
6. Cover: concept and 5-word headline are good, contrast high, but (a) the red/dark-red slab at the bar's right looks like a rendering artefact, (b) the brand badge overlaps the bar's lower-right corner, (c) bottom ~25 % empty, (d) palette (yellow) differs from the reel (maroon/gold) and (e) it carries no date or "10 ग्राम" beside ₹2,800 (the brief says every price is dated).

## Realism / honesty (7)
1. Price source: tier B, read from search-result summaries only (DT Next / Free Press Journal pages unreachable). Dated "4 दिसंबर 2026" everywhere and never "आज का भाव": good. Publish-day check list in research/sources.md (re-open PTI, RBI MPC statement) is still open. The chip "3 दिसंबर का बंद भाव" asserts a 3 Dec close that PTI states only as the previous level; say "पिछला भाव".
2. 50 g jewellery: voice and card say ₹14,000 on "गहने"; the card is computed at the 99.9 % bullion rate, and 22 K jewellery would be ~₹12,850. The only qualifier is the ~24 px chip in f14 plus the caption/first comment. Either say "लगभग ₹13,000 से 14,000" in the voice or enlarge the chip and make it a spoken caveat.
3. Illustrations: the "10 ग्राम · तस्वीर सांकेतिक" label (f08) is on a Goldas/"chip gold" certificate image whose real weight is not 10 g and whose brand text is visible: remove the brand/or label it "प्रतीकात्मक, वज़न अलग". "Gold bullion bars" (Stevebidmead) looks like a stylised/rendered image; the caption, credits chip and YouTube sheet call all three "photos" and say "No generated images" – verify the source is a real photograph or relabel as "image".
4. BY-SA bangles photo is shown graded/blurred (an adaptation) for ~20 s; CC BY-SA 4.0 share-alike applies to the adaptation: attribution is on screen and in the first comment (good) but the licence/share-alike obligation for the video is not addressed in caption.md (Remixing = Off conflicts with BY-SA). Decide: swap to a CC0 bangle photo, or state the share-alike terms.
5. RBI scene: see Story 2: tier B, 6.00 % shown with a "+0.50" badge, "यहाँ वजह नहीं जोड़ी गई" disclaimer too small; spoken line gives no such warning.
6. AI voice disclosed in caption and YouTube sheet ("altered or synthetic: yes"); good. Alt text is 735 characters, within the 1000 limit; it matches the scenes (check the notes breakdown).

## Prioritised fix list
BLOCKERS (must fix before posting)
1. Captions hidden behind scenes (index.html line 25 `#cap` z-index 9 < scene zIndex i+1 at app.js line 360): raise cap/credit/flash z-index above all scenes; re-render the affected chunks (from ~21 s to 60 s); re-check every second of the new mp4 for a caption wherever the voice speaks.
2. Stale/mismatched photo credits on plain scenes (app.js ~366): drive the credit from the visible photo only; enlarge it slightly.
3. Voice human listen: CTA (g12 "शेयर", "नर्डलॉजिक डॉट सी ओ"), g5 "ग्यारह", g6 "कागज़", g9 "रिज़र्व"; re-take any that sound wrong.
4. Dead/empty frames: fill the lower half of the card scenes (f09, f12, f14-f17, f20-f23, f25) with a visual (e.g., the 280/gram bar sticks, tola scale tilting, gold-per-year ladder), or enlarge the cards; remove the grey GOLDAS scan strip.
5. 22 K jewellery caveat: say it in the voice or show it big next to ₹14,000.
MAJOR
6. Ending mix: add a closing sting/hold the bed through 60 s (earshot -8.6 LU), reduce SFX density, add one hit at 9.83 s and 28.43 s or accept as stops; raise the voice-over minimum (7.1 dB at 26.75 s) by ducking music a further 3 dB under voice.
7. RBI scene: voice the "separate news, not the cause" line or cut it; fix the "क्योंकि" opener of g13.
8. Move the personal stake ("आपके सोने में...") into the first 5 s.
9. Pie transient (start from 0 and grow to 2.2 %), caption chunking (don't end a page on "10" or start one on "है।"), legibility of the small sources/notes (>= 32 px), remove "10 ग्राम" claim from the Goldas image, check the "photo vs render" label.
MINOR
10. Cover: remove the red slab artefact, move the logo badge away from the bar, add "4 दिसंबर · 10 ग्राम" to the cover, fill the bottom.
11. Add more photographic variety (3 photos repeat for ~50 s): e.g., a second CC0 bar/jewellery photo, a hand with a tola weight, a shop scale.

## Verdict: DO NOT SHIP
