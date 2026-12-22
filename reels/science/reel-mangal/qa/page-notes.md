# Page notes — reel-mangal "Observing Log" (site/index.html + core.js + scenes.js)

Status: page built and linted against a PLACEHOLDER `site/timing.js` (`tools/fake_timing.py`, `placeholder:true`, g1 0.0 ... g11 54.45, end 57.4 s).
Real voice not ready when this was written (run 5, 2 of 11 takes done). When `audio/timeline.json` + `audio/voice.wav` exist:
`python3 tools/make_timing.py`, then re-run the checks below. Scene boundaries, every cue and the caption all read `window.TIMING`, so nothing else changes.

## Files
- `site/index.html` (fonts, CSS, script order), `site/core.js` (palette, helpers, dome slit, plate, lock ring, captions, shutter cuts, `__seek`, `bootPage`), `site/scenes.js` (11 scenes + ambient scan hairline), `site/skychart.js` (data helper, `window.SKY`, objects is an ARRAY; scene 9 maps it by `id`).
- `tools/fake_timing.py [last_group_end]` writes the placeholder timing from `script.json` `cap` word counts.

## Scene -> elements -> anchors (`gs(g)` group start, `wk(g,word)` word onset, `we` word end)
1 (g1) LOG 01: headline "सितारा नहीं." (frame 0), "?" -> "मंगल." slam on wk('मंगल') (last words of g1), slit clip01 with scale creep, wandering dashed lock ring that springs onto the red dot on 'मंगल', label "लाल बिंदु" (on 'लाल') -> "मंगल · ग्रह", ruler scroll, star trails.
2 (g2) LOG 02: "19 फ़रवरी", Sun/Earth/Mars appear on 'सूर्य','पृथ्वी','मंगल' (dashed placeholders before), dashed line + stamp "सीधी रेखा" on 'सीधी', "NOT TO SCALE / पैमाना नहीं", compass + rising ray to ENE and "18:05 उगता मंगल" on 'उगेगा', night bar 18:05 -> 07:16 on 'रातभर'; slit clip02 (tube rows cropped) -> clip05 wipe on 'शाम'.
3 (g3) LOG 03: counter rolls to 10,14,15,244 ('लगभग' .. 'किलोमीटर'), "10 करोड़ 14 लाख km" words on their words, true-length lane + 264 Moon-distance ticks ('करोड़'), slit clip03.
4 (g4) LOG 04: slit clip07, chips "बिना रुके" ('बिना') and "मंगल की ओर" ('ओर'), speed dial -> 60 on '60', km odometer (1 s = 1 h label), lane on 'मंगल'.
5 (g5) LOG 05: "193 वर्ष" (193 forced in by +0.55 s), year odometer 2027 -> 2220 reaching 2220 at the word '2220', time-compression label, lane/timeline with lock ring at arrival, assumptions plate (dim rows, tick on).
6 (g6) LOG 06 race lane: slit clip09 (darkened) with true-scale lane, clock x100, light dot crosses in exactly 3.38 s (338 s / 100), arrival = end of 'सेकंड'; motorcycle stays at Earth, plate "5.6 km"; scoreboard bars; at 'यानी' slit clip12 opens with "−5:38".
7 (g7) LOG 07: four true-scale bars (5.58, 5.76, 9.61, 10.14 crore km), 2027 on 'यह', 2025 on 'रिकॉर्ड', 2018 on 'नज़दीकी', 2003 on '2003', half-marker + "1.8×" plate on 'आधी'; dashed skeleton bars before.
8 (g8) LOG 08: orbit diagram, dashed straight line + X on 'सीधे'/'नहीं', transfer arc + craft on 'घुमावदार', dates/78 crore km plates, slit clip17 (0-2.55 s only, rate <= 1) on 'मंगलयान' with tags "AI वीडियो" + "रोवर: प्रतीकात्मक · मंगलयान ऑर्बिटर था".
9 (g9) LOG 09: sky chart drawn from `SKY` (Mars 37.4/92.1, Jupiter 47/97.9, Moon 54.8/100.2 97.5% lit, Regulus 37.6/97.2), objects on 'बृहस्पति' / 'नारंगी', lock ring + 10° line, legend plate; slit clip14 -> clip15 (window 4.2-5.9 s, sky only, hill excluded) on 'बृहस्पति'..'नारंगी'.
10 (g10) LOG 10: slit clip20, comment plate typing on 'कमेंट', stars light on 'तारे', send icon flies on 'भेजिए'.
11 (g11) end card: slit clip22 + brand roundel (`img/profile.jpg`), "@nerdlogic.co", LIKE/SHARE/SUBSCRIBE light on 'लाइक'/'शेयर'/'सब्सक्राइब', five recap rows (all in by gs+1.4 s), held to 57.4 s+ (page length fixed at 60.00).
Global: star dots + star-trail arcs (rotation = f(t)), 10-tick progress, shutter-door cuts (sequential, no double exposure), plain 40 px word-highlighted caption (chunks <= 2 lines), ambient cyan scan hairline every 2.1 s.

## Checks run (placeholder timing)
- `overlay-lint site 0.25`: 0 findings. `change-cadence site`: 0 stretches over 2 s (longest 0.75 s). `window.__miss` empty (all anchors resolve). No page errors.
- Footage moves: frame diffs 0.25 s apart inside the slit are 3-32 (mean abs/255) in every scene sampled (1.5, 7, 14, 19, 28, 31, 41.5, 45, 49.5, 53, 56 s).
- Contact sheets reviewed at ~405 px wide (phone feed) for all 11 scenes at entrance/mid/end.
- Deliberate overlays (data-ov): bg svg, shutter doors, progress ticks, scan hairline, "मंगल." slam (scales over the headline gap), profile roundel/rings.

## Derived / not-spoken numbers on screen (flag in caption/sources)
"264 x Moon distance" (101,415,244 / 384,400), night end 07:16 (computed), "1 s = 1 hour" odometer factor, "1 s ~ N years" label, 10 deg Mars-Jupiter line (SKY.seps), 1.8x (10.14 / 5.58), 78 crore km + 5 Nov 2013 / 24 Sep 2014 (tier B, Wikipedia/ISRO, tagged on screen), "5.6 km" (60 km/h x 338 s). Assumption rows in scene 5 ("सीधी रेखा", "मंगल सबसे पास") are on screen only (script says 60 km/h, non-stop, Mars).

## Known issues / assumptions
- Placeholder timing: re-check word anchors and the hold of each scene once real times exist; g1's lock lands on the last words, g6's light run starts at max(gs+0.15, 'सेकंड' end - 3.38 s).
- clip02: a faint light sticker shape on the mount (not legible text at 1:1 final size); no ink patch added. clip17 only used 0-2.55 s. All clips tagged "AI वीडियो".
- Mono tags (22 px) are small at phone size but secondary. Instrument Serif has no Devanagari (fallback Khand). Moon on the chart is enlarged (labelled by the legend, not to scale).
- Frame 0 composed (headline, ring, slit, caption). End card holds >= 2.5 s fully built if the last group ends near 57+ s.
