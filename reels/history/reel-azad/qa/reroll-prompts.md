# Azad re-roll prompts (kept in sync with Drive AZAD-REROLL-PROMPTS.md)
Not blocking: shot 20 is already replaced in the cut by shot 09 reversed + mirrored (empty path). Re-roll only if you want a dedicated clip.

## A — replace shot 20 (students) with an object shot
Photorealistic video, empty sunlit tree-lined campus path, dappled light shifting on the paving, leaves drifting, a slow dolly forward, no people, no animals, no text, no logos, no weapons, 6 seconds of continuous motion.

## B — end-card backdrop (shot 22), cleaner first 1.7 s (currently trimmed)
Locked single continuous slow dolly forward down the centre aisle of an empty old courtroom toward an empty judge's bench, drifting dust in window light, no cut, no morphing, no people, no text.

Install: re-encode to 1080x1920 VP9 (`scale=1080:1920:flags=lanczos,unsharp=5:5:0.9:3:3:0.4`, crf 34, 24 fps) as site/clips/shotNN.webm, update site/clips.js, re-render and re-mix.

## C — native-resolution re-rolls for the soft 480p clips (courtroom shot 01/03/22, jail cell shot 02, empty bench shot 09)
Reuse each clip's original prompt (GROK-PROMPTS.md in the Drive folder) and append: "native 1080x1920, sharp fine detail, no people, no text, no faces, steady slow dolly."
