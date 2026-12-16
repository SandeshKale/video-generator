# Clip audit: clips/src (12 clips)

All clips: H.264, 480x854 (9:16), 24 fps, 6.04 s, with an audio stream (drop audio in the edit). Method: 8 frames per clip (tile sheets) viewed; bottom strip of 4 clips checked at 1:1 for watermarks (none found). No visible text, logos, digits or watermarks in any clip. Audited by eye on frames only; motion judged from the tiles, not optical flow.

| Clip | (a) Realism | (b) Physics/contact | (c) Motion | (d) Text/logo | Verdict | Biggest defect |
|---|---|---|---|---|---|---|
| shot01 | PASS | PASS (moon rises, plausible size and colour) | PASS | none | PASS | Moon slightly large for telephoto, acceptable |
| shot02 | FAIL | FAIL (moon spans the whole frame width, composite look, no haze at its lower edge) | PASS | none | FAIL | Moon is cartoonishly huge and looks pasted over the skyline |
| shot03 | FAIL | FAIL (kids' hands and faces shift between frames, plastic AI skin) | PASS | none | FAIL | Faces and hands read as AI/CGI, not camera footage |
| shot05 | PASS | PASS (coin pinched between thumb and finger; frame 1 shows a small gap) | PASS | none | PASS | Coin contact is loose in the first frames; faint bokeh dot grid |
| shot07 | PASS | PASS | PASS (slow tilt, moon drifts) | none | PASS | Moon is small in frame (use a crop/scale in the edit) |
| shot09 | PASS | PASS for the first ~4 s | PASS | none | PASS (trim) | Sepia tint; the pull-back at the end shows a shaded right limb that reads as a gibbous moon, so cut at ~4 s |
| shot12 | PASS | PASS (clouds pass in front of the moon, trees consistent) | PASS | none | PASS | Moon is slightly sharper and brighter than the scene exposure |
| shot14 | FAIL | FAIL (the "moon" is a blown-out white disc with an orange halo and no craters, it reads as a lamp or sun; the glitter path starts below a dark gap, away from the source) | FAIL (frames are almost identical, only the ripple moves; no push-in) | none | FAIL | Moon has no surface detail and the reflection does not connect to it |
| shot15 | FAIL | FAIL (the "thali" is a hollow metal ring, not a plate; the moon fills the opening and grows beyond the rim) | PASS | none | FAIL | Object is not a thali: it is an annulus with the moon visible through the hole |
| shot17 | FAIL | FAIL (white, overexposed moon looks stickered on, sharp edge, clipped at the right edge; clouds never pass in front of it) | PASS | none | FAIL | Moon is a composite over clouds, overexposed with no cloud occlusion |
| shot20 | FAIL | FAIL (left man's face and arm shift, pointing arm drops and the hand morphs, glossy AI faces; phone held as a selfie, not toward him) | PASS | none | FAIL | Face and limb morphing, AI look |
| shot22 | PASS | PASS (chimneys occlude the lower moon edge correctly) | PASS (push-in then pull-back) | none | PASS | Moon grows about 3x relative to the buildings, slightly over the top |

## FAIL clips
shot02, shot03, shot14, shot15, shot17, shot20 (6 of 12). PASS: shot01, 05, 07, 09 (trim to ~4 s), 12, 22. Shot05 and shot22 are borderline passes.

## Re-roll prompts (image-to-video, 9:16, 6 s, 480p or higher)

**shot02**: Photorealistic handheld-free tripod telephoto footage, vertical 9:16, of a full moon rising orange just above a distant city skyline at dusk, the moon only about one fifth of the frame width as a real 400 mm lens would show it, thin atmospheric haze blurring its lower edge where it meets the rooftops, a few tree branches silhouetted at the frame edge, very slow locked-off push-in. Natural camera noise, no text, no logos, no speech.

**shot03**: Photorealistic documentary footage, vertical 9:16, of an Indian family of four (parents and two children) seen from behind and from the side on a flat rooftop at night, faces mostly in shadow and turned toward a bright full moon that appears at a natural small size in the upper sky, one warm bulb on a wire for practical light, hands resting still at their sides or on the parapet, slow gentle push-in on a gimbal, shallow depth of field, natural skin texture and film grain. No text, no logos, no speech.

**shot14**: Photorealistic night footage, vertical 9:16, of a bright full moon with visible craters and dark maria sitting low over a calm dark sea, thin clouds drifting across it, a long shimmering silver reflection path running unbroken from the horizon straight down toward the camera, small ripples moving across the water, slow steady push-in on a tripod with a telephoto lens, natural exposure with no blown-out highlights. No text, no logos, no speech.

**shot15**: Photorealistic footage, vertical 9:16, of a hand holding up a plain round steel plate (a solid dish with a flat bottom and raised rim, seen at a slight angle so its inner surface is visible) against a dark blue twilight sky, a small bright full moon visible behind and just above the plate's rim, fingers wrapped under the plate's edge touching the metal, slow push-in with the camera slowly moving forward, natural handheld micro-motion, realistic reflections on the steel. No text, no logos, no speech.

**shot17**: Photorealistic telephoto footage, vertical 9:16, of a full moon, natural pale cream colour and exposed so craters stay visible, partly hidden then revealed by drifting orange and pink dusk clouds that pass in front of it, deep blue sky above, moon fully inside the frame with space around it, very slow push-in, soft cloud edges overlapping the moon's limb. No text, no logos, no speech.

**shot20**: Photorealistic handheld footage, vertical 9:16, of two young Indian men standing on a flat rooftop at night in medium shot, one looking up with his arm held steady and pointing at a distant bright full moon, the other holding his phone up toward the sky with both hands, string lights glowing behind them, calm minimal movement, natural skin and hair texture, faces slightly in profile, slow gimbal push-in, shallow depth of field. Phone screen dark, no text, no logos, no speech.
