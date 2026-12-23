# Semantic clip QC — 12 AI clips (Grok Imagine, 480x854, 24 fps, 6.04 s)

Method: every clip was decoded to frames (145 each) and viewed at full clip resolution: strip at start / middle / end of the window actually used, a strip of the fastest second (frame-difference), 2x zooms on faces, hands and the red dot, a 4x3 contact sheet, and the same clip as it appears in `reel.mp4` (slit crop) at the scene times. Checklist and per-item timestamps are in `semantic-qc.json`. Scratch frames and sheets: `/tmp/claude-0/s/697901682895/scratchpad/mangal/sqc/` (`contact_sheet.png`, `strip_NN_*.png`, `rf_NN.png`).

Result: 9 PASS, 3 RE-ROLL. Of the RE-ROLLs one clip (shot17) is not in the delivered film, one (shot22) can be fixed legitimately in the page by swapping in shot01, and one (shot20) needs a re-roll.

## Summary

| Clip | Scene (film s) | Used window (clip s, crop y px) | Verdict | Key reason |
|---|---|---|---|---|
| shot01 | 1 hook (0-5.2) | 0-5.2, y116-650 | PASS | silhouette, clean pointing hand, dot star-sized; minor: pink LED-like dot, Milky Way on a near-full-Moon night |
| shot02 | 2 (5.2-8.9) | 1.2-4.55, y312-631 | PASS | rigid, photographic; tube brand lettering is outside the crop |
| shot05 | 2 (8.9-10.9) | 0.3-1.7, y350-669 | PASS (grade) | over-saturated HDR look; sunset glow vs "Mars rises opposite the Sun" |
| shot03 | 3 (10.9-15.9) and 8 (38.6-41.0) | 0-3.0 and 3.0-5.8 | PASS | clean regolith; reads like real Perseverance imagery, so keep the "प्रतीकात्मक" label in both scenes |
| shot07 | 4 (15.9-21.2) | 0.4-5.4, y131-587 | PASS | coherent bike/rider; dust dome and odd glow outside/at the edge of the crop |
| shot09 | 6 top (26.2-31.2) | 0-4.0, y191-537 | PASS | sky-only backdrop (southern Milky Way, eucalyptus cropped out) |
| shot12 | 6 lower (28.0-31.2) | 0.2-3.1, full disk at 0.5x | PASS (label) | Hubble-grade disk; reword the tag so it does not imply a small scope |
| shot14 | 9 (41.0-43.7) | 0-2.4, y87-297 | PASS | only twilight sky in crop; people/hands outside; "east at 9 pm" vs sunset-side sky is a minor mismatch |
| shot15 | 9 (43.4-46.0) | 4.2-5.3, y359-569 | PASS | steady bright point fixed against stars; Uluru-like rock outside crop |
| shot17 | not used | (0-2.6 planned) | RE-ROLL | rover morphs, near-copy of NASA Curiosity; not in the film, leave out |
| shot20 | 10 (46.0-51.8) | 0.3-5.5, y231-677 | RE-ROLL | hand/phone smear 3.7-4.5 s (film 50.0-50.6 s), blank phone back, logo-like chest prints, beauty-smooth faces |
| shot22 | 11 end card (51.8-60) | 0.1-5.7 ping-pong, y150-425 | RE-ROLL (page swap possible) | a second big glowing red orb grows to ~5x star size, contradicting the single-star-sized-dot rule |

## Checklist matrix (R = result, minor/major = severity of FAIL)

