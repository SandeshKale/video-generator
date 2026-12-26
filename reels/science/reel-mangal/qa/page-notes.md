# Page notes — reel-mangal "Observing Log" (site/index.html + core.js + scenes.js)

Status: page finished against the REAL timing (`site/timing.js` from `make_timing.py`, groups g1 0-4.43 ... g11 51.81-54.93, reel 60.00 s, end card from 51.81 held to 60 s). `window.__miss` empty; all anchors resolve by word.

**g6 race lane vs audio (important):** `audio/events-spec.md` / `events.json` (08:01, older than `timing.js` 08:19) are stale: they put the light-dot departure at 24.01 s and the impact at 27.38 s, but with the real timing 'सेकंड' ends at 28.04 s and g6 only starts at 26.21 s. The page therefore runs the dot from 26.35 s ('रोशनी?') to 28.04 s (end of 'सेकंड'), i.e. 1.69 s of screen time = 338 s / 200, so the readout reads x200 (was x100) and the scoreboard says "1 सेकंड = 200 सेकंड". Clock counts 0:00 -> 5:38 over the same run; the "5 मिनट 38 सेकंड" line and the impact flash land on the word end. The audio sweep/hole/impact must be re-timed to 26.35 / 27.64-28.04 / 28.04 (or tell me to switch back to x100 with a departure inside g5).

## Files
- `site/index.html` (fonts, CSS, script order), `site/core.js` (palette, helpers, dome slit, plate, lock ring, captions, shutter cuts, `__seek`, `bootPage`), `site/scenes.js` (11 scenes + ambient scan hairline), `site/skychart.js` (data helper, `window.SKY`, objects is an ARRAY; scene 9 maps it by `id`).
- `tools/fake_timing.py [last_group_end]` writes the placeholder timing from `script.json` `cap` word counts.

## Scene -> elements -> anchors (`gs(g)` group start, `wk(g,word)` word onset, `we` word end)
1 (g1) LOG 01: headline "सितारा नहीं." (frame 0), "?" -> "मंगल." slam on wk('मंगल') (last words of g1), slit clip01 with scale creep, wandering dashed lock ring that springs onto the red dot on 'मंगल', label "लाल बिंदु" (on 'लाल') -> "मंगल · ग्रह", ruler scroll, star trails.
2 (g2) LOG 02: "19 फ़रवरी", Sun/Earth/Mars appear on 'सूर्य','पृथ्वी','मंगल' (dashed placeholders before), dashed line + stamp "सीधी रेखा" on 'सीधी', "NOT TO SCALE / पैमाना नहीं", compass + rising ray to ENE and "18:05 उगता मंगल" on 'उगेगा', night bar 18:05 -> 07:16 on 'रातभर'; slit clip02 (tube rows cropped) -> clip05 wipe on 'शाम'.
3 (g3) LOG 03: counter rolls to 10,14,15,244 ('लगभग' .. 'किलोमीटर'), "10 करोड़ 14 लाख km" words on their words, true-length lane + 264 Moon-distance ticks ('करोड़'), slit clip03.
4 (g4) LOG 04: slit clip07, chips "बिना रुके" ('बिना') and "मंगल की ओर" ('ओर'), speed dial -> 60 on '60', km odometer (1 s = 1 h label), lane on 'मंगल'.
5 (g5) LOG 05: "193 वर्ष" (193 forced in by +0.55 s), year odometer 2027 -> 2220 reaching 2220 at the word '2220', time-compression label, lane/timeline with lock ring at arrival, assumptions plate (dim rows, tick on).
6 (g6) LOG 06 race lane: slit clip09 (darkened) with true-scale lane, clock x200, light dot crosses in 1.69 s (338 s / 200), departs 'रोशनी?', arrival = end of 'सेकंड' (28.04 s); motorcycle stays at Earth, plate "5.6 km"; scoreboard bars; at 'यानी' slit clip12 opens with "−5:38".
7 (g7) LOG 07: four true-scale bars (5.58, 5.76, 9.61, 10.14 crore km), 2027 on 'यह', 2025 on 'रिकॉर्ड', 2018 on 'नज़दीकी', 2003 on '2003', half-marker + "1.8×" plate on 'आधी'; dashed skeleton bars before.
8 (g8) LOG 08: orbit diagram, dashed straight line + X on 'सीधे'/'नहीं', transfer arc + craft on 'घुमावदार', dates/78 crore km plates, slit clip17 (0-2.55 s only, rate <= 1) on 'मंगलयान' with tags "AI वीडियो" + "रोवर: प्रतीकात्मक · मंगलयान ऑर्बिटर था".
9 (g9) LOG 09: sky chart drawn from `SKY` (Mars 37.4/92.1, Jupiter 47/97.9, Moon 54.8/100.2 97.5% lit, Regulus 37.6/97.2), objects on 'बृहस्पति' / 'नारंगी', lock ring + 10° line, legend plate; slit clip14 -> clip15 (window 4.2-5.9 s, sky only, hill excluded) on 'बृहस्पति'..'नारंगी'.
10 (g10) LOG 10: slit clip20, comment plate typing on 'कमेंट', stars light on 'तारे', send icon flies on 'भेजिए'.
11 (g11) end card: slit clip22 + brand roundel (`img/profile.jpg`), "@nerdlogic.co", LIKE/SHARE/SUBSCRIBE light on 'लाइक'/'शेयर'/'सब्सक्राइब', five recap rows (all in by gs+1.4 s), held to 57.4 s+ (page length fixed at 60.00).
Global: star dots + star-trail arcs (rotation = f(t)), 10-tick progress, shutter-door cuts (sequential, no double exposure), plain 40 px word-highlighted caption (chunks <= 2 lines), ambient 2 px / 16 % cyan hairline every 2.1 s drawn BEHIND the scenes (never over text).

