# Clip prompts — Akshaya gold-origin reel
**No generated (Grok) clips are used or required.** Every moving picture is either NASA's public-domain kilonova simulation (SVS 12740) or our own Blender renders (`blender/film.py`: ring, nucleus, earth, coins) plus procedural page canvases. There are no people, so the "painterly faces" realism blocker of the Golmaal reel cannot occur here.

## Optional live-action upgrade (only if you want a human beat; not needed to ship)
If a jeweller-counter beat is wanted for scene 6 instead of the CG coin pour, generate (Grok Imagine, 9:16, 6 s, **no on-screen text, no logos, no faces in close-up, hands only**):
1. `akshaya-hands-gold.mp4` — "Macro cinematic shot, 24 fps, a jeweller's hands in warm shop light slowly sliding a single plain 22-carat gold ring across a dark velvet tray, soft reflections on polished gold, shallow depth of field, steady locked camera, realistic skin and metal, physically correct contact shadows, no text, no logos, no faces."
2. `akshaya-ring-lift.mp4` — "Close locked-off shot of a hand lifting a gold ring from dark velvet toward the camera, ring catches warm light, five fingers anatomically correct, no jewellery brand marks, no text, ultra realistic, slow motion."
Run `scripts/semantic_clip_qc.py` on any clip before it enters the cut; only PASS clips go in.
