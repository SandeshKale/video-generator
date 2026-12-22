# Audio events spec — reel-mangal ("Observatory Night" score)

Times are from the real voice timeline (`audio/timeline.json` + `site/timing.js`); `audio/events.json` is the machine-readable copy.

Anchors: display words of `site/timing.js` first, Whisper words second, group start if a word is missing (listed in `audio/mix-report.json` → `missed_word_anchors`). "hard" = exactly on the word onset; "soft" cues are moved into the nearest silence (time shown is where they actually sit).

Score: low sub drone D1/A1 from frame 0; bowed open-fifth pad changing per group (D, Bb, Gm, D, Bb, A → D at the impact, Gm, C, Dsus2, F, D; 72 bpm grid); glass/vibraphone motif A5 F5 D5 E5 sparse in g2, g3, g7, g9; soft heartbeat on the grid except g4–g6; bike-engine pulse under g4 only; music ducked ~19 dB under every word, held until the last word of g11 ends; 1.2–4.5 kHz carve; a 0.4 s hole in the whole bed before the g6 impact; outro motif after the last word.

| t (s) | group | anchor word | sound | the page should show at this moment |
|---|---|---|---|---|
| 0.12 | g1 | group start | radar blip (soft) | rooftop sky scan / the dot is a faint hint |
| 1.75 | g1 | बिंदु | radar blip | the red dot becomes visible in the slit |
| 2.66 | g1 | नहीं | low strike | "सितारा नहीं": the star label is crossed out |
| 3.61 | g1 | मंगल | LOCK: click + rising bell + radar ping + sub swell | lock ring snaps onto the red dot (spring), headline "तारा नहीं. मंगल." |
| 5.22 | g2 | 19 | date tick | "19 फ़रवरी" date stamp lands |
| 6.05 | g2 | सूर्य | glass note (piece appears) | Sun disc appears |
| 6.39 | g2 | पृथ्वी | glass note (piece appears) | Earth disc appears on the diagram |
| 6.88 | g2 | मंगल | glass note (piece appears) | Mars disc appears (rust) |
| 7.27 | g2 | सीध | snap click + glass | the three bodies lock onto one straight line |
| 9.58 | g2 | रातभर | low glass note | sky arc sweeps through the night / star-trail sweep |
| 9.68 | g2 | उगेगा | soft rising swell (ends at the rise) | Mars rise marker climbs at the ENE horizon (18:05 IST) |
| 11.33 | g3 | सवाल | two-note question (unresolved) | question headline "कितनी दूर?" appears |
| 12.45 | g3 | दूर | stretch whoosh (soft) | Earth→Mars true-length lane draws across |
| 13.72 | g3 | लगभग … किलोमीटर | tick roll (26 ticks, ends on landing bell at "किलोमीटर") | km odometer rolls to 10,14,15,244 and lands at t=14.81 |
| 15.38 | g3 | after "किलोमीटर" | quiet 10-tick row (soft) | 264 Moon-distance tick row runs along the lane |
| 16.67 | g4 | मोटरसाइकिल | bike engine pulse (16ths @ 72 bpm), rev-up then steady, fades out through g5 start | motorcycle appears on the road at "मोटरसाइकिल"; engine fully gone by t=21.55 |
| 17.35 | g4 | 60 | speed-tag tick | "60 km/h" speed tag pops |
| 19.85 | g4 | मंगल की ओर | forward whoosh (soft) | arrow / road points toward Mars |
| 21.25 | g5 | तक़रीबन … 193 | tick roll ends on bell+thump at the end of "193" | year odometer 2027→2220 rolls; "193" lands at t=22.43 |
| 24.73 | g5 | साल 2220 | short roll + low bell | "2220" year lands on the odometer |
| 26.39 | g6 | light dot departs | light-speed rising sweep | light dot leaves Earth on the true-scale lane at "रोशनी" (printed ×200 (338.3 s ÷ 200 = 1.69 s) time compression), arrives at t=28.04 (1.66 s run) |
| 26.70 | g6 | 5 मिनट 38 सेकंड | bright bell | clock 5:38 starts / "5 मिनट 38 सेकंड" readout |
| 27.64 | g6 | before impact | 0.4 s silence in bed and sweep | dot is in its last stretch before Mars; page keeps motion going |
| 28.04 | g6 | end of "सेकंड" | single clean impact (after a 0.4 s hole in the whole bed) | light dot reaches Mars (flash), clock reads 5:38 |
| 29.87 | g6 | पुराना | reversed glass swell (soft) | Mars appears 5 minutes old: `−5:38` tag |
| 31.28 | g7 | यह (sentence start) | low marimba note | tone shifts to the honest caveat; bar chart frame appears |
| 31.63 | g7 | रिकॉर्ड | bar-grow tick set (8 ticks) | bar 2018 grows on this word |
| 32.02 | g7 | नज़दीकी | bar-grow tick set (8 ticks) | bar 2025 grows on this word |
| 32.42 | g7 | नहीं | bar-grow tick set (8 ticks) | bar 2027 grows on this word |
| 32.98 | g7 | 2003 | bar-grow tick set (4 ticks) | bar 2003 grows on this word (2003 = about half the others) |
| 34.61 | g7 | आधी | descending two-note | ratio mark (≈1.8× closer) on the 2003 bar |
| 36.53 | g8 | सीधे | thin tick | straight dashed line to Mars drawn |
| 37.05 | g8 | घुमावदार | curved-path whoosh (soft, L→R, 1.3 s) | real transfer path curves out and in |
| 38.56 | g8 | मंगलयान | three-note chime | Mangalyaan label + dates 5 Nov 2013 → 24 Sep 2014 on the path |
| 39.10 | g8 | 10 महीने | three clock ticks | "10 months" tag on the path |
| 42.09 | g9 | पूर्व | compass glass note (left) | sky chart: east horizon marker |
| 43.01 | g9 | बृहस्पति | warm low bell | Jupiter (brighter dot) highlighted on the chart |
| 43.82 | g9 | नारंगी | radar blip | orange dot highlighted |
| 44.74 | g9 | वही मंगल है (मंगल) | LOCK again (callback to g1) | reticle locks on Mars in the sky chart |
| 46.30 | g10 | छत | warm kalimba motif D F A D | chai clip / rooftop; warm tone for the family on the roof |
| 47.65 | g10 | कमेंट | pop tick | comment prompt chip pops in |
| 50.55 | g10 | भेजिए | send whoosh (soft, rising) | prompt chip flies off / share arrow |
| 51.85 | g11 | लाइक | click + glass ping (LIKE) | LIKE button pops on the end card |
| 52.34 | g11 | शेयर | click + glass ping (SHARE) | SHARE button pops on the end card |
| 52.72 | g11 | सब्सक्राइब | click + glass ping (SUBSCRIBE) | SUBSCRIBE button pops on the end card |
| 53.54 | g11 | nerdlogic.co | (no cue; the motif waits for the last word) | handle chip is already on the end card |
| 55.15 | g11 | after last word | bright resolved outro motif (D major) + sub | end card holds; last visual pulse; page may fade the loop-echo here |
| 57.40 | g11 | closing sting (60 s − 2.6) | D-major chord hit + sub boom | end card final beat: a last pulse / settle on the end card (any change is optional) |

Key sync points for the page builder: LOCK (red dot ring snaps) at t=3.61; light dot must ARRIVE at Mars at t=28.04 (end of "सेकंड"; it departs at the word "रोशनी", t=26.39, 1.66 s run = 338 s ÷ 204); bed hole 27.64–28.04; year/km odometer landings at t=22.43 ("193") and t=14.81 ("किलोमीटर"); bike engine audible from t=16.67 to t=21.55; end card buttons LIKE/SHARE/SUBSCRIBE on the three words in g11; outro motif at t=55.15.