## Checks run (real timing)
- `overlay-lint site 0.25`: 0 findings. `change-cadence site`: 0 stretches over 2 s (longest 0.75 s). `window.__miss` empty (all anchors resolve). No page errors.
- Footage moves: frame diffs 0.25 s apart inside the slit are 3-32 (mean abs/255) in every scene sampled (1.5, 7, 14, 19, 28, 31, 41.5, 45, 49.5, 53, 56 s).
- Contact sheets reviewed at ~405 px wide (phone feed) for all 11 scenes at entrance/mid/end.
- Deliberate overlays (data-ov): bg svg, shutter doors, progress ticks, scan hairline, "मंगल." slam (scales over the headline gap), profile roundel/rings.

## Derived / not-spoken numbers on screen (flag in caption/sources)
"264 x Moon distance" (101,415,244 / 384,400), night end 07:16 (computed), "1 s = 1 hour" odometer factor, "1 s ~ N years" label, 10 deg Mars-Jupiter line (SKY.seps), 1.8x (10.14 / 5.58), 78 crore km + 5 Nov 2013 / 24 Sep 2014 (tier B, Wikipedia/ISRO, tagged on screen), "5.6 km" (60 km/h x 338 s). Assumption rows in scene 5 ("सीधी रेखा", "मंगल सबसे पास") are on screen only (script says 60 km/h, non-stop, Mars).

## Known issues / assumptions
- clip02: checked at 1:1 over its whole window: only a blank pale curved sticker shape on the mount, no readable characters; no ink patch added. clip17 only used 0-2.55 s. All clips tagged "AI वीडियो".
- Mono tags raised to 24-26 px (slit tags, plate tags, source line, chart degrees 22). Instrument Serif has no Devanagari (fallback Khand). Moon on the chart is enlarged (labelled by the legend, not to scale).
- Frame 0 composed (headline, ring, slit, caption). End card holds >= 2.5 s fully built if the last group ends near 57+ s.

## Reviewer-fix pass (hook / moon / rover / layout)
- Scene 1: full headline "सितारा नहीं. / मंगल." from t=0 (no "?"); brighter glowing red dot + steady pulsing ring (r 72, dashed r 92) at t=0; lock at 3.61 s only tightens the ring, pulses the dot and the headline (accent, not first appearance).
- Scene 9 Moon: Sun position computed in JS from the date/time (alt -37.0, az 277.7); bright-limb angle toward the Sun in chart coords = 83.5 deg (almost straight up, since Sun and Moon are in nearly the same vertical circle); 97.5 % lit from SKY.moon.fraction, with a shaded far limb (the true dark crescent is ~1.5 px).
- Scene 8: rover clip17 removed; clip03 window 3.0-5.8 s, tag "मंगल की सतह · AI वीडियो (प्रतीकात्मक)". Scene 3 now uses clip03 at 0-2.7 s (different window).
- Scene 6 Mars slit: disk scaled to .50-.54 inside the slit on a black field, tag "दूरबीन से (प्रतीकात्मक) · AI वीडियो" above the -5:38 bar.
- Scene 11: slit window moved to clip22 rows 240-680 (no person visible, dot clear of the roundel).
- Layout: headlines of scenes 3, 7, 9, 10 moved ~20 px down; "257 x चंद्रमा तक की दूरी" moved clear of the slit arch; "NOT TO SCALE / पैमाना नहीं" on one line; slit hairline flush with x 150-918; mono SVG labels 24 px, tags 26 px.
- Year odometer is linear in time; label "1 सेकंड ≈ 92 साल" is exact.
- overlay-lint 0.25 s: 0 findings. Lane x200 sync unchanged (26.39 -> 28.04 s).

