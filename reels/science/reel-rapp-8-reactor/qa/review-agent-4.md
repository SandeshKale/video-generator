# Independent review 4: RAPP-8 "पूरा साल, 7 सेकंड" (frozen copy `reel_v2.mp4`, same size as `reel.mp4`)

Reviewer did not build this reel and did not trust earlier reports. Audio was NOT heard. "PIXELS" = seen on extracted frames (69 frames: 0, 0.5, 1, 2, 2.5, 3, 4 s; every cut at -0.1 / +0.1 / +0.7 s; every scene midpoint; last frame; contact sheets at ~360 px and full-size views). "PROXY" = measured on the audio file (ffmpeg, faster-whisper medium on the final mix, regression against `audio/voice.wav`) or read from the builder's JSON.

## Score table (>= 8 required)

| Axis | v1 | v2 | >= 8? | Basis |
|---|---|---|---|---|
| Hook | 6 | 7 | NO | PIXELS + PROXY. Payoff now on time (see below), but frame 0 is still a grainy, posterised bulb and the gap after the first question is 0.57 s, not ~0.3 s |
| Story | 8 | 8 | yes | PIXELS. One cause chain, the 72-day strip and kW chip are good set-ups, the 7 s hook is paid off at the end |
| Motion | 6 | 7 | NO | PIXELS. Skeleton rows, 72-day strip and legend fixed most of the dead lower halves; 4 scenes still have 25-35 % of the frame empty for 0.7-4 s |
| Voice | 6 | 7 | NO (cannot be proven without a listen) | PROXY only. Recogniser now hears most key numbers correctly; "सात" is still heard as "साथ" |
| Mix | 7 | 7 | NO (cannot be proven without a listen) | PROXY. -14.0 LUFS and -1.3 dBTP VERIFIED; voice-over-rest figure is not reproducible by me (builder 26.5 dB median, my lower-bound regression 15.5 dB median / 9 dB min) |
| Polish | 7 | 7 | NO | PIXELS. A new overprint defect hides the CC BY-SA credit for about 3 s; end-card house row contradicts its own label; "साल / के" caption break survives; tiny mono type |
| Realism / honesty | 8 | 8 | yes | PIXELS + arithmetic. Hypothetical framing and identity labels are good; tier-B facts and one self-contradicting end-card object cap it at 8 |

Overall: NOT SHIPPABLE as is. Five axes are 7, two of them (Voice, Mix) cannot be raised on proxies alone. The reel is clearly better than v1 and is close; the fixes below are small.

## Arithmetic (checked by hand)
- 630,000 kW x 8,760 h = 5,518,800,000 kWh; x 0.8 = 4,415,040,000 kWh = 441.5 crore, voiced "करीब 440 करोड़" (0.3 % rounding, disclosed in the exact-kWh box "4,41,50,40,000 kWh", Indian grouping correct).
- 4,415,040,000 / 1,200 = 3,679,200 = 36.8 lakh, shown and voiced as 37 lakh. 440 crore / 1,200 = 36.7 lakh also rounds to 37. 37 house icons counted on the frame at 43.2 s: 10 + 10 + 10 + 7 = 37, correct.
- 1,200 kWh / 630,000 kW = 0.0019048 h = 6.857 s, shown as 6.9 and "7 सेकंड". 365 x 0.8 = 292 days, 73 days "off" (a simplification: a capacity factor is energy, not days, but the scene is labelled as an illustration).
- 700 vs 630 bars: widths 768 px vs 691 px = 0.90, honest zero baseline. 1 crore = 1,00,00,000 chip correct. 72 days from 19 Sep to 30 Nov 2026: 11 + 31 + 30 = 72, correct.
- Unstated nuance: "7 सेकंड" is at 100 % power, 37 lakh uses 80 % (that would be 8.6 s per home). The top chip says "अगर पूरे 630 MW पर चले" and the ring says "पूरी ताकत पर", so it is not wrong.
- Consistency of 440 / 37 lakh / 6.9 s across hook, scenes, recap, end card and caption.md: consistent everywhere I looked.

