# Clips owed for the final build (none exist yet: this build uses proxy graphics) — 24 Dec 2026

The final reel needs real video (AI image-to-video, as on Dandi). Generate the 8 clips below (Grok Imagine, 9:16, 6 s). Prompts and the global period-accuracy constraints are in `script.md` (A1 to A8). Order of value for traction: **A5 (jail gate at dusk), A3 (parade, five step forward), A1 (cartridge macro), A6 (riders on the road)**, then A2, A4, A7, A8.

## Swap steps (per clip)
1. Save as `src/aNN.mp4` (e.g. `src/a5.mp4`); drop the audio track.
2. Run the semantic gate first: `python3 scripts/semantic_clip_qc.py <folder> --out <out>` (prepare), look at the contact sheets (start/mid/end + fastest second), answer the seven checklist items per clip, re-run with `--review`. **Only PASS windows may enter assembly.** Also check the period list: no modern clothes, no concrete/poles/wires/vehicles, no text, correct hands/feet, contact shadows.
3. Prep for the page: `ffmpeg -i src/aNN.mp4 -vf "fps=30,scale=1080:1920:flags=lanczos" -c:v libvpx-vp9 -crf 32 -b:v 0 -an site/v/aNN.webm` (frame repeat, no blending).
4. In `site/index.html` add a `place({f:'aNN', at:<scene start>, off:<window start>, rate:1})` layer under the matching scene's cards, hide that scene's proxy canvas art (`drawFx` block) and set the top tag to "AI-ANIMATED STAND-IN FOOTAGE · NOT THE REAL PLACES" (replace "PROXY GRAPHIC · REAL FOOTAGE TO COME").
5. Keep the cards off faces and torsos (cards sit at y 300-490 or 1000-1250; frame the subject between), re-run `tools/text-audit.mjs`, re-render only the affected slices (`tools/render_all.sh` is 4 slices), `tools/splice.sh`, then the gates (loudness, motion gate, earshot, decode).

## What each proxy scene stands in for
| Scene | Time | Proxy now | Clip that replaces it |
|---|---|---|---|
| 1 hook | 0-4 s | 3D paper cartridge | A1 (macro of a real-looking paper cartridge turning in a hand) |
| 2 bite | 4-9 s | 3D tip tears off | A2 |
| 3 rumour | 9-13 s | RUMOUR card + stamp | none needed (card only) |
| 4 parade | 13-19 s | 90-dot formation | A3 |
| 5 sentence | 19-25 s | dots grey, chain, bars | A4 |
| 6 breakout | 25-31 s | gate panels + red dots | A5 |
| 7 road | 31-38 s | schematic route map | A6 |
| 8 Delhi | 38-44 s | arch + counter | A7 (no likeness of any real person) |
| 9-10 | 44-52 s | rings, timeline cards, embers | A8 (spark) |