## Second-review fix pass (render 994c06dd)
- S1 hook: glow core now a radial-gradient halo (r≈26 px, pulsing) + bright 4 px core; designed move in 0.1–1.8 s: a rust reticle line + crosshair sweeps from the headline's "मंगल." down to the dot (pure f(t)), while the ring contracts from 2.1×R0 (≈150 px) to lock size by 1.5 s; lock snap at 3.61 s unchanged.
- S2: compass reduced to 4 ticks + single 'पू' label (no 'उ'/'द'/'प' letters, so no collision with 'सूर्य' or 'पूर्व से ज़रा उत्तर'); Sun/line appear by A+0.25 s.
- S9: horizon label 'क्षितिज', rust east marker and compass ticks arrive at A+0.15–0.3 s; a cyan altitude hairline sweeps the chart continuously (plus the existing azimuth scan).
- S6: lower slit placeholder is live from scene start (cyan scan hairline, pulsing dashed border, tag '12 · दूरबीन से मंगल') until Mars opens on 'यानी'.
- 'पूरब' → 'पूर्व' on the end-card recap; no 'पूरब' remains.
- Caption chunker: a trailing chunk of ≤2 words (e.g. 'पर था।') is merged into the previous chunk when total ≤52 chars.
- overlay-lint 0.25 s: 0 findings (240 samples). `__miss` empty. timing.js/audio untouched.

