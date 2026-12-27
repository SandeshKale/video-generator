# Grok avatar motion + lip-sync

## Prompt (verbatim as supplied by the creator via Muse, 27 Dec 2026). Do not edit; fill only [n/N] and [exact line].
Upload: the green `start_frame_9x16.png` (not the raw photo, see notes) + the narration audio chunk.

```
Use the uploaded photo as the exact identity reference and first frame. Animate ONLY this person: preserve exact face, features, skin tone, hair, age, likeness, zero identity drift - no beautify/slim/age/alter. Presenter framed in BOTTOM HALF of vertical 9:16 (1080x1920): head+shoulders anchored lower half, centred, eyes ~58% of frame height, looking into camera. Background: ONE flat, evenly lit chroma-key GREEN screen (#00B140) filling the whole frame, exactly as in the first frame, for every second of the clip - no gradient, no shadows, no objects/text/captions/logos/graphics anywhere, top half empty green. Keep green light off the face, hair, glasses and clothing; no green reflections; crisp hair edges. Natural performance: accurate lip-sync to provided narration chunk [n/N], spoken line: [exact line]; subtle nods, blinks, eyebrow emphasis, small gestures if hands in frame, calm confident explainer energy. Locked-off camera, no zoom/pan/shake. Photorealistic, sharp face, soft key light, true colours/clothing. Neutral start/end pose (mouth closed, to camera) for invisible stitching.
```

Negative:
```
different person, changed face, identity drift, morphing, beautified, distorted lips, warped hands, text/captions/watermark/logo, props, other people, camera movement, cartoon/CGI, any background other than flat green, black or beige background, background change, green spill on skin or hair, green clothing
```

Workflow: image-to-video talking avatar, 9:16, max resolution, same seed/settings for all chunks; reject and regenerate any chunk with face drift; download as `grok_avatar_01.mp4`, `grok_avatar_02.mp4`, ...

## Input / output contract (what the pipeline does)
| | |
|---|---|
| In | `<project>/inputs/grok_audio/`: `chunk_NN.wav` (48 kHz mono, about 8-10 s, cut only at sentence boundaries), `chunk_NN.prompt.txt` (the prompt above with [n/N] and [line] filled), `start_frame_9x16.png`, `manifest.json` |
| Out | `<project>/inputs/grok/grok_avatar_NN.mp4`, one per chunk, 9:16, no captions or watermark over the face |
| Stitch | each clip is scaled to cover 1080x1920, trimmed to its chunk length (last frame held if short), muted, joined to `site/host.webm` (VP9) |
| Fail | a missing or extra file stops the run and lists what is expected |

## Notes (Claude's, not part of the prompt)
- `user_avatar.jpg` is 2:3 with the face in the upper half, which conflicts with "first frame" + "eyes at 58 %". `start_frame_9x16.png` is the same photo, cut out and placed on a chroma-green 9:16 canvas so the eyes sit at 58 %. Prefer uploading that.
- **Not verified:** whether Grok Imagine accepts an audio file for lip-sync, and its real clip-length limit. If it only takes the spoken line and generates its own voice, set `"audio": "clip"` under `avatar` in `reel.config.json`; the pipeline then takes narration and captions from the clips.
- Identity check is manual: compare a few frames of each clip with the photo before dropping it in.
- Label the finished reel as AI avatar in the caption.

## What Grok actually did (27 Dec 2026, four clips)
It spoke the right words in **its own voice**, not the uploaded audio. The reel sessions' voice (the creator's OmniVoice clone) is required,
so set `avatar.audio` to `"narration"`: our narration is the soundtrack and each clip's picture is retimed word by word to match it.
Framing came back with eyes near 70 % of frame height (not 58 %), so full-screen captions sit above the head.
