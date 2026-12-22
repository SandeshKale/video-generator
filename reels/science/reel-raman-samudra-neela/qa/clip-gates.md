# Raman clip gates (12 clips, 480x854 24fps 6.04s)
Global: no black bars, letterbox or static corner watermark in ANY clip (cropdetect = 480:854:0:0 everywhere, no static rows/cols, corners have temporal motion). No crop needed for 02, 07 or any other clip. Mean abs frame diff 0.5 s apart: all clips moving (min 4.7 in 05 slow pan, others 8-44).

| Shot | Text/logo | Physics/contact | Realism | Motion | Crop | Best window (start s, len) | Avoid | Verdict |
|---|---|---|---|---|---|---|---|---|
| 01 sea | none | fine; foam burst bottom-left 0.5-3.2 s reads as surf | real | sea shimmer + push, diff 13-28 | none | 3.3 (to 6.0) | 0.5-3.2 foam | PASS |
| 02 steamship | none (no name/flag) | hull/deck lean + camera move reads as dolly, smoke drifts correctly, barge ropes ok | convincing sepia photo-motion | diff 22-44 | none | 2.0 (to 6.0) | 0-1.0 funnel cut off left | PASS |
| 03 man at railing | none | prism pinched between fingers ok, railing/sea ok, face never seen | real | diff 14-19 | none | 0.3 | none | PASS |
| 05 prism | none | spectrum fan emerges from prism corner; prism cut at left edge | real macro | slow pan diff 5-7 (genuine but slow) | none | 3.0 | none | PASS |
| 07 lab | FAIL: big letter "F" on large bottle label + other letter labels, handwriting/printed sheets, fan-fold computer printout (anachronistic) | ok | looks 1960s-70s US lab not 1920s | diff 28-42 | none helps (F in frame all 6 s) | - | whole clip | FAIL |
| 09 Raman | none | holds folder 0-4 s, push-in crops it out after ~4.2 s | face stable, blinks 2.1/3.8/5.5 s, no warping; upscaled soft at end | diff 7-17 | none | 0.2 (to 3.6) | 4.5+ (no folder, face fills frame, eyes shut at 5.5) | PASS (real person's likeness, intended) |
| 12 rice | none | grains slide/fall plausibly; a few grains stand on end 1.5-2 s | real macro | diff 8-19 | none | 1.0 (to 4.5) | 5.5+ slows | PASS |
| 14 fish | none | fish glides, little tail beat, mouth fixed open | slightly glossy but good; rays/ripples real | diff 14-17 | none | 1.5 (to 5.0) | 0-1.0 silhouette half out of frame | PASS |
| 15 medal | none, blank | hangs from ring; looks oval/CG-polished | airbrushed-ish | zoom + sway diff 7-12 | none | 0.0 (to 4.0) | 5+ medal fills frame, ribbon gone | PASS (marginal realism) |
| 17 students | none (flask labels blank) | rainbow has a jagged torn notch from ~1.2 s (shadow-like artefact), finger crosses beam ok | real, faces stable (girl grimace ~5 s is expression) | diff 23-37 | none | 0.0 (to 2.8) | 3.0-5.5 notch biggest | PASS (cautious) |
| 20 chai | none | phone held with fingers in real contact, cup grip ok, table phone leaves frame by camera push | real, faces stable | diff 18-33 | none | 0.5 (to 4.0) | 5.0+ phone tilts oddly | PASS |
| 22 sea | none | foam burst 0.8-3.0 | real, but SAME framing/clouds as 01 | push/pull diff 15-42 | none | 3.3 (to 6.0) | 0.8-3.0 foam | PASS (looks like 01) |

## Re-roll prompt for 07
Black-and-white vintage 1920s Indian university science laboratory bench, wooden bench with glass flasks, beakers, a brass Bunsen burner, a wooden test-tube rack and a glass retort on a stand, soft window light, film grain. EVERY label, bottle, notebook and paper is completely blank, plain, with no letters, no digits, no writing, no printed sheets, no computer paper, no fluorescent tubes, no electrical sockets. Slow gentle dolly-in along the bench, steady camera, everything stationary except a faint dust haze. Photorealistic archival footage, vertical 9:16, no text, no watermark.
