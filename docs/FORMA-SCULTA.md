# Forma (now called Sculta): our newer alternative to Blender

Added 28 Dec 2026 at the creator's request. **Status: not yet built or run here.** Everything below comes from the
projects' own READMEs; speed and quality figures are the vendor's and have not been reproduced.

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
2. Command form from the README (not run here):
   ```bash
   npx -y sculta-3d@0.5.1 eval --strict --out part.glb --render part.png part.sculta
   ```
3. Import the GLB into the Blender scene as usual and check scale (`assets/models/tools/load_model.py`).
4. Do not copy its source into this repo (GPL).

## Test before it may replace Blender rendering
Render one existing scene both ways at 1080x1920 on this machine (4 CPU cores, no GPU) and compare seconds per frame,
noise, materials, lighting, depth of field, text handling and frame-to-frame stability. Promote it only if it matches.

## Cautions
Under a month old and already renamed, so expect breaking changes. Published benchmarks were run on Apple Silicon.
