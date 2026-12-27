# Avatar explainer pipeline (@nishit.ai layout)

Format evidence: `docs/nishit-avatar-format.md`. Roles: `docs/delegation-plan.md`.

```bash
python3 tools/avatar-explainer/make.py reels/tech/reel-muse-network-v4
```
Stages: check (photo lock, facts) → narration → word timing → avatar ingest (+ Grok packet) → mix → page → render → `verify.json`.

## Setup on a new machine
```bash
bun install
```
```bash
python3 -m venv /root/vv && /root/vv/bin/pip install torch torchaudio omnivoice faster-whisper librosa soundfile
```
`python3` needs numpy and Pillow; `ffmpeg` and Playwright Chromium are required. Another venv: set `OMNI_PY`.

## Manual steps (in order)
1. Qwen fact-check: paste `prompts/qwen_research.md`, save the JSON as `<project>/factpack.json`.
2. Run the command above. It writes `<project>/inputs/grok_audio/` (audio chunks, filled prompts, start frame).
3. Grok: one clip per chunk, saved as `<project>/inputs/grok/grok_avatar_01.mp4`, `_02` ...
4. Run the same command again. All clips or none: a partial set stops the run.

## Project files
| file | what |
|---|---|
| `reel.config.json` | avatar path + sha256, voice, layout, fps, loudness, step cards |
| `script.json` | one group per shot: layout S/F/G, on-screen text, spoken spelling, keywords, fact ids |
| `factpack.json` | facts with sources and tiers |
| `scenes.js` | the graphics for each shot, pure functions of local time |
| `inputs/narration.wav` | optional: your own recording replaces the cloned voice |

## Options
`--stage check|voice|avatar|page` stops early; `--stills 0,3.5` writes review frames; `RETRY=g3` re-rolls one voice take;
`layout.pill=false` gives plain captions; `captions_in_graphic=true` keeps captions on graphic-only shots.

## Topic-specific parts
A new topic needs a new `script.json`, `factpack.json`, `scenes.js` and a different palette. The engine is shared.

## Voice (same rules as the reel sessions)
The voice is set in `reel.config.json` `voice`: `design.instruct` = `male, middle-aged, low pitch, indian accent` (OmniVoice voice design; the accent
classifier rated it Indian, and the young-adult variants and the Adam reference American). The design take is saved as `audio/voice_ref.wav` and every group is cloned from it.
OmniVoice clone, `num_step` 32, speed 1.0 and slower when a take exceeds 3.6 words/s, one take per breath group
(`script.json` `breaths`), takes picked by word coverage and speaker similarity, room tone under the gaps, voice at least 13 dB over music.
`avatar.audio`: `"narration"` keeps that voice and retimes the Grok picture to it; `"clip"` uses the clips' own voice instead.

## Hindi reels and the shared graphics kit (27 Dec 2026)
If a project has no `scenes.js`, `site/kit.js` draws each shot from its storyboard `visual` (hook, stat, thermo, calc, ask, demo, list, chip, cta; optional `logo`, `photo`, `icon`).
`script.json` also takes `say` (spoken Devanagari), `chunks` (one avatar clip each) and `direction` (mood per clip). Real recordings go in `inputs/demo/<id>.mp4`.
Photos: `assets/photos/commons/` with `credits.json`. Covers: `bun tools/avatar-explainer/covers.mjs`. QC: `python3 tools/avatar-explainer/qc.py <project>` writes `qc.json`.

### Presenter clips: green screen and cut-out
Start every Grok clip from `prompts/grok_start_frame_9x16_green.png` (your own photo on chroma green, #00B140). With `"matte": true` in the reel's avatar config, `matte.py` places the presenter on one teal backdrop: green clips are colour-keyed with despill, older non-green clips are cut out with the u2net human model. Results are cached in `inputs/grok_matted/` (not committed; raw clips are listed in `inputs/grok/SOURCES.json`).
With `"audio": "narration"` each clip is retimed against its own narration chunk; the build fails if a clip gets fewer than 3 word anchors. Clips that speak much slower than the narration are sped up to match (see `lip_sync.per_clip[].pace` in verify.json).