## Hook (7): PIXELS + PROXY
- Voice-only energy (`audio/voice.wav`, -45 dB gate): first question 0.02-1.61 s, next phrase 2.18-3.96 s. So the gap is 0.57 s (builder said ~0.3 s; v1 was 0.89 s). Whisper on the final mix: "सिफ" 2.70, "साथ" (= सात) 2.90, "सेकंट" 3.10, "में" 3.34.
- On screen: "7 सेकंड" slams in between 2.6 and 2.7 s and is fully formed at 2.8 s (frame series at 0.1 s steps). So it is on screen ~0.2 s before the word is voiced and the word starts at 2.9 s: payoff at or before 3.0 s is MET (v1: ~3.4-3.5 s).
- The cut to the Kakrapar photo and an empty ring is at 1.888 s, in the middle of the silent gap, with the headline "ये रिएक्टर: सिर्फ़" ready. Good.
- Frame 0 (full-size view): a posterised, high-grain bulb, a large pale blown-out window shape across the upper half, headline and chip legible. It is brighter than v1 but is still not "crisp"; the 1,200-unit plate only appears at ~0.5 s, so frame 0 has no number object. This is why the hook is not an 8.
- The hook is hypothetical (chip "अगर पूरे 630 MW पर चले / अभी ग्रिड से नहीं जुड़ा" from frame 0, "सकेगा", eyebrow "अगर पूरे 630 MW पर चले").

## Motion (7): PIXELS
Better than v1: skeleton rows (29.4 s), the 72-day strip + D2O chip (12.65-15.2 s), the 70 MW / kW chip (15.9-17.8 s), the legend + 292/73 chip (21.7 s), loss legend (45.2 s). Cuts at +-0.1 s are clean: no double-exposed text in any of the 15 cut pairs. A scan band crosses every ~2 s; the longest near-static stretch I found is the 5.3-7.2 s RAPP-8 title card (~2 s, only the ring/meter moves), so the 2-second rule is fine.
Still airy (empty share of the frame between top chip and caption, measured on frames):
1. 25.0-29.4 s gauge scene: the 0 -> 80 % gauge sits in the upper half; y ~1150-1400 is empty (the NPCIL source box appears only at ~27 s). Empty about 25-30 % for 4 s. This is the weakest scene.
2. 47.46-48.2 s recap card: only an outline and a vertical bar at +0.1 s, rows still arriving at +0.7 s; y 800-1400 empty for ~1 s.
3. 15.2-15.9 s bars: only the 700 bar is on screen, lower half blurred background (~0.8 s).
4. 32.75-35 s odometer: a "0 -> 292 -> 440" number plus a placeholder box; y ~1160-1330 empty.
5. 20.9-21.5 s 365-day grid starts as 3 rows; the lower half fills within ~1 s.
Frame 51-60 s end card is well filled; changes every ~2 s (ring, house row, text).

## Voice (7, PROXY only)
- qc3 (builder): g1 99.3, g2 99.3, g3 91.4, g4 102.6, g5 89.7, g6 56.5 (terms 63), g7 89.0, g8 87.2 (ratio 48), g9 100.3, g10 88.1. g6, the calculation line, is still the lowest score; g8 recovered.
- Whisper (medium, Hindi) on the FINAL mix hears: "630 मेगा वौट" (छह सौ तीस OK), "8,760" (आठ हज़ार सात सौ साठ OK), "80 %" (अस्सी प्रतिशत OK), "440 करोड" (चार सौ चालीस करोड़ OK), "1200" (बारह सौ OK; v1 heard "बारासो"), "37" (सैंतीस OK). Misses: "सात" is heard as "साथ" in the hook (2.90 s) and in the CTA (54.14 s), "लाख" as "लाग" (42.80 s), "सेकंड" as "सेकंट", brand as "नर्डलोजिक डौट सियो". These are probably recogniser errors on a cloned voice, but "सात" is the single most important word of the reel and it is unproven.
- Flow: longest internal silence in any take 0.35 s; designed gaps in the voice track: 0.57 s after the hook question, 1.04 s after "कितने घर रोशन होंगे?", 0.8 s before the calculation, 1.07 s after "440 करोड़", 1.09 s after "37 लाख घर". Pause design is deliberate and reads well. Hook speed: 15 words in 4.1 s (3.7 w/s) is fast but it is the hook.
- I cannot hear it. Whether it sounds natural, whether "सात" is clear, is for a native listener. An 8 cannot be proven.

