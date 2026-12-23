# Semantic clip QC · reel-love-and-war

Method: every source clip (480x854, 24 fps) was extracted at 12 fps; per clip I viewed a full-clip sheet (every 0.5 s), the fastest second (found by frame difference) as a 6-frame strip, and native-size frames at the start, middle and end of each used window. Crops for s03 slot 12 and the s05 fallback were simulated. `scripts/semantic_clip_qc.*` does not exist (repo or origin/main), so this was done by hand. Audio not assessed. Likeness and realism are judged by eye. Machine-readable version: `semantic-qc.json`.

Slot k = reel 2.5k to 2.5k+2.5 s; source time = off + rate x (t - slot start).

| Clip | Slots (reel s) and source window | Verdict | Main reasons |
|---|---|---|---|
| s01 | 0 (0-2.5) src 0-2.5; 13 (32.5-35) src 3.2-5.7; 23 end card src 0.2-2.7 blurred | PASS | Pilots from behind; performer stable. Soft hand at src 4.5 and 5.5, glossy plastic AI look. Whole clip usable. |
| s02 | 3 (7.5-10) src 0.3-2.8; 16 (40-42.5) src 3.2-5.7 | PASS | Face/hands stable. Possible real-actress resemblance (not named). Whole clip usable. |
| s03 | 2 (5-7.5) src 0.2-2.7; 12 (30-32.5) src 3.2-5.7 flipped | PASS | Clean. US star-and-bar on the background jet from src ~3.4 s, cropped out of slot 12 only by the 1.12 zoom + mirror. Rest of clip safe only with that crop. |
| s05 | 4 (10-12.5) src 0.2-2.7; 7 (17.5-20) src 3.3-5.8 flipped | PASS | Best clip: photoreal rain street, feet/reflections/trams consistent. Whole clip safe. |
| s07 | 1 (2.5-5) src 0-1.75 (rate .7); 8 (20-22.5) src 0.15-1.9 flipped | PASS (window only) | Dust billows like an explosion behind an already airborne jet (src 0.75-1.9), fin drifts. Airframe morphs src 2.0-3.0; US star roundels from 3.2 s. Safe only to ~2.0 s. |
| s09 | 11 (27.5-30) src 0-2.5; 18 (45-47.5) src 0-2.5 flipped sc 1.3 | PASS | Very real. Helmet rivets/buckle pop in from src ~2.25 (cropped in slot 18). Do not extend past 2.25 s. |
| **s12** | 5 (12.5-15) src 0-2.5; 22 (55-57.5) src 0-2.5 flipped | **RE-ROLL** (new finding) | src 0.6-1.8 (reel 13.1-14.3 and 55.6-56.8): dancer "floats" down off the stage, legs dangling, no ground contact; framing/scale jump and face change at src 1.4-1.7. Smoke puff above her head from 2.8 s. |
| **s14** | 9 (22.5-25) src 0-1.5 at rate .6 | **RE-ROLL** | Jets morph into propeller planes, crossing smoke X, planes tip vertical, trail detaches, US roundels from 2.0 s. See below. |
| s15 | 10 (25-27.5) src 3.2-5.7 flipped; 15 (37.5-40) src 0.2-2.7 | PASS | Clean. Jacket tail becomes a long flat ribbon at 3.2-5.9; face ghosted behind windscreen at 5.0+. Possible real-actor resemblance (not named). |
| s17 | 17 (42.5-45) src 0.2-2.7; 19 (47.5-50) src 3.3-5.8 flipped | PASS | Clean, cinematic. Possible real-actor resemblance (not named). Whole clip usable. |
| s20 | 6 (15-17.5) src 3.2-5.7 punch-in; 20 (50-52.5) src 0.3-2.8 | PASS | Blank marquee. Poster at door edge has illegible pseudo-text; foreground face smears at 2.9 s. Whole clip usable. |
| s22 | 14 (35-37.5) src 3.2-5.7 flipped; 21 (52.5-55) src 0-2.5 | PASS | Clean; pilots from behind. Whole clip usable. |

Pass: s01, s02, s03, s05, s07, s09, s15, s17, s20, s22. Re-roll: s12, s14.

## Shot 14 (clip loveandwar-shot14.mp4, slot 9, reel 22.5-25.0 s)

