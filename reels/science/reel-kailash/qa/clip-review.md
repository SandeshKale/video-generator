# Kailash clip review (12 clips, Grok Imagine, 480x854, 24 fps, 6.04 s, h264, no audio)

Source is 480x854 (about 9:16 already, no crop needed; shot07 included). WebM (VP9, 540x960 upscale, -g 12) in site/clips/. Motion = mean abs luma diff per frame (96x170 gray), averaged per second; ~1.5 = slow camera drift, >4 = clear motion.
Contact sheets: qa/contact-shotNN.png (frames at 0..5 s), qa/grid-1..4.png. Not checked: audio (none), 4K detail (source 480p).
**Label for ALL clips: "AI-generated illustrative footage".** Generic prompts; none is verified footage of a named place.

| # | Shows | Motion (mean / min-sec) | Verdict |
|---|---|---|---|
| 01 | Snow-capped pyramid peak with banded strata, cloud wrapping the shoulder, brown cliff, green slope, small hut sliding through frame; slow lateral move | 5.5 / 3.8 | WARN |
| 02 | Giant snow pyramid peak and ridge, blue sky, brown valley; slow push, clouds drift | 1.5 / 1.35 | WARN (low motion) |
| 03 | Aerial snow ranges at sunrise, golden light climbing a sharp peak | 9.2 / 5.2 | WARN |
| 04 | B/W photo-look: two seated men (faces to camera) under prayer flags among rocks; men leave, flags + rocks remain | 5.1 / 4.2 | FAIL |
| 05 | Decorated black yak walking by a lake, red harness, lowers head to drink | 12.1 / 9.8 | PASS |
| 06 | Pilgrim in brown robe with staff and a dog walking on a rocky lakeside path | 6.0 / 4.2 | WARN |
| 07 | Day-time temple: women in saris at a flower-covered, orange-draped lingam stone, lamp lit, camera pushes in | 5.4 / 4.2 | FAIL (for brief) |
| 08 | Star-trail sky over snow ridge, snow-covered table in foreground | 1.7 / 1.4 (ground 3.2, sky 1.2) | WARN |
| 09 | Same decorated yak as 05, walks up a slope toward camera; frame 0 is nearly identical to 05 | 11.6 / 9.6 | PASS (duplicate of 05) |
| 10 | Aerial drone push to a snowbound hillside monastery | 2.7 / 1.5 (rises to 4.2) | PASS |
| 11 | Glacier + cairns, camera pushes toward a glaciated peak | 15.0 / 9.2 | PASS |
| 12 | Hundreds of lit diyas in sand pattern, flicker, camera tilts, red cloth edge | 4.3 / 3.7 | PASS |

## Per-clip notes, gates, honesty

**01 WARN.** Realism good; motion continuous (lateral drift, clouds move). Physics OK, light consistent. Hut changes shape/size as it moves (slight morph), foreground grass/rocks smear. Honesty: shows a pyramid with horizontal strata; it is NOT guaranteed to be Kailash (the real peak is a black-rock pyramid with a vertical ice-streaked south face) and must not be labelled "Mount Kailash" as fact; label "AI-generated illustrative footage" and say "inspired by Kailash".
Re-roll: "Ultrarealistic vertical video, locked-off telephoto shot of Mount Kailash in western Tibet at clear morning: a symmetrical dome-pyramid of dark layered rock with a vertical ice-streaked south face, snow in the vertical crevices, thin cloud sliding slowly across the base, steady slow push-in, natural light, no buildings, no text, no people."

**02 WARN.** Plausible Everest north-face look (Rongbuk valley style) but cannot be labelled "Mount Everest" as fact. Motion is a very slow push + cloud drift only (1.5): reads near-static on a 6 s hold; no morphing, no physics problems. Re-roll: "Ultrarealistic vertical video of the north face of Mount Everest above a barren Tibetan valley, strong wind blowing a long snow plume off the summit ridge, clouds racing across, camera slow dolly-in and slight tilt up, crisp daylight, no text, no people."