| Item | 01 | 02 | 05 | 03 | 07 | 09 | 12 | 14 | 15 | 17 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| warped faces | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | PASS | n/a |
| hands / fingers | PASS | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | FAIL major | n/a |
| extra / missing limbs | PASS | n/a | n/a | n/a | PASS | n/a | n/a | n/a | n/a | FAIL major | PASS | PASS |
| floating / contact shadow | PASS | PASS | PASS | PASS | PASS | PASS | n/a | n/a | n/a | PASS | PASS | PASS |
| gravity / momentum | PASS | PASS | PASS | PASS | FAIL minor | PASS | PASS | PASS | PASS | PASS | FAIL minor | FAIL major |
| astronomy | FAIL minor | PASS | FAIL minor | PASS | FAIL minor | FAIL minor | FAIL minor | FAIL minor | FAIL minor | n/a | n/a | FAIL major |
| light / shadow | PASS | PASS | FAIL minor | PASS | FAIL minor | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| text / logo / Grok mark | PASS | FAIL minor (cropped) | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL minor | PASS |
| identity / likeness | PASS | PASS | PASS | FAIL minor | PASS | PASS | FAIL minor | PASS | PASS | FAIL major | PASS | PASS |
| morphing / flicker | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL major | FAIL minor | FAIL major |
| ultrarealism | PASS | PASS | FAIL minor | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL minor | FAIL major |
| honest label on screen | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | n/a | PASS | PASS |

The recurring minor astronomy note: clips 01, 07, 09, 15 and 22 show a dense, pristine Milky Way, which cannot be seen on a ~97%-lit Moon night (the film itself states the Moon is almost full). It is not worth a re-roll on its own; any re-roll prompt should ask for a bright-Moon sky with only the brightest stars. No Grok corner mark is visible in any of the 12 source files (bottom-right 200x80 px checked on all; they were already cropped).

## Per-clip notes

**shot01 (hook).** Man seen from behind points at a single red dot. Fastest second 3.2-4.2 s is a steady dolly (mean diff 0.78); no anatomy, feet or parallax problems. The dot is star-sized, holds against the Milky Way as the camera pushes, and has a white core with a red halo plus a faint blue smudge below it at 2.6 s. It is more pink-red than Mars's amber-orange. Fix in page (optional): warm the halo and reduce bloom. Tag "AI वीडियो" is on screen.

**shot02.** The most photographic clip. Telescope tube text and a faint label arc exist in the source but the page crop (y >= 312) keeps them out; confirmed on film frames 6.2, 7.5 and 8.7 s. Keep the crop top at or below y 300 and zoom no more than 1.06.

**shot05.** Golden horizon over a plant field. No physical defect. The grade is oversaturated and blown to cream, and showing a sunset glow beside "Mars rises in the evening" can be read as Mars in the sunset, whereas Mars rises opposite the Sun. It is on screen for about 2 s. In page: desaturate and darken this video only, keep the on-screen "पूर्व से ज़रा उत्तर" text.

**shot03.** Used twice (scene 3 inset at clip 0-3 s; scene 8 at clip 3-5.8 s). Rocks have contact shadows and consistent parallax; ground texture is slightly smeared. Looks like real Perseverance imagery, so the label matters: scene 8 has "मंगल की सतह · AI वीडियो (प्रतीकात्मक)", scene 3 has only "AI वीडियो". Use the full label in both.

**shot07.** Rider from behind on a village lane. Inside the crop everything is coherent. Outside or at its edge: the ground glow is centred on the rider without a clear headlamp throw, and the dust plume has a flat horizontal front edge below y 640. Keep the crop bottom at y <= 590.

**shot09.** Southern-sky Milky Way timelapse with a eucalyptus silhouette. The crop keeps only sky. A small red star enters at the left edge at about 3.9-4.0 s, which could be mistaken for Mars; stopping the window at 3.8 s avoids it. Backdrop only, under the race-lane graphic.

**shot12.** Mars disk, rotating cleanly with polar caps fixed (0.2-3.1 s); after about 4.5 s the axis tilt visibly shifts, outside the window. Hubble-grade sharpness, so "दूरबीन से" over-promises; suggest "बड़ी दूरबीन जैसा दृश्य (प्रतीकात्मक) · AI वीडियो".