As built: `src = 0.6 x (t - 22.5)`, so the reel shows source 0.00-1.50 s (1.58 s with the fade tail).

What is wrong, by source time:
- 0.00-0.40 s (reel 22.5-23.2): two swept-wing jets climb up-left. Clean, but their contrails already cross in an X.
- 0.40-0.90 s (reel 23.2-24.0): both aircraft morph into straight-wing propeller planes (spinner visible at ~0.83 s). This sits in the middle of the shown window, stretched by the 0.6x slow-down.
- 0.90-1.58 s (reel 24.0-25.1): both planes tip to near-vertical, wings edge-on; the left plane's smoke trail detaches from it (gap at 1.58 s); trails stay crossed and one ends in a knot.
- 2.0-3.6 s (not shown): P-51-like planes with yellow cowl and white US-style star-and-bar roundels fill the frame; one dives at the camera.
- 3.6-6.0 s (not shown): smoke loops tie into rings and knots; a tiny prop plane tips nose-down and spirals.

Least bad window of this clip: none for 2.5 s. Only src 0.00-0.40 s is clean and holding it needs slow-motion/freeze (about 5 fps, reads as a stutter). A crop that removes every aircraft (src >= 4.8 s, region below y ~460 of 854, ~2.1x extra zoom, ~4.7x upscale) leaves soft clouds with smoke knots; usable only as a heavily blurred, graded bed under the reunion plate and not recommended.

Recommendation: replace slot 9.
1. Set `SHOT14_MODE = 'fallback'` (already coded): s05 Bombay tram street, src 1.2-3.7, sc 1.4, ox -110. I viewed that crop at 1.2, 2.4, 3.4 and 4.6 s: clean, photoreal, no aircraft, no faces. It is a third use of s05, so to overlap slot 4 (src 0.2-2.7) less, prefer `off: 2.9, rate: 1` (src 2.9-5.4) with the same crop.
2. Alternates, all repeats: s20 src 0.8-3.3 (crowd, sc 1.04); s02 src 1.0-3.5 at sc 1.5 on the orchestra/curtains (face still present); s22 src 3.6-6.0 unflipped.
3. Do not use: new s07 windows (morph from 2.0 s, US roundels 3.2+), s12 src 0.6-1.8, s03 from 3.4 s unmasked.

Slot 9 carries only the reunion plate, the caption pill and the whoosh SFX at 22.45 s, so any clean 2.5 s window works. Swapping also removes a third consecutive aircraft shot (slots 8-9). The AI label stays on screen for all of it. Shot 14 remains a flagged re-roll; the prompts are in `SHOT14-SWAP.md`.

## Resolution in the 23 Dec build (what was done with each RE-ROLL)
- **s14 (slot 9):** no clean 2.5 s window exists, so slot 9 now uses `SHOT14_MODE='fallback'`: the clean s05 tram street (src 1.2-3.7 s, zoom 1.4, shifted crop) with no aircraft. **The clean re-roll is still owed by the creator**; the original is kept as `SHOT14.orig` and the swap steps and prompts are current in `SHOT14-SWAP.md` and in Drive "Love and War" (`LOVE-AND-WAR_reroll-prompts_shot14.md`). The slot is not "fixed": it is a documented stand-in (s05 now appears three times).
- **s12 (slots 5 and 22):** the floating step-down and the face/framing jump at src 0.6-1.7 s are cut out. Both slots now play only the windows the QC rated OK: src 0.0-0.55, 1.7-2.7 and 4.8-5.75 s (`segs` in `site/index.html`, two hard cuts inside the slot). The remaining risk (the dancer's face differs slightly between segments, a possible real-actress resemblance) stays flagged; a true fix is a re-roll of the dance clip (prompt below in Drive file if wanted).
- **s03 (slot 12):** the US star-and-bar roundel (src >= 3.4 s) stays cropped out by the zoom 1.12 + mirror; the entry carries a comment so the crop is not changed.
- **s07:** used only at src 0-1.9 s (rate .7), as QC advised. No clip is used outside its QC-safe window.
- Likeness flags (s02, s12, s15, s17: possible real-actor resemblance, not named) are unchanged: every shot is labelled "AI दृश्य · असली कलाकार नहीं" and no actor name appears on or beside a face.