## Fix pass 4 (3rd-render review, semantic clip QC, tier-A check)
- **Scene 8 rebuilt** (no footage window; the voice says मंगलयान = orbiter): orbit diagram enlarged and centred (Sun at centre; Earth orbit r182, Mars orbit r288, tagged 'चित्र प्रतीकात्मक'), heliocentric longitudes seated as given: Earth at launch 43°, Mars at launch 130.6° (dashed ghost + 'तब का मंगल'), Mars at arrival 287°; transfer arc Earth 43° -> 287° (244° of travel, radius eased RE->RM, symbolic), Mars runs 130.6° -> 287° on its own orbit (dotted trail) and meets the spacecraft at 'लगे' (arrival ring pulses afterwards). The false 'सूर्य के आर-पार' row is gone: the straight dashed line now goes from Earth to where Mars was at launch and gets the X on 'नहीं'; row text 'सीधी रेखा / वहाँ पहुँचने तक मंगल आगे जा चुका होगा'. Second row 'घुमावदार रास्ता / यान वहाँ पहुँचता है जहाँ मंगल होगा'. Dates plate tagged 'तारीख़ें / रास्ता: ISRO': 5 नवंबर 2013 -> 24 सितंबर 2014 with '323 दिन' arrow (on '10'), path line 'रास्ता: ~67 करोड़ km · ISRO (666 मिलियन km)'. Wikipedia 78 crore removed from the page. 323 d is derived (launch to insertion); spoken '10 महीने से ज़्यादा' is consistent (10.6 months).
- **Clips:** end card now uses shot01 (clip 0.1-5.7 ping-pong, rows 192-632 px, push-in 1.00 -> 1.15 about the dot, AI tag kept); selfie shot20 only clip 0.3-3.3 s forward/back (never 3.4-4.7); scene 3 tag 'AI वीडियो (प्रतीकात्मक)'; shot12 tag 'बड़ी दूरबीन जैसा दृश्य (प्रतीकात्मक) · AI वीडियो'; shot09 window ends 3.78 s; shot05 and shot14 graded darker/less saturated/cooler (CSS filter + multiply tint, those two slits only); shot14 crop moved up (y0 104->94, dot at clip (549,363)) with a small lock-style ring on the dot; scene 9 opening is now deep-dusk blue instead of the pink sunset; shot02 crop (y0>=500, zoom<=1.06) and shot07 (bottom row <= 944 px at all times) already within the limits, unchanged.
- **Uniform finish on all slit videos:** an SVG feConvolveMatrix unsharp (amount 0.5) on a window-sized wrapper per slit + 10 % overlay-blend grain tile (pure function of t: tile offset by floor(t*30)).
- **Dead stretches:** scene 5 after arrival: three comet dots keep travelling the track, '2220' tag breathes, bike dot pulses, a highlight sweeps the four assumption rows every 0.55 s; scene 6 Mars disc zooms 1.00 -> 1.08 and the '-5:38' tag blinks; end card: slow slit push-in, highlight cycling down the recap rows every 1.2 s, pulse + glow on SUBSCRIBE every 1.2 s; the ambient vertical hairline is switched off on the end card.
- **Hook:** extra light snap on 'बिंदु' (1.75 s): ring springs in (scale 0.74 -> 1 over 0.3 s), expanding ring, 15 % arch-shaped flash, 2 px shake, glow bump; the heavier lock stays at 3.61 s ('मंगल').
- **Cosmetic:** headline full stops are now '।' ('सितारा नहीं।' / 'मंगल।'). No 'पूरब' anywhere in site/*.js or script.json (g9 caption uses 'पूर्व').
- **Gates:** overlay-lint 0 findings (240 samples, step 0.25 s); `window.__miss` empty; no page errors. Not re-run: change-cadence (advisory), full-length motion QC on the render.
- **For the lead:** script.md scene-8 row and qa/clips.md still mention shot17/shot22 and the 78 crore figure; caption.md still carries '78 crore'/'more than 10 months'/UTC labels listed in research/tierA-check.md. Not touched by me.

## Fix pass 5 (page only; timing.js / audio / script.json untouched)
Realism / readability fixes after the 4th-render review (Realism 7: dense pristine Milky Way vs the film's own 97 %-lit Moon, smooth faces).
- **Sky dimming** (`slit()` option `sky`, core.js): on every star-field window (S1 hook, S6 shot09, S9 shot14 + shot15, S11 end-card echo) a `backdrop-filter: blur(.8px) brightness(.7-.8)` layer masked by a gradient (S1 only: fades out below ~60-72 % so the rooftop/horizon stays sharp) **intersected with a radial hole around the red dot** (r 26 px clear -> 66 px full; end card 40 -> 95) so the dot, ring and halo are untouched; the hole follows the dot every frame (`sl.sky.set(x,y)`, positions derived from the measured dot track). A faint cool moon-haze veil (7 % radial from the upper left) sits above it. `contrast<1` was tried first and lifted the blacks (sky got brighter): contrast stays 1. Result: far fewer visible stars, Milky Way band is a faint texture, dot is the brightest object.
- **End card**: the lock ring was inside the detached `sl.ov`; it now lives in the roundel svg (`eRing`, page coords 150+x, 200+y) so the Mars dot is circled at 360 px.
- **Selfie (shot20, S10)**: crop is faces only. The slit shows clip y ~220..852 (ct 0.3) shrinking to ..784 (ct 3.3) with scale 1.18-1.23 and a moving transform-origin, so hand, phone back and shirt prints never enter the window (checked at 0.3 / mid / 3.3 s). Ping-pong window 0.3-3.3 s kept. Grain 14 % (`grain` option, default 10 %).
- **S2**: tag now reads `दिल्ली · उदय 18:05 · अस्त 07:16` (mono 22 px, under the NOT TO SCALE line, appears with the rise marker; the old separate 'अस्त 07:16' label was removed). 'उदय' / 'रातभर' bar labels unchanged.
- **S8**: Earth `पृथ्वी (प्रक्षेपण पर)`, ghost Mars `मंगल (प्रक्षेपण पर)` (keeps the X, placed top-left), moving Mars `मंगल` -> `मंगल (पहुँचने पर)` at arrival. Dates plate enlarged (150,890,768x212) with sub-label `प्रक्षेपण से · ISRO: ~300 दिन (TMI से)` under the 323 दिन arrow; plate fonts 24 px, claims plate unchanged (44/36 px). Orbit slightly smaller (RE 175, RM 276, CY 604) to keep the arrival label above the plate.
- **S6 placeholder** (`phd`, 26.2 -> 28.0 s) no longer an empty dashed box: a rust Mars disc grows with a pulsing ring and the scan hairline until the telescope slit opens on 'यानी'. (Slit not opened earlier: it is the evidence for the spoken word.)
- **qa/used-windows.json**: written for every footage slit (clip, t0-t1 of the clip actually shown, union crop box in 768x1366 clip px, per-frame start/end crops, ping-pong flags, no holds/flips).
- **Checks**: overlay-lint (see result below), `__miss` empty, no page errors; screenshots viewed at full size and as 360 px sheets for hook (0/1.8/3.7 s), S2 (10.3 s), S8 (38.7/39.6 s), S9, S10, end card.
- **Known / rough**: S8 dates plate is dense (date, 323, sub-label and path line within 212 px) but legible at 360 px; the dot on the end card is small by design (loop echo) and relies on its ring; backdrop-filter dimming only works in the Chromium render path (it does in render.mjs).
- **overlay-lint result**: 0 unique findings over 240 samples (step 0.25 s).

## Fix pass 6 (semantic gate: shot01 windows RE-ROLL, dot grows ~40-80x)
- **The red dot is a graphic marker over AI footage (the clip's own dot grows).** The footage's dot (and, in the end-card window, the faint blue companion below it) is covered every frame by a feathered radial patch of the local sky colour (`slit()` option `patch`, rgb 9,20,36 (sampled 11,23,40, darkened a step so the patch never reads lighter at 360 px) around the dot; solid to ~55 % of its radius, feathered to 100 %; radius 60+3*ct px, x camera push, so it always covers the growing glow). It sits above the dim layers and under the grain, so star grain continues over it; at 1:1 there is no seam, blob or double dot (checked S1 at 0/1.2/2.5/3.7/5.0 s and end card at 54/57/59.5 s). The earlier radial hole in the dim layer was removed for these two windows (the patch makes it unnecessary).
- A constant-size marker is drawn on top: core r 1.8 px (3.6 px), warm red/orange glow r 6 px (12 px), breathing <= 5 %; no growth, no camera scale. S1: `dg1` (glow/core shrunk from r26/4.2); end card: `eDot` in the roundel svg. Existing lock ring/reticle/flash overlays unchanged, and they carry the 360 px legibility. 'AI वीडियो' tag unchanged.

## Fix pass 7 (marker legibility at 360 px)
- Graphic dot marker enlarged but still star-like: core r 3.5 px (7 px, #FF6A3D) with a 2 px near-white centre, soft glow 24 px diameter (alpha <= .55, no hard edge, no ring > 28 px), breathing <= 5 %. End card: core 6.4 px, glow 22 px. Patch over the footage dot unchanged (radius 60+3*ct covers its glow). Checked hook 0/0.6/1.8/3.7/5.0 s and end card 54/57/59.5 s at 1:1 and 360 px: reads as the brightest point inside the ring, no orb.

## Fix pass 8 (render-7 review)
- **Scene 9 slit**: shot14 dropped; shot15 plays the whole scene (clip 1.0 -> 5.8 s at 0.96x, no wipe, no ping-pong needed). The window follows the point (tracked line: x = 386+8.6(ct-.8), y = 1076-61.4(ct-.8) clip px), dot kept at slit y 170. Same treatment as the hook: the footage's glowing point is covered by the feathered local-sky patch (colour 52,46,47 sampled after dimming, radius 66+3(ct-.8), light grain .08 so no noisy disc), the constant marker (core 7 px, glow 24 px) is drawn at the tracked position, and the lock ring appears on 'नारंगी' (tOr-.1). Sky dimmed harder than the others (brightness .5, blur 1 px, 7 % moon-haze) because this twilight clip is much brighter than the hook sky. Hill silhouette stays only at the bottom edge at the start and pans out.
- **Selfie**: bottom edge raised by 10 px for the first second (extra chin/neck); later frames are limited by the phone's top edge (phone top == bottom edge at ct>=1.5), so no more is possible. 'AI वीडियो' tag moved to the top-right of this slit so it no longer covers the right chin. Grain 14 % and unsharp already applied to all slits.
- **End card marker**: core 8 px, glow 26 px (same soft star-like edge, constant).
- qa/used-windows.json updated (shot14 removed, shot15 and shot20 entries).

## Fix pass 9 (page-only realism polish; windows unchanged, used-windows.json unchanged)
- Selfie (shot20): grain 18 %, saturate .92 (skin ~8 % less saturated), stronger unsharp (`kSharp2`, centre 4.2 / -0.8, this slit only), subtle photographic vignette (`vig` .22, radial, inside the slit). Crop unchanged (no hand/phone/prints).
- Scene-9 sky: brightness .45, moon-haze 10 %; end-card sky: brightness .6 (from .7), haze 9 %. Marker untouched. Patch colours re-sampled for the new dimming (S9 48,42,43; end card 7,17,30); no seam at 1:1.
- Hook marker: core 8 px, glow 26 px (same soft edge, constant). End card already 8/26.
- Mono recap sub-labels on the end card 22 -> 24 px (fit without overlap); scene-5 labels were already >= 24 px (plate tag 26 px, 'साल का मीटर' 24 px, rows 50 px).
