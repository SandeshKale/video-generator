# Kailash reel: re-roll prompts for the single blocker (footage realism, g7 and g8)
Grok Imagine, image-to-video settings used so far: 480p, 9:16, 6 s. Same labelling stays on screen: "AI-जनरेटेड फ़ुटेज · प्रतीकात्मक दृश्य, असली नहीं".

## Replaces shot05 (g7, 28.3-33.9 s): yak fills the frame, no lake visible
"Ultrarealistic vertical video, wide shot of a plain black yak (no decorated harness) standing at the edge of a calm turquoise high-altitude lake on the Tibetan plateau, snow peaks across the water, gentle ripples and a slow cloud shadow crossing the far shore, the whole animal with all four hooves planted in frame, camera slowly pushing in at yak height, no people, no text."

## Replaces shot06 (g8, 33.9-40.5 s): faceless hood-blob pilgrim at large scale
"Ultrarealistic vertical video, wide full-body shot from behind and the side of a Tibetan pilgrim in a brown chuba and fur hat walking a rocky lakeside path with a wooden staff, small white-and-brown dog trotting alongside, snow peaks behind, camera tracking at a distance so the whole figure and both boots stay in frame, no face close-up, no text."

## Optional, lifts Motion/Realism further (from qa/clip-review.md)
- shot01 (hook; the small hut morphs): "Ultrarealistic vertical video, locked-off telephoto shot of Mount Kailash in western Tibet at clear morning: a symmetrical dome-pyramid of dark layered rock with a vertical ice-streaked south face, snow in the vertical crevices, thin cloud sliding slowly across the base, steady slow push-in, natural light, no buildings, no text, no people."
- shot02: "Ultrarealistic vertical video of the north face of Mount Everest above a barren Tibetan valley, strong wind blowing a long snow plume off the summit ridge, clouds racing across, camera slow dolly-in and slight tilt up, crisp daylight, no text, no people."
After new clips arrive: encode to VP9 WebM 540x960 (-g 12) into site/clips/, no page change needed (same file names), re-render, concat, mux audio/final.wav.