**03 WARN.** First 0.5 s is a fast zoom (diff 17 at 0-1 s) and the framing/peak shape changes noticeably between frame 0 and 0.25 s, then settles into a sunrise push. Consistent light afterward, physically fine. Re-roll: "Ultrarealistic vertical aerial video gliding forward over the snow-covered Himalaya at sunrise, one sharp peak catching golden light, shadows and cloud shadows moving steadily, constant smooth speed from the first frame, no cuts, no text."

**04 FAIL.** B/W (palette clash with every other clip), two men facing camera (face close-up gate), they leave and the remaining shot is flags and rocks; the left man at frame 0 shows a stiff, still face. Re-roll: "Ultrarealistic colour vertical video of Tibetan prayer flags snapping in strong wind across a rocky Himalayan pass, flags in saturated blue white red green yellow, rocks and dry grass moving, wide shot, camera slow lateral track, no people, no text."

**05 PASS.** Yak walks, hooves contact ground, tassels swing, head lowers to the water; coherent. Minor: harness pattern is dense (not readable text). Closest to the lake beat. Same animal as 09.

**06 WARN.** Real walking motion, staff and dog grounded, good. The pilgrim's head is a faceless fur-hat blob (reads odd, but avoids face), and the head leaves the frame at the end. Different clothing from 07 and 04 (no pilgrim continuity exists). Re-roll: "Ultrarealistic vertical video, wide full-body shot from behind and the side of a Tibetan pilgrim in a brown chuba and fur hat walking a rocky lakeside path with a wooden staff, small white-and-brown dog trotting alongside, snow peaks behind, camera tracking at a distance so the whole figure and both boots stay in frame, no face close-up, no text."

**07 FAIL (for brief).** Prompt was "shiva temple night lamps": clip is bright daytime with several faces (women, one filming on a phone), a garbled-script orange cloth (baked unreadable glyphs) and a depiction of a religious object with real-looking worshippers: face gate fail, text gate fail, wrong mood. Motion/physics are fine. It does not need a 9:16 crop. Re-roll: "Ultrarealistic vertical video at night of a small stone Himalayan shrine lit only by dozens of flickering clay oil lamps, marigold petals on the stone, thin incense smoke rising, camera slowly pushing in low, deep warm shadows, no people, no text, no writing on cloth."

**08 WARN.** Star trails drift, mist moves slightly, but the mountain and snow table are frozen (ground diff 3.2 mostly noise/edges): mostly a time-lapse plate with a static foreground. Ridge is jagged, nothing like shot 01's pyramid; the snow-covered table is an odd prop. Cannot be labelled Kailash. Re-roll: "Ultrarealistic vertical time-lapse of a single symmetrical snow-covered pyramid peak at night under rotating star trails, cold blue light, drifting low mist in the valley, faint moving shadows on snow, camera slowly pushing forward, no tables or objects, no text, no people."

**09 PASS (duplicate).** Yak walking uphill, nice contact; but same animal, harness and starting frame as 05 (viewer sees a repeat). Use only one of 05/09, or re-roll 09: "Ultrarealistic vertical video of a herd of yaks with plain black fur crossing a Tibetan plateau grassland, dust at their hooves, hooves clearly planted, distant white mountains, camera tracking at yak height, no decoration, no text."

**10 PASS.** Smooth drone push to a hillside monastery, snow, light consistent, no morphing noticed; motion low for the first 2 s (1.5) then increases. Honesty: generic monastery, not a named one.

**11 PASS.** Strong parallax push over glacier and cairns; cairn stones show slight shape change late in the clip but acceptable; light and shadows consistent. Can be labelled "a Himalayan glacier" only.

**12 PASS.** Flames flicker and camera tilt; realistic bokeh; red cloth edge on the left is partial and harmless; sand patterns shift slightly while the camera tilts. No text, no faces.

## Cross-clip consistency / honesty
- No pilgrim continuity across shots (04 B/W men, 06 brown robe, 07 women in saris); do not claim "the same pilgrim".
- Kailash in 01 (banded pyramid) vs 08 (jagged ridge) do not match; use 01 only as the hero mountain and avoid 08 as Kailash.
- 05/09 duplicate yak.
- All clips: label "AI-generated illustrative footage"; name mountains only as "inspired by". Shot 01 cannot honestly be called the real Kailash; shot 02 cannot be called the real Everest.
- Recommended re-rolls (priority): 04, 07, 08, 09, 03, then 01, 02, 06.