**shot14.** Family on a roof at dusk; only the twilight sky strip with the tiny red dot is shown. Family faces and a child's pointing hand (4.4 s) are outside the crop. The pink-lit clouds read as the sunset side while the narration says look east at 21:00; darker, cooler grade plus a crop shifted up to y 60-270 reduces this. The dot is nearly invisible at phone size (add a small ring in the chart-matching style).

**shot15.** A steady bright orange point above a hill (Uluru-like, not Indian) under a dense Milky Way. Phase correlation shows the point and the stars drift together under the push-in (about 28 px per 0.7 s), so it is fixed against the sky. Only sky and the point are in the crop; the hill tops out at y 610 and the crop ends at 569. Bloom is larger than the red dots in other clips.

**shot17.** Not used on the page (`site/scenes.js` scene 8 uses shot03; `script.md` and `qa/clips.md` still list shot17, update them). The rover changes shape between 0 and 2.6 s and is a near-copy of NASA Curiosity imagery for a story about ISRO's orbiter. Leave it out.

**shot20.** Faces keep identity and are plausible but heavily smoothed. At 3.7-4.5 s the hand holding the phone becomes a smear of merged fingers and the phone tilts as it swings away; this is visible in the film at 50.0-50.6 s. The phone back is a blank black slab with no camera module, and both T-shirts have tiny skull/brand-like prints. Frame-diff spike 2.6x median at 4.33 s. Re-roll preferred. Stop-gap: jump-dissolve edit skipping clip 3.4-4.7 s (not clean, no slow-motion), or accept it.

**shot22.** In the full clip a second red light grows from a star-like dot to a large glowing ball while the man points at the original small dot. The used crop (y 150-425) contains both, so the end card shows an inflating red orb behind the roundel from 52 s to the end. `qa/clips.md` called this clip "red dot star-small", which is incorrect for the used window. Legitimate in-page fix: swap to shot01 (clip 0.2-5.9 ping-pong, crop y ~120-395), which gives the single steady dot and is the intended loop echo of the hook. Both are AI clips and the AI tag stays.

## Fixes by type

In the page (window / crop / grade / overlay / label), no new clip needed:
- shot22: swap source to shot01, crop y 120-395.
- shot05 and shot14: darker, less saturated grade, crop tweaks as above.
- shot03: use the full "प्रतीकात्मक" label in scene 3.
- shot12: reword the tag.
- shot09: end the window at ct 3.8 s.
- shot01: optional warmer, smaller dot halo.
- Docs: remove shot17 from `script.md` scene 8 row and `qa/clips.md`, correct the shot22 and shot20 notes.

Needs a re-roll (prompts in `semantic-qc.json` and below):
- shot20 (hands, phone, logo-free shirts, camera module).
- shot22 only if the page swap is not wanted.
- shot17 only if a spacecraft shot is ever wanted (orbiter prompt, no rover).

Re-roll prompts (also in `semantic-qc.json`):
1. shot20: "Two friends on a rooftop at night, blue-hour sky with a few stars, sharing chai in small glasses, one friend holds a smartphone steady at arm length for a selfie, we see the phone back with a visible dual camera module and a plain matte case, both hands have five natural fingers, hands stay still on the phone, natural skin texture with pores and slight stubble, no beauty smoothing, plain t-shirts with no prints or logos, slight handheld sway, warm doorway lamp light from the left, no text, 9:16, 6 s, realistic."
2. shot22: "Night sky over a small Indian town rooftop, one tiny star-sized orange-red point steady near the faint Milky Way (it never grows, no glow ball, no second red light), a young man seen from behind points at it, slow push-in then slow pull-back, nearly full moon so only the brightest stars are visible, water tank and power lines in silhouette, no text, no logos, 9:16, 6 s, realistic."
3. shot17 (only if wanted): "Realistic Indian Mars-orbiter-style spacecraft (boxy gold-foil bus, one hexagonal solar panel, dish antenna) drifting in space, the orange-tan disc of Mars filling the lower third, slow push-in, stars, no rover, no text or logos, rigid structure with no shape change, 9:16, 6 s."
