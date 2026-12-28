# Forma (now called Sculta): our newer alternative to Blender

Added 28 Dec 2026 at the creator's request; **built and tested here the same day** (results below). Figures elsewhere in
this file that are not in the test section come from the projects' own READMEs.

## What it is
The project released as *Forma* (2 Dec 2026) is now **Sculta** (`github.com/wrong-nebula/sculta`, v0.5.1 on 25 Dec 2026):
a small Rust engine that AI agents drive with a short text language instead of Blender's Python.
It covers Blender's **mesh modelling, booleans and preview renders**, not animation or final rendering.
The same author has separate tools for the other jobs:

| Tool | Job | Licence |
|---|---|---|
| Sculta | modelling, booleans, format conversion (GLB, OBJ, STL, USD, FBX import), studio previews | GPL-3.0-or-later |
| BoneDry | rigging and animation | MIT |
| Jolteon | rendering: CPU path tracer (optional Metal/Vulkan), reads glTF and `.hdr`, aperture depth of field | MIT |
| Hullyeah, RootCause | mesh clean-up; trees and terrain | not checked |

## How we use it
- **Modelling (props, exact-size parts, cut-outs, conversion):** try Sculta first, export GLB, and render in Blender.
  Fall back to Blender if a part comes out wrong.
- **Animation and final frames:** still Blender (standing rule of 19 Nov 2026, `docs/BLENDER-FIRST.md`) until BoneDry
  and Jolteon pass the test below.

## First use
1. Get it only from the official GitHub releases (check the SHA-256) or the npm package `sculta-3d`, and pin the version.
   The README warns about unofficial download sites; forks such as `paperwave/forma` are not the official project.
2. Command form from the README (here the engine was built from source; the npm route was not run):
   ```bash
   npx -y sculta-3d@0.5.1 eval --strict --out part.glb --render part.png part.sculta
   ```
3. Import the GLB into the Blender scene as usual and check scale (`assets/models/tools/load_model.py`).
4. Do not copy its source into this repo (GPL).

## Test on this machine (28 Dec 2026, 4 CPU cores)
Shot: the gold ring from `reel-akshaya-gold-origin` (`blender/film.py ring`), 1080x1920, four frames, same GLB geometry,
HDRI, two area lights, depth of field and camera path. Versions: Sculta 0.5.1, Jolteon 0.1.0, both built from source with cargo.

| Renderer | Seconds per frame | Result |
|---|---|---|
| Blender Cycles, 16 samples | 31 (23-38) | reference; 16 samples looked the same as 32 |
| Jolteon, 16 samples, Intel OIDN 3 denoiser | 24 (18-32) | very close; floor reflection a little fainter |
| Jolteon, 32-64 samples, built-in denoiser | 43-84 | speckled floor reflection that more samples did not remove |

Sculta made the same ring as a watertight mesh with one line, in about 10 ms of its own run time.

To get Jolteon to match:
- Its `sensor` is the frame **width**; for a portrait frame matching Blender's 36 mm height use `sensor=20.25`.
- `denoise="oidn3"` with `JOLTEON_OIDN3_WEIGHTS=<rtvsd_col_alb_nrm_i8.tza>` (from `RenderKit/oidn-weights`, about 1.9 MB).
- `tone="agx"`, `ev=0.5`. Blender's black camera background with HDRI lighting is `env(..., bg_ev=-24)`.
- **Bug in 0.1.0:** `eval --out x.png` above 2 megapixels prints `OK` but writes nothing and exits 1. Add `--exr tmp.exr`.
- Run it with a clean environment (`env -i ...`), as for any new third-party binary.

**Not tested:** frame-to-frame flicker, textured assets, many objects, fog or volumes, rigid-body shots, BoneDry animation.
So Blender stays the default renderer. Jolteon is a candidate for simple product-style shots once a moving clip has been
checked for flicker.

## Cautions
Under a month old and already renamed, so expect breaking changes. The projects' own benchmarks were run on Apple Silicon
and claim far bigger speed gains than we measured.