## Mix (7, PROXY)
- VERIFIED (ffmpeg ebur128 on the MP4): integrated -14.0 LUFS, LRA 2.5 LU, true peak -1.3 dBFS.
- earshot-final.txt: "launch-grade, 20 of 23 in range, 0 critical, 0 major" (v1: "needs work", one critical). Remaining minors: realness uncertain (p_real 0.50, last 8 s lowest), nearly mono (-21 dB side), thin sub, one visual event at 24.73 s with no sound.
- Voice-over-rest: the builder reports median 26.5 / p10 21.8 / min 14.6 dB (>= the 19 / 13 standing target). I tried to reproduce it by fitting `voice.wav` to `final.wav` in 250 ms windows inside voiced spans (short FIR). That gives median 15.5, p10 12.2, min 9.0 dB. This method is a conservative lower bound (any gain change or EQ difference leaks voice into the "residual"), so it does not prove a failure, but I cannot confirm the builder's number either. The lowest windows are the first 250 ms of sentences that start on a scene cut (25.25, 5.5, 0.0, 20.5, 36.0, 47.5, 51.5, 18.25 s): this is where cut whooshes/hits collide with the first syllable. Worth a listen at exactly those points.
- Not auditioned by anyone.

## Polish (7): PIXELS
1. 2.2-5.3 s (hook scene): the identity label box ("फोटो: ककरापार (गुजरात), इसी डिज़ाइन की यूनिट · RAPP-8 की नहीं") sits exactly on top of the photo-credit line ("फोटो: Reetesh Chaurasia / Wikimedia Commons, CC BY-SA 4.0"). The credit shows through the semi-opaque box as overprinted, struck-through text (verified on a 1080-px crop at 2.2 s and 4.5 s). The CC BY-SA credit is effectively unreadable here, and the line above it ("पूरी ताकत पर: 1,200 kWh ÷ 6,30,000 kW ≈ 6.9 s") touches the box edge. The new bigger label caused this; the identity label itself is now clear and readable, good.
2. 50.95-60 s end card: the 12-house row lights ~4 houses per second (12 in 3 s, restarts at 55.4 and 58.4 s) while the label under it says "पूरी ताकत पर हर 6.9 सेकंड में एक घर का पूरा साल" and the ring beside it counts 0 -> 6.9 s. Row and label contradict each other by ~25x. The row also shows 9 lit houses at 50.8 s when the top meter says 7.
3. 29.35-32.6 s caption: "630 मेगावॉट × साल / के 8,760 घंटे × 80%" still splits "साल के" across two lines (the builder said breaks were balanced). Also 36.8 s "महीने / में", 44.6 s "पहले / की है", 47.4-49.2 s "बिजली / का ज्ञान देता है।" split noun phrases. No single-word orphans.
4. 42.7-43.5 s legend "1 घर = 1 लाख घर" is wrong wording (one icon = 1 lakh homes).
5. 5.3-7.2 s: NASA inset caption wraps "NASA Black Marble · रात की / रोशनी" with an orphan word.
6. Small type at 360 px: top honesty chip (~24 px mono/sans) is just legible; credits, source lines (22 px mono grey), month labels and the end-card house-row label (~20 px) are about 7 px at 360 px: unreadable in a feed.
7. Safe zone: all content is inside x 150-918 and y 150-1536 (photo bands and backgrounds are full-bleed, acceptable). Captions sit at y ~1420-1500. @nerdlogic.co with LIKE / SHARE / SUBSCRIBE is on the end card for 9 s (held >= 2.5 s), as required for a Hindi YouTube reel. Spoken CTA matches.
8. No typo found in the Hindi or English strings readable at full size (रावतभाटा, चित्तौड़गढ़, परीक्षण, प्रतीकात्मक, ईंधन, मरम्मत, ककरापार all correct). caption.md is 1,324 characters for the post body; alt text is 853 characters (<= 1000, good).

