# Scorecard r4 · reel-love-and-war · independent strict review of the delivered reel.mp4

Evidence: ffprobe and ebur128 on the delivered file; 72 slot frames (+0.7 / +1.4 / +2.1 s), frame 0, 18 frames around six cuts, 7 full-size frames (plates, labels, stand-in slot), end card at 57.6-59.9 s, cover at full size, per-slot frame-difference, voice.wav onset check against `site/timing.js`, the earshot reports, `qa/mix-stem-check.json`, `qa/semantic-qc/SUMMARY.md`, `caption.md`, `sources-alt.md`, `script.md`. I did not listen and did not re-run earshot. Nothing was committed, pushed, posted or edited except this file.

## Scorecard

| Axis | Score | >=8? | Previous |
|---|---|---|---|
| Hook | 8 | yes | 8 |
| Story / Script | 7 | no | 7 |
| Motion | 8 | yes | 8 |
| Voice | 7 | no | 6 (capped) |
| Mix | 8 (borderline) | yes | 7 |
| Polish | 7 | no | 7 |
| Realism, with the stand-in | 7 | no | 6/7 |
| Realism, with the original shot 14 | 6 | no | 6 |

**Mean 7.4 (with stand-in). Verdict: NOT shippable. Four axes are below 8.**

## Justification

- **Hook 8.** Voice starts at 0.04 s and frame 0 is fully composed (pilots, singer, caption pill). The "1971" plate arrives by 0.2 s and the premise is complete by 3.3 s. The title "LOVE & WAR" appears at 2.7 s but is never spoken. The pilots are seen from behind and the singer is small.
- **Story 7.** The dead stretch is fixed: the g4 to g5 gap is now 0.95 s (it was 2.7 s). The premise, the reunion list, the trailer, the budget, the delays and the question are clear. But 15-37 s is a cast list followed by a budget list with no conflict beat. The film title is never voiced. There are three stacked CTAs in 8 s (comment, send, like/share/subscribe).
- **Motion 8.** No frozen slot. Frame difference at 10 fps ranges from 2.6 (end card) to 13.8 per slot, and grain adds a baseline. The stand-in slot 9 now moves (5.3 against 1.3 before). Weaknesses: 23 identical 2.5 s hard cuts; the tram street appears three times (10, 17.5 and 22.5 s, the last two only 5 s apart under the same reunion plate); the dancer, helmet, convertible and injured-pilot clips are each used twice.
- **Voice 7.** The earshot gate is passed and is trusted: launch-grade, first sound at 0.05 s, no clipped onsets. Caption highlights now sit within 0.03 s of the voice onsets I measured at 19 phrase starts. Coverage is 0.941-1.0. Pauses are designed; the longest inside-reel gap is 1.55 s. Not sped up.
  - **Pace gate (from `timing.js`).** Displayed-word rates are all <=3.49 w/s, which passes. Counting spoken words (numbers and the brand expanded, "उन्नीस सौ इकहत्तर", "तीन सौ पचास"), g1 is 3.72, g9 3.65 and g6 3.64 w/s, marginally over 3.6. Those rates include pauses, so the articulation rate is higher.
  - **Pronunciation evidence earshot cannot see.** Whisper heard "रण्भीर" for रणबीर, "सामर्या" for सांवरिया, "भंषाली" for भंसाली, and the English pass wrote "Samaria" and "Bhanchali". All of it is in g4, the key reunion line. A respelled re-roll of सांवरिया changed nothing. This is probably a real mispronunciation of सांवरिया, which collides with the hero's name "समर".
