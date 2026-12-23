# Re-roll prompts — Golmaal 5 (Grok image-to-video, 9:16, ultrarealistic, no text/logos/watermark; audio is dropped at assembly)
Status as of the 23 Dec fix round. The semantic clip gate (`qa/semantic-qc/semantic_qc.json`) gave 11 PASS and 1 RE-ROLL. No Google Drive access in this session, so this file is the source of truth: copy it to the Golmaal Drive folder.

## 1. shot05 — car chase (RE-ROLL; no longer used in the cut)
Fault: the blue car is on two wheels / rolled 30-45 degrees at 0-0.9 s, lifts its right wheels from 3.3 s, hovers rolled 45-70 degrees over the grey car at 4.0-4.8 s, and changes from a hatchback to a notchback.
Prompt: "Image-to-video, 9:16 vertical, ultrarealistic, photographic, 6 seconds, handheld-feeling chase camera. Keep the exact blue sedan and beige sedan from the source image. Two ordinary Indian family sedans race side by side down a dry hillside dirt road with a long dust cloud behind them, the beige car slightly in front and nearer to camera, the blue car just behind and wider, both drivers wide-eyed and laughing. IMPORTANT PHYSICS: all four wheels of both cars stay on the ground for the whole clip, both cars stay level and upright (body roll never more than 5 degrees), no jumping, no wheelies, no two-wheel balancing, no flipping, no rolling, no airborne frames. Wheels spin, suspension compresses slightly over bumps, tyres kick up dust and gravel, contact shadows stay under every tyre. Cars keep a constant shape and colour (same blue notchback sedan throughout, never changing model), never intersect, small safe gap between them. Camera tracks alongside at a steady speed with mild vibration. Warm afternoon sun, dry hills behind. No text, no logos, plain blank number plates, no subtitles, no watermark."
A new shot05 would restore a car-chase beat; the cut now uses the jeep (slot 4) and the empty theatre (slot 12) instead.

## 2. shot09 — mystery figure (passes the gate, but its face reads as a generic man; the cut crops the head out)
A back view removes the likeness risk completely and lets the head stay in frame:
"Vertical 9:16, cinematic night, a man in a dark charcoal suit walks DOWN stone mansion steps, seen from behind at hip height, face never visible, hands relaxed at his sides with five fingers each, feet planted on the steps, smooth steady camera tracking down, soft rim light, ultrarealistic, no text, 5 seconds."

## 3. shot01 — hook bike clip (usable only 0-2.5 s; mouths stretch from ~2.2 s, a shop board shows pseudo-Indic glyphs at 4.5-5 s)
"Vertical 9:16, real handheld phone-camera footage, golden-hour Mumbai lane, five Indian men in their 40s laughing and riding on one motorcycle at slow walking pace, the front rider holds the handlebars with both hands, everyone faces the camera with natural smiles, keep every face stable with no warping or stretched mouths, natural skin, no extra fingers, steady light, blurred background with no readable signs, 6 seconds."
Also check shot22 (same scene, usable 3.4-6 s) after a new shot01.

## 4. Optional: more variety (the cut reuses 12 clips over 24 slots)
- Pointing-man living room: "Three Indian men in a living room react to a phone screen with amused surprise, one points at it, natural expressions, steady camera, no face warping, ultrarealistic, 6 seconds."
- Jeep road trip (a mouth distorts at ~19.6 s in slot 7): "Three friends in an open jeep on a misty tea-estate road, laughing, one raises an arm, steady rear camera, faces stable, five fingers per hand, ultrarealistic, 6 seconds."