## Realism / honesty (8): PIXELS + arithmetic
- Good: hypothetical wording everywhere; "अभी परीक्षण जारी" voiced and shown; every photo is labelled for what it is (dam: "रिएक्टर नहीं", model: "असली प्लांट नहीं", Kakrapar: "RAPP-8 की नहीं", NASA map, Unsplash city "प्रतीकात्मक शहर"); illustrations are labelled; loss caveat voiced, boxed and repeated in the recap; credits for all four CC BY-SA photos are in the caption (but see Polish 1 for the on-screen overprint).
- Weak: every fact is tier B (research/sources.md says the NPCIL / PIB / WNN primaries were not opened); the "73 दिन बंद" chip turns a capacity factor into days off; the chain-reaction tree is labelled as an illustration of one-to-one average in small type while the dominant picture is doubling; the end-card house row (Polish 2).

## Remaining defects, ranked (timestamp -> fix)
1. 2.2-5.3 s credit overprinted by identity label -> put the credit line below the label with 10 px of space (or merge both into one two-line solid box), and move the "पूरी ताकत पर ..." formula line up so it does not touch the box.
2. 50.95-60 s end-card house row contradicts its 6.9 s label -> light one house per 6.9 s cycle (and keep the ring in step), or relabel it as a pure decoration ("12 घर"); remove the stray label if it stays decorative.
3. Voice: "सात" in the hook (2.9 s) and CTA (54.1 s) is heard as "साथ" by Whisper -> have a native Hindi speaker listen to 2.5-3.5 s and 53.5-55 s; if unclear re-record g1 / g10 with the spoken text "सात" spelled to force the vowel (for example "सात सेकंड"), or replace by the digit-free word "सेकंड" emphasis.
4. Mix at sentence onsets on a cut (5.5, 18.25, 20.5, 25.25, 36.0, 47.5, 51.5 s) -> listen; shorten/lower cut whooshes so they end before the first syllable (at least -6 dB under voice), or move the hit 120 ms ahead of the cut.
5. 25.0-29.4 s gauge scene lower third empty -> bring the NPCIL source box and a second object (fleet MW x 8,760 h = 56,681 million units tick) in within 0.5 s, enlarge the gauge by ~25 %.
6. 47.46-48.2 s recap card empty at entrance -> start with the 630 MW and 8,760 rows already visible (they are the same numbers the viewer has just seen), or fade the card in with its first two rows.
7. Hook frame 0 -> reduce grain/posterise on the bulb image or swap for a sharper bulb frame; show the "1,200 यूनिट" plate from frame 0 rather than 0.5 s.
8. Caption breaks 29.35 s ("साल / के"), 47.4 s ("बिजली / का ज्ञान") -> break at the phrase: "630 मेगावॉट ×" / "साल के 8,760 घंटे × 80%"; "ये हिसाब उस दोस्त को भेजिए" / "जो बिजली का ज्ञान देता है।"
9. 42.7 s legend text "1 घर = 1 लाख घर" -> "1 आइकन = 1 लाख घर".
10. 15.2-15.9 s and 32.75-35 s -> pull the 630 bar and the "1 करोड़" chip in earlier, or enlarge the hero.
11. Credit / source / label mono lines at 20-22 px -> 28 px minimum, or drop the grey (contrast on photo backgrounds is low).
12. Before posting: open the NPCIL / WNN / PIB primary pages once (tier B -> A).

## Top fixes
1. Fix the credit-under-label overprint (2.2-5.3 s) and the end-card house row vs label contradiction.
2. Get a native-Hindi listen to the hook and CTA "सात" and to the first syllable of every cut-aligned sentence (mix collisions).
3. Fill the three still-airy scenes: gauge (25-29.4 s), recap entrance (47.5-48.2 s), bars start (15.2 s).
4. Make the hook's frame 0 crisp and show the number plate from frame 0.
5. Phrase-aware caption breaks and larger credit / source type.

## Verdict: NOT SHIPPABLE
Hook 7, Motion 7, Voice 7 (proxy), Mix 7 (proxy), Polish 7 are below the >= 8 bar; only Story 8 and Realism 8 pass. Progress over v1 is real (payoff by ~2.8 s, key numbers recognised, earshot "launch-grade", fuller scenes). With fixes 1-6 above, a re-check should lift Hook, Motion and Polish to 8; Voice and Mix will stay unproven until a human listens.