- **Mix 8, borderline.** -14.2 LUFS, true peak -1.9 dBFS, no clipped samples, LRA 4.0 LU. Earshot says launch-grade (92%, 0 critical, 0 major). Stem-based voice over bed is median 30.1, p10 23.9, min 20.3 dB (n=176), up from min 13.0. Minor flags: near-mono (side -31.9 dB vs mid, correlation 1.00), almost no sub bass, realness 0.73 "uncertain", 3 of 26 visual events with no sound (7.4, 13.1, 55.6 s). The final limiter takes up to 5 dB off at 47.3 s and 4 dB at 0.25 s, so there is some pumping. The bed is almost inaudible under speech; the creator has said elsewhere that clearly audible music is preferred.
- **Polish 7.** Improvements confirmed on frames:
  - The budget plate (top ~215) no longer touches the AI label.
  - Plates clear the heads at 31.3 s and 35.7 s, with only a graze by the standing man's head at 44.6 s.
  - The hedge chips are enlarged and readable (about 28 px; still small on a 360 px phone).
  - The end card is clean: atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE in order, no handle, no personal photo.
  - The cover is strong at full size and in the 3:4 grid crop.
  - Captions follow the voice.
  - The budget plate is hedged everywhere.
  - Hashtags: 5, 5 and 5. Facebook caption: 202 characters. Alt texts: 533 and 846 characters.
  - All Devanagari seen on frames is correct.
  Faults:
  - `caption.md` section 6 (YouTube description) still says "लाइक, शेयर और सब्सक्राइब करें, **Sandesh Explains**". This breaks the nerdlogic.co brand rule and would go live.
  - `script.md` line 9 still lists "@sandeshexplains" as on the end card.
  - `qa/onscreen-text.txt` (09:21) is older than `site/index.html` (09:26), so the proofreading file is stale. The frames themselves show no typo.
  - The end-card logo hold is about 2.4 s (57.6-60 s), under the 2.5 s standard.
  - The cover token count is 5 words, or 6 if "&" counts.
- **Realism 7 (stand-in) / 6 (original).** The grade and lighting are strong and the stand-in is clean (the rainy tram street, no aircraft or roundels). Strict clip QC still gives 5 PASS and 7 RE-ROLL. The page uses cropped windows of six RE-ROLL clips (s01, s03, s07, s09, s12, s20) in about 12 of 24 slots, which is defensible but not "only PASS clips enter assembly".
  - **s07 (1.6-5 s and 20-22.5 s):** a gear-down jet climbs with flame under the wing and a detached dust cloud erupting below it.
  - **s12 (12.5-15 s and 55-57.5 s):** the stitched dance clip shows a visibly different face between the wide and close pieces.
  - **Pilots (30-32.5 s):** open-mouth close-ups look slightly uncanny.
  - **Tram street:** three uses.
  With the original shot 14, the window used (0-1.6 s at rate .6) includes the prop-plane morph and trails, and US roundels appear later in the clip. Realism drops to 6.

## Claim and proofreading issues

- **0.2-3 s:** "1971 की जंग" is voiced unhedged. Tier B; the chip at 2.7 s hedges it. Acceptable for entertainment news.
- **28.0-30 s:** "आसमान में जंग" is voiced under "ट्रेलर में बस झलक है:", so it is hedged.
- **41.3 s:** "अब कल, 21 जनवरी" (and the caption and Facebook text) is true only if posted on 20 Jan 2027. Documented.
- **Budget:** the plate shows "₹350–425 करोड़" at about 32.5 s, hedged ("रिपोर्ट्स के मुताबिक", "अनुमानित, पक्का नहीं", "मेकर्स: ऑफ़िशियल आँकड़ा नहीं").
- No typo found on the frames I viewed.

## Single blocker

Realism needs new clips. Re-roll s12 (the stitched dancer), s07 (the takeoff dust and airframe), s14, plus s01, s03, s09 and s20 if the "PASS clips only" rule is to be literal. Also reduce the repetition (tram street three times, the other repeated clips).

## Fixes still open without new clips

- **Page/docs:** replace "Sandesh Explains" in the YouTube sheet; remove "@sandeshexplains" from `script.md`; regenerate `qa/onscreen-text.txt`; hold the end card 0.2 s longer (about 2.7 s).
- **Page, repetition:** swap slot 9 (22.5-25 s) from the repeated tram street to a different PASS window (for example s22, s17 or s15). Vary cut lengths on a few beats.
- **Voice, human ear:** one listen to g4 (रणबीर, सांवरिया, भंसाली). A re-voice of g1 could add the title "Love & War" and trim g1's pace.
- **Mix:** widen the stereo slightly, add a sub hit under reveals, and raise the bed 2-3 dB in the gaps.
