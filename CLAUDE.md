# CLAUDE.md

Guidance for Claude (or any agent) working in this repository. This repo
generates Instagram-Reel-style vertical (1080×1920, 9:16) MP4 videos from
self-contained HTML animations, rendered deterministically with headless
Chromium + ffmpeg. Read this before creating or editing a reel.

## Core render contract (read this first)

Every reel — whether a plain `.html` file or a bundled app — must expose
exactly two globals once its DOM/state is ready:

```js
window.__reelDurationSec = <number>;   // total video length, seconds
window.__seek = function(t) { ... };   // renders the EXACT visual state at time t
```

`scripts/render.mjs` is the only thing that ever calls `__seek`. It:

1. Loads the source (`file://` for a single HTML file, or a local
   `http://127.0.0.1` static server for a directory source — see
   "Directory sources" below).
2. Reads `window.__reelDurationSec`.
3. For `i` from `0` to `round(duration * 60)`:
   - calls `page.evaluate(t => window.__seek(t), i / 60)`
   - screenshots the page to `frame-000123.png`
4. Encodes the PNG sequence with ffmpeg:
   `libx264, yuv420p, preset medium, crf 18, 60fps, +faststart`.

**`__seek(t)` must be a pure function of `t`.** No `setTimeout`, no
`requestAnimationFrame` loops, no CSS `@keyframes`/`transition` driven by the
browser's own clock, no mutable counters that accumulate across calls. The
render loop calls `__seek` at fixed 1/60s virtual-time steps, but each
`page.screenshot()` takes a *variable* amount of real wall-clock time — any
animation not explicitly parameterized by the `t` argument will drift out of
sync and look jittery/wrong-speed in the final video. This is the single
most important invariant in this codebase; violating it is the most common
way a render looks broken despite "working" when eyeballed live in a
browser.

If you want to reuse one of the pre-vendored CSS/SMIL animation packs under
`assets/animations/` (which are all real-time-clock by default), the fix is
to pause it and set a negative `animation-delay` equal to `-t` inside
`__seek`:

```css
.loader { animation-play-state: paused; }
```
```js
window.__seek = function(t) {
  el.style.animationDelay = `-${t}s`;
};
```

Full detail and the reasoning behind it is in `assets/ATTRIBUTION.md` under
"Using `animations/*` with the render pipeline".

**MANDATORY GATE before any assembly (user, 23 Dec 2026): every video clip must have a PASS from `scripts/semantic_clip_qc.py` before it goes into a reel, GIF or video. See "STANDING RULE — semantic clip QC" at the end of this file and `docs/SEMANTIC-CLIP-QC.md`.**

## Every reel needs its own visual identity — hard, non-negotiable rule

`reel-openai-loop-method` was first built by copying
`reels/tech/reel-anthropic-rundown-ios/build.mjs` as a template and only swapping the
script content — same dot-grid/hatch texture, same streamline gutters, same
card style, same color wash, same `prototypes/reel-app/src/humaaans` character. This
was called out explicitly and strongly: reusing a prior reel's palette,
background texture, component language, or character is not acceptable,
even when the underlying layout mechanics (safe-zone, band system, GSAP
entrances) are legitimately worth reusing. **Every new reel needs a
genuinely distinct design system**, decided before writing any scene markup:

- **Color palette** — pick new accent colors; don't default to whatever the
  last reel used. `reel-anthropic-rundown-ios` is green/blue/amber on navy;
  `reel-openai-loop-method` is cyan/magenta on near-black. The next reel
  needs a third combination, not a variation on either.
- **Background texture/motion language** — the *kind* of background motion
  should differ, not just its color. Rundown-ios uses a drifting dot-grid +
  diagonal hatch; loop-method uses a graph-paper grid + horizontal scanline
  sweep + vertical data-readout gutters (replacing dots entirely). Pick a
  texture metaphor that fits the new reel's topic.
- **Component language** — rundown-ios uses rounded-rect cards and pill
  chips; loop-method uses angular clip-corner panels and monospace
  bracket-tags. Don't reuse one reel's card/chip shape verbatim in the next.
- **Typography** — see "Typography" below; pick a display font suited to
  the new reel, don't reflexively reach for whatever the last reel used.
- **Characters** — see "Character variety" below; never reuse the exact
  same humaaans pose (or, ideally, the same pose+colors) across reels, and
  don't reuse the same pose twice *within* one reel either.

**Practical workflow**: before building all of a new reel's scenes, mock up
2-3 representative scenes in the proposed new visual system (a small
throwaway `mockup.mjs` + static HTML, screenshotted with Playwright) and
get them approved before committing to the full build — this is what
avoided a wasted full rebuild when the first loop-method attempt reused
rundown-ios's system. Delete the mockup files once the full build
supersedes them (don't leave stale mockup HTML/scripts committed).

The one thing that *should* carry over between reels unchanged is the
**mechanics**, not the look: the `window.__seek(t)` contract, the safe-zone
box, the GSAP-scrubbed entrance pattern, the signal-bridge-style
gap-filling requirement (see "Layout system" below), and the typography
*rules* (contrast, shadow, letter-spacing scale) — just applied through
each reel's own distinct palette/fonts/components.

## Repository map

```
video-generator/
├── reels/                    Vertical 1080×1920 Instagram reels, one folder per reel, by category
│   ├── tech/                  AI / tech news and tutorials (reel-ai-*, reel-openai-*, reel-claude-*, ...)
│   ├── science/               Science channel (reel-01-your-voice, reel-02-cells, reel-03-bacteria, plan-first-10.md)
│   └── wellness-productivity/ Hack Zone series (psychology, wellness, productivity hacks)
├── gifs/                     LinkedIn GIFs (gifs/tech/gif-*), plus gifs/research/ topic deep dives
├── videos/                   Landscape 1920×1080 long-form videos (videos/tech/video-*)
├── posts/                    Text/image post briefs (posts/tech/linkedin-*)
├── prototypes/               reel-app (React/Vite POC), reel-motion-showreel-demo, proto-2d-puppet
├── tools/                    Small apps (tools/post-runway: posting tracker + SQL)
├── docs/                     Reference notes (MOTION-*, ANIMATION-RESOURCES, OPUS-VIDEOS, DESIGN-POLISH, AVATAR-PROMPT-TEMPLATE)
├── scripts/                  render.mjs (generic renderer), static-server.mjs, ig_insights.py, checkers
├── assets/                   Curated third-party icon/illustration/logo/photo/animation/font library (see assets/ATTRIBUTION.md)
│   ├── models/               196 CC0 .glb props (city, streets, vehicles, shelving, kitchen, server rack, phone, tower…) + loader/preview tools — see assets/models/README.md
│   ├── ui-kit/               generic app-UI screens (SVG/PNG, 2 themes) for phone screens/insets
│   ├── animations/hud-parts/ t-driven geofence/grid-cell/ray-cast/bar-chart/glow-card SVG parts
│   ├── animations/caption-rig/ word-by-word highlighted captions (yellow chip + keyword tints), pure function of t
│   └── space/                NASA/ESO/Hubble imagery, Black/Blue Marble Earth maps, star maps, black-hole loops + a Blender Earth (assets/space/README.md has the credit lines)
├── insights/                 Instagram performance data, reports, caption/hashtag templates
├── account/                  Account (@sandesh_explains) setup material and profile images
├── package.json / bun.lock   Root deps (Bun-managed): playwright, gsap
├── README.md                 User-facing overview and quick start
└── CLAUDE.md                 This file
```

**Where new work goes (standing rule, user instruction Oct 2026):**
- A new reel → `reels/<category>/reel-<slug>/` where category is `tech`, `science` or `wellness-productivity` (create a new category folder only if none fits and say so).
- A new LinkedIn GIF → `gifs/<category>/gif-<slug>/`; a landscape long-form video → `videos/<category>/video-<slug>/`; a text/image post → `posts/<category>/`.
- Experiments that are not a shipped content type → `prototypes/`; shared reference notes → `docs/`.
- Folders sit **three levels below the repo root** (`reels/<cat>/<name>/`), so a reel's own `build.mjs` reaches the shared library with `../../../assets`, `../../../scripts` and `../../../prototypes/reel-app/public/profile.jpg` (gifs/videos are also three deep; `site/` sub-folders add one more `../`). Note: older sections below still say `../assets`/`reel-x/` for brevity — read them as relative to the new location.
- Old names in this file that look like `reel-foo/` are folder names under `reels/<category>/`.

## STANDING RULE — git identity (user instruction, Oct 2026)
All commits are authored as **Sandesh Kale <kale.sd111@gmail.com>** (`git config user.name "Sandesh Kale"`, `git config user.email kale.sd111@gmail.com` in every new clone/session before committing). Keep the Claude co-author trailer lines as configured by the session.

**Runtime/package manager: Bun**, not Node/npm. `bun install` resolves
`package.json` against the committed `bun.lock` (a human-readable text
lockfile — diff and commit it like any other source file, unlike npm's
`package-lock.json`); every script in this repo (`render.mjs`,
`static-server.mjs`, every reel's `build.mjs`/`cover-build.mjs`) is run
with `bun <script>` instead of `node <script>`. This is a drop-in swap —
none of these scripts use anything beyond standard `node:fs`/`node:path`/
`node:http`/`node:child_process` APIs, which Bun implements natively, so
no source changes were needed to move off Node. `prototypes/reel-app/` (the Vite
POC) is likewise installed and built with `bun install` / `bun run
build`; Vite's own CLI is unchanged, only the package manager invoking it
is different.

**Playwright's Chromium download must stay version-pinned.** This repo
pins `playwright` to an exact version (not a caret range) in
`package.json` precisely so `bun install` resolves to the same
`playwright-core` build whose expected Chromium revision matches whatever
build is already sitting in `PLAYWRIGHT_BROWSERS_PATH` — letting the
version float can silently resolve to a newer `playwright-core` that
expects a Chromium revision nobody has downloaded yet, which fails at
render time with a confusing "executable doesn't exist" error rather than
an install-time one. If you ever bump the `playwright` version
intentionally, re-run `npx/bunx playwright install chromium` (or confirm
the environment's pre-provisioned browser cache covers the new revision)
before trusting a render.

## `scripts/render.mjs`

```
bun scripts/render.mjs <source.html|dist-dir> <output.mp4> [scale]
```

- **Source resolution**: `stat()`s the source path. If it's a directory
  (e.g. a Vite `dist/` build), spins up `scripts/static-server.mjs` and
  loads `index.html` over `http://127.0.0.1:<port>/`. If it's a file, loads
  it directly via `pathToFileURL(...)` (`file://`).
  - **Why directories need a server**: Chromium enforces CORS on
    `type="module"` `<script>` tags even when loaded over `file://`. Vite's
    build output always uses `type="module"` entry scripts, so a bare
    `file://` load of `dist/index.html` silently fails to run any JS. Plain
    hand-written reel HTML files use classic (non-module) `<script>` tags
    and load fine over `file://` directly — no server needed for those.
- **Canvas size**: source documents are always authored at a fixed CSS size
  of 1080×1920 (9:16 vertical). `deviceScaleFactor` (the optional `scale`
  arg, default `1`) determines the actual pixel output:
  - `1` (default) → 1080×1920, native Full HD.
  - `2` → 2160×3840, 4K UHD.
  - Both are captured at native pixel density — never upscaled.
  - **Always render at Full HD (scale 1) — never 4K (scale 2) — standing
    instruction.** 4K capture is dramatically slower in this repo's
    typical execution environment: a 58s reel measured ~20 frames/min at
    scale 2 (headless Chromium falls back to a software/swiftshader GL
    renderer there, and compositing cost scales with pixel count), a
    ~3 hour projected render, versus ~4 frames/sec at scale 1, under 15
    minutes for the same reel. Full HD is also plenty of resolution for
    an Instagram Reels upload. Don't pass `2` unless a human explicitly
    asks for a 4K render for a specific reason.
- **Frame rate**: hardcoded to 60fps. Total frame count = `round(duration *
  60)`, duration read from `window.__reelDurationSec` on the loaded page.
- **Encoding**: `ffmpeg -framerate 60 -i frame-%06d.png -c:v libx264 -pix_fmt
  yuv420p -preset medium -crf 18 -r 60 -movflags +faststart <output>`.
  CRF 18 is visually near-lossless but produces large files (a 60s Full HD
  render can be 30MB+). If a render needs to be smaller (e.g. to fit a
  platform's upload size limit), re-encode the already-produced MP4 at a
  higher CRF rather than re-running the full Chromium capture pass — it's
  much faster and the frame content is identical:
  ```bash
  ffmpeg -y -i big.mp4 -c:v libx264 -preset medium -crf 23 \
    -pix_fmt yuv420p -movflags +faststart smaller.mp4
  ```
  This is a lossy re-encode of an already-lossy file — fine for delivery,
  but if a *pristine* smaller file is ever needed, re-render from the PNG
  frames at the target CRF directly instead.

## Two authoring patterns used in this repo

### 1. Plain self-contained HTML (`reel-anthropic-opus-5-5*/reel.html`)

A single `.html` file with inline `<style>` and `<script>`. Scenes are
`<div class="scene" id="sceneN">` elements shown/hidden by a `SCENES` array
of `{start, duration, el}` entries; `window.__seek(t)` finds the active
scene(s) for `t`, toggles `display`, and calls a per-scene render routine
that sets `opacity`/`transform` on child elements based on local elapsed
time within the scene. `reels/tech/reel-anthropic-opus-5-5/reel.html.tmpl` shows the
templated form (`{{PROFILE_PIC_B64}}` substitution) used to generate a
variant with a different profile picture.

### 2. Generated HTML via a Node build script (`reels/tech/reel-anthropic-rundown-ios/build.mjs`, `reels/tech/reel-openai-loop-method/build.mjs`)

This is now the standard pattern for a new reel — two live examples exist
(`reel-anthropic-rundown-ios` and `reel-openai-loop-method`), each with its
own fully distinct visual system built on the same underlying `build.mjs`
structure (see "Every reel needs its own visual identity" above). Used
when a reel needs many real icons/logos/illustrations pulled from
`assets/` rather than a handful of hand-copied inline SVGs — keeps the
curated asset folder as the single source of truth instead of risking drift
from copy-pasted SVG markup. **`reel.html` in this folder is a generated
artifact — never hand-edit it.** Edit `build.mjs` and regenerate:

```bash
cd reels/tech/reel-anthropic-rundown-ios && bun build.mjs
```

Key pieces of `build.mjs`:

- **Asset-reading helpers** (read real files out of `../assets/`, never
  hand-copied):
  - `tablerIcon(name)` — extracts `<path.../>` from a tabler-icons SVG,
    wraps it in a `viewBox="0 0 24 24" fill="none" stroke="currentColor"`
    outline-icon shell.
  - `brandLogo(path)` — for solid-black-fill brand marks (Apple, OpenAI):
    strips the hardcoded `fill="#000000"` and sets `fill="currentColor"` on
    the wrapping `<svg>` so the logo's color can be controlled via CSS.
  - `brandLogoAsIs(path)` — keeps original fill colors untouched. Needed for
    logos like Notion's, which layer a white background-square path under a
    black mark path — recoloring via `currentColor` makes the mark invisible
    against its own (also recolored) white square.
  - `flowbiteIllustration(name)` — keeps full multi-color illustration SVGs
    as-is.
  - `humaaansPart(relPath)` — the older pattern: converts a single humaaans
    body-part file (authored as a React/JSX component with embedded SVG
    path data) to plain static SVG, regex-replacing JSX-cased attributes
    (`strokeWidth={1}` → `stroke-width="1"`, `fillRule="evenodd"` →
    `fill-rule="evenodd"`), then manually stitches head+torso+bottom
    together with hardcoded `translate()` offsets. **Prefer `humaaansFull()`
    for new reels** (see "Character variety (humaaans)" below) — it works
    on full pre-composed poses with resolvable color props instead of
    manually-positioned parts, and gives access to 24 poses instead of one.
    `humaaansPart`/the single curated `prototypes/reel-app/src/humaaans` figure are
    kept only because `reel-anthropic-rundown-ios` still depends on them;
    don't extend that pattern further.
    strips the component wrapper.
- **`buildHtml({...})`** — the template-literal function that emits the full
  HTML document: CSS (`<style>`), scene markup (10 scenes), and the
  `<script>` block containing the `SCENES` array and `window.__seek`.
- **Entrance-animation helpers** (defined inside the generated `<script>`,
  all driven by an eased progress value `e ∈ [0,1]` computed from `t`, and
  built on **GSAP** — `assets/animations/gsap/gsap.min.js`, vendored core
  build, loaded via a plain `<script src="../assets/animations/gsap/gsap.min.js">`
  tag so it works over `file://`):
  - `scrubTl(el, cacheKey, buildTl, e)` — the shared primitive. Builds a
    `gsap.timeline({ paused: true })` once per element (memoized on the
    element via a `WeakMap`, keyed by `cacheKey` so the same element can be
    reused with different params without going stale) and scrubs it with
    `tl.progress(clamp(e, 0, 1))` — **never `tl.play()`**. This keeps every
    entrance a pure function of `e` (and therefore of `t`), same invariant
    as the rest of the render contract, while getting GSAP's tested easing
    curves instead of hand-rolled bounce/back/cubic math.
  - `dropIn(el, e, dropHeight, rotateDeg)` — bounce-drop entrance
    (`ease: 'bounce.out'`), for "falling into place" elements.
  - `tumbleIn(el, e, rotateFromDeg)` — rotate+scale entrance
    (`ease: 'back.out(1.7)'`), slight overshoot, for a "tumbling in" feel.
  - `runIn(el, e, fromX)` — horizontal slide+tilt entrance
    (`ease: 'power2.out'`), for a "running in from the side" feel.
  - Use these instead of the older generic `enter()` helper (still present,
    plain CSS `transform`/`opacity` interpolation, no GSAP) when you want
    more kinetic, less uniform motion — mixing all three across a scene's
    elements is what gives these reels their "tumbling, dropping, running"
    character. `reels/tech/reel-openai-loop-method/build.mjs` has the same three
    helpers verbatim — copy that block into a new reel rather than
    re-deriving it, but keep `enter()`'s plain-CSS fallback for anything
    that doesn't need the extra weight of a GSAP timeline.

## Lottie — for motion-designer-authored animations

`assets/animations/lottie/lottie.min.js` (vendored the same way as GSAP —
see `assets/ATTRIBUTION.md` for the full license/usage note) plays back
After Effects animations exported via the Bodymovin/Lottie plugin. It's
a second, narrower exception to "engines aren't assets": a Lottie export
is a baked keyframe timeline, and `anim.goToAndStop(frame, true)` +
`anim.totalFrames` is a clean match for `window.__seek(t)`, same
principle as GSAP's `tl.progress(e)`.

Use this only when a motion designer hands you an actual `.json`
Bodymovin export to bring in — it's a playback runtime, not a source of
animations; nothing under `assets/animations/lottie/` is itself an
animation to reuse. Reach for GSAP's `dropIn`/`tumbleIn`/`runIn` first
for anything a JS timeline can express — Lottie is worth the extra
weight specifically when a scene needs something only After
Effects can author reasonably (complex character animation, hand-drawn
frame-by-frame work, elaborate masking).

**Two non-obvious things that will break this if skipped** (verified by
hand — the JSON schema is unforgiving about both):

1. **Inline the JSON as `animationData`, never load it via `path`.**
   `path` triggers an XHR fetch, which hangs forever under `file://` —
   the exact same CORS class of bug as Vite's `type="module"` scripts
   (see "Directory sources" below). `build.mjs` should `JSON.parse` the
   exported file at build time and inline the object into the generated
   `<script>`, the same way a profile picture gets inlined as base64
   rather than referenced by URL.
2. **Seek using `e * (anim.totalFrames - 1)`, not `e * anim.totalFrames`.**
   Valid frame indices are `0..totalFrames-1`; asking for frame
   `totalFrames` overshoots by one and lottie-web holds an unexpected
   in-between value at exactly `e = 1` (confirmed by hand-testing a
   scale-keyframe animation — off by one frame produced a visibly wrong
   final value instead of the authored end state).

```js
function lottieSeek(anim, e) {
  if (!anim || !anim.totalFrames) return;
  anim.goToAndStop(clamp(e, 0, 1) * (anim.totalFrames - 1), true);
}
// inside window.__seek(t): lottieSeek(anim, (t - scene.start) / scene.duration);
```

**tsParticles and p5.js were evaluated for generative backgrounds and
deliberately not vendored** — see `assets/ATTRIBUTION.md` for why
(tsParticles is a live physics sim with no deterministic-seek API;
p5.js is safe but not enough of a win over this repo's existing
CSS/SVG-driven textures to justify the dependency weight). Don't reach
for tsParticles for a reel background — it cannot be made to satisfy
the core render contract without patching its internals.

## Video overlays — real footage textures (film grain, light leaks, dust)

`assets/animations/video-overlay/` holds a small set of transparent-mood
texture clips (`light-leak-dust.webm`, `dust-particles.webm`,
`film-grain.webm` — see `assets/ATTRIBUTION.md` for sourcing/license)
sourced from Pixabay and re-encoded to VP9/WebM. This is a fourth,
narrower exception to "engines aren't assets" in the same family as
GSAP/Lottie: a plain HTML `<video>` element's `currentTime` + `seeked`
event is itself a deterministic seek primitive, no different in kind from
`tl.progress(e)` or `anim.goToAndStop(frame, true)`.

```js
function videoSeek(videoEl, t) {
  return new Promise((resolve) => {
    function onSeeked() { videoEl.removeEventListener('seeked', onSeeked); resolve(); }
    videoEl.addEventListener('seeked', onSeeked);
    videoEl.currentTime = t;
  });
}
// inside an async window.__seek(t):
await videoSeek(overlayEl, (localFrame + 0.5) / overlayFps);
```

**Two things that will break this if skipped** (hand-verified with
synthetic frame-numbered test clips before vendoring — see
`assets/ATTRIBUTION.md` for the full verification writeup):

1. **The overlay file must be VP9/WebM, never H.264/MP4.** This repo's
   pinned Playwright Chromium (`headless_shell`) cannot decode H.264 at
   all — `video.error.code` comes back `4`
   (`MEDIA_ERR_SRC_NOT_SUPPORTED`), because open-source Chromium builds
   don't ship the proprietary decoder. Every stock-video site defaults to
   MP4 downloads, so transcode before vendoring:
   `ffmpeg -i in.mp4 -an -c:v libvpx-vp9 -crf 34 -b:v 0 -vf scale=1080:-2
   out.webm` (the scale flag also cuts 4K source footage down to this
   repo's canvas width — no reel needs more).
2. **Seek to the middle of the frame's window, not its exact boundary.**
   `t = (frame + 0.5) / fps`, not `t = frame / fps` — landing exactly on
   a boundary risks an off-by-one from floating-point rounding, the same
   class of bug as Lottie's `totalFrames - 1` fix. Verified correct
   across both a single-keyframe ("long GOP") encode and an
   all-intraframe encode, seeking forward and backward — real video
   seeking through B/P frames decodes precisely, it isn't snapped to
   keyframes.

**Cost worth knowing before overusing this:** ~12ms per seek-and-capture
round-trip in testing. One overlay running for a full 60s/60fps render
adds roughly 45s of render time — fine for a texture on 2-3 scenes, not
something to put on every scene of every reel. `film-grain.webm`
specifically is white with black scratches (a photographed film-damage
texture, not synthetic grain) — composite it with `mix-blend-mode:
multiply` so the white background stays neutral and only the marks
darken what's underneath.

## Scene-to-scene transitions

Hard cuts between scenes work but feel abrupt; a short crossfade reads as
more polished without calling attention to itself. Pattern from
`reels/tech/reel-openai-loop-method/build.mjs`'s `window.__seek`:

- Each scene's visibility window is extended backward by a small
  `TRANS` constant (e.g. `0.32` seconds). For `raw = t - scene.start`:
  - `raw < 0` (still in the pre-roll/overlap with the previous scene):
    opacity eases `0 → 1` and the scene drifts in a small amount
    (`translateY`, ~20px) as `raw` approaches `0`.
  - `raw > duration - TRANS` (approaching the next scene): opacity eases
    `1 → 0` with the same small drift, in the *opposite* direction.
  - Otherwise: fully visible, `scene.render(t)` runs normally.
- This means **two scenes render simultaneously during the overlap
  window** — `.scene` visibility can no longer be a single CSS
  `.active` class toggle; drive `display`/`opacity`/`transform` directly
  via `style.*` in `__seek` instead.
- Skip the fade-out on the very last scene (`i === SCENES.length - 1`) —
  fading the final scene to nothing right before the video ends looks like
  a bug, not a transition.
- **Keep it subtle.** A short opacity+small-drift crossfade, not a wipe,
  zoom, spin, or any transition effect that draws attention to itself —
  explicitly requested as "cool but not over the top." If a transition
  effect is noticeable as an *effect* rather than just a smooth handoff,
  it's too much.

## Character variety (humaaans)

Early reels (`reel-anthropic-rundown-ios`, and the first draft of
`reel-openai-loop-method`) all reused the exact same single humaaans
figure — assembled from `prototypes/reel-app/src/humaaans/{head/Short.jsx,
torso/PointingUp.jsx, bottom/SkinnyJeans.jsx}` — including using it *twice
in the same reel* (hook scene and CTA scene). This was called out
explicitly: reusing one character everywhere reads as templated, not
designed.

**Use `assets/illustrations/humaaans-react/` instead** — 24 full
pre-composed "standing" poses (plus several "sitting" poses), vendored
from the `react-humaaans` npm package (MIT). Unlike the old
`prototypes/reel-app/src/humaaans` set (three separate body-part files manually
stitched together with hardcoded `translate()` offsets), each pose here is
one self-contained file with its own color props already resolved —
`standing/standing-N/StandingN.js`. Extraction pattern (see
`reels/tech/reel-openai-loop-method/build.mjs`'s `humaaansFull()`):

1. Read the pose file's source text.
2. Parse its `defaultProps` block (`skinColor`, `hairColor`, `shoeColor`,
   `coatColor`, `shirtColor`, `pantColor`) via regex — or pass an
   `overrides` object to recolor specific props for a given reel's palette
   (e.g. `{ coatColor: '#0e7c86' }` to tint a character toward a reel's
   accent color).
3. Extract the inner `<svg>...</svg>` markup and substitute every
   `{propName}` JSX interpolation with its resolved hex value, plus the
   couple of `{darken(propName)}` calls (a small hand-rolled HSL-darken
   helper in `build.mjs`, ~10% lightness reduction, replicating what the
   source's `tinycolor2`-based `darken()` does — no need to vendor
   `tinycolor2` itself for one operation).
4. Wrap the result as `<svg viewBox="0 0 380 480">...</svg>` — same
   viewBox the old single-figure set used, so it drops into existing
   sizing/positioning code unchanged.

**Rule going forward**: pick a *different* pose (and consider different
color overrides) for each character appearance, both across reels and
within a single reel if it uses more than one. Never reuse the exact same
`standing-N` pose+color combination twice. `assets/illustrations/humaaans-react/LICENSE.md`
has the full provenance note.

## Motion-showreel styles (intro stings / abstract showreel reels)

`MOTION-SHOWREEL-STYLES.md` (repo root) is a reserve catalog of abstract
motion-graphics styles for a standalone showreel/sting — kinetic
typography, glitch transitions, isometric blueprint, liquid glass,
particle fields, CRT terminal, brutalist type, and more — each with a
concrete `t`-driven CSS/SVG build technique already checked against this
repo's deterministic-seek constraint. `prototypes/reel-motion-showreel-demo/`
(starburst → morphing shape with a live rotation gizmo → wave grid →
closing wordmark, all wrapped in fake-editor HUD chrome) is the approved
feasibility demo/reference implementation for this whole category. Check
the catalog before inventing a new showreel/sting style from scratch.

## Design-polish notes

`DESIGN-POLISH-NOTES.md` (repo root) is a checklist of small, concrete
CSS/SVG techniques for the next reel build — tabular numbers on counters,
the nested-border-radius formula, shadow-based elevation, squircle
corners, icon-morph crossfades, and an asymmetric (faster/quieter) exit
timing for the scene crossfade. All zero-dependency, all compatible with
the deterministic `window.__seek(t)` contract. Skim it when polishing a
new reel's component details.

## Scene eyebrow/tag copy must be content-specific, never a generic reused label

`// STAT CALLOUT` was copy-pasted verbatim as a scene-9 eyebrow across
**four separate reels** (`reel-anthropic-bio-lab`, `reel-claude-price-war`,
`reel-meta-muse-takeover`, `reel-openai-pro-max`) before this was caught —
a scene-type label standing in for what should have been a line specific
to that scene's actual number (e.g. bio-lab's "26% of Anthropic's own AI
R&D led by Claude" got the same tag as price-war's "22% of a monthly
budget" and muse-takeover's "5:1 giants joined vs. blocked" — three
unrelated stats, one interchangeable label). The eyebrow/mono-label tag
above a headline or stat should read like a caption written for *that*
number, not a category name for the slot it fills — compare the fix
(`// THE HANDOFF`, `// THE REAL COST`, `// THE SCOREBOARD`, `// THE NEW
CEILING` — one per reel's actual stat) against the generic version. This
generalizes past just the stat scene: any `// EYEBROW` tag in a new
reel's `build.mjs` should be written fresh for its own scene's content,
never reused from a previous reel's structurally-similar scene, and
worth a quick grep across a new reel's own scenes for accidental
duplicates before considering it done.

## Creative benchmark — what made the strongest reels actually work

`reel-openai-pro-max` ("$500/Month"), `reel-claude-price-war`, and
`reel-openai-loop-method` are this repo's high bar — explicitly named by
the user as the standard to clear. `reel-ai-roast-me` was explicitly
called out as falling short ("low on creativity and frames are too
empty") even after a density pass added more cards/chips to it. Comparing
them side by side, the gap isn't card count — it's *what kind* of visual
each scene builds. This section is a checklist to apply to the next
reel's script/mockup, not a note to go rebuild roast-me.

**The actual differences, concretely:**

- **Real, specific numbers everywhere, not one stat plus vague sentences.**
  Price-war's scenes cite exact prices (`$0.10 / $0.50`, `$2 / $10`),
  exact percentages (`22% weekly limit`), exact durations (`4 hours`),
  named benchmarks (`beats Fable 5.1`) — nearly every scene carries 2-4
  concrete data points, not one headline claim restated in different
  words. Roast-me had exactly one real number (310,000+) and filled the
  rest with abstract restatement ("no relationship on the line," "it's
  not reading you"). Before scripting a new reel, list out every hard
  number/fact available on the topic and make sure most scenes anchor to
  one, the way a real news segment would.
- **A bespoke, literal data-visualization centerpiece per key beat — not
  a reusable card with a new sentence in it.** This is the single biggest
  gap. Compare:
  - `reel-openai-pro-max`'s `priceTag()` ladder (scene 3): four pricing
    tiers stacked with escalating visual weight so the *jump* from $200
    to $500 is something you see, not just read.
  - `reel-claude-price-war`'s `ticket` component (`.ticket` + `.stamp`):
    a dashed-border receipt card with multiple `label → value` rows and a
    rotated rubber-stamp verdict (`-50%`, `4 HOURS`, `WINNING`) punched
    in the corner — used differently in every scene it appears in because
    each scene's *data* differs, not just its wrapper text.
  - `reel-openai-loop-method`'s scene 6: a **live circular progress
    ring** (SVG `stroke-dasharray`/`stroke-dashoffset`, t-driven) with a
    counting number in the center (`1` → `2` → `3`) synced to a `LOOP 1/3`
    label, plus an actual **icon → arrow → icon → arrow → icon** flow row
    showing a real process pipeline. This reads as "designed motion
    graphics," not "a styled div."
  A reusable card component (this reel's scorch-card, price-war's
  ticket, whatever) is fine as connective tissue between scenes, but at
  least 2-4 scenes per reel need something built specifically for that
  scene's data — a ladder, a ring, a stamped receipt, a ticker — that
  would look wrong or empty in any other scene.
- **Head-to-head / comparison visual language when the topic has two
  sides.** Price-war puts real OpenAI and Anthropic logos side by side
  with explicit win/lose color coding (`.brand-badge.win` /
  `.brand-badge.lose`) rather than describing the comparison in prose.
  If a topic has a rival, a before/after, or a such-vs-such shape, show
  both sides as objects on screen, not as two sentences.
- **Explicit narrative scaffolding via a numbered step tracker.**
  `checkpointHead(current, total, id)` (price-war) and `stepHead(current,
  total, id)` (loop-method) render a small `CHECKPOINT 2/5` /
  `STEP 4/5` readout with a dot-progress row, so the viewer always knows
  where they are in the story. Any reel with a sequence (steps, stages,
  checkpoints) should make that sequence visible on screen, not just
  implicit in the voiceover-style copy.
- **A persistent scrolling ticker-tape marquee for a data-heavy topic.**
  Price-war runs two full-width marquees (top and bottom gutters,
  `.ticker-top`/`.ticker-bottom`) scrolling real headline fragments and
  numbers (`SOL -50%`, `OPUS 5.5 BENCHMARK LEADER`, `22% BUDGET`) on a
  continuous loop for the *entire* reel — ambient reinforcement of the
  story's data density, and it doubles as gutter-filling texture. Worth
  reaching for specifically on a numbers-heavy topic (pricing, market,
  benchmarks) — not a fit for every reel's tone.
- **A real quote with real attribution.** Price-war's scene 7 is a bare
  quote (`"My go-to agent changed to Claude Code with this release." —
  Ben's Bites, this week`) — no card, no chip, just large type and a
  named source. It reads as reported fact, which is a different kind of
  credible than a stylized card making the same claim anonymously. Use
  a real, findable quote when the research turns one up, attributed by
  name.

**Practical takeaway for scripting the next reel**: after drafting the
10-scene script, go back through it and ask *"what is the one object I
could put on screen that makes this scene's specific claim visually
obvious, using this topic's own real numbers?"* for every scene — not
"which existing component do I drop this text into." If the honest
answer is "just a headline and a supporting sentence," that scene needs
either a sharper fact to hang it on or to be merged with a neighbor.

### Banned: an eyebrow tag that names the storytelling beat instead of the story

Caught on `reel-openai-dots-vs-grok`'s mockup — a scene's eyebrow read
`// THE REVEAL`. That's the *scriptwriting* label for that beat (the
working title used while outlining "1. Hook, 2. Timeline, 3. The
Reveal, 4. Spec comparison..."), copied straight onto the screen instead
of being replaced with something about the actual story. Flagged
immediately as reading "like a script guideline" — first misdiagnosed
as the supporting sentence beneath it, but the eyebrow itself was the
bug: it announces a narrative device to the viewer ("now I reveal
something to you") rather than naming what the scene is actually
about.

**The distinction, concretely**: `// THE CATCH` (used in prior reels) is
fine — "catch" names a real qualifier *in the story itself* (there's an
actual catch to the price cut, the discount, whatever). `// THE REVEAL`
is not fine — "reveal" names a *storytelling technique being performed
on the viewer*, not a fact about the topic. Same test applies to any
outline-stage label: `// THE TWIST`, `// THE SETUP`, `// THE PAYOFF`,
`// THE HOOK` are all scriptwriting vocabulary and read the same way if
they end up on screen unchanged. Before finalizing a new reel's eyebrow
copy, check every single one against "does this describe the topic, or
does it describe the beat's job in my outline?" — if it's the latter,
replace it with the content-specific version (this reel's fix:
`// THE REVEAL` → `// THE REDIRECT`, naming the actual mechanism
the story is about, not the narrative move the scene makes).

## Cover images

**See `.claude/skills/cover-art/SKILL.md` for the full step-by-step
pattern** (asset reuse, hero-graphic composition ideas, house-style
carryover rules, rendering snippet, and a pre-ship checklist) — invoke it
whenever a reel needs a cover. The summary below is kept for context but
the skill is the authoritative, up-to-date version. **Grid-first rules (3:4 crop, view-count badge, ≤5 words, constant structure) now override the older lockup — read them before designing any cover. The cover's accent/palette always comes from its own reel; there is no fixed brand accent (user decision).**

A reel's Instagram cover/thumbnail should be a **purpose-built design**,
not a screenshot pulled from the middle of the reel. A frame grab was
tried first for `reel-openai-loop-method` and explicitly rejected: "why
pull out a frame from the reel only... be creative." The fix —
`reels/tech/reel-openai-loop-method/cover-build.mjs` — is a small standalone script
(reuses the reel's own icon/logo extraction helpers, duplicated locally
rather than imported, since there's no shared module between reel folders
yet) that composes a dedicated single-frame layout: a custom hero graphic
that doesn't appear anywhere in the reel itself (an orbiting-icon ring
around the brand mark, one icon per step, in this case), a large title
lockup, a one-line subtitle, and a small branding footer. Rendered once
with Playwright (`page.screenshot()` on the standalone `cover.html`, no
`__seek` loop needed since it's a single static composition) to a PNG.

Pattern for a new reel's cover: write a `cover-build.mjs` alongside the
reel's `build.mjs`, reusing that reel's own visual system (colors, fonts,
component shapes) but inventing a genuinely new composition for the
thumbnail — not a scene from the video.

## Layout system — avoiding empty/dead frame regions

This repo has been iterated hard on **not leaving large empty regions of the
1080×1920 frame** (an explicit, repeated user requirement: "85% of the frame
should be filled with components and animations" / "Empty space I still
see"). If you add or edit a scene, apply these patterns:

- **Three-band layout**: each `.scene` is split into `.band` flex children
  (top/mid/bottom) so content spans the full vertical safe area instead of
  clustering in the visual center. `.band-top { flex: 1.25 1 0; }` (tuned
  down from 1.4, which over-inflated icon-only bands into looking *more*
  empty, not less). `.band-tight { flex: 0.62 1 0; }` for bands that hold
  only a short headline and don't need much vertical room.
- **Textured animated background** (`.bg-dots`, `.bg-hatch`, `.bg-glow`) —
  a low-opacity, slowly drifting dot grid + diagonal hatch + soft glow, all
  parameterized by `t` inside `__seek` (never CSS `@keyframes`). Kept at
  `z-index: 0` and low opacity so it reads as texture, not a competing
  foreground element. This replaced an earlier per-scene "large watermark
  icon" approach that the user found visually flat/repetitive.
- **Gutter "streamline" accents** — two vertical dashed lines in the left
  (`left: 64px`) and right (`right: 64px`) gutters, each carrying 3 glowing
  dots (`.stream-dot`, `box-shadow: 0 0 12px 3px currentColor`) that travel
  top-to-bottom on a continuous staggered loop, driven by `t`:
  ```js
  var streamH = 1920 - 150 - 50;
  for (var si = 0; si < 6; si++) {
    var speed = 0.14 + si * 0.015;
    var phase = (t * speed + si / 6) % 1;
    $('sdot' + si).style.top = (phase * streamH) + 'px';
    $('sdot' + si).style.opacity = 0.35 + 0.35 * Math.sin(phase * Math.PI);
  }
  ```
  These fill the otherwise-unused far-left/far-right vertical strips
  without competing with centered foreground content.
- **Card-wrapping sparse content**: a small row of icons/arrows floating
  alone in a large flex band reads as "empty space" even if technically
  non-empty. Wrap such rows in a semi-transparent bordered rounded-rect
  "card" div (matching the app's existing card style) to give them visual
  mass — see `#s7card` / `#s9card` in `reels/tech/reel-anthropic-rundown-ios/build.mjs`
  for the pattern. Prefer this over just increasing flex-basis on the
  containing band — that alone tends to make sparse content look *more*
  isolated, not less.
- **9:16 safe-zone guidance — treat as a hard requirement, not a
  suggestion.** Confirmed with a real on-device screenshot (Instagram Reels
  playback, iPhone 13 Pro Max) of `reel-anthropic-rundown-ios`: a caption
  pill ("Xcode still has to sign it") placed near the bottom of the
  1080×1920 canvas visually collided with Instagram's own UI chrome
  (username, caption text, audio credit) that Instagram overlays on top of
  the video — the app doesn't letterbox around a reel's content, it draws
  its own controls directly over the bottom and right edges of the frame.
  Any reel content placed there will look overlapped/cramped in the actual
  app, even though it renders perfectly clean in isolation (which is why
  this wasn't caught by screenshotting the raw MP4/HTML during
  development — always mentally check final placement against Instagram's
  own chrome, not just the bare frame).
  - **Bottom ~20% (bottom ~384px of the 1920px canvas, i.e. `y > 1536`)**:
    reserve for nothing. No pills, captions, CTAs, or icons should render
    here — this is exactly where Instagram draws the username, caption
    text (2-3 lines), audio attribution, and the progress bar.
  - **Right ~15% (right ~162px of the 1080px canvas, i.e. `x > 918`)**:
    reserve for nothing. This is where Instagram draws its vertical action
    rail (like/comment/share/save/audio-thumbnail icons).
  - **Left and right ~15% can also be physically cropped out of the
    picture, not just covered by UI — confirmed on `reel-anthropic-bio-lab`
    with a real on-device Reels-playback screenshot.** The DNA-helix
    gutters (`left:36px`/`right:36px`, 120px wide) were completely
    invisible in actual playback — not dimmed or overlapped, just entirely
    gone, on *both* the left edge (which has no Instagram UI overlay at
    all) and the right. This is a different mechanism from the action-rail
    finding above: Instagram Reels scales/crops the source video itself to
    fill a device's screen aspect ratio, and on a screen taller/narrower
    than exactly 9:16 (common — most modern phones are closer to 19.5:9 or
    20:9), that crop eats a meaningful slice off *both* left and right
    edges, independent of anything Instagram draws on top. Observed impact
    was severe enough to erase a 120px-wide element starting 36px from the
    edge entirely, meaning the real crop is well beyond the 15px
    action-rail margin — treat **~150-190px from each edge (matching this
    repo's own `.safe` content margin)** as the realistic limit of what
    survives on an arbitrary device, not just the 918px/162px UI-overlay
    boundary. **Practical rule: any decorative edge element (gutters,
    streamline dots, side accents) must be positioned with the same inset
    as the content safe-zone, never anchored near the raw canvas edge —
    "36px from the edge" is not a safe distance even though nothing else
    is drawn on top of it there.** `reel-anthropic-rundown-ios`'s
    `.streamline` gutters (`left:64px`/`right:64px`) have the same latent
    risk and should get the same inward fix whenever that reel is next
    touched.
  - **Top ~7-8% (top ~140px of the 1920px canvas, i.e. `y < 140`)**: also
    reserve for nothing, for two separate reasons that stack: (1) the
    phone's own status bar / notch / Dynamic Island physically covers this
    strip regardless of app, and (2) Instagram draws its own top overlay
    (back caret top-left, camera/create icon top-right) over roughly the
    same band on top of that. The same rundown-ios screenshot showed a
    small circular profile picture placed near the top-right corner —
    right where Instagram's own top-right icon sits — reading as
    cramped/half-obscured rather than as a clean brand mark.
  - **Bias primary text/content toward the upper-middle third** of the
    remaining safe area — it's the zone Instagram never covers regardless
    of caption length or UI state.
  - **Small brand/profile elements need deliberate contrast, not just
    placement.** The same screenshot showed a small (84px) circular profile
    picture that was hard to make out at a glance — it sat close in tone to
    a large pale illustration behind it, so the border/edge that should
    separate it from the background didn't read clearly at real playback
    size/compression (a render viewed as a still frame during development
    looks crisper than the same frame does after Instagram's own
    video-compression pass and at actual on-screen size). When placing a
    profile picture or small brand mark: keep it clear of the top exclusion
    zone above, give it a border/shadow with enough contrast to separate it
    from *any* background content behind it (not just the background it
    happened to be checked against during development), and prefer
    checking it at roughly its real on-screen size rather than only in a
    full-frame screenshot, where small details are easy to misjudge as
    "clear enough."
  - Not yet encoded as an enforced layout primitive (e.g. a CSS
    `.safe-zone` class with `pointer-events`/visual guide, or a lint check
    in `build.mjs`) — until it is, treat this as a manual checklist item on
    every scene: before finalizing a scene's layout, ask "would this element
    survive Instagram's own UI drawn on top of the top ~8%, bottom ~20%,
    and right ~15%, and is every small/brand element still legible at real
    on-screen size against whatever's behind it?" If a future reel keeps
    tripping on this, add that enforced primitive rather than continuing to
    eyeball it.
- **The gap between a headline/step-head band and the content block below
  it is a hard, non-negotiable fill requirement — not a place for a
  decorative glyph.** Confirmed by hand-annotated screenshots (red
  scribbles marking the exact dead zone) across six scenes of the Loop
  Method reel — a single small caret character (`▾`) sitting in that gap
  still reads as empty space, even though technically non-blank. The fix
  that actually worked: a **signal bridge** component —
  `reels/tech/reel-openai-loop-method/build.mjs`'s `.signal-bridge` (`.sig-wire` +
  `.sig-pulse` + `.sig-readout` + `.sig-cursor`, driven by the `sigBridge()`
  JS helper) — a short vertical "data wire" with a traveling glow pulse,
  feeding into a **terminal-style typewriter line that is specific to that
  scene's content** (e.g. `> spinning up 3 reviewer roles...` on the
  review-panel step, `> saving prompt as "loop-method.v1"...` on the save
  step), with a steady blinking cursor once typing finishes. This is the
  pattern to reuse (adapted to each reel's own visual system/theme, not
  copy-pasted verbatim) any time a band-tight-header-then-content layout
  leaves a gap:
  - **It must be content-aware, not generic filler.** Every line is written
    for the specific scene it sits in — restating or extending what that
    scene is about — never a stock phrase reused across scenes. A reader
    should be able to tell which scene they're on from the readout line
    alone.
  - **It must be a real, deliberately-designed component, not a background
    watermark icon.** A large, low-opacity ghost icon behind the content
    was tried earlier in this same reel and was explicitly rejected as
    "cheap" — see the git history around that fix. The bar is: does this
    look like it was designed on purpose for this exact spot, or does it
    look like padding? If it's the latter, it doesn't satisfy this rule.
  - **It must still be `t`-driven and deterministic** — a real wire pulse,
    typewriter character reveal, and cursor blink computed from local
    scene time (see `sigBridge()`), never a real-time CSS animation.
  - Apply this to *every* scene that has a distinct header band followed by
    a content band with a visible gap between them — which in practice has
    been most step/beat scenes in every reel built so far. A scene whose
    content already fills that gap on its own (e.g. a big hero visual
    starting right under the headline) doesn't need it.

Verify visually, don't just trust the code: use Playwright to screenshot the
page at several representative `t` values while iterating (`page.evaluate(t
=> window.__seek(t), someT)` then `page.screenshot(...)`), and actually look
at the images. Several bugs in this repo's history (icon overflow, invisible
logo marks, over-large empty bands) were only caught this way, not by
reading the generated CSS/markup.

## Typography house style

- **Fonts must be vendored, not assumed present, and never system fonts
  described as if a real font ("Poppins" etc.) is being used.** Chromium
  headless has no reason to have any particular font installed — an
  unavailable `font-family` silently falls back to whatever generic sans
  the container happens to have, and every reel through `reel-anthropic-*`
  did exactly this for months without anyone noticing (checked with
  `fc-list` — Poppins was never actually installed; the rendered output
  was a fallback font that merely looked close enough not to be flagged).
  **Vendoring pattern** (used for Poppins/Inter/JetBrains Mono/Space
  Grotesk, all in `assets/fonts/<family>/`): install the `@fontsource/*`
  npm package with `bun add --no-save @fontsource/<name>` (OFL-licensed,
  ships real `.woff2` files per weight), copy only the specific weight(s)
  actually used out of `node_modules/@fontsource/<name>/files/` into
  `assets/fonts/<name>/`, then `bun remove @fontsource/<name>` — the repo
  keeps the extracted font files, not the npm dependency. Reference them with
  `@font-face` + a relative `url('../assets/fonts/<name>/<file>.woff2')` in
  the reel's `<style>`, with `font-display: block` (so a frame captured
  before the font loads doesn't silently fall back and desync from later
  frames that did load it in time). Update `assets/fonts/LICENSE-OFL.txt`
  with each new family.
- **Pick a display font that suits each reel's own visual identity — don't
  reflexively reuse the last reel's font.** `reel-anthropic-rundown-ios`
  uses Poppins; `reel-openai-loop-method` switched to **Space Grotesk**
  after feedback that fonts should be "bigger and more fun" — a display
  font with more character/personality than a plain geometric sans, while
  staying legible at reel sizes. Every reel should still pair a display
  font (headlines/stats, weight 700+) with a neutral body font (Inter,
  body/sub/caption text) and, if the reel's theme calls for it, a
  monospace family for labels/tags/terminal-style text (JetBrains Mono in
  the Terminal/Signal system) — but *which* display font is a per-reel
  design decision, part of "every reel needs its own visual identity"
  above.
- **Never pure `#fff` for headline/body text.** Use a slightly tinted
  off-white instead (e.g. `#f1f3f8`/`#eef8fb`, or Tailwind's
  `slate-50`/`slate-200` range). This matters *specifically* in this repo
  because every scene's text sits directly on top of a moving textured
  background, and pure white against any moving background visually
  "vibrates."
- **Give headline/body text a soft text-shadow when it sits over the
  textured background or any illustration**, not just a flat color:
  `text-shadow: 0 4px 12px rgba(0,0,0,.5), 0 1px 3px rgba(0,0,0,.8);` A
  large soft shadow, not a harsh 1px drop shadow. This is the single
  highest-value fix for legibility given every scene in this repo overlays
  text on moving texture.
  - **Gotcha**: `text-shadow` is inherited by child elements. A gradient-text
    span (`background: linear-gradient(...); background-clip: text; color:
    transparent;`) inside a headline that has its own `text-shadow` will
    inherit that shadow — and since the fill is transparent, the *shadow*
    becomes the only visible thing, rendering as a solid dark silhouette
    instead of the intended gradient. This actually happened in
    `reel-openai-loop-method`'s first build. Fix: explicitly set
    `text-shadow: none` on the gradient-text span, and use `filter:
    drop-shadow(...)` on that span instead if it still needs a glow (unlike
    `text-shadow`, `drop-shadow` works correctly on a transparent-fill
    clipped-background element).
- **Letter-spacing scale**, keyed off font size, not one fixed value
  everywhere:
  - Large headlines (~60-90px): `-0.02em` to `-0.04em` (i.e. roughly
    -1.5px to -3px at 74px — the current `.headline`'s `-0.5px` is too
    weak to read as intentional tightening).
  - Body/sub text: default (`0`), don't tighten.
  - Small uppercase labels/eyebrows (`STAT-LABEL`, chip badges like
    `ERROR`/`FIXED`): `0.1em`-`0.2em` positive tracking + `font-weight:
    500-600`. The existing `.stat-label` (`1.5px` at 28px ≈ 0.05em) is in
    the right direction but could go a bit further.
- **Line-height**: tight (`1.1`-`1.2`) for headlines, loose (`1.5`-`1.6`)
  for any longer body/paragraph text. Current `.headline` (`1.15`) and
  `.sub` (`1.32`) are close to right already — the sub could loosen
  slightly if a scene ever needs 3+ lines of body copy.
- **Gradient text** (`background: linear-gradient(...); background-clip:
  text; color: transparent;`) is a good option for a single hero
  stat/headline per reel (e.g. a big number or the reel's core claim) to
  give it a "premium" metallic feel — don't overuse it, one gradient
  moment per reel reads as a highlight; gradient on every headline reads
  as noise.
- Apply all of the above starting with the next reel built from scratch;
  retrofitting an already-shipped reel is optional and only worth it if
  that reel is getting re-rendered anyway for another reason.

## Directory sources & the module-script/CORS gotcha

`prototypes/reel-app/` is a React + Vite proof-of-concept validating that the same
`window.__seek` contract works when the DOM is built once by React and then
mutated imperatively per-frame (React should **not** re-render on every
`__seek` call — see `prototypes/reel-app/src/Reel.jsx`: refs are set up once in a
mount-only `useEffect`, and `__seek` does direct `ref.current.style.x = ...`
mutation, never `setState`). Because Vite's build output uses `type="module"`
scripts, `prototypes/reel-app/dist/` must be rendered via `scripts/render.mjs`'s
directory-source path (local HTTP server), not `file://` — see "Source
resolution" above.

## Assets (`assets/`)

A curated pull from several open-source repos (icons, illustrations, brand
logos, photos, CSS/SMIL animation packs). Full per-source license table and
provenance in `assets/ATTRIBUTION.md` — **read it before**:

- Using a brand/company logo in a new reel (trademark/nominative-use notes —
  using a logo to *identify* a real product is fine, implying endorsement or
  redistributing it as your own asset is not; `assets/logos/svg-logos/` in
  particular carries no license grant at all and is for
  reference/identification only).
- Wiring up anything under `assets/animations/` (all real-time-clock by
  default — see the seeking technique above; required, not optional, for
  correctness under this repo's render pipeline).
- Adding a font or a character pose — see "Typography house style" and
  "Character variety (humaaans)" above for the vendoring patterns
  (`bun add --no-save`, extract, `bun remove`) used for
  `assets/fonts/` and `assets/illustrations/humaaans-react/`. The same
  pattern applies to any future third-party npm-distributed asset: vendor
  the extracted files into `assets/`, not the npm dependency itself.

**`assets/photos/servicestack/`** — 147 real Unsplash-sourced JPEGs
(2560x1000, ~30MB total), no attribution required. Unlike everything
else built so far, no reel has actually used a real photo yet — every
reel's visual identity has been abstract CSS/SVG-driven texture (dot-grid,
graph-grid, ticker-tape, ripples, price-staircase). A photo is trivially
compatible with the render contract (it's just a static
`background-image`, nothing to seek), but using one as a scene's hero
background is a *design* decision, not a mechanical one — pick a photo
whose subject/mood actually fits that reel's topic (architecture for a
hardware story, macro/texture for an abstract concept, etc.), not a
generic "photo behind text" filler, and keep the same off-white
text/soft-shadow/contrast rules from "Typography house style" for
anything overlaid on it. If a reel needs a specific photo not covered by
this set, don't fetch one ad hoc — check `assets/ATTRIBUTION.md`'s
"Real-photo sourcing repos evaluated" note first, since most obvious-
looking "bulk photo dataset" repos on GitHub turn out to be metadata-only
or link-lists, not actual files.

## Git / workflow conventions observed in this repo

- Every reel-generation session works on a dedicated branch
  (`claude/reel-generation-*`), commits after each meaningful milestone
  (build script change → regenerate → re-render → commit), and pushes
  regularly rather than batching everything into one commit.
- Rendered `.mp4` files **are** committed to the repo (not gitignored) —
  only `node_modules/` and `*.log` are ignored (see root `.gitignore`).
  Given MP4s can be tens of MB, avoid keeping multiple redundant large
  renders of the same reel around once a final version is settled — delete
  superseded uncompressed/oversized renders rather than accumulating them.
- Commit messages should be descriptive of *why*, not just *what* (e.g. "Fix
  Notion logo recolor stripping its background square" rather than "update
  build.mjs").
- Design-approval mockup files (a throwaway `mockup.mjs` + static HTML used
  to get sign-off on a new visual system before the full build — see
  "Every reel needs its own visual identity" above) should be deleted once
  the full `build.mjs`/`reel.html` supersedes them — don't leave stale
  mockups committed alongside the finished reel.
- **Standard deliverable set for a finished reel**, beyond the rendered
  MP4 itself: an elaborate Instagram caption (restating each scene's
  content in prose, not just a one-liner), a hashtag set (~25-30 tags,
  mixing broad and niche), and a purpose-built cover image (see "Cover
  images" above — never a frame grab). Produce these once a reel's design
  is finalized, not before — captions/hashtags reference the reel's actual
  final script, and the cover reuses the reel's finalized palette.

## Known platform limits worth knowing about

- File-delivery tooling in this environment (`SendUserFile`) has a **30 MiB
  upload limit**. A CRF-18 Full HD 60s render can exceed this (~34MB
  observed on the brighter navy dot-grid reel). If so, re-encode at a
  higher CRF (see "Encoding" above) rather than reducing
  resolution/framerate, and mention to the user that a slightly more
  compressed version was sent for that reason.
- **A darker, lower-contrast color palette compresses to a meaningfully
  smaller file at the same CRF than a brighter one.** The near-black
  cyan/magenta "Terminal/Signal" reel rendered at ~14-17MB at identical
  settings (CRF 18, same resolution/duration/framerate) where the brighter
  navy/dot-grid reel needed ~34MB and a CRF bump to fit the 30MB limit —
  worth factoring in when picking a new reel's background brightness if
  staying under the delivery limit without an extra re-encode pass
  matters.

## Landscape long-form benchmark — `videos/tech/video-ai-bubble-v2/` (16:9, 1920×1080@60, ~7 min)

The user called this "better than the previous one" and set it as the bar the next landscape video must **top in every aspect** (script, visuals, motion, audio, polish). v1 (`videos/tech/video-ai-bubble-machine/`, flat sticker graphics, 12 chapters, ~12 min) was rejected for: slow/low-quality animation, not engaging, too long, no real-world imagery, nothing ultra-realistic. Don't regress to that style.

**Recipe that worked (reuse, then improve):**
- Script: beat-level (87 beats / 28 scenes, ~1000 words), hook in the first 10 s, open loops, a mid-video twist, "what to watch" close. Every scene anchored to hard numbers; the sourced fact table lives in the v1 `facts.md`.
- Imagery: local photoreal generation (`imggen.py`, RealVisXL V5 Lightning bf16, 1344×768, ~70–100 s/image on 4 CPUs) → `depthgen.py` (Depth-Anything-V2-Small) → WebGL depth-parallax shader with camera moves, whip-pan transitions, grade/vignette/grain, dust motes (`site/engine.js`). Stock-photo hosts are blocked from this sandbox; Figma Weave (hosted generative models) is an untried route that needs the user to link it and approve credits.
- Overlay graphics: `site/comps.js` component set (num, bars, cols, ring, gauge, graph with traveling coins, ledger, dominoes, cells, timeline, list, quote, stamp, chips, card), all pure functions of `t`; scenes are declared in `timeline.mjs` with times relative to voice beats/words ("b2", "w1.4"), resolved by `build.mjs` from `timing.json`.
- Audio: Kokoro `af_heart` voice with word timestamps (`tts2.py`), numpy-synth music + SFX derived from the layer events, sidechain-ducked and loudnormed (`sfx.py`). Captions are word-highlighted from the same timings.
- Render: `render-slices.sh` — 8 time slices via `REEL_START/REEL_END`, 4 in parallel, ~45 min total, concat + mux. `scripts/render.mjs` now streams frames into ffmpeg (no PNG spool).

**Pitfalls hit (don't repeat):**
- Spooling PNG frames for 4 parallel long slices exhausted the disk allowance (silent `write` failures) — keep the ffmpeg pipe.
- `pkill -f`/`pgrep -f` with the pattern in the same command line kills/matches the invoking shell (exit 144). Wait on PIDs instead.
- Absolute-positioned overlay stacks must be sized from real heights (two meters overlapped; timeline labels sat on the line). Screenshot every distinct layout, not just one frame per scene, before launching a 45-minute render.
- Generated people can carry artifacts (a bunny-suit shot had rabbit ears) — prefer people-free prompts or check every image.
- Master at CRF 17 with film grain is ~2 GB; deliver a CRF-28 share encode (~51 MB, fits GitHub) and a ≤30 MiB preview for chat.

**Known headroom to beat next time:** more genuinely real/photographic imagery, higher-fidelity voice than Kokoro (richer prosody), fewer repeated overlay chip/card forms, stronger per-scene bespoke visuals, sharper thumbnail, and a pre-render automated layout-overlap check.

## Reel feedback log — `reel-openai-agents-escaped` ("decent output"); applies to every reel from now on

Benchmark order of precedence: **each new reel must beat the previous reel in every aspect** (script, visuals, motion, voice, audio, CTA, polish). When starting a reel, list the previous reel's weaknesses below and fix all of them before adding anything new.

1. **Captions must never collide with foreground content or busy background detail.** The word-highlight caption block sits at y≈1330–1490; graphics ended at ~1250–1300 and some (scanner, quote, folders) ran into it, and captions also sat over bright rack/LED texture. Rules: reserve the caption band as a no-go zone in layout (content ≤ y 1270 for 1–2 caption lines, ≤ 1220 for 3), give captions a dark scrim/pill behind them (not just a text-shadow), keep to ≤2 lines (shorten beats or reduce font) and run an automated check that no layer's bounding box intersects the caption box at any sampled time (extend the planned pre-render overlap checker).
2. **The end CTA must be unmistakable and branded.** Last scene needs: the creator's profile picture (`prototypes/reel-app/public/profile.jpg`, circular, high-contrast ring, ≥200px) + handle **@sandesh_explains** (large, readable) + a clear single action ("Follow for the follow-up"), held on screen ≥2.5 s with the voiceover saying the ask. A question stamp alone ("Would you?") is not a CTA. Keep it inside the safe zone (above y 1536, inside x 150–918).
3. **Use far more foreground imagery, animation and components.** Every scene should layer: photoreal cut-outs/inset photos or screenshots-style panels, brand logos (`assets/logos`, nominative use), icons (tabler), characters/hands/devices where useful, animated charts/maps/flows, particles, and kinetic type — not one panel over a dim background. Target ≥4 distinct foreground elements per scene, with continuous motion (parallax inset photos, travelling lines, counters, tickers). Backgrounds must stay secondary.
4. **Voice-over must be more nuanced and natural.** Kokoro `af_heart` reads flat/uniform. Next reel: (a) write the script for the ear (contractions, rhythm, emphasis, short punchy sentences, questions), (b) add SSML-like control via per-phrase speed/pauses and varied sentence splitting in `tts.py`, (c) evaluate better engines available offline (OmniVoice is cached in the HF hub dir; try its expressive/emotion controls, plus other Kokoro voices) with A/B takes of the hook line, and pick by listening to spectral/prosody variation, (d) add breaths/micro-pauses and slight pitch/speed variation on key numbers, (e) consider mixing in room tone. Don't ship the default flat read.
5. **Always top the previous reel's benchmark** — see the log above; this list is cumulative.


## Reel benchmark — `reel-google-suncatcher` ("Orbital Mission Plot")

Latest vertical benchmark (96 s, 1080×1920@60, indigo/magenta/mint, Syne + Space Mono). What to keep and what to beat:
- **Kept**: timeline DSL (`timeline.mjs` + `build.mjs`), sentence-level Kokoro `am_michael` voice, `check.mjs` layout lint (0 issues), 5 time slices via `render-slices.sh`, purpose-built `cover-build.mjs` cover, CTA with profile photo + @sandesh_explains + FOLLOW held ≥3 s.
- **Photos are AI-generated** (RealVisXL) — every `photo` component carries a visible "AI IMAGE" tag and the caption says so. Never caption a generated image as if it were real footage.
- **Image-gen speed**: ~11–15 min/img at 640×1152 on a cold host, ~3–4 min at ≤576 px with 5 steps. Generate small prints at small sizes from the start; kill+restart the generator to change sizes (it skips existing files).
- **Pitfall**: Syne 800 is very wide — size headlines for ≤768 px (the lint catches overflows); a bad Python patch once wiped `mockup.mjs` (patch a copy / use git before scripted rewrites).
- **Known headroom**: runtime 96 s (aim ≤80 by cutting script to ~170 words), mid-scene frames still sparse before layers enter (bring key layers in within ~1 s of scene start), no real footage/screens.


## Reel benchmark — `reel-ai-cheats-starcraft` ("Retro RTS Console", 52 s)

Built from the user's pointers: lower the 3-second skip rate, more natural voice, varied music, proper SFX.
- **3-second hook**: voice starts at 0.00 s (`LEAD=0`, leading silence trimmed in `tts.py`), frame 0 is already fully composed (stamp, arena, a terminal line typed), captions visible at t=0, no scene transition before 3 s, payoff (download bar fills, slot swap) lands by ~3.5 s.
- **Voice**: sentence-level Kokoro `am_michael`, spoken fillers (`um,` / `uh,`) get their own slower/softer clips with small breaths (`synth_s` in `tts.py`); keep fillers out of the hook. `5.5` is spoken "5 5" — `build.mjs` `fixW` merges it back for captions.
- **Music**: `sfx.py` now composes five cues that switch by scene (urgent chip alert → briefing groove → suspense → reflective bells → bright outro) with 0.9 s crossfades, plus ~15 event-driven SFX (stamp+glitch, typing, download climb, swap, hop, buzz, rewind, jump, alarm, 1UP). Verified distinct tempo/brightness per cue with librosa. Reuse the cue system, change the genres per reel.
- **Pitfalls**: `note(kind, m, dur, ...)` — don't name a duration `d` (collides with the ADSR decay kwarg). `ln -sfn` onto an existing dir makes a nested link. A scripted rewrite once wiped a file — commit first.
- **Headroom**: only ~20 s of the scene content moves independently of the voice; consider more ambient motion (blinking cursor, idle sprites already) in sparse beats, and real footage if ever available.


## Standing feedback (Oct 2026) — voice pace, fillers, GIF variety

- **Voice pace**: the 52 s StarCraft reel (Kokoro base speed 1.3) was "too fast to understand". Use **base ≈ 1.05–1.12** (slightly slower, not slow); keep the hook sentence only a touch faster than the rest. Re-check word timestamps so the hook payoff still lands near 3 s by shortening the hook text, not by speeding it up.
- **Fillers**: separate "um"/"uh" clips sounded unnatural. Don't insert synthetic fillers as separate clips; prefer natural phrasing, commas and short pauses (or at most one inline hesitation as part of the same take with an ellipsis). Don't regenerate shipped reels for this; apply it to new ones.
- **Every new reel must top the benchmark set by previous reels** (see the benchmark sections above).
- **GIFs**: every new GIF must differ from the previous GIF in **orientation (alternate horizontal/vertical), visual style, format/layout and palette**. Previous GIFs: `gif-agentic-graphrag` (horizontal 1600x900, dark forest-green + lime/sky/coral/amber, SVG blueprint flow diagram with numbered connectors); `gif-ai-work-treadmill` (vertical 4:5, pop-art yellow/blue/pink, humaaans runner on a treadmill + burst stat badges); `gif-agent-security` (horizontal 16:9, light isometric layered-architecture diagram, indigo/blue/teal/slate with emerald/rose/amber signals, Plus Jakarta Sans — the "professional LinkedIn architecture" register the user preferred for LinkedIn; pop-art is fine for Instagram-style, not LinkedIn); `gif-mcp-stateless` (vertical 4:5 1080×1350, dark charcoal + postal red/airmail blue/kraft + reply green, Bricolage Grotesque 800 + Inter + JetBrains Mono; sorting-hub metaphor for MCP's stateless spec, 8 letters in flight + gateway + 4 servers + off-ramp clock + SDK equalizer + ticker — next GIF should be horizontal and use a new palette); `gif-agent-metro` (horizontal 1600×900, dark midnight-plum transit map, yellow/aqua/lavender ticket classes + coral/orchid/blue lines, Unbounded + Inter + JetBrains Mono, 6 trains + gates + departures board + neighbour networks; **user: static-looking slides are rejected — 'agentic graphrag' (dense, ~25 independently moving parts) is the gold standard; propose wild/abstract metaphors and approve before building**); `gifs/tech/gif-agent-front-door/v2` (vertical 4:5 1080×1350, light architecture diagram with extruded cards, navy + orange + teal, Plus Jakarta Sans; user rejected the cartoon facade `facade-v1` and asked for the diagram register of the two earlier LinkedIn GIFs — next GIF should be horizontal and use a new palette). A first vertical attempt (cream/navy/coral bar-chart infographic) was rejected as "just a text slide": **a GIF must lead with a visual metaphor/illustration (character, object, scene), keep text to a short headline + number badges, and be bold/catchy** — not a text-and-chart slide. Humaaans extraction for SVG scenes: `gifs/tech/gif-ai-work-treadmill/hum.mjs` (`humaaansFull`). `gif-agent-memory` (horizontal 1600×900, cream) came next; then `gif-agent-coworkers` (vertical 1080×1350, **dark petrol-navy `#0b1620` + violet/mint/sky/rose/saffron, Space Grotesk + IBM Plex Mono + Inter**; Google's Gemini agent as a live control-plane diagram — user asked for a **dark background, standout visuals and many *logical* moving elements**: every motion is a system step (objective → model switch → sub-agent spawn with ID stamp → bus → policy bounce → gateway lane → tool, each crossing prints a signed audit line and charges a spend meter; cap pause + admin resume; sub-agents fold away). Then `gif-agent-workflows` (horizontal 1600×900, **dark espresso `#15100d` + ember/cobalt/jade/magenta/gold, Outfit 800 + DM Mono + Inter**; Claude Managed Agents dynamic workflows — the current benchmark: a typed program whose executing line is highlighted, a 64-cell fan-out grid fed by a queue with live WORKING n/64 and STARTED n/1,000 gauges, result dots flying to the program, merge → review (round 1 rejected) → revise → pass, report through the shared-files band, a scrolling event strip with real event names, and benchmark bars; frame 0 offset to mid-action because LinkedIn shows frame 0 as the still). Then `gif-agent-containment` (vertical 1080×1350, **graphite-olive `#11130e` + ice-cyan/chartreuse/coral/sodium-amber, Big Shoulders Display 800 + Geist Mono + Inter**; Anthropic's Oct 9 disclosure of agents working around restrictions — the current benchmark: built from an engagement deep-dive in its `research.md` (saves + dwell time; walkthrough beats static diagram; ≤5 MB and ≤400 frames or LinkedIn freezes frame 1). A July flashback (live internet on, a request reaches a real site) flips to Oct 9 (airlock seals); four real workaround types are each caught at a different, further-out layer of a numbered 4-layer stack plus a training gauge; a ledger fills row by row as a save-worthy reference; skeleton rows avoid an empty panel early in the loop). Next GIF should be horizontal with a new palette and beat this one.

- **LinkedIn GIF/post visuals — approved style and a standing layout rule** (user approved `gif-agent-security`): professional, architecture-oriented, light, clean. For every future LinkedIn visual: **everything must be legible** (body text ≥ ~18 px at 1600×900 canvas, ≥ ~22 px at 1080-wide; check at the final GIF scale, not just the full-res screenshot), **use the empty space in the frame** (no dead corners or large blank bands; scale up the hero diagram, add purposeful elements such as legends, callouts, stat chips), but **do not over-clutter** (leave breathing room between elements, ≤ ~5 numbered items, one clear focal visual). Check legibility and balance on a downscaled frame before delivering.

## External reference — `MOTION-DESIGNER-NOTES.md`

Distilled lessons from `kaventro/motion-designer` (MIT): beat-grid timing and holds, the reading-time rule (0.5 s + ⅓ s/word), sub-agent reviewers with a 7-axis scoring rubric, determinism checks (seek-order, loop closure, banned APIs), a pure-`t` effects list, motion-blur/deband render knobs, mix-balance targets (voice 16–20 dB over music), and a sound-brief method. Skim it before planning a reel's timing, QA or audio; items are *not* implemented unless the note says DONE.

## External reference — `ANIMATION-RESOURCES-NOTES.md`

Verified evaluation of a user-supplied character-animation/mocap repo list (CMU BVH, Bandai Namco, Ready Player Me, FreeMoCap, EasyMocap, AI4Animation, CC0 lists): which are **licence-safe for this monetised channel** (CMU, CC0 packs), which are **non-commercial/RPM-only traps** (Bandai Namco, AI4Animation, Ready Player Me), and a plan for driving 2D/2.5D rigs from BVH as a pure function of `t`. Read it before pulling in any third-party motion data. Not implemented yet.

## STANDING RULE — strict visual validation before shipping any reel (user instruction, Oct 2026)

`reel-ai-rich-upsell` shipped with several components overlapping (chips colliding with each other, a tag on top of
email text, a chips row past the safe zone) even though `check.mjs` printed "0 issues". The lint was too lenient. From now on
**a reel is not shipped, and no MP4 is sent to the user, until all of this has been done and passes**:

1. `bun scripts/visual-validate.mjs <reel>/site 0.25` → **0 unexplained findings**. It has no type exemptions, checks
   collisions *inside* layers (chip×chip, tag×text), text overflow/clipping, the 150–918 safe zone and caption hits, and starts
   0.6 s after each layer's entrance. Every remaining finding must be a deliberate overlay (e.g. a stamp on a ticket) and be
   named as such in the reel's notes; anything else gets fixed and re-validated.
2. Also run the reel's own `check.mjs` (keep both; neither replaces the other).
3. **Look at the pixels, not just the numbers:** contact sheets of every scene at ≥3 times (entrance +0.7 s, mid, just before
   exit) plus every scene transition, viewed at full size, then at ~360 px wide (phone feed). Better: spawn reviewer sub-agents
   with the 7-axis rubric from `MOTION-DESIGNER-NOTES.md` and ship only when every score ≥ 8 and every report says `clean`.
4. Layouts must be sized from real measured heights/widths (flex-wrap rows of chips need their widths checked; animated
   scale transforms must not make neighbours collide). Re-run 1–3 after **every** fix and after any re-render of a slice.
5. State in the delivery message what was validated and the result; if anything was knowingly left, say so explicitly.
Reminder: when a lint is "clean" but a human sees overlap, fix the lint first (add the missing check), then the reel.

## Reel benchmark — `reel-ai-chat-not-diary` ("Glass Diary by Lamplight", 75 s)

Latest vertical benchmark (Oct 2026): umber night + amber lamplight + ice-glass panels + wax-seal crimson; Sora 800 + Fraunces italic (diary ink) + Inter + JetBrains Mono. Sensitive-news handling is part of the benchmark:
- **Unnamed private individual, "alleged / charged, not convicted" language throughout, redaction bars instead of the threat text, balanced closing question.** The script discloses that the story involves the model's own maker and stays strictly on attributed reporting; every figure has a tier (A multi-outlet / B single outlet / C not to say) in `script.md`.
- **Mid-scene density fix:** key layers arrive in the first 0.3–0.7 s of each scene (heads/shells independent of the voice), so no frame is blank while waiting for a word; voice-synced items (stamps, rows) land on their words.
- **Pitfalls hit:** `el(tag,cls,html,st)` argument order silently dropped icons (extra arg ignored); layer `t1` is the layer's *end* time (don't reuse it as a component param); `hl` can't be both a head-word flag and a time key; `text-shadow` on the head swallowed the gradient accent (set `text-shadow:none` on `.hl`); transforms applied before an entrance starts inflate bounding boxes in the validators (apply only when `u>=0`); `pkill -f render` kills your own shell — kill PIDs.
- **Validated:** `visual-validate.mjs` 0 findings, `check.mjs` 0 issues, contact sheets at full size and ~360 px, 25 final-video frames incl. all transitions.
- **Headroom:** no photography or real footage (abstract glass/diary objects only), still ~6 distinct component families; next reel should try a bright/light palette (the dark lamp look is now used here and in earlier covers).

## Reel benchmark — `reel-robot-cartwheel` ("Studio Slate", 65 s, mocap-driven rig)

Bright slate/yellow/pink; Outfit 800 + Inter + Space Mono; cover in Anton on yellow. **New mechanic:** `bvh2json.mjs` turns CMU BVH clips into 2D joint tracks (`site/mocap.js`), `site/rig.js` draws one 12-joint rig in two skins (human mocap suit / robot / ghost outline) sampled as a pure function of `t` (loop-cropped walk/run, `damp` for the stiff-controller look, `rotate`/`shift` for authored flips and slips). Scenes are plain DOM pages in `site/app.js` (no layer DSL): every scene has independently moving figures, not number cards.
- Lint: `check.mjs` (page-child overlaps, safe zone, caption hits, text overflow, figure-clipped-by-stage) — 0 issues at 0.125 s. `scripts/visual-validate.mjs` assumes `#fx > .c` layers and is vacuous for this reel; use `check.mjs` + contact sheets instead.
- Pitfalls: ground lines/shadows must live in the Stage background (unscaled), not inside the scaled figure group; ghost outline drawn *over* the robot or it hides; hard-cut page swap (no crossfade — overprinted text looked broken); caption picker must prefer the latest chunk; mocap clips are ≤4 s, so loop/clamp deliberately.
- Credit line "mocap.cs.cmu.edu … NSF EIA-0196217" is in `caption.md`; figures are labelled "ILLUSTRATION · NOT THE ROBOT'S FOOTAGE".
- Headroom: no real footage; scene-start frames are still airy for ~0.2 s; music reuses the synth cue system with new genres.

## Reel benchmark — `reel-apple-camera-no-video` ("Dollhouse Cutaway", 69 s, talking host + paper puppets)

Warm cream/terracotta/teal/butter paper-cut look; Bricolage Grotesque 800 + Inter + Space Mono; cover in Anton. **New mechanics:** (1) `site/puppet.js` — layered, clothed paper-puppet characters (shaped torso, mitten hands, hair/ears/glasses, head-turn, bun/pompom secondary motion) placed on CMU mocap joints via two-point transforms; far limbs darker; `bust`/`front` options for a frontal host. (2) **Rhubarb lip-sync** (MIT, run offline on `audio/voice16.wav` with `-d dialog.txt`) → `site/mouth.js` cues → `K.viseme(t)` drives Pip's 9 mouth shapes; deterministic blink. (3) Fixed layout so the story scans: cutaway room on top, host bottom-left, sticky-note corkboard bottom-right (notes in 4 fixed slots, ≤2 lines).
- Lint: `check.mjs` (page-child overlaps, safe zone, caption hits, text overflow, figure clipping, **note-out-of-pad / note-overlap**) — 0 issues at 0.125 s. `scripts/visual-validate.mjs` is vacuous here (no `#fx` layers). Reviewed contact sheets (every scene at +0.8 s/mid/end−0.4 s) and 12 frames of the final MP4; audio mix not auditioned.
- Pitfalls: `PUP.svg` face param must be continuous (-1..1) for head turns; foot-locked walking = clip time from screen x (`walkAt`); `rig.sample` loop needs `Math.max(0,…)` after the cycle subtraction (float edge crashed a render); note slots beat free placement; 3D (bpy) is not renderable at video scale on this CPU box (see ANIMATION-RESOURCES-NOTES.md round 3).
- Headroom: bodies are side-projected mocap (no torso turns); passing characters overlap in 2D; no real footage.

- **Update (Oct 2026): host = the creator's own photo, lip-synced.** `reels/tech/reel-apple-camera-no-video/site/photohost.js` animates `profile.jpg` (1408²) as a *photo puppet*: Rhubarb cues → a feathered jaw patch drops (D/C/E/F/G/H/B shapes blend over 70 ms) over a painted dark mouth cavity with teeth/tongue, plus head sway/bob from the cues; Pip (the cartoon host) was removed. Per-window instances (`win.__ph`), crop window 960×1030 source px. Blink overlay was tried and dropped (eyelid blobs over glasses looked bad). Heavier tools (SadTalker, Wav2Lip, LivePortrait) need GPU + large checkpoints and several carry non-commercial terms — not used.

- **Update 2 (Oct 2026): host mouth = MLS-warped viseme images.** `reels/tech/reel-apple-camera-no-video/tools/mls_visemes.py` pre-warps the photo's lower face for the 9 Rhubarb shapes with Moving-Least-Squares (affine) control points (jaw/chin/lower-lip follow the drop, corners pinned, painted dark mouth + teeth/tongue), writes `site/vis/v_*.png`; `site/photohost.js` cross-fades prev→cur viseme (70 ms) under a feathered mask. Replaced the earlier jaw-patch translation (visible seam/ghosting). Natural-looking, but a deformation of a still: real talking-head quality still needs a GPU model (HF ZeroGPU token or a paid API).

- **Update 3 (Oct 2026): host = MoDA talking-head video (hosted, GPU).** The MLS warp was replaced by real model output: `multimodalart/MoDA-fast-talking-head` (HF Space via `gradio_client`, `/generate_motion`, needs a user-supplied HF token passed as an env var — never written to a file or commit) run on `profile.jpg` (512² crop) + the voice-over split at silences into 7 chunks (~10 s each, ~15 s generation per chunk). Chunks are snapped to the 25 fps grid, stitched, and encoded to `site/host.webm` (VP9; headless Chromium can't decode H.264). `site/hostvideo.js` seeks the visible scene's `<video>` to `(frame+.5)/25` on `seeked`; `app.js` `seek()` now returns a Promise. `photohost.js`/`tools/mls_visemes.py` stay as the CPU fallback. Result looks natural (real jaw/cheek/head motion); chunk joins are not visible because cuts fall in pauses.
  - **Pitfall (video seeking in renders):** the first MoDA render shipped with a *frozen* host: page screenshots over `file://` showed motion, but `scripts/render.mjs` serves directory sources over HTTP and `static-server.mjs` had no `Range` support or `.webm` MIME, so `<video>.currentTime` changes never produced new frames. Fixed in `static-server.mjs` (206 range responses, `video/webm`), and `hostvideo.js` copies each seeked frame into a `<canvas>`. **Always verify a video-driven element on the final MP4** (frame-diff of the host crop at several times, `mean diff` ≈ 2 when moving, ≈ 0 when frozen), not only on a `file://` screenshot.

- **Update 4 (Oct 2026): host mouth re-sync via LatentSync (user-run on Colab).** MoDA's head motion is good but its lip articulation is weak (user feedback). Free HF ZeroGPU quota is spent by MoDA, and the dedicated-GPU lip-sync Spaces were down, so `reels/tech/reel-apple-camera-no-video/lipsync-colab/` holds `LatentSync_lipsync.ipynb` (installs LatentSync in a py3.10 venv, picks 1.5 on ≤15 GB GPUs / 1.6 on ≥20 GB, runs the 7 chunks) + `lipsync-input.zip` (the 7 MoDA clips `c*.mp4` and voice chunks `c*.wav`). The user runs it and returns `lipsync-out.zip` (`l0..l6.mp4`); then `python3 reels/tech/reel-apple-camera-no-video/tools/stitch_host.py <dir> l` rewrites `site/host.webm` (same 25 fps frame snapping, 1718 frames), re-render, and verify mouth motion on the final MP4 with the frame-diff check. The notebook is untested on a GPU (dependency pins resolved with `uv pip compile` only). Wav2Lip Spaces were rejected: non-commercial terms and blurrier mouths.

## Reel benchmark — `reel-chatgpt-intelligent-ui` ("Widget Toybox", 80 s, Hindi voice-over, English on screen)

Ice-blue paper + cobalt/tangerine/lemon; Fredoka 700 headlines + Inter + DM Mono; cover in Anton. **User rule: only the voice-over is Hindi; every on-screen word (headlines, widgets, captions) stays English** — captions are English subtitles timed to the Hindi sentences. New mechanics:
- **Hindi TTS with word timing:** Kokoro `hm_omega` (`lang_code='h'`, base 1.14) gives no token timestamps for Hindi, so `tts.py` derives per-word times from Kokoro's own `pred_dur` (phoneme durations, scaled to the audio length). Script tokens are `spoken=shown`; hyphenated spoken tokens are split for TTS and merged for display. Each Hindi sentence carries an English translation (`script.json` → `en[beat][sentence]`); caption words are spread proportionally across the sentence's spoken span. Animation cues look up Hindi words by substring (`wordT(si,'पंख')`); `build.mjs` uses the same rule for SFX events.
- **Cursor mascot** (`engine.js`): arrow with googly eyes driven by per-scene keyframes `[t,x,y,rot,mouth,lookX,lookY,tap]` + tap ripples; pure function of `t`.
- **Wireframe-to-filled background**: boxes fill with colour per scene; `K.skel/K.stat` skeleton placeholders (dashed, shimmer) swap to the real widget on its word, so no stage region is blank while waiting for the voice.
- Lint `check.mjs` (safe zone, caption band, text-out-of-card, overlaps with `data-collage`/`.ov` exemptions) → only the deliberate exit of the old text wall remains (SAFE-X, 1.0–1.75 s). Reviewed 35 frames of the final MP4 incl. cuts, plus phone-size frames. **Voice and mix not auditioned** (no audio playback here); the Hindi pronunciation of tech words (ChatGPT/GPT-6/UI) is transliterated in Devanagari and should be heard once by a native speaker.
- Pitfalls hit: `el(tag,cls,html,st)` argument order again silently swallowed styles (use `ST(sty,html)`); a loop variable named `s0` clobbered the scene start in `tts.py` (all later scenes shifted — shot-checked early frames caught it); helpers captured at script load (`var en=K.en`) must live in `core.js`, not `engine.js` which loads last.
- Headroom: bodies are flat UI widgets (no photography); music is the usual synth cue system; the real Intelligent UI was not shown (labelled "Illustration · not OpenAI's actual interface").
  - **Result (Oct 2026): the Colab LatentSync pass was integrated** (`host.webm` now built from `l0..l6.mp4` via `tools/stitch_host.py`). Compared with MoDA alone: clearly wider/more varied mouth shapes (full closures, rounded vowels), head motion and upper face preserved (diff ≈ 2/255), no seams; cost = a softer lower face (LatentSync 1.5 works at 256 px; beard detail smoothed), not visible at the 270 px host-window size. Output arrived via Drive as `lipsync-out.zip` (download tool result is saved to a file when large — decode the base64 `content` field with python). Verified on the final MP4 with the host-crop frame diff (mean ≈ 2 at 8 sample times). Sync against the audio was judged by eye only.

## STANDING RULE — talking-host performance (user instruction, Oct 2026; applies to every future reel with a host)

After approving the LatentSync-synced host in `reel-apple-camera-no-video` ("This is good"), the user set these requirements for every next host reel:
1. **Eyes, blinks and eyebrows must match the script** — raise/furrow on questions, stress words, surprises and the "catch"; a blink on sentence/clause boundaries, not random; no blinking mid-hook.
2. **Head movement must match the script** — nods on emphasis, a small lean-in on the hook and the CTA, stillness on dry facts; not generic sway.
3. **The host must keep looking at the camera** — no drifting gaze "here and there". Check every chunk's frames (eye/iris position relative to the lens) and regenerate or gaze-correct any chunk that wanders; the CTA and hook must be dead-on camera.
Practical plan: write a per-sentence *performance track* next to the script (emotion, brow, blink beats, nod beats, gaze=camera) and use it to (a) pick the MoDA `emotion_name`/chunk boundaries per sentence instead of fixed ~10 s chunks, (b) choose/keep the source frame frontal with eyes on lens, (c) verify with a frame review (gaze + brow + head per sentence) before the LatentSync pass, and (d) re-run only chunks that fail. Judge by eye on frames at several points per sentence — the numeric proxies (dark-pixel mouth ratio, frame diff) cannot see gaze or brows.


## STANDING RULE — every post deliverable ships ALL its text in one `linkedin.md` (user instruction, Oct 2026)

For every GIF, reel or image post, the folder's `linkedin.md` must contain, together: (1) the post body (recommended + a shorter version), (2) hashtags, (3) the first comment (sources/how-to-read/caveats), (4) alt text for the visual (LinkedIn limit: **max 1000 characters** — count it and keep ≤ ~900). Never leave alt text or the first comment only in chat or in a separate/missing file, and send `linkedin.md` with the media. Older folders (`gif-agent-front-door`, `gif-mcp-stateless`, etc.) that lack any of the four should be completed when next touched.

## STANDING RULE — asset-family variety per reel (user feedback on `reel-plate-reader`, Oct 2026; applies to every future reel)

`reel-plate-reader` ("Somebody keeps notes on your car", Highway Signage) was judged "not so good" even though it was clean and in sync: **it used only ~2 asset families** — AI photoreal stills with depth parallax, plus DOM sign panels/text — out of the many this repo holds. The user's instruction: *"so many asset types for you to choose from but you picked just 1–2. Remember for the next reel."* The reel is kept as shipped; the rule below governs everything after it.

**Hard requirement:** every new reel must use **at least 5–6 distinct asset families**, chosen deliberately from the library, and the script's asset table must show *which scene uses which family*. Families available here (use real mixes, not decoration):
1. Photoreal AI stills + depth-parallax WebGL (RealVisXL + Depth-Anything; `reels/tech/reel-plate-reader/site/gl.js` is the reusable 9:16 layer)
2. Blender `bpy` 3D renders (8 CC0 HDRIs for lighting in `assets/hdri/`) — Quaternius rigs/clips, toon/riso shader, objects built procedurally (`reels/tech/reel-humanoid-cage-match/blender/`)
3. CMU mocap 2D rig (`rig.js`, `bvh2json.mjs`) driving human/robot skins
4. Cut-out puppet from a generated character sheet (`prototypes/proto-2d-puppet/`) — still rough; use only if its known artifacts are acceptable
5. humaaans characters (`assets/illustrations/humaaans-react/`, 24 poses)
   - **Also available (Oct 2026):** Open Peeps (hand-drawn line-art people, mix-and-match, `assets/illustrations/open-peeps/compose.mjs`) and Open Doodles (33 full-scene doodles, `assets/illustrations/open-doodles/`). They count as separate families from humaaans; same rule: never reuse the same pose/recolour twice.
6. Flowbite / other illustrations and brand logos (`assets/illustrations`, `assets/logos`, nominative use only)
7. tabler icons (plus Phosphor in 4 weights, Heroicons and 336 developer logos under `assets/icons/`) + SVG components (rings, ladders, receipts, dials, maps, ledgers) built per scene's data
8. GSAP-scrubbed entrances (`dropIn`/`tumbleIn`/`runIn`) and Lottie exports where a real `.json` exists
9. Real-footage texture overlays (`assets/animations/video-overlay/` grain, leaks, dust)
10. Real Unsplash photos (`assets/photos/servicestack/`, 147 images) — as backgrounds, insets, collages
11. Kinetic type / ticker marquees / counters and the audio family (cue-switching score, event SFX, voice)
    - **Also available (Oct 2026, third batch):** `assets/icons/naive-icons/` (163 coloured hand-drawn icons, MIT) and `assets/animations/rough/rough.min.js` (Rough.js, hand-drawn strokes; always pass a fixed `seed`). anidoodle (Apache-2.0 code-drawing engine, 32 styles) was evaluated and suits a dedicated sketch-style reel.
    - **Also available (Oct 2026):** CC0 UI sound effects in `assets/sfx/uisfx/` (12 packs, 78 cues, mp3), CC0 brand marks in `assets/icons/simple-icons/` and `assets/logos/gilbarbara/` (nominative use), gradient/palette JSON in `assets/palettes/`.

**Process change:** (a) in the screenplay table add an **"Asset families" column per scene** and a bottom line "families used: N (≥5)"; (b) no scene may be *photo + panel + text* only — each scene needs a different primary visual family from its neighbours (e.g. 3D render → photo+parallax → mocap figures → illustration → data component → real-footage texture); (c) run an **asset-mix audit before the full build** (list families per scene, flag any family used in more than 4 scenes or any scene with <2 families) and fix the plan first; (d) the mockup step must show **at least 3 scenes from 3 different families**, not 3 scenes in one system; (e) report the final family count in the delivery message.
**Compatibility notes learned:** mixing families needs one unifying grade/frame (shared palette tokens, grain pass, consistent outline weight) so the mix reads designed, not collaged; photoreal + flat vector scenes should be separated by wipes/whip cuts, not blended in one frame.

## STANDING RULE — keep raising the visual benchmark every reel (user instruction, Oct 2026)

*"Also you need to keep on upping your visual benchmark."* A new reel must be **visibly more ambitious than the previous one, not just different**. Operationalised:
1. **Name the bar before scripting.** In the new reel's `script.md`, add a "Benchmark to beat" block listing the previous reel's concrete visual ceiling (below) and 3+ specific things the new reel does that it did not (e.g. a new asset family, a new camera/motion mechanic, a scene type nobody has built).
2. **Every reel introduces at least one new technique** (a shader effect, a 3D object built procedurally, a new kind of data object, real-footage compositing, a new transition grammar) *and* reuses ≥3 proven families from the asset-variety rule above.
3. **Compare against the previous reel's contact sheet** before shipping: the new sheet must be denser, more varied (family changes between neighbouring scenes) and more polished at phone size. If it isn't, iterate before sending.
4. Ceiling so far — `reel-plate-reader` (Highway Signage): photoreal AI stills + depth-parallax camera moves + whip cuts + sign-panel components + word-synced cues; **weak on variety (2 families)**. Earlier peaks to combine with it: `reel-humanoid-cage-match` (3D riso characters + mocap rig + corner host), `reel-robot-cartwheel` (mocap-driven rig in every scene), `reel-openai-pro-max`/`price-war` (bespoke data objects per scene), `reel-apple-camera-no-video` (talking host + puppets). The next reel should be the first to **mix 3D renders, photoreal parallax, mocap figures and bespoke data objects in one story** with a shared grade.

## Reel benchmark — `reel-ai-shopping-agent` ("Checkout Lane", 59 s, avatar host in a self-checkout kiosk)

Cool store-white / shelf-label amber / price-sticker magenta / receipt paper / mint; Plus Jakarta Sans 800 + VT323 + Inter + DM Mono; cover in Anton. **Voice = the creator's AI avatar clips** (4 × ≤15 s from the user's avatar tool, Indian-accent audio; prompts in `avatar-prompts.md`, ≤4000 chars each, per-sentence emotion timeline). Clips were stitched with `ffmpeg` (trim 14.5/14.35/14.5/15 s at pauses, +1 s freeze tail), word times from `faster-whisper` (`avatar/words.json` → `timing.mjs` → `site/timing.js` + `events.json`), host video = `site/host.webm` (VP9, 24 fps) seeked per frame. The avatar's backdrop is a bookshelf (not black), so it is shown inside a kiosk screen, not keyed.
- **New techniques:** (1) **depth-occluded mocap robot** — the rig is rasterised each frame and masked by the parallax shader's own displayed depth (`dispDepth()` in `app.js`), so real shelves pass in front of it; (2) **3 Blender layers under one grade** (chrome cart, box wall, brass balance built as stand/beam/pan ortho layers so the beam tips as a pure function of `t`); (3) kiosk host that **reacts** (LED/header flip to ERROR on "wrong") and grows from a corner unit to the CTA stage; (4) receipt used as motif (prints in scene 4, torn in scene 7, becomes the CTA).
- **Families used (11):** photoreal+depth parallax, Blender 3D, mocap rig, humaaans, logo (Stripe; Meta/Walmart as text name-chips, no logos in the library), tabler icons + bespoke SVG/DOM objects, GSAP-style bounce entrances/kinetic type, real-footage overlays (dust/leak/grain webm), real Unsplash photo (desk), avatar-in-kiosk, synth score + event SFX.
- Pitfalls: u-functions take **absolute t** (I first passed local time and half the scene objects vanished); `wt('word')` must strip punctuation and repeated words need `wt(k,n)`/`wtp(part,k,n)`; Whisper writes "6"/"100" for spoken numbers (display map in `timing.mjs`); photo-space figure anchoring (not screen-space) keeps robot glued to the floor under camera pushes; disk ran to <400 MB — delete stale `/tmp` renders before generating images.
- Lint: `check.mjs` (page-child overlaps, safe zone, caption hits, kiosk hits, overflow) — remaining items are deliberate (headline word stack, VS badge straddling the two cards, chips inside the tablet) or sub-0.3 s entrance transients.

## Reel benchmark — `reel-ai-adobe-clones` ("Fine Print", 73 s, avatar host choreography)

Ink / safety-orange (the trap) / electric-lime (the open alternative) / bone; Barlow Condensed 800 + JetBrains Mono + Inter; cover in Anton on lime. User: "this is good". New: **host choreography** (one `#host` element keyed to a pose list — wide call window → corner tile → mid-size → big CTA; border colour follows trap/open), **Blender glass slabs stacked in CSS 3D**, **turnstile turntable sprite (12 frames scrubbed by `t`)**, **three depth-occluded mocap robots**, a **wall→code-rain diagonal dissolve** driven by `mixAt(t)`, odometer, fee calendar, $150M split bar, parity gauge, invented IDE with typed Rust.
- **The avatar tool burns subtitles into its clips** — the host canvas crops the source to its top 600×600 px; the prompt now forbids on-screen text.
- **Whisper misses short tail phrases and mishears names** (it dropped "Is it?" and heard "Adabi") — check energy after the last word and fix `avatar/words.json` by hand.
- **Rendering:** 3 of 5 slices died ("Target page, context or browser has been closed") when 3–4 Chromiums ran at once or while other Chromium jobs ran; run **2 slices at a time**, never run previews/covers during a render, and delete partial slices (`[ -f $f ]` treats a truncated file as done).
- Blender pitfalls: parenting children created at world coordinates to an empty at the same location doubles the offset (use an empty at the origin); `setup()` re-reads factory settings, so create materials *after* it; a 3D object must read instantly at phone size (the turnstile looked like a pedestal).
- Lint additions: `check.mjs` now has an **occupancy check** (≥ 65 % of 90 px safe-area cells hold a foreground element at entrance +0.4 s and +1.5 s).

## STANDING RULE — tutorial / how-to reels (user instruction, Oct 2026)
"Telling a hack, teaching a cool AI trick, providing steps to a cool tech idea" is a standing reel genre alongside news reels. Requirements: (1) every command/number must be read first-hand from the vendor page the same day (tier A) — no invented speeds or benchmarks, terminal output labelled ILLUSTRATIVE; (2) a numbered step board/tracker visible throughout; (3) each command shown big, typed, held ≥ 2 s so it can be screenshotted; (4) an honest "catches" beat before the CTA; (5) end with a **save-worthy recap card** held ≥ 2.5 s, CTA = Save + Follow; (6) all the usual rules (families ≥ 5–6, benchmark block, own visual identity, occupancy check). First instance: `reel-ai-offline-laptop` ("Wi-Fi off. AI on.", Ollama).

## STANDING RULE — avatar prompts must be subtle and natural (user instruction, Oct 2026)
Use `AVATAR-PROMPT-TEMPLATE.md` (≈2.2–2.6k characters): tone-first ("friend over coffee, not an announcer"), one mood note per ~5 s section, explicit expression limits (faint smile, ≤ 2 nods, blinks every 3–5 s none in the first second, no hand gestures), conversational voice with ≤ 1 stressed word per sentence, and **no on-screen text**. The user generates Part 1 first and reviews before the rest. **Every creator instruction about the avatar is in the template's "Rules log" (R1–R13); run `python3 scripts/check-avatar-prompts.py <reel>/avatar-prompts.md` and get 0 FAIL before delivering prompts.** (On the Claudex reel, a "subtlety" fix stripped the energetic 0–3 s hook the creator had asked for, because that rule lived only in old prompts.)

## External reference — `OPUS-VIDEOS-NOTES.md`

An index of `yihui-dev/awesome-opus5-5-videos` (513 code-rendered viral videos and their prompts). It has:
- techniques mapped to this repo and marked DONE / ADOPT / TRY:
  - beat-locked cuts and a shared beat file for music and visuals;
  - SFX aligned by measured peak;
  - subframe motion blur via `tmix`;
  - the "high-end minimal" banned-effects list;
  - no decorative corner text;
  - the preserve-3d opacity gotcha;
  - 2-reviewer + 1-fixer review rounds with backup and rollback;
  - a numeric mix report;
- a list of the entries worth re-reading.

Read it when planning a reel's motion grammar, score or QA. The prompts belong to their creators: learn from them, never copy them.

## Reel benchmark — `reel-ai-reads-tokens` ("AI can't read.", 74 s, Letterpress Tokenizer)
An evergreen mind-blowing explainer with a hack: AI reads tokens, not words. The creator's name "Sandesh" splits as Sand + esh; "I love you" is 3 tokens in English vs 6 in Hindi (24 on the older tokenizer); it writes one token at a time and plans its rhymes ahead (Anthropic interpretability).
- **Look:** newsprint + pastel token highlighters; Alfa Slab One + IBM Plex Mono + Inter + Noto Sans Devanagari.
- **New techniques:**
  1. **Captions set at the real o200k token boundaries** (tiktoken at build time). Every number on screen is a first-hand measurement (`research/measure.py`).
  2. **Beat-locked score:** each scene cut restarts the cue's bar, so cuts land on downbeats.
  3. **Peak-aligned SFX** taken from the page's own event list (`tools/events.mjs` dumps `window.EV`).
  4. **A numeric mix report** (`audio/mix-report.json`): voice over music + SFX median 19.7 dB, min 11.1 dB; −14.0 LUFS, −0.9 dBTP.
  5. **An edit-inserted pause** (8-frame freeze + silence) to land the "Sand… esh" beat the avatar take underplayed.
- **Pitfalls:**
  - Blender Euler order: rotate about the object's own axis with `rotation_mode='ZYX'`, or a prism's axis tilts toward the camera.
  - Alfa Slab has no "␣" glyph (it renders as tofu in 3D text).
  - Editing a running bash queue script has no effect (bash keeps the old inode); restart the queue instead.
  - `pgrep -f` in a watcher matched itself again.
- **Validated:** `check.mjs` (only deliberate overlays remain); contact sheets of 38 frames at full size and phone size; host-crop frame diff on the final MP4 (moving in every scene sampled).
- **Not validated:** the mix was measured, not auditioned. Whisper heard "Transiter" for "tokenizer" in Part 5 (flagged to the creator).

## Reel benchmark — `reel-ai-trading-pipeline` ("A bot that can't panic.", 70 s, Patch Bay)
A tutorial reel: build a disciplined Claude + TradingView pipeline in four blocks (brain, signal, hands, supervisor).
- **Look:** graphite + brushed aluminium, with meaning-coded cables (data blue, alert amber, order red, approval lime). Fonts: Chakra Petch 700, Martian Mono and Inter; the cover is in Anton on data-blue.
- **New techniques:**
  1. **Cable match cuts.** Every scene's cable leaves the right edge at the height where the next scene's cable enters. Each cut is a 0.28 s camera push (both scenes on screen), so the cable reads as one unbroken signal path.
  2. **A Blender tool wall revealed key by key.** `blender/tiles.py` renders the same 35-key wall in two states (off and lit) and exports the projected key centres (`site/3d/tiles.js`). The page lights keys on their words with CSS radial-gradient masks.
  3. **A rack that changes state.** The page cross-fades between Blender renders of the rack as each block is plugged in.
  4. **A mocap doorman** switches from a patrol (walk in place) to a kick that bounces the oversized order.
  5. **A modular-synth score that gains a voice per block:** bass pulse, then counter-arp, drums, pad. A drone plays under the honest part.
- **Creator rules from this reel:**
  - Keep content market- and broker-neutral (no India/SEBI/static-IP lines; the loss stat is ESMA's 74–89%).
  - The CTA is "follow for more".
  - Unwanted spoken lines are removed in `avatar/stitch.py` (`DROP` spans, `END` trim at a measured energy dip, `GAP` for a longer beat), not by regenerating clips.
- **Pitfalls:**
  - Word-drop indices must be applied to the raw Whisper list before `fix()` merges words. Apply `END` before `DROP`.
  - Typed panes that start on a late word leave 2–3 s of empty frame; start typing near the scene start.
  - Don't emit lines that haven't started typing yet (the cursor otherwise lands on blank lines).
- **Mix:** voice over music + SFX median 20.2 dB, min 11.0 dB; −14.0 LUFS, −1.0 dBTP.

## Reel benchmark — `reel-teach-a-skill` ("Teach your AI once.", 61 s, Card Catalogue, cloned voice)
A tutorial reel (no avatar): teach Claude a skill in 4 steps (pick, ask with format/tone/example, save and switch on, test in a new chat), plus why dozens cost almost nothing (~100 tokens each until needed) and the catches.
- **Look:** walnut + brass + card stock + typewriter navy, with stamp red and library green. Fonts: DM Serif Display, Courier Prime and Inter; the cover is in Anton on brass.
- **New techniques:**
  1. **The creator's own voice, cloned offline.** OmniVoice zero-shot on CPU from their 15 s recording (`voice/gen.py`). It needs the scipy resample shim for torchaudio (`voice/torchaudio_shim_functional.py`, put on `PYTHONPATH`). The same shim fixes `diffusers` imports.
  2. **Picking takes.** `voice/pick.py` scores each take by Whisper WER plus closeness to the creator's pitch (~101 Hz). Listen and override with `FORCE=lNN:XN`: one take added a stray word that WER missed.
  3. **Word timing.** `timing.py` aligns the script's display words to Whisper's words by text (difflib). Numbers are mapped first ("100" → hundred), so captions show the written words and SFX land on the right ones.
  4. **A Blender frame sequence scrubbed by `t`.** 12 drawer-out frames plus 5 card-lift frames, cross-faded on one canvas. The page sets the label-plate names in DOM type, at plate positions Blender projects for each frame.
  5. **Card flip-through cuts.** The outgoing scene tips back about its top edge and the next rises. The fades barely overlap, because a 50/50 overlap reads as double-exposed text.
- **Pitfalls:**
  - CPU jobs contend: voice cloning, Blender, image generation and the render all fight for 4 cores. OmniVoice took ~1–20 min per take while Blender ran, and Blender finished in minutes once alone.
  - `film-grain.webm` (multiply) washes out any scene that isn't fully opaque. Give every grain scene an opaque backdrop, and gate the grain off during cuts.
  - Courier Prime has no "×" glyph (it falls back); write "3X".
  - A scratchpad folder reused from an earlier session showed stale screenshots; use unique folder names.
- **Mix:** voice over music + SFX median 20.1 dB, min 11.0 dB; −14.6 LUFS, −1.5 dBTP.

## Reel benchmark — `reel-morning-brief` ("I was asleep when Claude wrote this.", 63 s, Dawn Edition, cloned voice)
A tutorial reel (no avatar): Claude reads Gmail + Google Calendar and writes a weekday 7 a.m. brief as a Cowork scheduled task. Four steps (connect, write the brief, schedule, read), the drafts-not-sends trick and the catches.
- **Look:** a reel-long wall clock (`clockMin(t)`, 6:58.8 → 7:40) drives the sky gradient from pre-dawn indigo to bright morning, plus the masthead time. Paper/ink/coral with leaf and sky. Fonts: Newsreader 800 + italic, Red Hat Mono, Inter; cover in Anton on the sunrise ground.
- **New techniques:**
  1. **Voice: Qwen3-TTS-12Hz-0.6B-Base (Apache-2.0) on CPU** replaced OmniVoice. The reverb came from the reference room and OmniVoice copied it; Qwen's ICL mode stays dry. **x-vector mode copies timbre only and loses the creator's Indian accent; ICL mode keeps accent and rhythm.** Takes are scored by Whisper WER + resemblyzer similarity + a dryness (gap floor) term + an accent penalty from SpeechBrain `Jzuluaga/accent-id-commonaccent_ecapa` (use the cosine *margin* indian − best other; softmax of its scores is flat). Cap `max_new_tokens` or ICL takes can run away. "A bit slow" was fixed with pause tightening (>0.40 s → 0.28 s) + atempo to ~2.85 words/s, not a faster synthesis.
  2. **Blender bedroom in four lighting states** (night/blue hour/sunrise/morning) cross-faded on the wall clock; the sun enters only through the window (camera-invisible blockers). Clock dials are blank in Blender; hands are drawn in SVG from projected face points so they move as a pure function of `t`.
  3. **Sunrise-wipe cuts** (`clip-path: inset()` + a warm band), and the hook holds through the music drop (`VS[1] = SC[1] + .95`).
  4. **Mix:** voice-activity ducking, a 1.2–4.5 kHz carve in the music, kick sidechain pump, reverb on music only, oversampled limiter, 2-pass loudnorm → −14.0 LUFS, voice over music median 19.9 dB (min 11.6).
  5. **Dashed placeholders** (`skel()`) hold slots until their words arrive, which lifted the early-scene occupancy.
- **Pitfalls:** a wipe that only clips the *incoming* scene overprints both scenes when scenes are transparent over a shared background (sky) — clip the outgoing scene to the complement too. Previews at +0.8 s/mid/end never land inside a 0.42 s cut, so this was caught only on frames of the final MP4 (check frames *inside* every cut before rendering); the generated "closed laptop" came back open with a lit screen — the screen was painted dark in the image (raw kept, disclosed in the caption); the `film`/light-leak overlay at .45 screen washed out a bright photo scene (keep ≤ .16 outside the hook); white skeleton outlines vanish on a light sky (use ink ones); `pgrep -f` waiters matched themselves again — wait on a log line instead.
- **Validated:** `check.mjs` 0 issues (occupancy below 65 % only on the two full-bleed image scenes, 1 and 6, and scene 2's entrance), contact sheets of every scene at +0.8 s/mid/end at full and phone size.

## STANDING RULE — pick every next reel from real Instagram performance (user instruction, Oct 2026)
*"Use this repo to decide what should be our next reel. Always make use of this repo to decide what should be the next reel."* (instaloader/instaloader, MIT; account @sandesh_explains.)
1. **Before scripting any new reel**, refresh `insights/ig-posts.json` and run `python3 scripts/ig_insights.py report` → `insights/report.md`. It matches each post to its reel folder by caption, ranks reels by views (×median, posts < 2 days old excluded from medians) and engagement, and ranks tag values from `insights/reel-tags.json` (genre, company, voice, host, length).
2. **Fetching:** Instagram answers anonymous requests from this sandbox with HTTP 429 (seen 12 Oct 2026). Fetch from the creator's machine: `instaloader --login sandesh.explains` once (session file stays local), then `python3 scripts/ig_insights.py fetch --login sandesh.explains`, and commit `insights/ig-posts.json` (public stats only). **Never commit a session file, cookie or password, and never ask for the password in chat.** If a fresh fetch isn't possible, use the latest committed `ig-posts.json` and say how old it is.
3. **Decide with evidence:** prefer tag values with ≥3 reels and mean ≥1.2× median; copy the hook pattern of the top 3 reels, avoid the bottom 3; treat single-reel results as hints. Put a **"Why this reel" block** in the new `script.md` citing the report rows used, then re-run the report 48 h after the reel goes live.
4. **Data via Grok (user's route, Oct 2026):** `insights/GROK-INSTAGRAM-PULL.md` is the brief the creator gives Grok. It returns `ig-posts.json` (public stats + per-reel Insights: reach, saves, shares, follows, skip rate, avg watch), `audience.json` and `trends.md` (X trend scan with primary sources). When Insights are present, `report` ranks by 0.5×views + 0.3×saves+shares per reach + 0.2×3-s hold. Pick topics from `trends.md` only with a primary-source link; UNVERIFIED items need tier-A confirmation first.
5. **Keep `insights/reel-tags.json` current:** add every new reel when it ships (genre, company, voice, host, length).

## Pitfalls found on `reel-claude-in-sheets` (Oct 2026)
- **Load every font face before `__ready`.** `document.fonts.ready` resolves for faces already in use. Text first set inside `__seek` requests its face late, and with `font-display:block` it is invisible on frame 0 (cells were blank in the MP4 but fine in previews). Call `document.fonts.load('600 20px Inter')` etc. for every face, then mark ready. `scripts/render.mjs` now waits for `window.__ready !== false`.
- **Standalone SVG files must be valid XML.** The Open Peeps fragments (`fill={{bg}}`) and `humaaansFull()` (`fill=#57331F`) produced unquoted attributes. Inline HTML tolerates them; `<img src="x.svg">` shows a broken image. Both are fixed at the source. Validate generated SVGs with `xml.dom.minidom` before use.
- **Pre-speech noises in cloned voice takes:** Qwen ICL takes can carry a short sound before the first word, and Whisper folds it into the first word's start. `reels/tech/reel-claude-in-sheets/voice/clean.py` cuts short leading/trailing blobs separated by ≥ 0.12 s gaps and softens isolated clicks/breaths, logging each change in `vo/clean_report.json`. Run it after `pick.py`.
- **Scene cuts with tiles:** shrinking the outgoing scene's tiles in place interleaves strips of both scenes' text. Cover with solid tiles in the first half, uncover in the second, and show only one scene at a time.
- `pgrep -f`/`pkill -f` matched the invoking shell again (exit 144). Never use them; keep the PID from `$!` instead.

## Reel benchmark — `reel-claude-in-sheets` ("Claude just moved into your Google Sheets.", 47 s, Cell Shock, cloned voice)
The first reel picked from the Instagram data. Skip rates were 59–87% and average watch 3–7.5 s, so it is built around the first 3 s: frame 0 already shows a messy sheet, the voice starts on "Claude" at 0.00 s, and the sheet cleans itself and becomes a chart by 2.6 s. A tutorial: install (Workspace Marketplace) → open (Extensions ▸ Claude ▸ Open Claude) → ask, then the Python join, the approval card, Docs/Slides, the catch, recap and a **comment-keyword CTA** ("Comment Sheets" → `dm-prompt.md`, sent by hand or ManyChat).
- **Look:** electric-violet ground `#4b22c9` with a faint cell grid. White cards have plum ink borders; accents are sunflower, tomato and teal. Fonts: Rubik 800, Azeret Mono and Inter; the cover is in Anton. The ground was chosen by measuring mint, violet and plum at phone size (the white sheet's contrast was ~1.1:1 on mint and ~10:1 on violet).
- **New techniques:**
  1. **Cells-to-chart morph:** the sheet's own total cells fly (FLIP) onto the tops of growing bars.
  2. **A Blender spreadsheet board:** messy tiles settle into a grid, then extrude into 3D bars. Frames are cropped to their shared bounding box.
  3. **rough.js strokes drawn by `t`:** underlines, lasso, arrows and circles.
  4. **Real CC0 UI samples** (uisfx soft pack) mixed with the synth score.
  5. **A two-phase cell-tile cut on one canvas:** tiles cover the outgoing scene, then uncover the incoming one, so only one scene is visible at a time.
  6. **A shared step tracker** across the step scenes.
  7. **A humaaans colleague at a desk** (sitting-1, recoloured). The creator rejected the black-and-white Open Peeps figure as unrelated.
- **Families (9):** Blender 3D; humaaans; logos and icons (simple-icons, Phosphor, naive-icons); bespoke DOM sheets, menus and cards; kinetic type and captions; real-footage overlays (film grain on the catch, dust on the CTA); an Unsplash photo; rough.js hand-drawn strokes; and the audio family (score, samples and the cloned voice).
- **Pitfalls:**
  - **`light-leak-dust.webm` strobes:** luma jumps 3 ↔ 248 every few frames. It washed the CTA in the first render; use `dust-particles.webm` behind anything the viewer must read.
  - **Measuring loudness:** measure voice-over-music on each word's *voiced* frames. Whisper word spans include silence, which made the minimum look 5 dB worse than it was.
  - **Python patch scripts:** one failed `assert` aborts the whole patch. Chain the lint with `&&` so it never runs on stale code.
- **Validated:**
  - `check.mjs` (new for this reel: safe zone, caption band, tracker hits, text overflow and out-of-box, overlaps with `data-ov` exemptions, occupancy). Only deliberate items remain: the hook's flying total cells (2.0–2.25 s) and scene 4's pane sliding in under the window's clip.
  - Frames of the final MP4 at frame 0, inside all 9 cuts, at every scene midpoint and across the slice joins.
  - Overlay motion and steadiness measured on the MP4.
  - Mix: −14.0 LUFS, −3.3 dBTP. Voice over music + SFX: median 20.9 dB, min 10.7 dB on the take's soft last word "prompt.".
- **Headroom:**
  - **Runtime:** 47 s against the ≤40 s target. The cloned read is slow on the long product names, and tempo is already at the 1.12× cap; shorten the text instead.
  - **Cuts:** the tile cuts are bold; consider a quieter variant if they feel loud.
  - **Audio:** not auditioned (no playback here).

## Reel benchmark — `reel-synthid-check` ("Is that clip AI? Google can sometimes tell.", 34 s, Hold to the Light, cloned voice)
Tutorial picked from the Instagram data: open synthid.com → upload → read, then the catch (no watermark ≠ real) and a comment-keyword CTA ("Comment CHECK" → `dm-prompt.md`). Facts tiered in `script.md` (Google post = A; sign-in/free/quota from press = "REPORTED" on screen).
- **Look:** banknote cream/navy grounds with guilloche lines, currency green, stamp vermilion, brass light; Bodoni Moda 800 + Chivo Mono + Inter; cover in Anton.
- **Hook rework (user: "first 3 s cannot be quieter"):** the first mockup (small phone, stamp at 2.7 s) was rejected as quiet. The build is full-bleed: giant headline from frame 0, a light band whipping across a depth-parallax AI storm still with a hidden dot lattice, views counter, then screen shake + flash + slam stamp on the word "Google" (1.96 s) with a kick/crash/sub hit; the score is four-on-the-floor from frame 0.
- **New techniques:** light-band reveal of a hidden dot pattern (`sweep()` canvas helper) reused as the scene-cut wipe; Blender lightbox frame sequence scrubbed by `t`; navy "honest part" ground blended across the cut.
- **Families (10):** photoreal AI still + depth parallax, Blender 3D, humaaans, logos (Google/OpenAI/NVIDIA/Apple), Phosphor icons, bespoke DOM (browser, drop zone, evidence cards), rough.js strokes, Unsplash photo, footage overlays (dust, grain), kinetic type + synth score/CC0 samples.
- **Validated:** `check.mjs` (only the full-bleed hook occupancy, scene 9 at 61 %, one transient stamp overshoot remain), contact sheets, 20 frames of the final MP4 incl. cuts. Mix −14.0 LUFS, −3.1 dBTP, voice over music median 20.1 dB, min 12.4 dB. Audio not auditioned.
- **Pitfalls:** `Write` fails if the file changed since last read (re-Read first); cursor click timed after the scene end (check that scripted interactions finish before the scene does); SIGSTOP a CPU-heavy job instead of killing it; cold model load ~10–16 min.
- **Update (13 Oct 2026, creator feedback on `reel-synthid-check`):** (1) voice sounded reverberant → `reels/tech/reel-synthid-check/dereverb.py` (Habets-style late-reverb spectral subtraction + 18 dB gap expander) then EQ (+3 dB at 130 Hz, −2 dB at 330 Hz, +3 dB at 3.2 kHz, +1.5 dB shelf at 9 kHz); music-bus plate reverb cut from .26 to .10; not auditioned, the numeric tail metric was too noisy to trust. (2) Music was "too low": gap/duck levels raised from −10.5/−8.5 to −5.5/−8.0 dB (voice over music median 16.0 dB, min 7.3 at the hook's first word). (3) A TTS reads a brand like "SynthID" as one word: spell it phonetically in the spoken text ("Synth eye dee", via `voice/spoken_fix.json`) and keep the display text "Synth ID" in `lines.json`; Whisper then hears "Synth ID".

## STANDING RULE: `reel-ai-trading-pipeline` is the minimum polish level for every reel (user, 13 Oct 2026)
*"I like the visual treatment used for trading pipeline reel. It just feels wholesome and highly polished. I need every reel to be on that level or above that."* A flat card-on-dark mockup (the first "Use It Today" draft) is below this bar. Every new reel, including the Use It Today series, must have all of the following:
1. **One meaning-coded accent system.** Each colour stands for one concept (data blue, alert amber, order red, approval lime) and stays consistent across the reel, on a graphite ground with subtle texture.
2. **A signature through-line object** that runs through every scene and turns each cut into a match cut, like the trading reel's cable, which leaves one scene where the next picks it up, with a camera push along it.
3. **A crafted 3D centrepiece** (Blender, real materials: brushed metal, glass, LEDs, knobs) that **changes state with the story** (the rack gains plugged-in blocks). Moving parts are drawn in SVG from projected points, so they move as a pure function of `t`.
4. **Real-looking interface panes:** a terminal, code, chat or settings window with typed text, a window title bar, and an "ILLUSTRATIVE" or source label.
5. **A fixed hierarchy in every frame:**
   - a mono eyebrow with a status dot (`// BLOCK 2 · YOUR RULES IN CODE`)
   - a big headline, with the key word in a solid colour block
   - the centrepiece
   - a chip row
   - a mono source line
   - the caption pill above a dashed accent rule
6. **A colour-coded step tracker** (numbered chips, top right) and a **host tile** (avatar) in a corner when there's a host.
7. **An end recap card** (save-worthy) plus the branded CTA.
8. **A layered score** that adds a voice per step, with peak-aligned SFX.

Compare every new contact sheet against `reels/tech/reel-ai-trading-pipeline/reel.mp4` frames before sending. If it doesn't look at least as finished, iterate first.

**Additions from the same review (13 Oct 2026):**
- **Voice:** use the avatar-clip voice from the trading reel (the creator's AI avatar), not the Qwen clone, for the Use It Today series.
- **2-second change rule (creator's definition):** something on screen visibly changes at least every 2 seconds for the whole reel, including the end card (give it a typed keyword, a stamp, a pop or a pulse every ~2 s). Check it with `bun scripts/change-cadence.mjs <reel>/site` before rendering. It must report 0 stretches over 2 s. It masks the caption band and Instagram's UI zones, so word highlighting alone doesn't count. On its first run, `reel-synthid-check` failed only on its static end card (4.8 s). (The avatar opening full frame for ~2 s, then shrinking to a corner tile, is a separate layout choice, not this rule.)
- **No spellcheck-like marks:** never use wavy red underlines. They read as typo indicators. Highlight words with solid marker bands instead.

## STANDING RULE: caption structure for every Use It Today reel (user, 13 Oct 2026)
Every `caption.md` follows `insights/caption-template.md`: a 300–700 character caption with the comment-keyword CTA on line 1, **the avatar disclosure line** ("🤖 Host: my AI avatar (a likeness of me, voiced by AI). The script, research and edit are mine; I use Claude to help build these."), tier-A sources, and a separate **"Hashtags (top 5)"** section: exactly 5 tags, one per role (topic, intent, audience, niche keyword, series `#UseItToday`), each with a one-line reason, chosen with `insights/hashtag-research.md`. Instagram caps captions at 5 hashtags and says hashtags classify content rather than raise reach.

## Reel benchmark — `reels/science/reel-01-your-voice` mockup v2 ("X-ray Plate", 15 s animated preview)
Photoreal head plate + depth parallax + a **generated X-ray registered to the ear** inside a circular lens; the lens is the signature object *and* the transition (camera dives into it, flash, emerges inside the X-ray plate), followed by a whip pan with blur. The camera is one `{z, cx, cy}` state that drives both the WebGL shader and every DOM anchor (`scr()` in `site/app.js`), so overlays stay glued to the photo while it moves.
- **Lessons:** a Blender mannequin next to a photoreal face looks like a toy (Blender = objects, not people); mirror a generated plate to put the face where the layout needs it and register anchors afterwards; register an X-ray to the ear and jaw, not to the skull centre; generated people need a visible "AI IMAGE" tag; diffusers on this box needs a stub `torchaudio` on `PYTHONPATH` (`/tmp/stub/torchaudio/{__init__,functional}.py`, re-create from `reels/tech/reel-teach-a-skill/voice/torchaudio_shim_functional.py`); Open Peeps `bust/Device` + a worried face is the logical "wince at a phone" pose (humaaans poses are all walking).
- **Voice:** the avatar-clip voice (same as the trading reel), prompts in `avatar-prompts.md` (rules R1-R15, 0 FAIL).

- **Full build (14 Oct 2026):** `reels/science/reel-01-your-voice/` is the first timeline-driven reel: `timing.json` (voice line and word times) → `site/timing.js` → every scene boundary, word cue, caption and SFX derives from it, so a voice swap re-times everything (`VOICE-SWAP.md`, `timing_from_voice.py`). Transitions are kinds on the scene boundaries (`dive` into a lens/mic/ring, `whip`, `tilt`, `rise`, `cross`) with a matching WebGL plate move, flash and SFX. A Blender sequence (`blender/ear.py`, 16 camera positions) is scrubbed by t and the routes are drawn on its projected anchor points. The page publishes its own event list (`window.EV`, dumped to `events.json`) so `audio_full.py` aligns SFX without guessing.
- **Pitfalls:** the cadence checker reads small localized motion as static (a ripple or a bobbing arrow did not count; a moving scan band did); frame 0 must set every pop-in element to opacity 1 from t=0; `Write` on a file edited by a script needs a re-Read (write to a new filename instead); keep chip transform-origin at the left or a scale overshoot leaves the safe zone.

## Reel benchmark — `reels/science/reel-02-cells` mockup ("Plasma & Light-Body", cinematic bar)
Script + fact ledger: `reels/science/reel-02-cells/script.md` (facts read from the full Sender & Milo 2021 text). Mockup: `mockup/` (silent 15 s preview, 3 scenes).
- **Look:** warm crimson plasma, amber gut, cyan = neurons that stay, lime = newly made; Familjen Grotesk + Fragment Mono. Meaning-coded colour, no legend.
- **New techniques:** (1) `site/gl3.js` three-pass pipeline: depth-parallax plates with depth-of-field and chroma shift, 2D sprite canvas composited as a texture, then mip-biased bloom + anamorphic streak + filmic curve + grain; (2) Blender red-cell sprite sheet (biconcave Evans-Fung mesh, 8 tilts) drawn as a depth-sorted, focus-blurred stream in a 2D canvas, with fog/blur variants pre-baked; (3) Blender plates with a depth map from a material override (no compositor needed); (4) a body of light: silhouette sampled to points, renewal wave and burst as pure functions of `t`; (5) odometer counter = 3.82 M x t.
- **Creator taste rules (14 Oct 2026):** the skull/X-ray was "scary" and the vessel-tunnel "looks weird". Science reels: nothing frightening, no skeleton imagery, open lit fluid instead of a pipe.
- **Pitfalls:** Blender camera placed outside a closed tube end-cap saw only the cap (open/extend the tube); emission strength 40 + volume scatter blew the plate out and tinted it teal (use ~2 and low haze); `bun preview.mjs` pipes every 2nd frame to ffmpeg for a 30 fps preview; render ~2.3 s/frame in swiftshader (a 32 s reel at 60 fps is ~70 min).
- **Cost:** mockup plates were rendered at 810x1440 / 24 spp; final plates should be re-rendered at higher spp.

## STANDING NOTE — new Instagram account (14 Oct 2026)
The previous account was suspended. **The new handle is `@sandesh_explains`** (underscore) with a new profile photo (`account/profile-square-1000.jpg`, also `prototypes/reel-app/public/profile.jpg`, used on every end card and cover chip). It posts **science, wellness and tech** reels. Full profile brief for the account-setup assistant: `account/SETUP-sandesh_explains.md`. Old-account stats in `insights/` are history; reels built before this date (`reels/science/reel-01-your-voice`) still show the old handle/photo in their rendered MP4 and need a re-render before posting.

- **Full build (14 Oct 2026), `reels/science/reel-02-cells/` ("Four million. Every second.", 30 s, cloned voice):** timeline page (`site/main.js`, voice-timed; counter = 3.82 M x t crossing 100 M while line 8 is spoken), 9 scenes joined by match moves (push/pull/cross, no wipes), Blender plates (gut, RBC sprites at 512 px) + procedural plasma/marrow/void plates, light-body figure, neuron constellation, happy Open Doodle friend, branded end card. Audio `audio_cells.py` (heartbeat + pad, dark and reverberant inside the body, opens to full range when the camera leaves; voice over music 17.2 dB, -14.3 LUFS, -2.4 dBTP; measured, not auditioned). Voice: Qwen3-TTS ICL clone, 3 seeds per line, `voice/assemble.py` sets the pauses (tune them so a spoken number lands with the counter). Validated: `change-cadence` 0 stretches over 2 s; contact sheet of all 8 transitions plus the join and ending; the last 5 s were re-rendered separately (`REEL_START=25 REEL_END=30`) and spliced with ffmpeg `trim`+`concat` after an end-card timing fix (a slice render is a quick way to fix late-timeline problems).
- **Pitfalls:** `ps aux | grep -q "[r]ender.mjs site"` inside a command that also contains that text killed the invoking shell (exit 144) again: keep PIDs in a file. A waiter on `grep -q Done: render.log` fired for a render I had killed because the new render reused the same log file: use a unique log per render. Whisper writes spoken numbers as digits, so `timing_from_voice.py` maps them back to words. `grep -r` over the repo root hangs on the large tree: grep specific folders.
- **Not validated:** voice and mix not auditioned; no `check.mjs` equivalent for this page (safe zone and overlaps judged on frames); the cells-reel page has no occupancy check.

## STANDING RULES — creator taste and voice quality (user, 14 Oct 2026; apply to every reel from now on)
1. **No human-looking cartoon characters.** The creator called Open Peeps, humaaans and Open Doodles people "extremely pathetic". Do not use illustrated or cartoon humans in any new reel, cover or GIF (they are still in `assets/` but off the menu for people). Use objects, icons, light/particle forms, real photos of objects, 3D objects, data objects and the creator's own photo instead. Characters may stay only as non-human mascots (e.g. a cursor).
2. **Nothing frightening in science reels:** no skulls, skeletons, X-ray bone imagery or pipe-like vessel interiors (see the cells reel notes).
3. **Voice-over must never contain broken sentences.** A sentence is spoken in one take with natural flow, never cut mid-thought. Rules: (a) write the script as flowing breath groups and generate **one take per breath group (1-3 short sentences)**, not one take per sentence fragment; (b) **no pause cutting and no tempo change** after generation (the old `pick.py` shortened pauses over 0.40 s and time-stretched takes up to 1.12x, which can clip soft word endings and sounds choppy); (c) only designed silences (a guess beat, a try-it beat, before the CTA) go between takes, 0.25-0.40 s otherwise; (d) every take must pass an automated flow check before it is used: Whisper transcript equals the script word for word, no internal pause over 0.55 s, speaking rate 2.3-3.6 words/s, no clipped onset, ending decays naturally (`voice/pick2.py` in `reels/science/reel-01-your-voice/`); (e) numbers are spelled the way they should sound ("twenty twenty-five") in the text sent to the TTS; (f) still not auditioned by ear here: flag that in the delivery message.

## STANDING RULE — reel #02 stays as shipped; every next reel must top the bar (user, 14 Oct 2026)
- **`reels/science/reel-02-cells` is kept exactly as shipped** (its Open Doodle friend scene and old-picker voice are NOT to be redone unless the creator asks).
- **Every next reel must really top the already high benchmark in every aspect** (script, visuals, motion, voice, audio, CTA, polish), measured against `reel-01-your-voice` v4 and `reel-02-cells`, on top of the cumulative standing rules above (no cartoon people, nothing frightening, unbroken voice-over via `voice/pick2.py` flow checks, benchmark-to-beat block in `script.md`, ≥5-6 asset families, new technique per reel, strict validation before sending).
- `reel-01-your-voice` v4 state: skull and doodles removed, breath-group voice, `change-cadence` 0 stretches, mix −14 LUFS; voice and mix not auditioned by ear.

## STANDING RULES — 2-second change rule handled gently; music never over the voice (user, 14 Oct 2026)
1. **The 2 s change rule must not cut or shorten important visuals.** The rule exists to keep frames alive, not to rush the story. Measured approach for every next reel:
   - Design each scene with a **hero visual that holds for its full reading/comprehension time** (0.5 s + 1/3 s per word, minimum ~2.5 s for a diagram or number) and **never remove or swap a key visual early just to satisfy the checker.**
   - Satisfy the rule with **secondary, ambient motion layers** instead: a scan band or light sweep, pulsing rings, parallax drift, a ticker, a counter or cursor, particles, a slow camera push, a highlight moving across the hero. Plan one "pulse" element per scene, timed so a visible change lands at most every ~1.5 s while the hero stays put.
   - Run `change-cadence.mjs` while building, not at the end. For a gap it flags, **first add or enlarge an ambient motion layer**; only change scene content if the hero has already been on screen longer than its reading time.
   - If the checker still flags a stretch that is a deliberate hold (e.g. a key number the viewer must read), name it in the notes as a deliberate hold, keep the visual, and do not cut it.
2. **Background music must never overpower the voice-over.** Targets, measured on voiced frames only: **voice over music (median) ≥ 19 dB and minimum ≥ 13 dB**, with the music bed ducked under every word (voice-activity ducking + a 1.2-4.5 kHz carve), kept simple under the voice (no lead melody in the speech band), and louder only in designed gaps (hook sting, try-it silence). `reel-01-your-voice` v4 measured only 16.3 dB median: below this bar, so lower its music bed ~3-4 dB if it is ever re-mixed. Report the median/min numbers in every delivery; listen-check is still not possible here, so say so.

## GIF benchmark — `gif-ai-workslop` ("Someone sent you workslop. Now it's your job.", horizontal 1600×900, 12 s loop, 10 fps, 120 frames, 4.4 MB)
Picked from a topic deep dive (`gifs/research/gif-next-research/research.md`; the creator approved topic + metaphor). **Cream paper `#f6efe0` + ink `#1b2a33` + deep teal + tomato + marigold; Fraunces 900 + IBM Plex Mono 600 + Inter.** Metaphor: a customs inspection desk. Three belts (peer / report / boss) carry glossy documents into a lens; 2 of 12 are stamped HOLLOW and ride a rework chute to a bench; a clock, an 8-hour day bar, a 100-dot grid (15.4%), sender bars (40/18/16) and a $186 bill counter run alongside. Source: BetterUp Labs + Stanford (HBR, Sept 2025), read via The Decoder summary (tier B); documents and the 2-in-12 ratio are labelled schematic.
- **Pitfall:** `scripts/render.mjs` serves only the GIF's own folder, so `../assets/fonts` URLs 404, the font promise never settles and `__ready` hangs (the first render also showed serif fallbacks). `build.mjs` now copies the fonts into `./fonts/` and `app.js` sets `__ready` after `document.fonts.load` with a `.catch`.
- A 120-frame render takes >2 minutes: run it with `nohup` and wait on the log, not in the foreground. Encode: `fps=10`, `max_colors=40`, `dither=none` gave 4.4 MB (48 colours 4.8 MB, 12 fps 6.7 MB). Keep flat backgrounds.
- Loop: frame 0 is offset 4.5 s into the loop (`OFF`), counters ramp and reset during the last 0.6 s of the internal clock.
- Next GIF: **vertical 4:5 (1080×1350)** and a new palette (not cream/teal/tomato).

## GIF benchmark — `gif-ai-rollout` ("Everyone got the same AI. Only some teams lit up.", vertical 4:5 1080×1350, 12 s loop, 10 fps, 120 frames, 3.5 MB)
Topic from a second research pass: Gallup, "Employee Engagement Remains Flat as AI Adoption Accelerates" (J. Harter, 21 Jul 2026; 43,262 US workers), read in full (tier A). **Lilac paper `#ebe8ff` + indigo ink `#14122b` + ultramarine + lime + coral; Archivo Black + Martian Mono + Inter; hard offset shadows.** Metaphor: three identical office towers, 100 windows each (1 window = 1 in 100 employees, lit = engaged): manager doesn't back AI use 30%, manager backs it 48%, frequent use + clear plan + manager 53%; a breaker panel of three toggles with bars (+18 / +15 / +8, separate comparisons, labelled "not additive"), confetti on 53%, drifting clouds, cars, blinking antennas, a fact ticker. Caveats printed on the GIF (survey data, not proof of cause).
- Encode: `fps=10`, `max_colors=64`, `dither=none` gave 3.5 MB (flat colours; lit windows twinkle between two fixed limes, not by opacity, to keep the palette small). Render with `nohup`, the same font-copy trick as workslop (`fonts/` next to `index.html`).
- `validate.mjs` has the canvas size hard-coded (bounds 1066 × 1342 here): update it when the format changes. Only the scrolling ticker (deliberately clipped) remains.
- Next GIF: horizontal 1600×900 and a new palette (not cream/teal/tomato, not lilac/lime).

## Reel benchmark and feedback — `reels/entertainment/reel-ramayana-trailer-review` ("Film Leader", 55 s, Hindi avatar, trailer review) — "decent output" (Oct 2026)
Hindi avatar clips (544², ≤13.1 s of speech per 15 s clip after the ~27–33 words/part fix), card-style annotated stills with a small borderless feathered avatar bottom-right, English captions beside it, 11 scenes timed from Whisper word times (`avatar/transcribe.py` → `avatar/stitch.py` → `words.json`), voice-ducked score + SFX (`audio.py`), `change-cadence` 0 stretches after adding ambient motion (scan band, pulses). Lessons: abstract/poetic lines and 31–34 words per 15 s clip fail (cut-offs, "no logical script"); use concrete cause→effect sentences, ≤28 words, "finish by ~12.5 s". Hindi Whisper needs hand-checking; clips carry a cover-art mjpeg stream (probe `v:0`).

**Standing checklist for every next reel (user feedback on this reel):**
1. **No overlapping components.** Several elements overlapped or crowded (stamps over column text, labels colliding, ticker/caption/avatar proximity). Before rendering: lay out from measured sizes, run an overlap check on every scene at entrance +0.7 s, mid and end (bounding boxes of text/cards/labels, not just page children), and view the frames at full and phone size. Fix the lint first if a human could see an overlap it missed.
2. **No typos.** Proof-read every on-screen string, caption line and the caption/hashtag text against the script before rendering (spell-check pass over `timing.js`/scene copy; check names, e.g. Ravana/Ram/Kumbhakarna, product names, numbers and dates). Include the Hindi spoken text in the avatar prompts.
3. **More tasteful motion.** Go beyond push-ins and sweeps: depth parallax on stills, staggered/choreographed entrances, match-cut or whip transitions with a matching SFX, animated data objects, camera moves that carry across a cut, kinetic type on key words, subtle ambient layers. "Tasteful" = purposeful, eased, never busy; each scene gets one signature move.
4. **Show the people the script names.** When the voice names a character, actor, place or object, show it at that word. Sources, in order: stills from supplied footage (≤2.5 s, commentary use), official press/publicity images with credit when obtainable, a typographic name-card with role as a fallback. **Never generate or illustrate a real person's likeness with AI and never present it as the real person**; fictional characters may use stills from the film only. Check licensing and put credits in the caption. (Stock/press hosts are blocked from this sandbox: ask the creator for images or use frames from the trailer they supply.)

## External reference — `docs/STYLE-ROAST-EXPLAINER.md` (comedy explainer house style, Oct 2026)
The "Roasted & Explained" style for funny/roast/dark-comedy explainers, synthesised from five research briefs (`docs/COMEDY-EXPLAINER-RESEARCH.md` + four creator-supplied). Use it for any comedic reel: the six beats (cold roast → plain truth → wrong-but-right analogy → escalation ×3 → dark turn → toast + callback + send CTA), the four truth tests on **every joke** (remove-the-jokes, mapping, myth, source), the dark dial (default 2, one moment at 3) and its banned list (no suicide/self-harm, religion/mythology, caste/region/gender, named politicians, real tragedies, profanity), `REAL FACT` / `ANALOGY` / `MYTH` truth markers, **no deadpan hosting** (creator, 18 Oct 2026: an expressive, sarcastic host and a hard, high-energy hook in the first 2–3 s; avatar rule R4 applies), and the script template with a "fact carried" column.

## Reel benchmark — `reels/tech/reel-roast-phone-battery` ("Roast of Your Phone Battery", Roasted & Explained #01, 51.5 s, English avatar; Hindi version pending)
The first comedy explainer (`docs/STYLE-ROAST-EXPLAINER.md`): one escalating cooking gag (slow-cooking → oven → roasting → "the friend whose phone sleeps in an oven"), every rung carrying a sourced fact (Apple battery pages, Apple Support 108055, Apple iPhone safety page, Battery University BU-808).
- **Look ("Kitchen Timer"):** the first light palette in a while: warm off-white enamel tiles; meaning-coded green = health, orange → red = heat, magenta = full-charge stress, cyan = the fix. Unbounded 800/900 + Geist Mono + Inter; cover in Anton.
- **New techniques:**
  1. A googly-eyed **battery mascot** (`mascot()` in `site/app.js`): charge level, colour, mouth, brows, sweat, blush, belt (bloats, and the buckle pops), sunglasses, blinks. All of it is a pure function of `t`, and it is the through-line in every scene.
  2. A **heat dial** (top right) that is the step tracker. It drives the warm/cool background glow and clicks with an SFX on each rung.
  3. A **Blender bed whose pillow lifts** (9 hinge frames scrubbed by `t`, `blender/bed.py`). It returns in the oven scene, where it is scrubbed backwards so the pillow slams back down. Projected anchors (`site/3d/bed.js`) keep the mascot, steam and glow glued to the phone.
  4. **Two voice versions from one page:** `timing.py <v>` looks scene starts and cues up by spoken word and writes the joke ladder labels (oven/roasted vs tandoor/kebab). Each version has its own avatar folder, host video and mix.
- **Avatar prompts:** an expressive host needed rule **R16** (an expressive mode with anti-mugging guardrails) in `scripts/check-avatar-prompts.py`. The English clips came back in order, and Whisper dropped "Congratulations" (an energy check found it, and it was added by hand).
- **Pitfalls:**
  - A Blender hinge rotates the wrong way with positive angles about +x (the front edge sinks): use negative angles.
  - An AgX view transform plus about 4× lower light energy fixed a blown-out first render.
  - A shadow-catcher plane leaves a grey rectangle on the cream page: mask the image edges with intersecting linear-gradient masks.
  - Overlapping crossfades double-expose text; use sequential cuts (out in the first half, in in the second).
  - An inline `//` comment inserted mid-line broke `__seek` (the page error was "window.__seek is not a function").
  - A `glob` of the uploads folder picked up every earlier upload; copy the named files only.
- **Mix:** measured on 250 ms windows inside word spans: voice over music + SFX minimum 13.1 dB, median 27 dB, −14 LUFS. The CTA melody waits for the last word, and the SFX duck under speech. Not auditioned.

## GIF benchmark — `gif-prompt-cache` ("Don't break the cache.", horizontal 1600×900, 12 s loop, 10 fps, 120 frames, 1.9 MB)
An architecture GIF on prompt caching. Topic and metaphor were approved from `gifs/research/gif-next-research/research-2026-10-18.md`. Sources: Anthropic and OpenAI prompt-caching docs, plus Lumer et al., arXiv 2601.06007 (tier A).
- **Look:** pale concrete `#eceae4` with a static blueprint grid; steel blue, safety-yellow crane, hit green, miss red, re-write orange. Fonts: Manrope 800, Azeret Mono and Inter.
- **Metaphor (a pre-cast tower):**
  - TOOLS and SYSTEM are the foundation slabs, with one floor per turn.
  - A green scan runs up the tower on each hit (read 0.1×).
  - A timestamp brick pushed into SYSTEM cracks it; every floor above turns red and re-pours (1.25×).
  - The crane moves the brick to the newest floor; after one re-write, everything hits again.
  - Alongside: a cost bar per turn, a 5-minute TTL ring that resets on hits, a cached-prefix bracket, five numbered rules (the current one highlighted) and a measured-savings box.
  - Frame 0 is offset to the red miss, the most explanatory still.
- **Pitfalls:**
  - A drifting background grid made the GIF 7.3 MB, because every pixel changed every frame. A static grid with `paletteuse=dither=none:diff_mode=rectangle` gave 1.6–1.9 MB.
  - The `E(tag, at, par, txt)` helper was called with text and parent swapped (`appendChild is not a function`); it now accepts both orders.
  - tabler has no `tool` icon (`puzzle` is used).
  - Mono labels inside pills need measured widths ("WRITE 1.25×" clipped at 116 px).
- **Validation:** `validate.mjs` reports one finding, the brick passing the TURN 1 label for one frame while it's lowered (deliberate motion). The GIF frames were checked at full size and at an 800 px feed width.
- **Next GIF:** vertical 4:5 with a new palette (not concrete/blueprint/safety-yellow).

## GIF benchmark — `gif-idempotency` ("Your AI agent just paid twice.", vertical 4:5 1080×1350, 12 s loop, 10 fps, 120 frames, 1.6 MB)
An architecture GIF on idempotency keys. The topic and metaphor were approved from two options. The other, retry storms with jitter (sources: AWS Architecture Blog, Google's 20 Aug 2026 us-west1 report on "cascading retries"), is still unbuilt and pairs with this one as a "retries" series.
- **Look:** pale sage with a dot grid, deep-teal ink, brass canisters and valve, oxblood for the duplicate, key blue, and green for replies and "charged once". Fonts: DM Serif Display, Red Hat Mono and Inter.
- **Metaphor:** a pneumatic-tube bank. Canisters move along SVG paths via `getPointAtLength`, so placement stays a pure function of `t`. The reply stalls at a TIMEOUT gate, and an agent timer ring runs out before the retry. A NO KEY / WITH KEY switch flips between two acts in one loop:
  - **No key:** charges 2, and the card is stamped DUPLICATE, $98.
  - **With key:** a valve plus a key store returns the saved response, ALREADY DONE is stamped, and the card is charged once.
  - Frame 0 is offset to the duplicate.
- **Source:** Stripe API reference, "Idempotent requests" (tier A). The agent "stacked retries" claims from blogs were left out (tier C).
- **Validation:** `validate.mjs` reports 0 text findings. Checked at full size and at a 540 px feed width.
- **Next GIF:** horizontal 1600×900 with a new palette (not sage/brass/oxblood, not concrete/blueprint).

## Reel benchmark — `reels/entertainment/reel-king-december-clash` ("Premiere Night", 50.6 s, Hindi avatar, English on screen)
December 2026 box-office war: Fauzi + Ranger (3 Dec) → Dune: Part Three + Avengers: Doomsday ("Dunesday", 16–18 Dec) → King (24 Dec). Built as three numbered clashes, then the date lock and a poll CTA. The end card shows **@sandeshexplains** (no underscore; creator request, 18 Oct 2026).
- **Look:** velvet plum-black + sweeping gold searchlights. One colour per film (crimson King, acid-green Avengers, sand Dune, cobalt Fauzi, gold = money). Bebas Neue (newly vendored) + IBM Plex Mono + Inter; the cover is in Anton.
- **Real posters:** official key art was downloaded from **TMDB** (the website and `image.tmdb.org` are reachable from this sandbox, `media.themoviedb.org` was cut off by the proxy, and the API needs a key). IMDb was not used. Credits are in `site/img/CREDITS.md` and the caption. A film without a poster (Ranger) gets a typographic title card. CineMaterial and PICRYL returned 403 here.
- **New techniques:**
  1. A **December film-strip ribbon** (the through-line) that scrolls to the date each scene is about.
  2. **Marquee-bulb poster frames** with a `t`-driven chase.
  3. Ticket-stub chips (CSS radial-gradient masks).
  4. A **Blender clapperboard** (`blender/clapper.py`, 9 hinge frames) whose slate text is DOM type placed on projected chalk-area anchors. It snaps shut on "बदलेगी" with a flash, shake and a 0.3 s hole in the score.
  5. A **projector-light sweep** every 1.8 s, the ambient layer that satisfies the 2-second rule without cutting any hero visual.
  6. Hindi cues are **word indices checked against expected first letters** (`timing.py`), and the English captions are phrase-mapped onto Hindi word spans.
- **Pitfalls:**
  - A statement that starts with `[` after a function expression with no `;` (`upd[1]=function(){…}\n [..].forEach`) indexes the function: always end `upd[i]=function…` with `;`.
  - `scripts/change-cadence.mjs` now prints per-step diffs with `CC_DEBUG=1`. Pops of about 260×390 px only reach a diff of about 1.9 (threshold 2), so use a full-stage ambient layer.
  - Dhol-style low drums were the masker under soft word endings: duck them extra (`drums * (1 - .45*duck)`), and put brass stabs after the word, not on it.
- **Validated:** `check.mjs` 0 findings (0.25 s steps); `change-cadence` 0 stretches (longest 1.5 s); 29 frames of the final MP4 (frame 0, inside all 7 cuts, scene midpoints, the 25.3 s slice join); host-crop diff 2.6–12 in every scene; mix −14.0 LUFS, voice over music + SFX median 24.4 dB, min 14.0 dB (250 ms windows inside words). Not auditioned.

## TOP VERTICAL BENCHMARK — `reels/science/reel-04-shot-right-now` ("You're being shot right now", "Cloud Chamber", 59 s, fast English avatar) — creator: "this one came out beautifully" (20 Oct 2026)
**Every next reel is measured against this one first** (then the older benchmarks). See "What made it work" at the end of this section: keep those qualities, then beat it.
A physics explainer packed for density: solar neutrinos (through your thumbnail, up through Earth at night), cosmic-ray muons and time dilation, K-40 decays inside you (≈260 bananas), 44 t/day of space dust, and the speed stack (spin → orbit → galaxy). FAST avatar mode (rule R17, ≤48 words per 15 s part).
- **Look:** near-black cloud-chamber haze; one colour per particle kind (cyan neutrino, magenta muon, orange shower, uranium-green decay, amber meteor, white-gold speed). Anybody (variable width) + Fira Code + Inter; cover in Anton on bright cyan with the cut-out host.
- **New techniques:**
  1. **A deterministic Canvas2D particle engine:** particle k is born at k/rate with an integer hash (a sin-hash left lattice gaps), analytic motion-blur streaks, quarter-size bloom. Thousands of particles per frame, still a pure function of `t`.
  2. **Physics guardrails as a build rule:** every slowed or sped-up view carries its factor on screen (1e9×, 30×, ≈110,000×, real time, 4×, 14,400×); three HUD counters run at the true rates since t=0; the air shower doubles per generation and the muon clock runs γ≈23× slow; the Sun is to scale with neutrinos at true speed.
  3. **A Blender rigid-body pour** (Bullet, 260 convex-hull bananas released layer by layer from a kinematic hopper) scrubbed at 24 fps, with decays drawn on the banana pixels.
  4. **A refined host matte:** u2net_human_seg + a temporal median on still pixels + a colour guided filter + inpaint-based colour decontamination (BiRefNet was sharper but 9–36 s/frame).
  5. **Three canvas layers:** base, particles (bloomed), UI on top. Drawing tags/clocks on the base canvas buried them under the streaks.
- **Pitfalls:** a rotating globe must turn west → east (centre longitude *decreases*) and must carry its markers; spiral arms must trail the rotation; slow, local motion (falling showers, a slowly rotating galaxy) reads as static to `change-cadence` — a full-stage scan band every 1.8 s fixed it without cutting any hero; three heavy jobs (matte, Blender, cadence) on 4 cores tripled each one's time; the disk hit 97 % from old `/tmp` matte folders (delete finished reels' work dirs).

### What made it work — the perfections to keep (creator-approved, 20 Oct 2026)
1. **One honest, physical idea per scene, shown as the real phenomenon, not a card about it.** Neutrinos are straight parallel tracks that are never stopped; muons are straight and doubling showers fall around them; decays are wiggly betas and straight gammas; meteors decelerate then burn out; the globe turns west → east. Every visual obeys physics, so "overwhelming" still makes complete sense.
2. **Truth labels on everything non-real-time.** Each slowed or sped-up view prints its factor (1,000,000,000×, 30×, ≈110,000×, 4×, 14,400×, "real time"); the Sun is drawn to scale. Viewers can trust the spectacle.
3. **A live through-line that never lets go:** three HUD counters at the true rates since t=0 (neutrinos per cm², muons through your palm, decays inside you), plus the 1 cm² detector square, appear in every scene, so the density feels like one story.
4. **Hook in the first frame:** frame 0 is already a full-screen neutrino rain with a 100,000,000,000 headline and the voice starting at 0.00 s; the number pays off by the first sentence.
5. **A new, bespoke object per scene (never a reused card):** life-size neutrino screen, layered Sun cut-away with true-speed outflow, Earth cross-section with a lit bed ray, 15 km air-shower ruler with airliner/Everest references and twin relativity clocks, 10×10 palm detector grid + scrolling trace, rotating decay cube, Blender banana pour, meteor sky over a real night-Earth photo, globe → orbits → galaxy speed stack, finale collage.
6. **Family variety (≥10):** Canvas2D particle engine, Blender rigid-body 3D, real NASA/Unsplash photography, depth/tilt sky photo, procedural globe from the Blue Marble texture, analytic Kepler orbits, SVG/Canvas clocks and gauges, kinetic type, cut-out avatar host, synth score + SFX with Geiger-click sonification.
7. **A clean cut-out host.** u2net + temporal median + guided filter + colour decontamination gave a halo-free matte (hair, glasses, hands verified on magenta/cyan/white/black); the host sits bottom-right inside the safe zone and moves in every scene (frame diff on the MP4).
8. **Layer discipline:** base canvas → bloomed particle layer → UI layer on top, so labels and clocks stay readable over thousands of streaks; a soft headline scrim keeps type legible on moving rain.
9. **FAST avatar mode (R17)** carried 170 words in 59 s without sounding rushed because every sentence was a concrete cause → effect with a number.
10. **Density without breaking the rules:** `change-cadence` 0 stretches over 2 s (longest 0.5 s), reached with a full-stage ambient scan band and per-scene motion, never by cutting a hero visual; caption and host kept clear of the Instagram UI zones; mix −14 LUFS with voice 22.7 dB median / 17.9 dB min over music + SFX (measured, not auditioned).
11. **Sequential cuts with a small "dive" and a faint flash** (no double exposure), validated on frames inside every cut and across the slice joins.
12. **Purpose-built cover:** bright cyan ground (pops on a dark grid), the cut-out host with tracks shooting through him, one 1 cm² square, 5 words, checked on the 3-up grid mock.
- **Known headroom:** voice and mix not auditioned by ear; "lives two microseconds" needs a listen (Whisper heard "lifts two microsex"); the render stalled on a per-stroke canvas `blur` filter (use wide faint strokes on the bloomed layer instead); the 66 MB MP4 exceeds GitHub's recommended size; no real footage.

## STANDING RULE — always show the avatar prompts file in chat (user, 20 Oct 2026)
Whenever avatar prompts are written or changed (`avatar-prompts.md`), **send the file to the user in the same reply with `SendUserFile` (display `render`)**, not just a path or a summary. Re-send it after every edit.

## STANDING RULE — avatar emotion must fit the context (user, 20 Oct 2026; rule R18)
The avatar smiles, laughs or emotes only when the moment suits it. Light or good-news lines can smile; serious, harmful or sensitive topics (scams, deepfakes, court orders, loss, tragedy) get a composed serious face, with at most a faint smile on the closing CTA. Write the MOOD line per section from what the sentence says, never from a default 'smile on the hook' template. Logged as R18 in `docs/AVATAR-PROMPT-TEMPLATE.md`.

## STANDING RULE — the "mom's photo" reference reel is the bar for flow, world and host integration (user, 20 Oct 2026)
*"I want all my future reels to have this kind of animation, motion, live action integration, clarity of thought and flow of speech."* Full study: `docs/REFERENCE-REEL-PACKET-JOURNEY.md` (162 s explainer; method = the public `goodnight000/cstack` skills: video-script, animated-video, video-edit, asset-library). Read it before scripting any reel. Rules, in order of impact:
1. **Script = one cause chain about one object the viewer owns** ("the photo your mom just sent"): stake + number + place in the first 9 s; each part is the previous part's problem; **follow one concrete example through every stage**; **plant a setup early and pay it off late**; a signpost before the hardest part; one busted myth; recap that visits every part and lands on the opening experience. Spoken ~2.7 w/s in plain words, complete sentences, every number on screen = voice. Write `time | line | picture | capture` before building.
2. **One continuous world and travelling camera, not scene cuts.** Max ~1 hard cut per 20 s; scenes hand over by match moves (pixels -> rain -> tile field -> city -> tower -> cable). Every beat is an *event* (cause and effect), camera answers it with anticipation/settle; parts arrive staggered; effects are punctuation.
3. **Host lives inside the world:** chest-up, ~15-20% of runtime, appearing to signpost (contract, "remember this", myth, "this is where it matters", meaning), never over a mechanism he isn't pointing at; scene grade/rim-light/spill matches his plate, CG tags and cables sit behind and around him, eyes on lens, small deictic gestures, cuts on speech boundaries. Plan the frame for the composite before filming (room above the head). Test one composite beside an untouched frame before doing all.
4. **Meaning-coded colour + live HUD:** one warm saturated colour for the thing followed, one for infrastructure, red for loss; a running clock/odometer plus a location tag; counters appear on their word.
5. **Bespoke object per claim, real-world anchors at the ends** (real UI/photo of the personal object), hook headline top in the first 3 s, bottom-third condensed captions with the number word in the accent colour, no pill.
6. **QA additions:** run the **mute test** (fresh agent describes the silent, caption-less cut second by second; every claim recoverable), look at consecutive-frame strips of the fastest second, and for ideas use a *fresh brainstorm agent with no production rules* then a separate picker (clarity, surprise, spectacle, cost). Honest framing preserved (illustration labels, slowed-by-N labels).
Existing rules (own visual identity, asset-family variety, safe zones, no cartoon people, voice flow, validation) still apply; this raises the flow/world/host bar on top of them.

## STANDING RULE — Hindi reels go to YouTube: the CTA is "Like, Share and Subscribe" (user, 21 Oct 2026)
Every **Hindi** reel is also posted on YouTube, so its call to action must say and show **like, share and subscribe** (Hindi: "लाइक, शेयर और सब्सक्राइब करें", plus "Sandesh Explains"), not only "follow". Concretely: (1) the avatar script's last line includes it ("... लाइक, शेयर और सब्सक्राइब करिए, Sandesh Explains को।"), so the voice-over asks for it; (2) the end card shows three buttons **LIKE · SHARE · SUBSCRIBE** next to the profile photo and **@sandeshexplains** (held ≥ 2.5 s); (3) the avatar prompts for the final part are written with that CTA from the start, and `caption-hi.md` carries the YouTube sheet (title, description, tags). English-only Instagram reels keep Follow/Save/Comment CTAs. First instance: `reel-upi-chai-journey` (its avatar clips were generated before this rule with "सेव करो, फ़ॉलो कीजिए", so its end card shows the three buttons and part 4 should be regenerated with the new CTA if the creator wants the voice to match).

## GIF benchmark — `gif-coupon-platform` ("Every coupon rule lives in the database.", horizontal 1600×900, 26 s loop, 6 fps, 156 frames, 4.7 MB)
A client case study from a one-page architecture PDF (names omitted): a physical-coupon QR platform (public check, PIN dealer validation, distributor onboarding, HQ control, payments on paper). **Midnight indigo `#0a0b1f` + saffron (the coupon/request) / sky (frontend) / mint (database truths) / rose (rejects, security) / lilac (auth); Sora 800 + Red Hat Mono + Inter; Phosphor + simple-icons marks.** Built as the "super dense architecture" the creator asked for: ~35 independent moving parts on one canvas (a request packet journey public scan → PIN login → validate → HQ read → reverse; the 7-step PIN list and the security-controls list light exactly when their step runs; a lifecycle state machine with a token plus four ghost tokens on the other edges; function list scrolling to the running function; 33 RLS tiles; pg_cron dial; ticker of CI gates; tech-chip marquee; ECG; counters). Frame 0 is offset to the validate moment (`OFF = 5.4`).
- **New technique:** `T()` auto-fit — every text declares its card's right bound (`B(x)`) and is shrunk to fit after fonts load; anything forced under 14.5 px is logged in `window.__fitBad`, so copy gets shortened instead of overflowing. `validate.mjs` lints text overlaps/bounds every 0.1 s and ignores moving labels (`.pk`) and clipped lists.
- **Pitfalls:** Red Hat Mono is ~0.62 em wide: use Inter for sentences and mono only for names/headers; Devanagari/Kannada are not vendored for Inter (use English language codes); a spinning dial must be continuous across the loop (hand = f(u) with a constant rate, not a ramp that wraps); 64 palette colours kept it at 4.6 MB, 96 gave 5.2 MB.
- Next GIF: vertical 4:5 with a new palette.
- **Feedback + fix (27 Oct 2026): "the coupon moves too fast to follow".** A 12 s loop with every event inside it was unreadable even though lint was clean. Fix = readability, not just slowness: (1) a **7-step timeline** (3-5 s each) with a live caption + numbered tracker in the header, (2) a **focus layer** (an SVG mask dims every card the current step does not use, regions ease in/out), (3) the long request/response paths got **>= 1 s each and a comet tail** whose length equals what the dot moved since the previous frame (`FPS` constant in app.js must match the GIF fps), (4) ambient motion that costs bytes (tech-chip marquee, scrolling ticker) was removed to pay for the longer loop: 26 s at 6 fps, 48 colours, 4.7 MB (8 fps would have been 6 MB). Rule: a LinkedIn GIF must carry **one thing to follow per moment**; the story step is named on screen.

## Asset family — 3D models (`assets/models/`, added 31 Oct 2026)
The 3D family now has a library, not just HDRIs: **196 CC0 `.glb` props** (Poly Haven scans, Quaternius streets/buildings/cars/cyberpunk, Kenney low-poly kits, and our own procedural server rack, smartphone with a texturable `screen`, delivery scooter, stove + pot, milk pouch, cell tower, map pin). Use them for the Blender family in the asset-variety rule: `from load_model import place` (`assets/models/tools/load_model.py`), then pick by `previews/*.jpg` and size by `INDEX.json`.
- **Scales differ per pack** (Quaternius street tile 2 m, Kenney 1 m, Poly Haven real metres): always pass `height=` to `place()`; never eyeball.
- **The 2017 Quaternius packs (simple buildings, public transport) are untextured clay**: tint them to the reel's palette. FBX imports of the 2019 Quaternius buildings come in fully transparent: convert from the OBJ.
- **Poly Haven needs a descriptive `User-Agent`** (Python's default gets 403); `kenney.nl` is blocked here but his GitHub starter kits clone fine; Sketchfab models need a login and per-model licences, so they are not vendored (see README for the routes that worked).
- Phone screen content comes from `assets/ui-kit/screens/<theme>/*.png` (generic UI, no real brands). Motion-graphics parts (geofence, grid cells, ray-cast dots, bar chart, glow card) are in `assets/animations/hud-parts/hud.js` and are pure functions of `t`.
- Not yet used in any reel: the first reel that uses them should note which props worked and which needed tinting/rescaling here.

## Asset family — space, Earth and captions (added 31 Oct 2026)
`assets/space/` holds NASA SVS black-hole loops/stills (public domain), NASA Blue Marble/Black Marble/cloud maps, star maps, 10 ESO/Hubble photos, and `blender/earth.py` (day/night Earth with real city lights, clouds, atmosphere rim; test frame checked). `assets/models/nasa/` has satellites/dishes (units differ wildly: always `place(height=)`). `assets/animations/caption-rig/captions.js` is the standard highlighted-caption component (`CAP.html(t, words, opts)`; ≤2 lines, scrim, off-white, Inter 800; load the font before `__ready`).
- **Credit rules:** ESO and ESA/Hubble images are **CC BY 4.0: show the credit line from `assets/space/images/CREDITS.json` on screen and in the caption**. NASA: acknowledge NASA, never imply endorsement, **never show the NASA logos**.
- **Gotchas found while building:** the NASA night-lights image has a dim blue land/ocean underlay, so a naive emission turns the dark side into fake daylight (threshold it); a Blender `Layer Weight → Fresnel` atmosphere glowed across the whole disc, use `|N·view|` for the limb instead; NASA GLBs re-exported through Blender grow ~4× (copy the originals); the Poly Haven and SVS downloads need a descriptive `User-Agent`/plain `http://` URLs; `git clone --filter=blob:none` + `sparse-checkout` is the way to pull a few folders from a huge repo (a plain `git ls-tree -l` on a blobless clone downloads everything).
- Login-gated or blocked items and their steps: `docs/ASSET-LOGIN-STEPS.md` Part B (Pexels/Pixabay/Vecteezy/Videezy, Solar System Scope, Google Earth Studio, Sketchfab/CGTrader satellites, audio libraries, SF Pro/Helvetica Now).

## Reel benchmark — `reels/tech/reel-quick-commerce-itna-jaldi` ("Itna jaldi kaise?", Neon Dispatch, 55.6 s, Hinglish voice-over only)
How quick commerce delivers "10-minute" milk (reported Reuters 13 Jan 2026 stop-promoting story → three decisions before the tap: store geofence, shelf forecast, scan packing). **Creator feedback shaped it:** (1) less text and more visuals from the asset library, (2) dark vivid palette (ink + order orange / store violet / stock lime / alert pink, meaning-coded), (3) Roman Hinglish captions, (4) ONE voice, no stitched feel.
- **Voice pipeline (read `docs/HINGLISH-VOICEOVER-GUIDE.md` §9-10 before any Hinglish/Hindi reel):** OmniVoice, all-Devanagari text (`B`) with the Roman master (`A`) and captions (`cap`); breath-group takes, every take after the first CLONED from the opening take the creator liked; no pause cutting, no tempo change; room-tone bed under the gaps; a **coverage gate** (a clone can silently drop words while the round-trip ratio stays 85-90%; rephrase the line, don't split it); speaker-similarity (WavLM x-vector) + pitch in the pick score. **Pitfall:** `faster-whisper` was fed 24 kHz audio as 16 kHz, so every word time was 1.5x too long (`voice/fix_words.py` rescales); always resample to 16 kHz before transcribing.
- **Look/mechanics:** Black Marble India night lights + HUD stopwatch (hook), Blender doorstep + milk-pouch sprite (bounce drop), Blender scooter sprite with scrolling speed lines that freeze on a word, Blender city diorama + HUD geofence, vivid aisle + HUD forecast bars, Blender phone sprite with a DOM pick-list mapped onto the projected screen quad (CSS homography), pigeonhole grid + scooter scan, neon-sign tagline swap, store-light dots sampled from real night-light peaks + odometers, comment-keyword end card. Caption rig used for the first time. Scene cuts = sequential dip-through-colour (no double exposure). `window.EV` events → `tools/events.mjs` → `audio_mix.py` (layered synth groove by scene, voice-activity ducking with look-ahead, SFX synthesised from page events).
- **Chrome gotcha:** `window.fence` exists in Chromium (Fenced Frame API) and is read-only/null — never name a global `fence`.
- **Validated:** `tools/check.mjs` (overlap, safe zone, caption band; remaining = deliberate eggs-row reorder and the stopwatch "10/MIN" stack), `scripts/change-cadence.mjs` 0 stretches (longest 1.0 s), contact sheets of every scene + cuts, 16 frames of the final MP4 incl. the 28.0 s slice join. Mix: -14.4 LUFS, -1.2 dBTP, voice over music+SFX median 26 dB but **min 6.4 dB** (SFX/cut whooshes near 43.2 s "सिस्टम"; below the 13 dB target), not auditioned.
- **Facts:** Reuters item and Eternal figures are tier B and labelled REPORTED on screen; check Eternal's shareholder letter before posting.
- **Headroom:** no real footage; scooter and phone are simple procedural models; bottom third below the caption is reserved so frames are top-heavy; only mix min below target.

## STANDING RULE — storytelling gate before any script (user, 31 Oct 2026)
*"Research more and work more on improving storytelling skills. The story should be interesting, engaging, with a good flow, and must convey the entire concept. The reel may go over 60 s if the story is gripping."* Read `docs/STORYTELLING-GUIDE.md` before writing any `script.md`: pick topics that pass its section-3 filter (named protagonist, concrete obstacle, a reversal, a showable mechanism, an honest ending), write the **But/Therefore beat sheet with connectors and the open-loop ledger**, run the one-sentence story test, get a cold-read review, and tick the section-5 gate before mockup. `reel-quick-commerce-itna-jaldi` is the cautionary case (a clean list with no reversal). Length is not penalised by Instagram per Mosseri (secondhand report); an unearned second is. Topic shortlist and the current pick: `insights/next-reel-topic-2026-10-31.md`.

## Reel benchmark — `reels/tech/reel-navic-clock-saga` ("The clock that broke India's GPS", "Ground Station", ~118.7 s, Hinglish voice-over only)
The first reel written with the storytelling gate (`docs/STORYTELLING-GUIDE.md`): protagonist = India's own GPS, obstacle = its atomic clocks failing, reversal = the GPS didn't fail, its *clock* did, honest ending = NVS-03 launched 30 Oct but **not yet in service**. Facts tiered in `script.md` (ISRO mission page = A; GPS World/The Week/Spaceflight101 = B on screen as REPORTED). Not claimed: satellite counts beyond "four needed, three working", the clocks' supplier/failure cause, Kargil, a service date.
- **Look:** teal-black `#031417`, amber = clock/time, sky = signals, tomato = error, ivory; Big Shoulders Display 800 + IBM Plex Mono + Inter; cover in Anton. Scope panels with notched corners.
- **New technique — the four-ray solve:** four rays from satellites to a phone dot with an error circle (3 rays leave a ring; the 4th collapses it to a point; a clock error widens it again), 1 ns ≈ 30 cm / 1 µs ≈ 300 m ruler. All pure functions of `t`. The score is four voices (pad, arp, pulse, bell) that **leave with each clock failure** and return on the turn.
- **Voice pipeline lessons:** the cloned-take coverage gate gave both false alarms and real failures. Check the heard text (`audio/qc3.json` words) against the script before rewriting: low cov on numerals/English-ish words was Whisper noise (g8, g9, g12), but g13b really dropped its last clause. Fix by rephrasing/regrouping, never by cutting the take. Whisper input must be 16 kHz.
- **End card:** profile + handle come in with the first CTA line, LIKE/SHARE/SUBSCRIBE follow their words, ≥2.2 s hold with a pulse (`make_timing.py` end = last word + 2.3 s).
- **Mix:** soft SFX (whoosh/pop/ping/buzz) are moved off a word's tail in `audio_mix.py`. Voice over music+SFX median 34 dB, p10 15 dB, min −6.6 dB at two soft word tails before a hit (39.1 s, 116.05 s); −14.3 LUFS, −1.2 dBTP. Not auditioned.
- **Validated:** `check.mjs` (remaining: moving timestamp tag in scene 3, quote box entrance transient), `change-cadence` 0 stretches (longest 1.0 s), contact sheets of the whole timeline. Independent cold read was declined by the creator, so the storytelling gate's cold-read box is not ticked.
- **Creator feedback after v1 ("very few moving and motion components or animations"):** the first render passed `change-cadence` only because a full-frame sweep band counted as change; safe-area occupancy was 28-60 % per scene (mean ~48 %, bar 65 %). Fix = a **density layer** in `site/app.js` (components wrapped around each scene's `r`): per-scene data panels that carry the scene's own facts (signal frame, clock log, separation sequence, system chips, ascent schematic), radar sweeps, pulses travelling the rays, orbiters with trails, marquee tickers, street-map cars and flickering windows, exhaust/smoke particles, and a **rotating hero satellite** (18 Blender yaw frames cross-faded by `t`, `blender/render_turn.sh` + `tools/crop_turn.py`). Mean occupancy 48 % -> ~62 %. **Lesson: a global ambient sweep is not motion; count independent moving parts per scene, and measure occupancy on the contact sheet before calling a reel done.** Marquee strips carry `data-mq` so the lint ignores their clipped text.
- **Pitfall:** a Blender turntable must be rendered with a wider lens than the still sprite (the wings clipped at the frame edge at lens 38; lens 22 fixed it).

## TOP VERTICAL BENCHMARK (storytelling film) — `reels/tech/reel-navic-clock-saga` v3 "3D world" (118.7 s, 30 fps, three.js)
Creator: "beautiful" on the mockup, then built in full (1 Nov 2026). **Study first: `docs/REFERENCE-SYSTEM-DESIGN-018.md`** (the creator's reference film is a continuous 3D world, not animated panels: personal anchor at both ends, data built into the set, algorithms shown running, a "THIS IS CALLED" card per term, few cuts and many camera moves). v1/v2 (flat DOM panels, `site/`, kept as the fallback source) failed that bar even after a density pass.
- **One three.js scene** (`site3d/head.js` + `site3d/tail.js` -> concatenated into `site3d/world.js`; edit the two parts, then `cat head.js tail.js > world.js`): NASA night-lights Earth (day/night shader, amber lights, blue rim), a phone on a desk at India's location, NavIC satellites, rays with travelling pulses, the error disc on the ground, a city of instanced blocks, a rocket pad + rocket, studio sets far from the Earth for cut-aways (satellite with three physical dials, launch stage, the rubidium clock).
- **Powers-of-ten camera:** the hook climbs from the phone's blue dot to orbit (D 0.19 -> 17.5), the phone map scene descends back (reverse climb), the launch is tracked from the pad to orbit, the last scene returns to the dot. `camG(D, el, az, fov)` keeps the India focus consistent so scene joins are continuous. Only 4 dip-cuts (to the satellite-clock studio, the stuck stage, the dead clock, the lab).
- **Pure of `t`:** `window.__seek(t)` hides every 3D object and DOM overlay, then `SCN[scene](t)` shows what that scene needs (`put()` = display + eased entrance). Canvas textures (phone screen, dials) are redrawn each frame.
- **Render:** `tools/render3d.sh` (2 parallel slices, `REEL_FPS=30`, ~0.6-0.8 s/frame in SwiftShader, ~10 min total) + `tools/shots3d.mjs` for stills. Instagram caps at 30 fps, so 30 is enough. Voice, timing and mix are unchanged (`audio/final.wav`, cues via `PT()` on the same `timing.js`).
- **Validated:** `change-cadence` 0 stretches (longest 2.0 s; four static holds were fixed with real motion: faster orbit/camera, dust motes, steam + countdown, a dolly), frames of the final MP4 at the slice join, cuts and the end card, −14.3 LUFS. Not auditioned.
- **Pitfalls:** an `#include` in a ShaderMaterial must start its own line; `E('', css)` elements need `position:absolute` (class-less overlays flowed into the page and vanished); a persistent `lookAt`/rotation set in one scene leaks into later scenes (reset in every scene that uses the object); a Blender-style close-up needs a camera-attached directional light or metals render black; the first dial/studio layout hid under the caption band (check the 1338-1500 px band on every new composition); keep studio sets far from the Earth so it stays out of frame.
- **Headroom:** the Earth texture is blocky at close range during the fast climb; rocket and satellite are simple procedural meshes; the cover is still the 2D-era `cover.png` (re-cut it from a 3D frame); no real footage.

## STANDING RULE — the 3D-world film is the permanent quality floor (user, 1 Nov 2026) — NON-NEGOTIABLE
*"This was a decent output. This needs to be a new checkpoint in terms of visual quality and animation that you can never come down from. All the future reels have to be above this level. This is non negotiable."*
- **Floor = `reels/tech/reel-navic-clock-saga` v3 (`site3d/`).** "Decent" is the creator's own word: it is the minimum, not the target. No reel that is flatter, sparser, less continuous or less polished than it may be shipped, whatever its topic. Each new reel must match it in every row of **`docs/QUALITY-FLOOR.md`** (real lit world not panels, travelling camera with ≤ ~1 cut per 15–20 s, personal anchor at both ends, "THIS IS CALLED" cards, one honest idea per scene with truth labels, real motion, clean layout, final-MP4 frame review, audio rules, branded CTA + purpose-built cover, own identity + a new technique) and beat it in at least one visible way.
- **Two lints are mandatory gates, run while building and before sending:** `bun scripts/change-cadence.mjs <site>` → 0 stretches over 2 s, and `bun scripts/overlay-lint.mjs <site> 0.25` → 0 findings (safe zone, caption band, overlay collisions; deliberate overlays carry `data-ov` and are named in the notes). On NavIC v3 the new overlay lint found 45 issues the older checks missed; all were fixed.
- **Start from the engine, never from flat DOM panels:** copy `site3d/head.js` + `tail.js` (concatenate to `world.js`), plan the camera path first, write the shot list as `time | line | camera | object | label`.
- The floor may only ever go up: when a later reel closes headroom items (real models + env map, bloom/DoF, higher-res close textures, real footage at the anchors), update `docs/QUALITY-FLOOR.md` so the new level becomes the floor.

## STANDING RULE — the 2-second change rule is REMOVED as a gate; explainers must be sketched in logical order (user, 1 Nov 2026)
*"That 2 s rule is causing the story flow to be rushed. That can be removed provided story flow is smooth, continuous and not at all static or boring. Explainers need to have clear visualizations and representations. This one has few of the scenes doing that easily but the others do not really work out well or look good. It should explain like a person who is extremely pro in sketching out visualizations in logical sequence to make sure the person viewing it understands it well."*
1. **Supersedes** every earlier "0 stretches over 2 s" requirement (the 13 Oct 2-second rule, the 14 Oct gentle-handling rule and the `change-cadence` gate in the quality-floor rule). `change-cadence.mjs` stays as an **advisory** report only. Nothing may be shortened, cut or sped up to satisfy it; holds are allowed as long as the frame stays alive and the viewer is learning. `overlay-lint` (0 findings) remains a gate.
2. **Pace follows comprehension, not a timer.** Each visual holds for its reading/understanding time (0.5 s + ⅓ s per word, longer for a diagram), the voice is never rushed to fit, and a scene may run long if the idea needs it. "Not static, not boring" is met by continuous purposeful motion (camera drift, pulses travelling the mechanism, live counters), not by constant swaps.
3. **The "expert sketcher" test for every explainer scene** (add to `script.md` as a scene table): (a) *one question* the scene answers; (b) the picture is **built step by step in the order it is spoken**: frame/axes first, then the objects, then the relationship (arrow, ray, ruler, overlap), then the answer highlighted; (c) each new element appears **on its word** and earlier steps stay visible so the logic accumulates; (d) the key relationship is drawn as geometry (ray, ruler, bar, equation line), never described only in text; (e) a beauty shot with labels (Earth + tags) is not an explanation: if the scene can be understood with the visuals muted-to-captions, it passes, if the viewer must read the narration to know what the picture means, it fails; (f) one new idea per scene, introduced with a "THIS IS CALLED" card only after its picture exists.
4. **Review method:** sketch each scene as 4–6 storyboard stills (step 1…n) before building; a fresh reader should be able to say what each scene taught from the stills alone. Scenes that fail this get redesigned, not decorated.
5. **Known failures of the NavIC v3 film under this rule** (to fix on any re-work): the repeated Earth-plus-labels shots (NavIC intro, "satellite sends a message", "the 4th clock", the final count), the dark city-block scene with only a glowing dot and a ruler, and the unexplained orbit rings; scenes that worked: the error disc collapsing under four rays, the three clock dials failing, the launch ladder, the rubidium clock.

## TOP VERTICAL BENCHMARK (explainer) — `reels/tech/reel-navic-clock-saga` v4 "3D sketches" (118.7 s, 30 fps) — the new quality floor (2 Nov 2026)
Built after the creator removed the 2-second rule and asked for an explainer that "sketches visualizations in logical sequence". Mockup (4 scenes, stepwise stills) approved with "looks ok. build it"; storyboard in `STORYBOARD-v4.md`.
- **New scene grammar:** every explainer beat is a studio set far from Earth (offset groups `gA..gD` in `site3d/scenes4.js`) built **step by step on the spoken words** with all objects AND labels as world objects (text sprites with cached textures, `cardS()` "THIS IS CALLED" cards, ring/disc/bar/arc/shell meshes). Scenes: (A) a gold time-stamp packet flying sat → phone with a travel-time bracket; (B) 30 cm ruler beside two phones, dip cut to three football pitches = 300 m, error dots and a red circle; (C) four translucent sphere shells (shader-clipped to the patch near the phone) with analytic trilateration: circle, two points (one thrown away), clock error inflating all radii, shrink-to-meet; (D) a 4-socket ledger gate with a "WORKING n / NEED 4" counter, a failing lamp, rays + pulses from each satellite to the phone ring, then GPS/GLONASS/Galileo/BeiDou bars vs NavIC-alone; (S12) the same gate with the amber own-clock in socket 4.
- **Tooling added:** `tools/build_world.sh` (head + tail_a + scenes4 + tail_b), `tools/label-lint.mjs` (3D label sprites vs safe zone, caption band and each other; the DOM lint cannot see them), `tools/shots3d.mjs`/`tools/qcsheet.py` (stills and contact sheets). Both lints are **0 findings**; `change-cadence` is advisory only and still lists 3-5 s holds that are now explanatory (rays and pulses, radar rings, breathing bars).
- **Pitfalls:** `Object3D.lookAt` uses world coordinates, so objects inside offset groups must aim at `OFF + target`; a powers-of-ten zoom from 30 cm to 300 m passes through an empty frame (the camera sat below a thin pitch plane and the ground is dark), so a dip cut replaced it; label clamps must be computed in camera-relative units (half-width ≈ distance × tan(fov/2) × 0.5625, safe ≈ 71 %); a patch that edited an in-memory copy and deleted the working file lost the work once: keep generated files split into source parts (`tail_a/scenes4/tail_b`) and rebuild.
- **Headroom:** sat models are still simple; no bloom/DoF; close Earth textures blocky; cover is the 2D-era image; voice and mix not auditioned; the "0.12 s" bracket and "10:00:00.120" are labelled illustrative (not voiced).

## STANDING RULE — cinematic, controlled camera; blocky or mocap humans only (user, 3 Nov 2026)
*"Make sure everything is 3D with genuine and real cinematic camera moves. No drift in camera. Camera motion should be a controlled one. If you need to show humans, try using Minecraft-like or Lego-like or mocap-like humans."*
1. **Everything is 3D** (world objects, labels, UI, charts), not DOM panels; only the header strip, captions and the end card's profile may be DOM.
2. **No ambient camera drift.** Remove idle sway (`sin(t)` wobble), slow constant push-ins and "breathing" cameras. Every camera move is a **designed shot**: a named move (dolly in/out, push, pull, truck, pedestal/crane, orbit, tilt, pan, follow, whip) with a start pose, an end pose, a start and end time tied to a spoken word or event, and an ease (ease-in-out or ease-out). Between moves the camera is **locked off, perfectly still**. Moves are authored as a shot list `time | move | from -> to | ease | motivation` in `script.md`, implemented as keyframes, and verified on frames of the final MP4. A follow-cam on a moving subject is allowed because the subject motivates it (damped, no overshoot).
3. **Humans** may appear only as **voxel (Minecraft-like), brick (Lego-like) or mocap-driven 3D figures** built as real 3D meshes (instanced for crowds). Flat cartoon people (humaaans, Open Peeps, Doodles) stay banned. The earlier "no human-looking characters" rule is amended accordingly; keep figures faceless/simple and non-frightening.
4. Add to `docs/QUALITY-FLOOR.md` row 2: "travelling camera" now means *authored shots*, never drift.

## Reel benchmark — `reels/tech/reel-district-ticket-rush` ("12,569 log aapke aage", "Showtime", 152 s, Hinglish voice-over only)
Explainer on the system design behind Samay Raina's District ticket sale (1 lakh+ tickets in under an hour, "12,569 ahead" queue screenshot). Five steps: spread the sale over 48 h, virtual waiting room (FIFO, ~21 admitted/s), seat hold (Redis `SET NX EX`), idempotency key, rate limits; then an honest "what we can see vs commonly built" scene. Facts tiered in `research/sources.md` (vendor docs = A, press = B, "2 lakh / Rs 40 crore" = C, never used).
- **Look:** stage-black, magenta = demand/crowd, cyan = system, amber = hold, lime = confirmed, red = rejected; Bungee + Cutive Mono + Inter; cover in Anton on hot magenta with an ivory ticket.
- **New techniques:** (1) **voxel (Minecraft-like) people** as instanced boxes sharing one matrix buffer (9,000 figures stand for 1 lakh, labelled "not to scale"), every position a pure function of `t`; (2) **screen-space label placement**: `PL()/PLM()/unp()` place a 3D label or mesh by wanted pixel position and pixel height for a given camera pose (the usable area is y 232-1290), and `clampLabels()` auto-fits labels into the safe box and hides any that leave it (so `label-lint` and `overlay-lint` stay at 0); (3) **authored shot list** (`shot()/lock()`: named move, from/to, eased, locked between) per `script.md` section 13; (4) **word-time cue lookup** `WS(sentence, 'substring|exact')` against the real Whisper words (a miss logs to `window.__ws`, check with `tools/ws.mjs`; Whisper spells brand words in Latin or variant Devanagari, so match on what it actually heard); (5) a **real terminal pane** with typed Redis commands (`OK` / `(nil)`), an arena seat state machine with a hold ring, a live dashboard, and a key-store ledger.
- **Voice:** OmniVoice clone of the creator's voice, 18 breath-group takes, quality gate loosened to an early exit (`ratio>=88`, `|f0-ref|<=12`, `sim>=.90`) after the strict gate ran all 6 candidates per group (~10 min each). Whisper garbled some numbers (the "12,569" line in group g9) and Hindi spellings; **not auditioned by ear: check g2, g9, g11 first**.
- **Pitfalls:** a camera at object height with content placed below it puts that content under the ground plane (frame with the content centre above ground); fonts must be loaded **before** `world.js` runs because label textures are drawn at build time (`index.html` loads the script after `document.fonts.load`); a `WS('x','एक')` substring matched an earlier word and fired a cue 2 s early; pop overshoot made labels exceed the safe width, so `clampLabels` shrinks any label wider than 748 px; a plan (top-down) view reads better than a side view for the bot wall.
- **Validated:** `label-lint` 0, `overlay-lint` 0 (step 0.25 s), 37 frames of the final MP4 incl. both slice joins and every cut. Mix: voice over music + SFX median 36 dB, p10 21 dB, min ~6 dB on soft word tails; -14.6 LUFS, -1.2 dBTP. Not auditioned.
- **Headroom:** the stampede reads as a flat carpet from above; no real footage or photography; bodies are simple voxels; the Hindi pronunciation of numbers needs a listen.

## Reel benchmark — `reels/science/reel-ram-setu-from-above` ("99.98% paani ke neeche", "Survey Sheet", 103 s, Hinglish voice-over only)
Bird's-eye 3D explainer (creator ask, 4 Nov 2026): what satellites can and cannot tell about Ram Setu (ICESat-2 laser bathymetry by ISRO/NRSC, 29 km vs ~48 km, 0.02% above sea level, asymmetric slopes; study says nothing on origin). Paper unreachable here: numbers are tier B (abstract as reported) and labelled so; ESA page 21 Jun 2024 and ICESat-2 six-beam/496 km facts read from search results.
- **Look:** ocean ink, bathymetric turquoise, sand, signal orange, chalk; Archivo Black + Martian Mono + Inter; cover in Anton on orange.
- **New techniques:** top-down/high-oblique authored shots; **photon-to-surface** (6,000 hash-born laser returns fall from the beams as the satellite passes, then the contoured seabed fades in under them); displaced Blue Marble relief plate; shader seabed with 1 m / 5 m contours; ICESat-2 stand-in model; 3D rulers on schematic land; `WS()` now accepts `a|b` alternates (Whisper spells Hindi loanwords many ways).
- **Pitfalls:** the cloned voice silently dropped "29 km" from the closing line twice (Whisper check caught it: rephrase, don't retry); a leftover `var EVL=[]` redeclaration emptied the sound-event list; `PLM` must subtract the group offset like `PL`; `fr()` with near-vertical pitch and a moved target needs a visual check; a build run from the wrong cwd copied the `reels/tech` path into `render3d.sh`.
- **Validated:** `label-lint` 0, `overlay-lint` 0, 22 frames of the final MP4 incl. both scene joins and the end card. Mix -14.5 LUFS, voice over music median 37.7 dB, min 7.6 dB on soft word tails. Not auditioned. **Headroom:** low-res NASA plate at the strait, schematic land and seabed (not survey data), simple satellite, frame 0 map small.

## Reel benchmark — `reels/tech/reel-ray-tracing-backwards` ("Light ulti chalti hai", "Optical Bench", 108 s, Hinglish voice-over only)
Ray-tracing explainer built from a puddle hook (creator ask 4-5 Nov 2026: "more polished and premium 3D assets", "better and more spatial camera movements"; the Pushpak draft was parked). One cause chain about the viewer's own game screen: nature's rays are wasted → send one ray backwards from the eye → reflection/shadow rays → BVH → 1968-2018 history → NVIDIA's claimed 10 B rays/s and the derived ~80 rays/pixel → noise + denoiser → honest hybrid ending. Facts tiered in `research/sources.md` (Cars 17 h/frame = D23, 10 Giga Rays = NVIDIA claim, never the "74 minutes"/"29 hours" blogs).
- **Look:** matte-black optical bench; tungsten = light, white-hot = primary ray, ice blue = reflection, violet = shadow ray, coral = wasted, sage = denoised. Instrument Serif + Martian Mono + Inter; cover in Anton on tungsten.
- **New techniques (premium-render pass, closes the QUALITY-FLOOR headroom items):** HDR studio environment via PMREM (softbox room) on physical materials; a post chain (MSAA scene → depth-of-field with CoC from the depth texture → 2-level bloom → ACES, chromatic aberration, vignette, grain); labels rendered in a second layer after DoF so they stay sharp; **planar puddle reflection** (mirrored camera into a render target, sampled by a shader) so the off-screen tower really shows in the puddle; **a real path tracer in a fragment shader** (1 / 8 / 64 spp, G-buffer, 2-pass edge-aware denoise) used as the 1/8/64 panels; real triangle BVH (median split, depth 6, slab-test path, Möller-Trumbore hit) on a torus knot; `E.dyn` live counters; auto-framing `fitPose`; label pixel-height clamp.
- **Pitfalls:** a whole-scene `sceneAt` loop that stopped one scene early silently never rendered the last scene (found only on a contact sheet); a back wall between camera and scene hid half the frame; labels not registered with the clamp list are invisible to the lints; DoF aperture 1.0 blurs everything (use 0.06-0.2 and CoC = |z-focus|/z·aper); camera too near a big sphere blows it out; Whisper spells Hindi loanwords many ways (matched by `WS()` alternates incl. digits and a `last` flag); a take can silently drop its final sentence (split such sentences into their own breath group); a container restart killed a 90-minute two-slice render → `tools/render_chunks.sh` renders six resumable chunks.
- **Validated:** `label-lint` 0, `overlay-lint` 0 (0.25 s step), 14 frames of the final MP4 incl. cut dips, end card and the five chunk joins (frame diff smooth). Mix −14.3 LUFS, −1.0 dBFS peak; voice over music+SFX median 42.6 dB, p10 20.8, min 4.7 dB at one soft word tail (22.1 s). **Not auditioned.** Hindi pronunciation of "BVH", "RTX" and the numbers needs a listen.
- **Headroom:** the render takes ~1.6 s/frame (DoF cost); the scenes have no real footage or photography; the eye/lamp models are simple; the 1/8/64 panels and the bench are not in one continuous world (dip cuts between 8 of 11 scenes).

## STANDING RULE — natural pauses in every voice-over (user, 6 Nov 2026: "natural pauses lack in your voiceover")
Measured cause (`scripts/voice_pause_report.py`): our cloned takes run sentences together (many sentence boundaries had a 0.0–0.1 s gap) and ignore commas, so the ray-tracing voice had **22% silence and a stop ≥ 0.4 s only every 6.6 s**, against the reference voice's **~31% silence and a stop every ~3 s** (0.8–1.2 s after named terms, questions and reveals, 0.2–0.3 s at commas; `docs/HINGLISH-VOICEOVER-GUIDE.md` §1). The old rule "no pause cutting" protected word integrity but left the delivery breathless.
- **Fix, applied to every new voice and every re-voice:** after the takes pass the flow/coverage gate, run `python3 scripts/pause_inject.py reels/<cat>/<reel>`. It aligns the script's punctuation to the take's Whisper words and, only where the measured gap is shorter than the target (`scripts/pause_rules.py`: `,` 0.26 s, `:` 0.45, sentence end 0.55, `?` 0.90, reveal ("kehte hain") 0.95, ±12% deterministic jitter; per-sentence override via `pause_after` in `script.json`), cuts at the lowest-energy point of the existing gap and inserts **room tone matched to that take's own noise floor** with 20 ms fades (no digital silence, no clicks: click count 15 → 16). Raw takes are kept in `audio/takes_raw` (idempotent). Then run `voice/build_voice.py` (assembles from cached takes; between-group gaps now come from the last sentence's punctuation, not a fixed table) and `voice/make_timing.py` so captions, cues and SFX follow the new word times.
- **Result on the ray-tracing reel:** 36 pauses inserted (+16.7 s): silence 22% → 32%, stops ≥ 0.4 s every 3.2 s, mid pauses (0.4–0.8 s) 5 → 25; reel length 108 s → 122 s. **Required check on every voice: `voice_pause_report.py` within the band (silence 28–34%, a ≥ 0.4 s stop every 2.5–3.8 s) and a click count not above the raw take's.** Still not auditioned by ear.
- **Script-writing consequence:** punctuation now carries timing, so write commas where a speaker would breathe, a colon after an intro word ("Technology:"), a `?` after every rhetorical question, and put the term reveal in its own short sentence ("Ise primary ray kehte hain.").

## Reel benchmark — `reels/tech/reel-billionaire-bill-swipe` ("Billionaire ka right swipe", "Swipe Deck", 106 s, Hinglish voice-over only)
Sarcastic fact-check explainer: the viral "Elon tweeted a bill-swipe app" claim was never posted (Lead Stories, 3 Nov 2026); the idea is then broken down in four lenses (technology, money, morality, ethics). Premium engine (PMREM, DoF, bloom) re-skinned light: blush ground, plum ink, gold = billionaire, green = paid, red = rejected; Unbounded 900 + Geist Mono + Inter; cover in Anton.
- **Techniques:** analytic swipe/stamp-slam/coin physics as pure functions of `t`, an instanced 3,428 voxel crowd, a log-scale ruler, a 1.1% wedge, bespoke object per scene; one cream label style for every 3D label.
- **Lessons:** vertical frames need tight, tall compositions (usable world height ≈ 0.39 × camera distance, width ≈ 0.24 × distance); label-lint flagged stacked station labels (show only the nearest); SFX that overlap word spans drop the voice-over margin: `audio_mix.py` now skips soft cues overlapping a word.
- **Voice pitfall (also fixed for ray tracing):** `scripts/pause_inject.py` must cut only inside real silence (a run of at least 30 ms under 10x floor) and insert quiet low-passed room tone; cutting at a "valley" gulped word tails and the brighter noise hissed. Result: silence ~24-26%, a stop >= 0.4 s every ~4.3 s (below the 28-34% band by design).
- **Validated:** label-lint 0, overlay-lint 0, frames of the final MP4. Mix -14.5 LUFS, voice over music median 42 dB, min ~2 dB at a few soft word tails. Not auditioned by ear.

## Reel benchmark — `reels/tech/reel-spam-call-roast` ("Loan ne aapko dhoondha", "Hold Music", 93 s, Hinglish voice-over only)
Roast explainer on spam calls: Truecaller's ~42 B calls (2025), the 1400/1600 telemarketing series and the reversal (81%/79% of those calls ignored, per Truecaller's CEO), the 18 Sep 2026 TRAI amendment (apps share reports with telcos, undeclared A2P = spam, up to 5 paise/min). Facts tiered in `research/sources.md`.
- **Look:** ink-navy ground, tangerine = ringing/telemarketer, mint = declared, red = blocked, periwinkle = infrastructure; Chakra Petch 700 + DM Mono + Inter; cover in Anton on tangerine. Same premium engine as the billionaire reel, re-skinned dark.
- **Explainer grammar (creator: "use explainer 3D animation style"):** each idea is built step by step on its spoken beat with a "THIS IS CALLED" card (1400·1600, Frequently Blocked, A2P call), the key relationship as geometry (dot wall = 40 M calls per dot, 81/79 bars, toll-booth arm, years wall), not only props.
- **Voice (user feedback applied from the start):** OmniVoice clone at speed 0.92, stricter gate (2.2-3.8 words/s, coverage >= 0.95), no pause injection: ~3.3 words/s, 30% silence, a stop >= 0.4 s every 4.3 s.
- **Pitfalls:** label-lint caught a term card pushing dyn counters into overlap (hide counters when a card shows); wide scenes need <= ±2.4 world units at distance ~20; `put(o,t,tIn,dur,hold)` hold time is the cleanest way to stop stacked labels.
- **Validated:** label-lint 0, overlay-lint 0, frames of the final MP4. Mix −14.6 LUFS, voice over music median 39 dB, min ~7 dB on soft word tails. Not auditioned.

- **v2 rebuild (10 Nov 2026) after creator feedback ("camera not cinematic, explainer 3D not used, feels 2D, explanation not ELI5"):** one continuous spatial colony (your house + doorbell, 1400/1600 lane gate, watchman hut, fraud agents, telco tower, three-arch REPORT/DECLARE/TOLL) that the authored camera travels through (~17 named shots, dolly/crane/orbit/track, no cuts, no drift); each idea is a 3D object built on its word (ring rain, 81/79 bars, FREQUENTLY BLOCKED stamp, toll arm). 94.9 s, 30 fps, `label-lint` 0, `overlay-lint` 0, frames checked at chunk joins, scene starts and the end card. Mix -14.6 LUFS, voice over music median 43 dB, min 7.4 dB. Voice and mix not auditioned.
- **Render pitfall:** the container is reclaimed while the session is idle, which killed 90-minute renders three times. `tools/render_chunks.sh` now renders 12 chunks (~237 frames, ~7 min each) and the session must stay active (a Monitor) until it finishes; the full render then took ~55 min.

## Reel benchmark — `reels/tech/reel-nvidia-spy-case-file` ("Sabke paas bayaan hain, saboot nahi", "Halftone Dossier", 97.2 s, Hinglish voice-over only)
First reel built from the Lemo-Opuscar index (`halftone-dossier`, runner-up `visual-investigation`): the Nvidia CEO letter/"spy plot" story as a case file of status stamps (CONFIRMED / ALLEGED / DENIED / UNPROVEN). Creator asked for more sarcasm and wit (10-11 Nov): the joke engine is the evidence gap (four statements, four empty EVIDENCE slots), never the people. Handling rules (live story, real names, attributed facts, no jokes about the affair or the woman, no likenesses) are in `script.md`; facts tiered in `research/sources.md` (press tier B, letter/board statement not opened).
- **Look:** manila desk, ink, overprint cobalt, marigold; green/violet/tomato/grey status stamps; Alfa Slab One + JetBrains Mono + Inter; cover in Anton.
- **New technique:** a **halftone dot-screen print pass** in the engine's post chain (`mHalf` in `a_engine.js`: two screens at different angles, ink + cobalt, shadows become dots; applied before labels are drawn so text stays crisp), plus 3D rubber-stamp slams (tool drop, scale-down impression, bounce) with shake + flash and a music **hole** before the verdict stamps.
- **Pitfalls:** `S.add(light).position.set(...)` moves the whole SCENE (add returns the scene), objects vanished until fixed; a vertical frame needs objects viewed from d~24-30 (width ~0.29 x d usable), so a 2x2 card board and ~6 unit sheets; screen-space ink text on halftone is only safe if the pass runs before labels; SFX that land on words need a lower VAD threshold (.006) so soft word tails still duck them.
- **Validated:** `label-lint` 0, `overlay-lint` 0 (0.5 s step), 16 frames of the final MP4 incl. chunk joins and the end card. Mix -14.6 LUFS, voice over music+SFX median 39.9 dB, min 4.8 dB at one soft word tail (3.2 s, a stamp landing on "chitthi"). Voice and mix not auditioned. Render in 12 resumable chunks (~55 min).
- **Open:** open Nvidia's letter and board statement (tier A) and re-check the news before posting.

## GIF benchmark — `gif-blast-radius` ("One fibre cut. 25+ products hit.", vertical 4:5 1080×1350, 20 s loop, 10 fps, 200 frames, 2.6 MB)
Topic chosen by the creator from `gifs/research/gif-next-research/research-2026-11-11.md` (option B, blast radius, with the "splitting tower" metaphor). Source: Google Cloud status incident report for us-west1, 20 Aug 2026 (tier A, read 11 Nov), plus the Google SRE book chapter on cascading failures (retry amplification 3 layers x 4 attempts = 64). **Rose-quartz paper `#f7e6e3` + burgundy ink + signal cyan / flare orange / failure red / recovery mint; Familjen Grotesk 700 + Geist Mono + Inter.**
- **Metaphor:** two three-floor towers (campuses; core / platform / apps) joined by a fibre bridge. Six named steps (maintenance, reroute fails, congestion, timeouts to retries, mitigate, split the tower) each carry a verbatim quote from the report. 27 product tiles fail floor by floor; retry dots split 1 > 3 > 9; instrument cards (clock, capacity, latency, attempts-per-click, other regions); last act splits the towers with bulkhead walls, a contained failure, and a four-rule ledger. Frame 0 is offset to the retry peak (step 4).
- **Honesty:** the report gives no percentages and two different time windows, so the bar and latency curve are labelled illustrative and the clock "compressed"; x64 is the SRE book's example; the "split the tower" lesson and rule 4 are labelled as not Google's words; "hit", not "down".
- **Pitfall:** the Write tool turns `\u00b7`-style escapes in JS strings into literal characters, so later scripted patches must match the real characters.
- Next GIF: horizontal 1600×900 with a new palette (not rose/burgundy, not concrete/blueprint, not sage/brass).

## STANDING RULE — pick the film style from the Lemo-Opuscar index (user, 9 Nov 2026)
*"New resource for you to learn from and choose style based on the script. Index it well so that you do refer and use the right style for each video."* Resource: `lemomo-ai/lemo-opuscar` (99 film styles after the 18 Nov 2026 refresh; code/docs MIT, demo films CC BY 4.0 and not vendored). Vendored text-only in **`assets/lemo-styles/`** (`styles/<slug>/{STYLE.md,style.json}`, `DIRECTOR.md`, `TECHNIQUE.md`, `INDEX.json`, licence); the working index is **`docs/LEMO-STYLE-INDEX.md`** (regenerate with `python3 scripts/build_lemo_index.py`, guide text in `scripts/lemo_guide.md`).
1. **Before mockup, every new reel gets a recorded style choice:** classify the script by topic type and story shape with the index's "pick by script type" table, read the chosen style's `STYLE.md` in full (and its "not" paragraph), and add a "Style" block to `script.md` (slug, why it fits, 3 invariants kept, what we adapt, runner-up). A reel without it is not ready for mockup.
2. **`STYLE.md` is the fixed grammar** (look, camera, motion, sound); story, shots, timings and palette choices are ours. Never copy a demo's layouts/characters/text, never name inspirations on screen.
3. **Our standing rules win over a style where they conflict:** distinct palette/fonts per reel, vertical 1080×1920 at 30 fps with the safe zones, authored cinematic camera, spatial 3D where the style allows, no cartoon people (voxel/brick/mocap/object casts only), honesty labels, validation gates, slow natural voice. Index flags: 🎬 needs real imagery/data (skip or ask), 🧍 relies on human-like characters, 🏮 cultural/mythological (never for roast jokes).
4. Read `assets/lemo-styles/DIRECTOR.md` once per reel (benchmark first, story shape, priority sound > rhythm > camera > directing, delivery checks).
5. **Refreshed 18 Nov 2026** (upstream `00a7f9e`, 17 Nov): 33 new styles (`bauhaus-shapes`, `hardcore-info`, `precise-mechanism`, `assembly-line-diagram`, `flow-field`, `map-explainer`, `pen-plotter`, `oscilloscope-math`, `marker-paper`, `sketchnote`, `ipad-sketch`, `spreadsheet`, `pip-simulation`, `security-xray`, `thermal-camera`, `dark-documentary`, `neon-tubes`, `pop-art`, `vintage-collage`, … see `docs/LEMO-STYLE-INDEX.md`), categories re-sorted ("Evidence Films" is gone; each real-data style says so in its own `STYLE.md`), and new rules in `DIRECTOR.md`/`TECHNIQUE.md`: **the language on screen is the film's, not the demo's** (one line in the upper line's place and size, an openly licensed face of the same kind), burned-in subtitles ship as `subtitles_<lang>.srt`, and **✦ styles (`comic-history`, `manga-panels`, `text-flash-cuts`) need an image generator we do not have** (skip unless the creator supplies images; credit generated images as generated). To refresh again: `git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar` (works from this sandbox), copy each `styles/<slug>/{STYLE.md,style.json}` plus `DIRECTOR.md`, `TECHNIQUE.md`, `LICENSE` and `styles/README.md`, classify new slugs in `scripts/build_lemo_index.py` `CURATION` (+ topic rows in `scripts/lemo_guide.md`), run `python3 scripts/build_lemo_index.py`.

## STANDING RULE — new brand: handle `nerdlogic.co` + atom-bracket logo (user, 12 Nov 2026) — supersedes every earlier handle/photo
*"Henceforth all reels will have handle as nerdlogic.co. Profile picture is added here."*
- **Every new reel, cover, GIF and post uses the handle `nerdlogic.co`** (write it exactly like that, lower-case, with the dot; on screen as `nerdlogic.co`, in captions as `nerdlogic.co`; hashtag series tag, if any, `#nerdlogic`). It replaces `@sandesh_explains`, `@sandeshexplains` and the "Sandesh Explains" channel name in end cards, covers, captions, YouTube sheets and CTA copy. (Spoken CTAs say "nerdlogic dot co"; spell it phonetically for TTS, e.g. "nerd logic dot co", and keep the display text `nerdlogic.co`.)
- **Profile picture = `assets/brand/nerdlogic-profile.jpg`** (1024², neon lime `<` atom `>` mark on near-black navy; also `account/profile-nerdlogic-1024.jpg` and `-320.jpg`). Use it, circular with a high-contrast ring, ≥200 px, on every end card and cover chip. The brand colour is the logo's neon lime on navy: give the avatar ring/handle chip enough contrast against the reel's own palette (a dark chip behind the ring when the ground is light). `prototypes/reel-app/public/profile.jpg` (the old creator photo) is no longer used for new work.
- The Hindi CTA rule still holds (like, share, subscribe) with the new name: "... लाइक, शेयर और सब्सक्राइब करिए, nerdlogic dot co को।"; the three LIKE · SHARE · SUBSCRIBE buttons sit next to the new picture and `nerdlogic.co`.
- Reels already rendered (`reel-nvidia-spy-case-file`: end card `@sandeshexplains`, old photo, spoken "Sandesh Explains"; spam-call v2 and earlier) are **kept as shipped** unless the creator asks for a re-brand; a visual re-brand is only the end card + cover chip (re-render the last slice), the spoken CTA needs a regenerated take.
- `caption.md` template (`insights/caption-template.md`): replace the series hashtag and the "Sandesh Explains" line with `nerdlogic.co`; the avatar/clone disclosure line stays.

## Reel benchmark — `reels/science/reel-ram-setu-from-above` v2 ("99.98% paani ke neeche", "Survey Window", 102.5 s, Hinglish voice-over only, nerdlogic.co end card)
Rebuilt on the creator's request (12 Nov 2026: "a better visual strategy from the opuscar library", real data if possible, polished texturing, replace only the CTA take) in the `lidar-survey` style (runner-up `satellite-briefing`; record in `script.md`). Only voice take g12 was regenerated ("... लाइक, शेयर और सब्सक्राइब करें, नर्डलॉजिक डॉट सी ओ को।", Whisper hears "nerd logic dot C O"); every other take and word time is the shipped voice.
- **Look:** cold near-black, desaturated photon ramp, one amber accent, brand lime only on the end card; Barlow Condensed + IBM Plex Mono + Inter; cover in Anton.
- **Real data (all fetched keyless from this sandbox):** NASA GIBS WMS `HLS_S30_Nadir_BRDF_Adjusted_Reflectance` (30 m, 79.15-80.00 E, 9.00-9.40 N, 2048x960, needs width <= ~2048, larger sizes return a blank 22 KB tile); ICESat-2 ATL03 photons from OpenAltimetry (`/data/api/icesat2/atl03?date&minx&miny&maxx&maxy&trackId&beamName&outputFormat=json&client=portal`, returns all six beams, classes noise..high, lat/lon/ellipsoid height; CMR `cmr.earthdata.nasa.gov` lists the granules/ground tracks; `cmr.earthdatacloud.nasa.gov`, ERDDAP and the ETOPO THREDDS tiles were unreachable). `research/fetch_photons.py` (1.1 GB raw, gitignored), `research/export_photons.py` -> `site3d2/photons.js` (216,000 of 1,097,777 returns, 1.5 MB base64).
- **What real ATL03 could NOT give:** a seabed. Two histogram/contiguous-layer estimators returned only surface scatter (bathymetry needs the curated processing of the paper). The film therefore shows the real photon cloud, a real side-on profile ("few returns from the bottom") and an image-brightness relief labelled ILLUSTRATIVE; depths stay REPORTED.
- **New techniques:** photon cloud placed at true lon/lat on a true-scale plate (1 unit = 1 km, vertical x120, x720 in the profile); scan front with relief rising behind it; per-track/per-front point shader; normals from a baked height gradient (derivative normals flicker into stripes on flat land); cloud pixels painted out by normalized blur and disclosed on screen; plate rotated 90 degrees so a 93 x 44 km landscape survey fills a 9:16 frame; follow-cam on the satellite with labels re-placed per frame in the camera frame; ruler B (Rameswaram north cape to Mannar coast) measures 48.9 km on the image.
- **Pitfalls:** transparent rays/rulers render *before* a transparent plate with depth write and vanish (give overlay meshes a higher `renderOrder`); `window.SX` style variables inside an IIFE are not visible in the next file (`var SX = B.SX`); a helper added at the end of one file must be called after its data is loaded; the CPU `git commit -A` of `research/data/raw_*.json` (1.1 GB) was pushed by mistake and had to be removed from history (check `git status` size before the first add in any folder that holds downloaded data; the `.gitignore` for it is in `research/`); disk allowance ran to 0 (delete `/tmp/scr/*` chunk folders of delivered reels).
- **Validated:** `label-lint` 0, `overlay-lint` 0 (0.5 s), stills of every scene, 14 frames of the final MP4 incl. chunk joins and the end card (LIKE/SHARE/SUBSCRIBE appear on their words). Mix -14.5 LUFS, voice over music+SFX median 37.7 dB, min 7.6 dB on soft word tails (measured, not auditioned). **The new CTA pronunciation needs one listen by a person.**
- **Headroom:** no photon-derived seabed; satellite is a procedural stand-in (ICESat-2 is not in the vendored NASA models and there is no GLTF loader in the page); the relief is illustrative; the image has two small cloud-fill smudges.

## Reel benchmark — `reels/tech/reel-ray-tracing-backwards` v2 ("Light Scan", 113.3 s, Hinglish voice-over only, nerdlogic.co end card)
Re-cut on the creator's request (12 Nov 2026: Opuscar process + new spoken CTA + rebrand) in the `hologram-hud` style (runner-up `glass-product`; record in `script.md`). Only voice take g13 is new ("... लाइक, शेयर और सब्सक्राइब करें, नर्डलॉजिक डॉट सी ओ को।", Whisper-checked, split off the old CTA sentence) and g12 was trimmed to its last sentence; every other take is the shipped voice.
- **Look:** near-black navy projector pad with a dot grid; one cold violet hue for wireframes of light, brand lime (#b4f000) spent only on locked values / the ray that counts; Rajdhani + Share Tech Mono + Inter; cover in Anton.
- **Grammar:** all 12 scenes are wireframe objects on one pad (puddle street scan with a rising clip plane, 380-ray lamp, eye + screen grid + primary ray + target-box lock, reflection and shadow rays, a real 5-level BVH on a torus knot, history ruler, GPU die, pixel stack, the four real shader path-tracer panels 1/8/64 rays + denoised, real-vs-guessed columns, solid street + end card). Rolling glyph readouts lock on their spoken word. HUD plates carry every label.
- **Honesty kept:** 10 Giga Rays/s = NVIDIA claim; Cars 17 h/frame = average, reported; ~27 boxes = ideal balanced tree; ~80 rays/pixel = derived paper math; schematic scenes are labelled.
- **Validated:** `overlay-lint` 0 (0.5 s); stills of every scene; frames of the final MP4. Mix −14.4 LUFS, voice over music+SFX median 40.9 dB, min 2.6 dB on soft word tails (SFX trimmed; below the 13 dB target; not auditioned). **The new CTA pronunciation ("nerd logic dot C O") needs one human listen.**
- **Pitfall:** the first scene-9 layout let the roll plate cover the panel labels (found only on the final-MP4 frame, the lint cannot see roll sprites): check each scene's top plate against the content below it on frames.
- **Headroom:** history scene is sparse; no real footage; scenes are dip-free but not one continuous camera path.

## STANDING RULE — captions: small, plain, no border or background (user, 12 Nov 2026)
*"The captions you are adding are too big, so they overlap with components of the reel. Remove the border/background added to the captions."*
- **Plain text only:** no scrim, no pill, no chip, no border, no frosted slab (this overrides the `glass-product` style's frosted-glass subtitle bar). Use `CAP.html(t, words, { plain: true, hi: <reel accent>, ink: '#f1f3f8' })` from `assets/animations/caption-rig/captions.js`: the spoken word is tinted and pops slightly, the rest is off-white, with a soft dark text-shadow for legibility.
- **Small:** 40 px by default (never above ~44 px), at most 2 lines in a 768 px box, kept below the content (content stays above y 1270, captions in the 1330-1450 band). A caption that touches any component is a bug: `overlay-lint` must stay at 0 with the caption box included.
- Reels shipped before this rule (e.g. `reel-ray-tracing-backwards` v2, which uses a chip + scrim at 50 px) keep their captions unless the creator asks for a re-render.

## Reel benchmark — `reels/tech/reel-gta-fake-pixels` ("Game ke 16 mein se 15 pixel AI ke?", "Neon Coast Glass", ~101.6 s, Hinglish voice-over only, nerdlogic.co end card)
Rebuilt from scratch on creator feedback (12 Nov 2026: script weak and not ELI5, visuals hard to follow, "glass-product would be better", bring in NVIDIA/DLSS/gaming, use GTA VI (19 Nov 2026) as the hook, enthusiastic delivery). Ray tracing + DLSS explained as one story: light bounces → one ray per pixel from the eye → 83 lakh pixels x 60 = impossible (Cars 17 h/frame vs 1/60 s = 3.67 M x, paper math) → three cheats (Ray Reconstruction = dot-to-dot, Super Resolution = sticker to poster, Multi Frame Generation = flip-book) → NVIDIA's claim 15/16 pixels AI → honest catch (AI frames cannot see your button press; GTA VI is console-only, DLSS is NVIDIA PC, Rockstar confirmed only a 30 fps target). Facts tiered in `research/sources.md`; script, style record and scene table in `script.md`.
- **Style:** Lemo-Opuscar `glass-product` (runner-up hologram-hud). Black studio, strip-light env baked to PMREM every frame, clear glass block (transmission) holding a made-up neon coast city (all contents opaque), accent family amber = real / rose = AI, brand lime only on the end card. Inter Tight 200 titles (newly vendored) + Inter. **The style's frosted subtitle slab was dropped** (creator rule: captions plain, small, no background/border; `CAP.html(..., {plain:true})`).
- **New techniques:** the film runs the three cheats on its own picture (render-target of the city → sparse-dot "noisy" shader → wipe to clean + rose paint; pixelated-quarter plate under a glass dome; exploded flip-book of six glass slides); a 16-cell glass plate through-line (1 amber real + 15 rose AI, filling as the cheats stack); world-anchored DOM labels projected each frame and clamped into the safe box (so `overlay-lint` stays 0); authored shot list per scene (named move, locked between).
- **Voice:** OmniVoice clone, speed 1.12, pitch target +8 Hz over the calm reference and a pitch-variation bonus in the take score (f0 ~140-165 vs 134 ref; mean pitch variation 3-4 semitones). Not auditioned; the text carries the enthusiasm (exclamations, "Suno!", pauses after reveals). Low Whisper ratios (g1, g8, g9, g11, g13) come from Latin/numeral spellings of Devanagari terms: read the heard text before rewriting (g1 "unnees november" and g8 "dhundhli" may be slightly off: listen once).
- **Pitfalls:** a `var pm` in a later file shadowed the PMREM generator (`pm.fromScene is not a function`); transparent line materials are skipped by the glass transmission pass, so threads inside the block were invisible until `transparent:false`; lights/emissive objects inside glass must be opaque; a 6-unit-tall comparison bar ran into the caption band (size content to y 460-1250 using px/unit at the shot distance); Whisper spells Hindi numbers as digits ("83", "60", "17") so `WS()` alternates must include them, with `last=true` for the second "60".
- **Validated:** `overlay-lint` 0 (0.25 s), stills of every scene, frames of the final MP4 incl. chunk joins and the end card. Mix −14.4 LUFS, voice over music+SFX median 37.8 dB, min 5.8 dB on soft word tails (below the 13 dB target; not auditioned).
- **Headroom:** no real footage; scenes 1-2 are dark; the cases (console vs PC) are simple glass boxes; DoF/bloom not used (the style asks for DoF); no dispersion (three r160).

## Reel benchmark — `reels/tech/reel-gta-fake-pixels/v2` ("Gali ka Game", tilt-shift mohalla, 105 s, Hinglish voice-over only, nerdlogic.co)
Ground-up remake after the creator called the glass-product version "pathetic… not ELI5, visuals not catchy" and asked to explain ray tracing + DLSS "to a 10th-pass person in a remote village". **ELI5 by everyday Indian objects in one continuous, bright, tilt-shift lane** (Lemo `tilt-shift`, runner-up `brick-toy`): jaali holes = pixels (4K = 83 lakh), the moon in a well = light bouncing to the eye, a thread from the eye through every hole = ray tracing, spools + wall clock = cost (Cars 17 h/frame), a rangoli artist joining dots = Ray Reconstruction, a hoarding painter enlarging a small photo = DLSS Super Resolution, a copy-corner flip-book = Frame Generation, a 4×4 phone grid (1 ASLI + 15 AI) = NVIDIA's claim, then the catch (AI frames don't hear your button → lag; GTA 6 is console, DLSS is NVIDIA PC, Rockstar confirmed nothing).
- **New techniques:** a voxel kid + POV phone whose screen is a **render-target game city** (pixelate/grid shader, `B.gameShot` read-back for 2D reuse); tilt-shift post (blur band by screen y) + manual ACES grade; GLTFLoader bundled into `assets/animations/three/three-gltf-r160.min.js` (Poly Haven/Quaternius props in the lane); eye-camera thread raycast that samples real scene colours; analytic rangoli/poster fills driven by `t`; a tabla/harmonium synth score.
- **Pitfalls:** OmniVoice dropped the second half of long groups twice (split g12/g15 into g12b/g15b); Whisper spells Hindi words many ways (`WS()` alternates incl. digits); `overlay-lint` needs `#stage`; `render_chunks.sh` ROOT must climb 4 levels from `v2/tools`; the game car leaves a finite city (modulo its x); a 1 px `Line` ray is invisible at 1080 px (use a tube); cover seek time must land after the grid has filled (or force it).
- **Validated:** `overlay-lint` 0, 0 cue misses, final-MP4 contact sheet incl. all chunk joins. Mix −14.6 LUFS, voice over music median 39.4 dB, min 5.9 dB on two soft word tails. **Not auditioned.**

## Reel benchmark — `reels/science/reel-pushpak-anatomy` ("Pushpak, part by part", 127.7 s, Hinglish voice-over only, nerdlogic.co)
Topic from the creator (13 Nov 2026: "find more topics like Ram Setu… anatomy of Pushpak, exploded view, how it incorporated science, mention the Ramayana movie"). Ram Setu-style topic list in `insights/next-reel-topics-2026-11-13.md`. Facts tiered in `research/sources.md` (film quotes via India.com; ThePrint "lotus-cum-hot air balloon"; Valmiki verses with numbers; Vaimanika Shastra 1918-23 + IISc 1974; our balloon and route calculations).
- **IP rule applied:** the creator asked to rebuild the film's Pushpak from multi-angle stills and explode it; declined (copying the film's production design). Instead: the one TMDB backdrop that shows it (`research/film-stills/`, credits file) appears ≤ 2.5 s, unmodified, credited, as commentary; our exploded model is built only from Valmiki's verses; the shared idea is a generic temple lotus base labelled "OUR TOUCH · NOT IN VERSE"; the balloon diagram is a generic passenger balloon.
- **Style:** Lemo `teardown` (indexed labels with verse numbers as the bill of materials, layers lift on one axis, closes back into one object). Temple gold + crystal on lapis night; Syne 800 + Fragment Mono + Inter; captions plain 40 px.
- **New techniques:** staggered explode with back-ease overshoot (`explodeAt`), petals that open with the explode; camera poses solved per scene with `fitV` (screen-y fit of two world points) and a `focus(layerY, dolly)` helper for pedestal/macro/engine shots; analytic thought rings, carrier swirl, vent airflow, hot/cold air density clouds, 25-balloon pop grid, chariot shatter, route that grows by `setDrawRange` stop to stop on a NASA GIBS relief map, a simple RLV landing with a motivated pan; word cues by `CUE(sentence, substring)` snapped to the nearest Whisper word.
- **Voice:** OmniVoice clone, 33 breath groups, speed 0.92; pauses: comma pauses injected, between-group gaps capped at 0.6 s → a stop every 2.8 s, none over 1.5 s, ~2.6 words/s; `voice_pause_report` silence 39 % (above the 28-34 band, counted from many micro-gaps). Whisper heard "27 km" for "सत्ताईस सौ" → rephrased "दो हज़ार सात सौ".
- **Pitfalls:** a camera pose written in absolute coordinates while the scene lives in an offset group showed an empty frame (always add the group offset); kill commands whose text contains the target name killed the shell again (keep the PID in a file); the map's route needed a numerically solved pose (project Lanka/Ayodhya for candidate poses) and the headline hidden once the stop labels arrive.
- **Validated:** `overlay-lint` 0 (0.25 s), 0 cue misses, stills of every scene. Mix −14.7 LUFS, voice over music+SFX median 41.3 dB, min 9.6 dB on soft word tails (below the 13 dB target). Not auditioned.

## Reel benchmark — `reels/science/reel-surya-tilak` ("Sooraj ko andar kaise laaye?", 109 s, Hinglish voice-over only, nerdlogic.co, CTA "share aur follow karein")
Ram Navami's Surya Tilak at Ayodhya as a village-level explainer: a sunbeam must reach a forehead under three floors of stone on a date that moves each year, so CSIR-CBRI + IIA built a hand-set mirror-and-lens periscope with 19 yearly settings. Facts tiered in `research/sources.md` (PIB and several press pages were 403 here: open first-hand before posting; "gearbox", pipe length and the 2026 duration are not said). Script uses seven everyday observations (roof-hole sunbeam with dust, mirror flash on a wall, lens burning paper, winter/summer shadows, Holi/Diwali dates, radio tuning, a cloud), each tied to a mechanism.
- **Style:** Lemo `white-model` adapted (the model never changes, only the light does), runner-up `teardown`. Warm ivory stone cut-away, brass, tungsten beam; Rozha One (newly vendored) + mono + Inter; plain 40 px captions. The idol is never modelled; temple is a labelled schematic.
- **New techniques:** additive light shafts as scaled cylinders with a `cut` uniform so the beam grows leg by leg, dust points lit only inside the beam; a Sun computed for Ayodhya's latitude and date (73.8° on 17 Apr 2024, 69.4° on 6 Apr 2025) that moves the spot and re-tilts mirror 1; a 19-notch setting wheel; a calendar set reached by light-change cuts; brick figures that each perform a story event (devotee, engineers, astronomer, technician) — **animated procedurally, not mocap**.
- **Voice:** OmniVoice clone, 30 breath groups, speed 0.92; silence 30 %, a stop ≥ 0.4 s every 3.4 s (in band, no pause injection). Whisper spelled g8 ("vaigyanikon ne"), g9 ("bachpan") and g30 ("share") oddly on every retry: needs one human listen.
- **Validated:** `overlay-lint` 0 (0.25 s), 0 cue misses, 46 frames of the final MP4 incl. all chunk joins, both calendar cuts and the end card. Mix −14.4 LUFS, −1.2 dBTP, voice over music+SFX median 46 dB, min 11.6 dB (below the 13 dB target). Not auditioned.
- **Known blemishes:** captions sit over 3D scene content in the crowd close-up (~45 s) and the wheel close-up (~86 s) — the DOM lint cannot see 3D objects under the caption band, so check that band on frames per pose; the "Agle saal, tilak hat gaya" headline appears ~2 s before the date flips; miss geometry and calendar dates are schematic/our approximation (labelled).
- **Pitfalls:** hook blew out with the camera close to a strong spot light; a pipe cut-away faces the camera only with the right `thetaStart`; roof steps hid the filter hood until moved; first headline must be forced visible at t=0.

- **v3 rebuild (14 Nov 2026) after two rounds of creator feedback** ("start too cold, no idol, no real images, people static, temple bland, no music"; then "benchmarks are far better… go way beyond" and "talk about the Ramayana movie, relevant to this reel"). 110.5 s. What changed and what to reuse:
  - **Hook = film vs real:** an official *Ramayana: Part 1* still (Ram against the sun, TMDB backdrop, ≤ 2.5 s, unmodified, credited, comment use) labelled VFX, then a cut to the **real sanctum photo with the idol** (PIB, GODL-India, Wikimedia Commons) where a drawn beam strikes the forehead on the word "asli" with flash + bell. Lines: "Film mein Ram ke peeche ka sooraj, computer ne banaya tha. Par Ayodhya mein, Ram Lalla ke maathe par, asli sooraj utarta hai!"; callback near the end "Na VFX, na bijli, na motor." The idol is only ever the real photo (hook, the 58 mm beat, a billboard inset in the 3D niche); the spot on it is labelled "drawn by us".
  - **Glass temple:** every stone mesh uses one additive fresnel "ghost" material on a near-black ground, so the light path, brass optics, marigold garlands, diyas, flags, petals and the crowd carry the colour. This is what fixed the muddy brown v1/v2 look; a decorated opaque sandstone model was still judged below the benchmarks.
  - **Real-photo plates:** low-res photos (960 px) are shown as a sharp framed card over a dark blurred fill (`plate()` in `site/world.js`, DOM, `data-ov`), never upscaled full-bleed; the 3D render is skipped while a plate is opaque.
  - **People:** hall crowd walks a queue loop (x by `t`, fade at the ends), raises hands at the tilak moments, near devotees bow, a priest does aarti, engineers walk.
  - **Headlines:** key word in a solid colour block; dark gradient scrims behind the headline and caption bands (needed over bright glass).
  - **Music was inaudible in v1** (ducked 32 dB; voice over music median 46 dB). Now `MUS=.38 DUCK=.58 SFXG=.3` plus a limiter that holds the bed ≥ ~13 dB under the voice while speaking: median 16.3 dB, p10 12.3, min 7.2 dB; −14.4 LUFS. **Creator preference: clearly audible music; the old ≥ 19 dB median target made it disappear.** Not auditioned.
  - **Pitfalls:** Wikimedia rate-limits hard (HTML error pages saved as .jpg; a timed-out foreground downloader kept running and overwrote good files: check `file` on every download, keep one downloader, use thumbnail URLs); `GAP[first group] >= .8` in `build_voice.py` put a dead pause after the hook (now .35); lint flags text over a plate's image unless the plate carries `data-ov`.
  - **Not done:** photoreal generated shots (Figma Weave reported the connected account as not linked); figures are still simple brick people; voice and mix not auditioned (new takes g1, g2, g28 need a listen). Engagement checklist: `docs/ENGAGEMENT-BRAIN-NOTES.md`.

## Reel benchmark — `reels/science/reel-jatayu-flight` ("Itna bada pakshi ud sakta hai?", 100.6 s, Hinglish voice-over only, nerdlogic.co, CTA "share aur follow karein")
Film tie-in picked from account data (Ramayana-linked reels did best): the film's Jatayu → Valmiki's "king of vultures" → a real vulture opened up (feather hooks, flight muscle ~25%, hollow bones = 5% skeleton, 9 air sacs, 11.3 km record) → square-cube limit (×4 wing, ×8 weight; kori bustard 19 kg, Argentavis ~70 kg) → the real loss (97% of India's vultures, diclofenac, 2006 ban) → the Jatayu Conservation Breeding Centre, Pinjore. Facts tiered in `research/sources.md`; script and style record (`teardown` in a real sky) in `script.md`.
- **Creator brief: "real images everywhere, ultrarealistic sky, exploded view, cinematic camera".** Every hero is a real photograph, museum specimen or film still (26 Commons photos with licences in `research/photos/CREDITS.md`; 4 TMDB stills, each ≤ 2.5 s, unmodified, credited, comment use). CG only for geometry (ruler, cubes, ladder, vial, Everest cone) and two drawn overlays (flight muscle, air sacs) labelled "drawn" on screen. The Argentavis image is labelled an artist reconstruction, next to a photo of its fossil mount.
- **New techniques:** (1) **real 360° sky domes** (Poly Haven CC0 tonemapped JPGs on a camera-following sphere, midday → sunset cross-fade; tilt the dome ~-0.4 rad so the frame shows clouds, not the hazy horizon); (2) **photo cut-outs as 3D planes at stations along a flight path** with one authored `MOVES` list (camera locked between moves, CSS blur on whips); (3) **film stills as planes in the sky with a slow camera arc** (the "subtle spatial movement" the creator asked for) instead of flat plates; (4) **exploded view from real specimens** (macro feather discs in depth, museum skeleton, bone plate) because no CC0 3D bird/skeleton scan exists; (5) cut-outs by numpy colour key (`b - r` against blue sky) + largest component, re-cut from the 3840 px original for hero birds.
- **Pitfalls:** a transparent sky dome with `depthTest:false` is drawn *after* opaque meshes and hides them (the Everest cone, cube edges): make every scene object `transparent:true`; an apostrophe in a `sed`-inserted label broke the whole page (`node --check site/world.js` after every scripted edit); a bad cut-out (6 px wide albatross) only showed up on the contact sheet; tags are DOM at fixed pixels, so re-check them after every camera-pose change; the voice run took ~2 h for 33 groups on CPU and survived worker restarts only because it is resumable.
- **Validated:** `overlay-lint` 0 (0.25 s), 0 missed cues, every take's heard text carries every script word, pause report in band (silence 36%, a stop every 3.0 s), contact sheets of the timeline. Mix −14.3 LUFS, −1.2 dBTP, voice over music+SFX median 16.4 dB, min 6.4 dB (audible bed, creator preference). **Not auditioned.**
- **Headroom:** birds are still photos on planes (no wing motion); no generated or real video; the sky at the horizon is low-detail; Whisper spelled "share" as "sher" and "Ravan" as "Ravar" in single takes — one human listen needed.

## Reel benchmark — `reels/science/reel-sone-ki-lanka` ("Sone ki Lanka: itna sona hai bhi?", 71.8 s, Hinglish voice-over only, nerdlogic.co)
Second film tie-in built on the Jatayu formula (film scene → real thing → honest limit → present-day twist), shortened to ~72 s after Jatayu's retention curve (first fact by 8 s, follow ask before the last payoff, end on the twist). Story spine = one unit a village viewer owns, the brick: house brick 3 kg vs gold brick 37 kg → all gold ever mined (219,891 t, WGC) is one 22 m cube → 60 lakh bricks → 600 houses, one village → Valmiki describes white buildings with golden doors, windows and rampart (never solid gold) → gold leaf, as the film's art team did on the throne → Indian homes hold about 1 brick in 9. Ledger in `research/sources.md`.
- **Style: `data-physical` + `teardown` (creator's choice), in a bright white-and-gold palace** (first mockups in a dark studio were sent back as not grand enough). Real CC0 PBR textures (Poly Haven brick, marble, white sandstone, metal roughness) and a real sunrise panorama; Antonio 700 + Red Hat Mono + Inter.
- **New techniques:** (1) **PBR gold that reads as metal**: PMREM built from the sky panorama *plus two true-HDR emissive suns* (an LDR panorama alone gave flat mustard), and a **per-brick normal map** (each cell a constant random tilt) so stacks glitter like stacks; (2) **growth as assembly**: the cube is nine layers that drop in, with the tonne counter tied to layers landed; (3) **teardown on one axis**: layers lift apart, an instanced brick stream leaves them, a house rises row by row, then 600 instanced houses spread by distance while the layers are used up; a gate's gold skins lift off white stone on their own axes; (4) a reusable palace kit (`column`, `colonnade`) and per-station shadow boxes.
- **Pitfalls:** the film still is on screen for two short windows, so hide the plinth/balance under it and keep the camera on the previous subject until the still arrives (an early whip left 1.5 s of empty hall); lifted gate skins block any close-up staged near the gate (the mithai and window demos were moved 60 m away); skins facing the camera reflect the horizon and go brown (bow them and add a little emissive); a worker restart killed the voice run twice (resumable, restart with `setsid nohup`).
- **Validated:** `overlay-lint` 0 (0.25 s), 0 missed cues, every take's heard text carries every script word, pauses: a stop every 2.6 s. Mix −14.2 LUFS, −1.2 dBTP, voice over music+SFX median 17.9 dB, min 8.9 dB. **Not auditioned.**
- **Headroom:** the gate teardown is still the weakest scene (flat panels); houses are plain boxes with a door; no depth of field; Whisper spelled "share" as "sher" and "saath lakh eentein" as one word — one human listen needed.

## Reel benchmark — `reels/science/reel-dev-deepawali` ("Devta bhi Diwali manate hain. Par yahi raat kyon?", "Shastra ya Science? Ep 01", 67.8 s, Hinglish voice-over only, nerdlogic.co)
Built from the NerdLogic Growth Playbook (15 Nov 2026): question-first hook, mini-payoff at ~25 s, late twist, one sendable take-away, follow ask before the last payoff, a two-half series badge that fills as the reel resolves. The late twist is our own calculation: on 24 Nov 2026 the full Moon rises 1.3–1.9° from the Pleiades (Krittika, the cluster Kartik is named after) versus 16° in 2025 (`research/moon_check.py`, PyEphem). Facts tiered in `research/sources.md`; the Mahabharata (Karna Parva 33–34) was read first-hand and names **no date**, and its bow is "the Year", not Meru, so the playbook's Meru/Vasuki lines were dropped; contested numbers (84 vs 88 ghats, 10/15/25 lakh diyas, 1985 vs 1991 origin) are never voiced.
- **Style:** Lemo `paper-lantern` (backlit paper lightbox), no figures; Shiva is only a bow and a ray. Indigo + marigold (diya light is the only saturated colour) + moon white; Baloo 2 + Tiro Devanagari (newly vendored) + Inter; Devanagari headlines with a marigold key-word block, plain 40 px Roman captions.
- **New technique:** every picture is a stack of flat canvas sheets on planes at real depths under a perspective camera (sheet = flat colour + fibre grain + warm backlight bleed + rim + baked soft shadow; lamps/stars/Moon are additive "holes" with bloom, a left-to-right/radial reveal shader and flicker). Camera moves are authored per set; light-off/light-on dips are the cuts. A chart helper places the Moon and the real Pleiades star offsets by degrees, so the "16° then under 2°" claim is geometry, not a drawing.
- **Families (8):** paper-lightbox 3D, real photographs (Dev Deepawali CC0, Pleiades NASA/ESA, a real hand photo cut out with a colour key), data objects (orrery with phase renderer, degree bar, day counter), kinetic Devanagari type, space imagery, rough paper page with a pulsing blank, footage-free ambient flicker, audio (own score + SFX + cloned voice).
- **Voice:** OmniVoice clone of the creator's liked take, speed 0.92, 17 breath groups; silence 34 %, a stop ≥ 0.4 s every 4.1 s. Whisper heard g9 "आस्मान में", g16 "चट…धखना", g6 "पलाया": probably Whisper noise, **one human listen needed**. Mix: −14.2 LUFS, −1.2 dBTP, voice over music+SFX median 15.5 dB, min 8.8 dB (audible bed, creator preference). Not auditioned.
- **Validated:** `overlay-lint` 0 (0.5 s), 0 missed cues, 21 frames of the final MP4 incl. all cut dips and the end card; end-card Moon fixed after the first render. Render ~10 min in 12 chunks.
- **Known blemishes:** the hand cut-out has a rough lower edge and a flesh tone against the night (CC BY-SA 3.0, credited in the caption; the adapted image is share-alike); temples read as plain cones; the cluster is drawn brighter than it is beside a full Moon (labelled); no on-screen credit for the hand photo.
- **Publish-day checks:** re-run `research/moon_check.py`, open PIB PRID 1677274, check weather, confirm the Guru Nanak Jayanti date.

## Reel benchmark — `reels/science/reel-pala-frost` ("4°C par bhi pala?", "Khet ka vigyan", 76.7 s, Hinglish voice-over only, nerdlogic.co)
Village-stake explainer chosen from `insights/next-reel-topics-2026-11-17-village.md`: a thermometer reads 4 °C and the field still frosts, because the leaf sits near the ground under open sky and radiates its heat away (clear, still night = worst; cloud sends heat back; cold air pools in low fields), then what helps (evening irrigation, covers, FAO on smoke vs Rajasthan advice), a two-thermometer test and Meghdoot / KCC. Facts tiered in `research/sources.md` (FAO frost handbook ch. 8 = A, Down To Earth Bihar Jan 2024 = A, reported; the "80%" figure dropped; no number for leaf-vs-air difference, readings labelled ILLUSTRATIVE).
- **Style:** Lemo `microscope` adapted (runner-up `lidar-survey`). Pre-dawn steel and graphite, frost-white, cyan = cold air, orange = heat leaving the leaf; Mukta 800 (newly vendored) + Inter; plain 40 px captions; no "EP" badge (creator), series tag "खेत का विज्ञान" only.
- **New technique (first path-traced film in the repo):** eight photoreal **Blender Cycles plates** (Poly Haven CC0 plants, furrow/soil PBR, night/dawn HDRIs; frost on leaves by noise thresholds; polythene tunnel; water in a furrow; two modelled thermometers with textured faces) rendered at 1080×1920 with a widened FOV and a 16-bit inverse-depth pass (`blender/plates.py`, a second cheap EXR render for Z; Blender 5 has no headless compositor). The page (`site/world.js`) shows each as a **depth-displaced mesh** (xy rescaled so the rest pose equals the render, `AMP` 1300 px, depth-based mip-bias rack focus, two render slots for 0.5 s dissolves) under authored shots. Depth maps are sqrt-encoded 8-bit, dilated (MaxFilter 15 + blur 2.5) so DoF-blurred leaf edges don't smear onto the sky.
- **Voice:** OmniVoice clone of the liked take, speed 0.92, 18 breath groups, designed `pause_after` gaps; the long Bihar number sentence failed the coverage gate until it was moved into its own group (g3b). Silence 28%, a stop ≥ 0.4 s every ~4.4 s (stops are long-pause heavy; rhythm kept, below the 28–34 band's density target). Whisper heard "Meghdoot app" oddly in g16: **needs one human listen** (also "ज़मीनी पाला", "पॉलीथीन").
- **Mix:** own cold glass-pad score + event SFX from `window.EV`; voice over music+SFX median 16.1 dB, min 12.0 dB (audible bed, creator preference), −14.8 LUFS, −1.2 dBTP. Not auditioned.
- **Validated:** `overlay-lint` 0 (0.5 s step, 154 samples); contact sheet of 27 frames of the final MP4 incl. all chunk joins, every dissolve and the end card. Render in 12 resumable chunks (~25 min).
- **Pitfalls:** bottom scrim at .97 hid a third of every plate (the plates fill the whole frame, keep the scrim ≤ .8 and start it at y 1250); a depth discontinuity shows as a jagged halo unless the depth map is dilated; Blender 5: `image_settings.media_type='MULTI_LAYER_IMAGE'` before OPEN_EXR_MULTILAYER, multi-part EXR (`OpenEXR.File(path).parts`), `Material.use_nodes` warnings are harmless; polythene needs alpha .22 (not transmission) to read as clear; a worker restart killed both the voice and plate jobs (both resumable, restart with `setsid nohup`).
- **Headroom:** no real frost macro photographs (planned last scale level), no thermal-view pass, plant models are a generic leafy stand-in, close leaf edges still show a soft halo, the cloud in the heat schematic is small and mostly off-frame.

## Reel benchmark — `reels/entertainment/reel-ipl-swap-purse` ("Same price. Same deal?", "Barabar paisa, barabar sauda?", 74.7 s, Hinglish voice-over only, nerdlogic.co, CTA "follow aur share")
IPL 2027 retention-day swap (Hardik Pandya to Punjab, Arshdeep Singh to Mumbai, ₹18 crore each, reported 11 Nov 2026): who got what, and what is left in each purse (₹32.6 cr / 9 slots vs ₹18.6 cr / 6 slots as of 17 Nov, Outlook India; auction 16 Dec, Goa). Topic, source plan and licence table in `insights/next-reel-ipl-2026-11-17.md`; fact ledger in `research/sources.md`. Creator brief: trending IPL topic, a suitable Opuscar style, real images and video where licensed. **No open-licence IPL match footage exists** (the ICC bars it on social), so the reel says on screen and in the caption that it has none.
- **Style:** Lemo `caption-news` (runner-up: `data-physical` for the coins, `telestrator` for rings). Graphite ground, Mumbai cobalt, Punjab crimson, gold = money, brand lime only on the end card; Teko 600/700 (newly vendored, latin + devanagari) + Inter. Slam headlines with one key word on a gold block, a source tag under every figure, plain 40 px captions.
- **Real images:** three PMO/PIB portraits (GODL-India, cropped to exclude the PM, credit chip on each card). No team logos (name chips only). Four more Commons photos were found but not used (Iyer, Ponting, Wankhede, Ahmedabad: the fetcher hit HTTP 429 on Wikimedia; text tiles stand in).
- **New techniques:** 111 leather-textured cricket balls rolling onto a board (one instanced mesh) for Arshdeep's 111 wickets; two coin stacks (1 coin = ₹1 crore, last coin scaled to the fraction) that drop and bounce from analytic physics, PMREM env from an emissive-panel scene; rolling ₹ counters, a 23-over strip, a calendar that highlights 16 Dec, a swap scene where the two cards cross with telestrator arrows.
- **Voice:** OmniVoice clone, 13 one-sentence groups, speed 0.92, coverage-checked by reading Whisper's heard text (low ratios were Latin/numeral spellings of Devanagari words, every script word present). Silence 27%, a stop ≥ 0.4 s every 4.2 s. Mix −14.6 LUFS, voice over music + SFX median 24.3 dB, min 11.3 dB. Not auditioned. Pronunciation of "नर्डलॉजिक डॉट सी ओ" and the money numbers needs one human listen.
- **Pitfalls:**
  - **Devanagari vowel signs that sit above the line (ै, ौ, ॉ) were invisible**: the key-word gold block is a tight inline-block with dark text, so the marks poked out above it onto the dark ground. Give the block `padding-top` ~20 px.
  - A rolling ordinal read "3th", "5th" on the way to "9th": hide the suffix until the number lands.
  - Frame 0 must already be composed: the counters were faded in and the headline arrived at 0.7 s, so the first frame was mostly empty.
  - Coins released 6.5 units above their stack reached the header band; 2.6 units keeps them under it. Flat coin tops reflect the emissive panel as cream discs: raise roughness, lower envMapIntensity.
  - `tools/events.mjs` and `render_chunks.sh` were copied from the pala reel with the wrong folder (`reels/science`): grep the path after any copy.
  - `overlay-lint` flags rolling counters next to their own labels (line-height boxes touching): confirmed on frames, not real overlaps; it also found three genuine safe-zone overflows (x > 918) that were fixed.
- **Validated:** `overlay-lint` 0 SAFE findings (remaining OVERLAP findings are counter-next-to-label boxes, the photo credit chips and the swap crossing, all checked on frames); contact sheet of 24 frames of the final MP4 incl. chunk joins, scene cuts and the end card; grid-first cover (`cover-build.mjs`: two PMO portraits with ₹18 CR plates, "SAME PRICE. SAME DEAL?", checked on the 3-up grid mock).
- **Headroom:** no match footage or video of any kind; people appear only as cropped 2024 PMO photos (India kit, labelled); the Cricbuzz purse page, the clubs' statements and the official 2026 table were not opened; a coin passes in front of a counter for a moment while it falls; the lower third of the frame is caption-only.

## Reel benchmark — `reels/entertainment/reel-ramayana-miracle-bill` ("VFX ka bill", "Radar Sweep", 99 s, Hinglish voice-over only, nerdlogic.co)
Explainer built from the creator's "bill for computed light" brief (Chandrayaan-3 ₹615 cr vs Ramayana Part 1 ₹835–900 cr, both reported; the comparison is called incomplete on screen). Chain: free sunlight → every ray is a question (8.3 M pixels, derived) → DNEG/Interstellar (~100 h per frame, reported; two real papers) → 42 capture cameras (cinematographer, reported) and three captured characters → Jatayu entirely CG vs two live actors → the ledger (render hours and power NOT PUBLIC; two budget numbers that do not match) → back to free light and the CTA. Facts tiered in `research/sources.md`; TRIBE v2 was assessed and not used (not runnable here, CC BY-NC) — `docs/TRIBEV2-NOTES.md`.
- **Style:** Lemo `dark-documentary` (world black until an analytic scan passes; scan-wipe cuts between two live renders). Meaning-coded: ice = real/free, ember = bill, violet = computed light, mint = sourced, rose = uncertain/illustration. Inter 200/600/800 + JetBrains Mono; plain 40 px captions.
- **New techniques:** Schwarzschild null geodesics integrated (RK4) with photons travelling the bent rays; CPU-raycast pixel-grid fan with three showcase rays (land / bounce / stop); instanced voxel rigs with wireframe after-images (actor, three retargeted characters, two live actors); a wireframe CG bird with flapping feather lines; top-down ledger with growing bars; shared `engine.js` post chain + scan materials with `scenes1/2.js` + `main.js` (7 scenes).
- **Voice:** OmniVoice clone, 15 breath-group takes, speed 0.92; heard text carries every script word; silence 27 %, a stop ≥ 0.4 s every 4.6 s. Whisper heard the CTA brand as "NuddLogic": needs one human listen. Mix −14.5 LUFS, −1.2 dBTP, voice over music+SFX median 22.8 dB, min 3.2 dB on a few short soft words (not an SFX: no event there). Not auditioned.
- **Validated:** `overlay-lint` 0 (0.5 s step), 0 missed cues, contact sheet of the final MP4 incl. every wipe and the end card; render in 12 resumable chunks.
- **Known blemishes:** each scene is near-black for ~0.1 s right after the wipe (the scan starts at 0; start `uS` higher next time); the Jatayu bird is dim and thin and the ledger scene is sparse; the sunlit wall reads as a grey window; scenes mostly lack real imagery (honest labels carry the story).

## Reel benchmark — `reels/science/reel-gilli-danda-sweet-spot` ("Sahi jagah par maaro", "Clay Lane", 61 s, Hinglish voice-over only, nerdlogic.co)
Gilli-danda × a cricket bat's sweet spot, tied to SMAT (14 Nov–6 Dec) and the IPL mini-auction (16 Dec, Goa). Chain: a gilli hit at its end flips (end strike), hit in the middle it only slides (same force, different place) → torque = force × distance → a bat's first bending mode: hit mid-blade it shakes, hit at the node ≈150 mm from the tip it stays still, hit at the edge the hand shock spikes → runners on the lane + SMAT/auction chips → CTA. Facts and corrections to the creator's brief in `research/sources.md` (the sweet spot is Rod Cross's vibration node, not the centre of percussion; gada/mythology link, origin age and "scouts watching" dropped).
- **Style:** Lemo `precise-mechanism` (runner-up `marker-paper`), light clay ground `#F1E6D3`, one flat colour per system (marigold = force, sage = stick/bat, grey-violet = vibration/measurement, red-orange = the gilli), own-colour outlines, soft cel (MeshToon 3 tones + back-face outline shader). Bricolage Grotesque 800 + IBM Plex Mono + Inter; plain 40 px captions (light-ground text-shadow swapped by regex).
- **New techniques:** **CMU mocap figurines in 3D** — `tools/bvh3d.mjs` does FK to hip-to-ankle-normalised 3D joint tracks at 30 fps (golf swings 64_01–03 stand in for the danda strike, 02_03 run, 02_01 walk), picks the yaw by cost (figure on the −x side, swing in the x-y plane, loop clips yawed so travel is +x), figures are cylinder/sphere limbs placed per frame, a retargeter aligns the danda tip to the gilli at the voiced strike word; a free-free beam mode-1 shape with a warped coordinate so the node sits at 0.176 L, hits excite it in proportion to the mode value at the hit point (the node hit excites nothing); an authored key-list camera (`camKeys`), runners wrapped on a modulo so traffic is continuous.
- **Voice:** OmniVoice clone, 10 breath-group takes, speed 0.92; heard text carries every script word; silence 25 %, a stop ≥ 0.4 s every 4.9 s. Mix −14.5 LUFS, −1.2 dBTP, voice over music median ≈15 dB (audible bed), min ≈3.7 dB where a strike SFX lands on a soft word tail. Not auditioned.
- **Pitfalls:** `audio_mix.py` `venv = sqrt(uniform_filter1d(v²))` can go slightly negative → NaN → the music/SFX vanished from the mix while LUFS looked fine (the ratio report showed n=4): clip with `np.maximum(0, …)` and check the report's `n`; a golf swing places the figure over the ball (face-on), so the figure overlaps the gilli — accepted, retarget by IK next time; the `.fig`/headline lines must sit inside x 150–918 and y > 140 or `overlay-lint` flags them; a bat built from a wide blade and a narrow neck reads as a bottle (flat blade + dark grip helped, still not perfect).
- **Validated:** `overlay-lint` 0 (0.25 s), 0 missed cues, contact sheets of the final MP4 incl. wipes, chunk joins and the end card.
- **Headroom:** the strike is a golf clip (no real gilli-danda mocap), the bat still reads bottle-like, figures overlap the strike zone, no real photography/footage, voice and mix not auditioned (check the CTA "नर्डलॉजिक डॉट सी ओ" pronunciation).

## Reel benchmark — `reels/entertainment/reel-gta6-vice-city-real` ("Nakli shehar, asli jagah", "Map Flyover", 92 s, Hinglish voice-over only, nerdlogic.co)
Launch-day (19 Nov 2026) GTA VI explainer: the fake city (Vice City) is Miami, its swamp is the Everglades, and Florida's most famous story (Ponce de León's fountain of youth) is the myth. Corrections to the creator's brief are in `research/sources.md` (GTA V ~220 M not 23 crore; the 47.5 crore trailer figure is Take-Two's cross-platform 24 h claim; ₹5,999 only "reported"; sign size/duration and "Techno Gamerz" dropped; "kal" → "aaj").
- **Footage reality:** Pexels, Pixabay and NASA image-library hosts return 403/404 from this sandbox, so there is no stock video. The film is a 3D map world over real **NASA GIBS imagery** fetched keyless (`BlueMarble_ShadedRelief_Bathymetry` and `VIIRS_Black_Marble`, bbox -88..-79 E, 22..31 N, 2048², WMS EPSG:4326). No Rockstar asset of any kind; the Miami sign is our own illustration, labelled.
- **Style:** Lemo `map-explainer` (runner-up `data-physical`); night-lagoon navy, citrus data amber, teal = real, red = myth; Manrope 800 + Noto Sans Devanagari + Azeret Mono + Inter; plain 40 px captions; cover in Anton ("FAKE CITY / REAL PLACE").
- **Techniques:** one three.js scene with studio sets at x offsets (pillars, arena + helicopter lowering the sign, parchment timeline with a 3D MYTH stamp slam and shake, consoles); sorted authored camera keys (unsorted keys skewed a shot); dip cuts only between sets; labels placed by screen projection and clamped into the safe box; instanced gator dots that cluster then spread along the peninsula; cues by Roman caption words (`CW`).
- **Voice:** OmniVoice clone, 10 breath groups, speed 0.92. Whisper heard "66 ke 66 zilon" for "sadsath", so the line was reworded to "har zile mein" and re-recorded (the number stays on screen). Silence 24 %, a stop ≥ 0.4 s every 5.0 s. The CTA brand is heard as "NuddLogic .co": **needs one human listen**.
- **Validated:** `overlay-lint` 0 (0.25 s), 0 missed cues, frames of the final MP4 incl. frame 0, scenes and end card. Mix −14.4 LUFS, −1.2 dBTP, voice over music median 13.6 dB, min −2.3 dB on one soft word ("vice", 36.0 s); not auditioned.
- **Pitfalls:** an 800-px-tall imagery strip ended inside the frame (fetch a larger bbox: south Florida needed lat 22); a stray `}` from a scripted label patch broke the page (`node --check` after every scripted edit); Whisper numerals vs spoken Hindi numbers; `monitor` greps with `tr` need line-buffering or they stay silent.
- **Headroom:** no real footage; arena, consoles and helicopter are simple primitives; the parchment and console scenes are sparse; gator dots are illustrative.

## STANDING RULES — Blender for all animation; earshot + Openverse for audio (user, 19 Nov 2026)
*"All next reels need to compulsorily use Blender for all animations including the background and everything. Also use earshot and Openverse for the audio department."*
1. **Blender renders everything that moves** (objects, backgrounds, camera, data objects, transitions), not three.js/CSS in the page. Only captions, the end card and the render contract (`__seek`, `__reelDurationSec`) stay in the page, which displays the Blender output. Details, pipeline and the render-time budget: `docs/BLENDER-FIRST.md`. Existing reels stay as shipped. The three.js "3D world" quality floor in `docs/QUALITY-FLOOR.md` still sets the *visual* bar; Blender is now the only way to reach it. The mockup step must be real Blender renders with the measured seconds per frame.
2. **Audio uses Openverse and earshot:** `scripts/openverse_audio.py` (open-licence recordings, credits file) and `earshot` (252 code-made SFX bank, kits, `describe/rank/timeline/critique`). Add an audio brief per scene to `script.md`, choose files by earshot evidence, credit every Openverse file in `audio/CREDITS.md` and `caption.md`. Mix targets and the "not auditioned" disclosure still apply. Details: `docs/AUDIO-EARSHOT-OPENVERSE.md`.

## Reel benchmark — `reels/science/reel-supermoon-illusion` ("Big moon? 14% true", "Night Sky Blender", 71.7 s, Hinglish voice-over only, nerdlogic.co)
The first **Blender-first** reel (creator rule 19 Nov 2026): every moving picture is a Cycles render (ghat of 420 instanced diyas with the NASA Moon, an orbit with the true ellipse and the Moon scaling perigee to apogee, a sky comparison of two equal Moons with calipers, Ponzo rails and a fingernail that hides both Moons); the page only seeks the film (`site/seg/film.webm`, 12 fps source) and draws plain captions + the end card. Topic from the creator's pasted plan (24 Nov 2026 Dev Deepawali supermoon); facts tiered in `research/sources.md` (NASA "up to 14 %" is the maximum vs the faintest full moon, never this month's figure).
- **Pipeline:** `blender/film.py SHOT t0 t1 fps outdir w h samples start` (one process = one shot, each frame a pure function of t; sentence times come from `site/timing.js`, so a new voice re-times everything); `blender/render_film.sh` (resumable, encodes each shot to VP9 and joins); `tools/render_chunks.sh` (12 page chunks + mux). Authored camera keys with smoothstep, locked between moves; labels are camera-parented 3D text with cue times.
- **Measured:** ~10 s/frame ghat, 4.4 s orbit, 7 s sky at 720x1280 / 12 samples on 4 cores; ~860 frames ≈ 1.7 h.
- **Blender pitfalls found:** variable-font TTFs render garbled (use Anton / IBM Plex Mono); Blender text has no Devanagari shaping (English headlines only); colours need sRGB→linear; call `view_layer.update()` before reading `matrix_world`; hidden collections do not instance (use `instance_offset`); **camera-parented labels placed far away fall under the ground plane and vanish (put them ~4 units out)**; **emissive HUD text is mirrored in glossy water: set `visible_glossy/diffuse/shadow/transmission = False` on label objects**; a model drawn at real angular size is invisible, so exaggerate and label ("moons drawn larger than life"); a "nail covers the Moon" demo must be sized to the drawn Moon, not the real 1° vs 0.5°.
- **Audio:** earshot bank renders placed on picture moments (`audio_mix.py`); Openverse files were found but the hosts blocked the download (403 freesound CDN, 429 Wikimedia), so none is used. Mix −14.5 LUFS, voice over music+SFX median 22.1 dB, min 8.5 dB. Not auditioned.
- **Validated:** `overlay-lint` 0, contact sheets of the final MP4 incl. cuts and end card, cover checked at phone size. **Headroom:** voice and mix not auditioned; 12 fps source; flat-looking fingernail; no real footage or photography; Devanagari headlines impossible in Blender text.

## Reel benchmark — `reels/tech/reel-gta6-mobile-scam` ("GTA 6 APK? = VIRUS", "Thermal Desk", 74.4 s, Hinglish voice-over only, nerdlogic.co)
Scam-warning + hardware explainer from the creator's 20 Nov 2026 plan: the "GTA 6 mobile download" search leads to malware (security-firm reporting), GTA VI is console-only, and a phone cannot run it (PS5 10.28 TFLOPS, 16 GB, ~200 W whole console; flagship phones lose 50-70 % GPU speed in 20-minute stress tests), ending on Rockstar's own San Andreas (mobile since 2013) from the official store. Ledger with corrections to the plan in `research/sources.md` (no "chip alone 180 W", throttling = stress tests not games, Netflix trilogy / Remote Play / GadgetsNow dropped).
- **Style:** Lemo `thermal-camera` (runner-up `security-xray`): the same desk shown visible, then through a thermal sensor (scan line), then visible again. Graphite + iron palette + tomato (scam) + pale green (official only).
- **New techniques:** (1) **two-pass thermal in Blender**: grayscale temperature render (Raw view, emission = (T-15)/55, animated Gaussian hotspots via node values) -> iron LUT with box downsample, noise, column stripes, vignette; instruments (scale bar, spot meters, bars that grow from their left edge) rendered in a third transparent overlay pass; (2) **scan-line wipe** compositing a visible pass and the thermal pass, both ways; (3) **one continuous world** with authored camera keys (push-in, orbit, truck, dolly, pull-back), stamp slam with camera shake and a red kick light, orbiting file cards, dust, a spinning fan; (4) resumable block render: 96-frame blocks -> VP9 segments (deletes PNGs, ~1.5 GB peak) -> joined `film.webm`.
- **Blender pitfalls:** `transform_apply(scale=True)` also bakes location/rotation unless `location=False, rotation=False` are passed (rotations then pivot around the world origin); a screen-anchored bar must be built with local x = right, y = up, z = depth (box dims in that order) and `facing(cam)` rotation, or it comes out thin and displaced; text rotated with an unrelated tilt loses its camera-facing orientation (compose `facing(cam, roll)`); emissive HUD text mirrors in glossy floors (`visible_glossy=False`); Openverse audio hosts were blocked again (403 freesound CDN, 429 Wikimedia); two labels left on after a cue overprinted at s9: give every label an `off` time.
- **Voice:** OmniVoice clone, 10 groups, speed 0.92; the generation process died once mid-run (resumable, restart with `setsid nohup`). Mix -14.4 LUFS, -1.2 dBTP, voice over music+SFX median 21.4 dB, min 8.6 dB. Not auditioned: check the CTA (g10) and the teraflops line (g4).
- **Validated:** `overlay-lint` 0, contact sheets of film and final MP4 incl. scans, end card and the label fix, cover at phone size. **Headroom:** 12 fps, generic console model, English-only labels, no real footage or photography, voice and mix not auditioned.

## STANDING RULE — crisp text in every Blender reel (user, 20 Nov 2026)
*"Text rendering is piss poor. Do not edit this reel but need this fixed in future reels."* `reel-gta6-mobile-scam` stays as shipped. From now on all on-picture text in Blender films goes through `scripts/blender_text.py` (shaped, supersampled PNG labels, rendered in a separate overlay pass at FINAL resolution with no denoise/DOF, then composited over the beauty pass; Devanagari supported). Never use Blender extruded text curves for readable labels. Details, rules and the test: `docs/BLENDER-TEXT.md`. Check a 1:1 final-resolution crop of the text before every full render.

## Reel benchmark — `reels/science/reel-pumice-raft` ("Rock that floats", "Sea Level Briefing", 63.4 s, Hinglish voice-over only, nerdlogic.co)
Pumice explainer from the creator's 20 Nov 2026 plan: a stone that floats (gas bubbles) -> the May 2026 Bismarck Sea eruption seen by NASA's Landsat 8 (4 Jun) -> pumice rafts reaching the Admiralty Islands -> rafts float months to years, 2012 raft ~400 km² at start -> the Ram Setu floating-stone legend framed strictly as story/faith (never claimed to be pumice) -> your own pumice foot stone. Facts read first-hand from the NASA Earth Observatory page and tiered in `research/sources.md`; "Sicily-sized", the 14-16 Nov report, "billions" and any density figure are NOT used.
- **Style:** Lemo `satellite-briefing` adapted (runner-up `microscope`): analyst grey plate + one amber reading, real NASA image as evidence. Sea teal / pumice cream / amber; Anton + IBM Plex Mono + Inter; plain 40 px captions; cover "ROCK THAT FLOATS" on bright teal.
- **First reel through the crisp text layer** (`scripts/blender_text.py`, `docs/BLENDER-TEXT.md`): all Blender labels are shaped, supersampled PNG planes rendered in a separate overlay pass at 1080x1920 (no denoise, no DOF) and composited over the 720x1280 beauty pass; text is clearly sharper than the previous Blender reels.
- **Pipeline:** `blender/film.py SHOT t0 t1 fps outdir W H samples start` (six shots STONE, CUT, SEA, PLATE, LEGEND, BUCKET, each a pure function of t, word cues from `site/timing.js`), `blender/render_film.sh` (resumable, ~9 s/frame, 760 frames ~1.9 h), `tools/render_chunks.sh` (12 chunks, ~35 min), `audio_mix.py` (earshot bank renders).
- **Voice:** OmniVoice clone, 10 groups, speed 0.92. Whisper wrote the spoken year as a digit ("2020" for "2026"), which tripped the coverage gate three times on g4: reworded to "isi saal Mai mein" and kept the year on screen. CTA heard as "follow share karo nerdlogic .co": needs one human listen. Mix −14.5 LUFS, −1.2 dBTP, voice over music+SFX median 21.7 dB, min 12.7 dB. Not auditioned.
- **Validated:** `overlay-lint` 0 (0.5 s step, 127 samples); frames of the final MP4 incl. cuts and end card; cover on the grid mock.
- **Known weaknesses:** frame 0 is an empty sea (the stone drops in over the first 0.5 s: next time start with the stone already in frame); the NASA plate is a 720x480 thumbnail and shows the plume, not the raft (MODIS GIBS plates were cloud-covered); pumice dots are drawn and labelled illustrative; the eruption plume is stylised spheres; the cutaway is illustrative; the Ram Setu shot is a plain shoreline with a stone (no bridge visible); 12 fps source; voice and mix not auditioned.

## Video benchmark — `videos/entertainment/video-ramayana-prime-focus-bet/full` ("Ramayana ka daav: gross ≠ kamaai", 419.8 s, 1920×1080@30, Hinglish voice-over, nerdlogic.co)
First long-form **landscape** video built to the creator's reference brief (2D flat-vector motion graphics, not Blender): a business case study of Prime Focus / DNEG around the Ramayana film's box office (gross ≠ net ≠ producer share). Creator feedback shaped it: looks approved ("good"), polish had to be clean/premium/fully vector (no grain, vignette, halftone, bitmap), voice "on point, good rhythm, audible talking style", and the Hinglish word **"karz" was mispronounced**.
- **Build:** `site/` = Canvas2D pages (`lib.js` primitives incl. a **vector ₹ glyph**, `scenes_a/b/c.js` = 45 scenes, one per spoken breath group, `app.js` timeline + colour-wipe cuts + plain 40 px captions); scene boundaries come from `timing.js` made by `make_timing.py` from the real voice (`audio/timeline.json`). `tools/render_chunks.sh` renders 16 resumable chunks (2 at a time, ~12 min total) and muxes `audio/final.wav`.
- **Voice:** `script.json` (A = Roman captions, B = Devanagari TTS text) → `voice/build_voice.py` (OmniVoice clone of the liked reference, 45 groups, flow/coverage gate; ~5 min per group on CPU, ~3 h total, container resets killed it several times: the job is resumable, restart it). Read `docs/HINGLISH-PRONUNCIATION-LEXICON.md`: the model mangles Urdu-origin nukta clusters (`कर्ज़`/`क़र्ज़` heard "कर्स"; **use `कर्ज़ा`/`कर्ज़े`**), `तनख़्वाह` (use सैलरी), `ब्याज` (use इंटरेस्ट), DNEG (say "डबल नेगेटिव"), and drops "सौ" in big numbers (spell every part). Low Whisper ratios on numeral/English words are spelling noise: read the heard text before rewriting.
- **Mix:** code-made score (key/tempo per chapter, silence hole before the number), SFX moved into clear windows (`clear_t`), music/SFX capped under the voice (`cap_under_voice`); voice over music median 26.5 dB, p10 20.6 dB, **min −1.9 dB at a few isolated 250 ms windows**; −14 LUFS. Not auditioned.
- **Validated:** `scripts/visual_qc.py` (new; ffmpeg + pixel statistics) verdict clean, flat-region noise 0.51 (grain-free); 45 final-video frames viewed at contact-sheet size, two layout fixes re-rendered (clipped label, card/label overlap), end card holds all of LIKE · SHARE · SUBSCRIBE ≥ 3.5 s; the voice says "like, share aur subscribe" (Hindi YouTube CTA rule).
- **Headroom:** 24 stretches ≥ 1.5 s are visually static once a diagram settles (allowed by the 2-second rule removal, but add ambient motion next time); no tier-A pass yet on Prime Focus filings (FY26 results, debt slide), numbers are reported/estimated and labelled; voice and mix not auditioned, "डबल नेगेटिव", "सैलरी", "इंटरेस्ट" and the CTA brand pronunciation need one human listen; no real footage or photography.

- **Round 2 (22 Nov 2026) on `video-ramayana-prime-focus-bet/full`** after creator feedback (text too small on mobile/TV, use TMDB images, visuals lack context, cover lacks context): captions 58 px (fit to 1740 px), a 64 px scene title + 38 px subtitle on every scene (`TITLES` in `site/app.js`), minimum tag size 38 px, real TMDB posters/portraits (`site/img/`, credited on the end card and in `caption.md`), and a context cover (`cover/cover.png`: poster, "GROSS ≠ KAMAAI", ₹1,547 CR gross vs ₹5,062 CR debt chips). Only one chunk had to be re-rendered after a label collision (g18) — delete just that `/tmp/rpf/chunks/cN.mp4` and re-run `tools/render_chunks.sh`. `visual_qc.py --cuts` crashed on this run (zero-size array) and the no-cuts pass exceeded the time limit, so `qc.json` is from the first render; frames of the final MP4 were reviewed instead. Voice and mix still not auditioned.

## Reel benchmark — `reels/entertainment/reel-gta6-rating-label` ("STEAMY? READ THE LABEL.", "Print Montage", 59.5 s, Hinglish voice-over only, nerdlogic.co)
GTA VI "steamy scenes" reframed as what the rating boards wrote (ESRB M 17+ with the identical seven descriptors as GTA V, read first-hand on esrb.org; PEGI 18 and its pulled summary; Australia/NZ store wording, press-reported). **Creator feedback shaped the look:** the first mockup (`visual-investigation`, text cards) was rejected as "completely textual, no viewer will like this"; the build uses real footage in windows.
- **Style:** Lemo `kino-montage` (runner-up `double-exposure`): real stock footage (Mixkit, Miami night, club, toast, car) graded to one ink→paper print look, one red, −18° bands carrying 2-4 words, red diagonal slab wipes on the beat. Paper `#EFE5D3`, ink `#17122B`, red `#F0364F`; Anton / Inter 800 / IBM Plex Mono; cover in Anton.
- **New techniques:** (1) **a Blender film built from flat emission planes, one frame = one pure function of t, rebuilt per frame in a single process** (`bpy` pip module, run with `/usr/bin/python3` 3.13), text planes in the same render (no denoise) so labels stay crisp — ~1.8 s/frame at 1080×1920, 4 samples; (2) per-window graded frame sequences cached by (clip, size, focus) with a percentile stretch per clip; (3) the **seven ESRB descriptors as seven footage strips**, highlighted on their spoken word; (4) curtain reveals in the ground colour instead of re-cropping textures.
- **Sourcing facts for footage:** Mixkit mp4 URLs work (`assets.mixkit.co/videos/<id>/<id>-720.mp4`, category pages list ~10 ids); Pexels/Pixabay 403, Wikimedia API 429, YouTube reachable (not used). **Rockstar's own policy allows fan footage only non-commercially, so no Rockstar trailer frames or screenshots were used** (monetised channel). Mixkit's Free vs Restricted licence must be checked per clip.
- **Pitfalls:** pip `bpy` 5.3 needs python 3.13 (`/usr/bin/python3`; the default `python3` is 3.11 with torch); `playwright` pinned by `bun install` expects chromium-headless-shell revision 1194, the box has 1243 (symlink `/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell` to the real binary); the shared `captions.js` has hard dark text-shadows that smear on a light ground (two rules; removed in this reel's copy); a Bash call that put the account email in `git -c user.email=...` was refused by a privacy hook — rely on the repo's configured identity instead.
- **Validated:** `overlay-lint` 0, contact sheets of Blender frames and the final MP4 incl. all wipes and the end card, 1:1 caption crops, chunk joins smooth. Mix −14.5 LUFS, voice over music+SFX median 20.5 dB, min 5.9 dB at one soft word tail. Not auditioned.

## Reel benchmark — `reels/science/reel-artemis-ii-ten-seconds` ("One liftoff. Six cameras.", "Live Countdown", 64.3 s, Hinglish voice-over only, nerdlogic.co)
First **real-footage, footage-first** reel built on Lemo `countdown`: NASA's own Artemis II launch cameras shown in real time on one clock (T−20 → 0 → T+), cells rising 1→2→3→4→6, one picture at zero, then splashdown, the press-reported distance record and the catch (the Moon was looped, not landed on; Artemis III 2027 = Earth-orbit docking test, Artemis IV early 2028 = landing, dates can move). Facts and sync evidence in `research/sources.md` and `script.md`.
- **Look:** near-black ground `#06080A`, panels `#0B0E11`, one orange `#FF5B1F` = "now/synced" (clock flips to orange at zero), grey = not synced; Anton digits + IBM Plex Mono + Inter; cover in Anton with four real frames of the same second.
- **Pipeline:** `blender/film.py --prep` caches graded 24 fps JPEG frames per camera range; one Blender frame = flat emission planes with UV-cropped footage + crisp `blender_text` labels, 1080×1920, 4 samples, ~1.3–2.5 s/frame; `render_film.sh` (note: run two ranges by hand if the half-split is wrong), page seeks `film.webm` (24 fps) and draws captions + end card; `audio_mix.py` = ticks, rumble, music hole before zero.
- **Sync method (reuse):** each camera's T0 is measured on frames: the flag shot's NASA field timer, the WB-57's burned-in UTC stamp and SRB flash, the first visible rise (VAB roof) and flame-pixel jump (Orion cam); cells that cannot be matched carry a NOT SYNCED badge. Sources: `images-api.nasa.gov` search → `images-assets.nasa.gov/video/<id>/<id>~medium.mp4` (ffmpeg can range-seek a remote medium file with `-ss`).
- **Rights rules applied:** NASA credited on screen ("FOOTAGE: NASA") and in the caption; no NASA logotype (the official trailer's capsule shot showed it and was dropped), no crew faces or names, no implied endorsement.
- **Pitfalls:** two voice jobs ran at once because the pid file held the `setsid` wrapper, tripling every take (check `ps` for `build_voice`); `render_film.sh` split by `/12` instead of `/24` so half B rendered nothing; a cached Blender material survives `reset()` and crashes the second frame (clear `_mc`); a missing `≈` glyph renders as a block (use `~`); bright plume under captions needs the footage dimmed (done for the CTA scene).
- **Not validated:** voice and mix not auditioned; `overlay-lint` cannot see a video-driven page; countdown clock vs the NASA field timer can differ by up to ~1 s; no native launch-commentary audio; the distance figure is AP-only.

## STANDING DECISION — voice engine and video route (user, 1 Dec 2026)
- **Voice: keep using OmniVoice** (the cloned breath-group pipeline in `ramayana-vs-dangal/voice/` and `vishwaroop/voice/`). The creator chose this knowing the model card says the pre-trained weights are **CC-BY-NC** (code Apache-2.0) and the audio tokenizer is under the Boson Higgs Audio community licence (expanded licence needed above 100,000 annual active users). Don't switch engines or re-raise this unless the creator asks.
- **No GPU machine is available** (this sandbox: 4 CPU cores, 15 GB RAM, no CUDA). Local video diffusion (Wan/LTX/Hunyuan) is off the table. Realism route: real footage (NASA, Mixkit, the creator's own clips, public-domain art via Wikimedia) + CPU-generated photoreal stills with depth parallax + Blender plates, with 2–4 hero shots per reel from **Grok Imagine clips the creator generates and uploads** (composite them as in `ramayana-vs-dangal` shots 2–3: crop the bottom 70 px Grok mark, drop audio, keep overlays). Paid hosted options (Gemini Omni via Composio, Replicate) only if the creator asks. Label generated clips as AI.

## STANDING RULE — free-tier 3D sources only; no paid models (user, 2 Dec 2026)
*"Use only the free tier sources for blender models. No paid models."* Allowed: **Blendkit free assets** (search `https://www.blendkit.com/api/v1/search/?query=<q> asset_type:model is_free:true`; a free asset's `downloads/<id>/?scene_uuid=<any uuid>` returns a signed `.blend` URL with no login; licence per asset is royalty-free or CC0, keep the asset name + licence in the reel's credits), **Poly Haven** (CC0, needs a descriptive User-Agent), **ambientCG** (CC0 materials, `api/v2/full_json`), **Blender demo files / Human Base Meshes** (CC0), **NASA 3D Resources**, and Fab/Megascans or Mixamo free tiers if the creator links an account (they need a login; not reachable from this sandbox). Never buy or use Superhive, KitBash3D, Poliigon paid, CGTrader/TurboSquid paid models. Render hero objects in Blender (Film → Transparent) and composite; never redistribute raw downloaded `.blend` files in the repo (keep renders and the credit line only). First use: `reel-mahabharata-akshauhini` (Blendkit "Diya" clay-lamp scan, royalty-free; ambientCG Wood099, CC0 on the chariot; Blendkit's free "Chariot" was a hand cart, so the two-wheeled ratha is our own model).

## Reel benchmark — `reels/science/reel-mahabharata-akshauhini` ("39 lakh ya 166 crore?", 62.2 s, Hindi cloned voice, nerdlogic.co)
Mythology-as-data explainer from the text itself: Adi Parva II's army unit (patti ×3 seven times, ×10 = akshauhini; 21,870 / 21,870 / 65,610 / 1,09,350) → 18 akshauhinis ≈ 39 lakh (our sum) → Stri Parva 26's 166 crore fallen (421×) → epic, not census → 18 days / armies / parvas. Option-2 realism route (no GPU): CPU RealVisXL stills with depth parallax + Blender objects, all composited in one Blender film.
- **Creator feedback mid-build: "words written in the video are not really helping; voice-over and the related visual should be strong enough."** No headline text in the film; each claim is an object: tokens dropping on their words, the patti formation multiplying ×3 (texture of real tiles, glow on the new ones), 1:1:3:5 ratio bars, 18 army blocks merging, one block vs a 421-block red column the camera climbs, ≠ between them, rows of 18 suns/armies/leaves. Only honesty tags and plain subtitles remain. Apply this to every next explainer.
- **When the image model refuses an object** (four-wheeled carts for a ratha twice, a printed book for a palm-leaf manuscript twice, a candle on the manuscript), build it in Blender instead: `blender/ratha.py` (two-wheeled chariot + ambientCG wood) and the palm-leaf fan in `film.py` (`leaf_tex`, Adi Parva verses in ink, Blendkit clay-diya scan as light).
- **Voice pitfalls:** the clone dropped "पाँच" inside a long patti sentence (digit-suppressed Whisper caught it); splitting the sentence fixed it. Whisper spells words several ways (रत/रथ, हाती, गोड़े, 18): word cues take `a|b` alternates. Sentence boundaries now snap to heard punctuation or to the sentence's first word (`tools/timing.py`).
- **Validated:** overlay-lint 0 (0.5 s), 22 frames of the final MP4, cover on the 3-up grid mock. Mix −14.5 LUFS, voice over music+SFX median 24.0 dB, p10 15.5, min 1.8 dB on near-silent word onsets. Not auditioned; g6 "एक ही ग्रंथ" and the CTA brand need one listen.
- **Headroom:** the ratio-bar scene is small in frame; the 18-pattern scene is empty for ~2 s before its rows; animal/soldier tokens are flat cut-outs; 24 fps film source.

### v2 rework (2 Dec 2026) — creator: "blender components should be animated and have motion; cinematic, not a school-like study video; QC that motion exists"
v1 was rejected. v2 is a lit, animated Blender world (`blender/kit.py` + `blender/film2.py`, 12 shots, each frame a pure function of t) graded in post (`tools/post.py`: depth haze, sun rays, bloom, AgX-like curve, split-tone, grain), with a Grok Imagine clip as the hook (labelled AI VIDEO) and free rigged assets (Blendkit warrior/elephant/draft horse, own ratha).
- **Motion QC is now a gate:** `scripts/motion_qc.py <mp4> <shots.json> <prefix>` (optical flow; camera = similarity fit, object = residual p97; PASS needs object motion in ≥ 50 % of samples and no static stretch > 1.5 s). v1 failed 7 of 12 shots; v2 passes 12 of 12. Low-texture frames (a smooth column against sky) are judged by frame difference, or the check reports false "static".
- **Cinematic look that worked:** a low backlit sun (3–4°) behind the subject, long shadows toward the camera, ground to the horizon; the flat noon-ish light of the first relight read as "study video".
- **Parallel rendering:** cloud sessions as render workers with sparse checkouts (`tools/remote_render.sh`, segments pushed to `claude/mbh-render-*` and spliced by `tools/assemble.sh`; local `exr_*` re-renders override cloud segments). Workers hit the 5-hour usage limit and one ran out of memory, so keep a local fallback.
- **Pitfalls:** 21,870 rigged pattis exceed 15 GB — use a box proxy where a patti is a few pixels (`patti_proxy`); Blender's camera clip_end (3 km in `kit.camera`) hid the ground under a 42 km climb and showed a navy band below the horizon; a sun just below the frame plus post sun rays washed a whole shot out (rays 0 there); a re-grade by editing the JSON sidecars needs the PNGs deleted (post skips PNGs newer than their EXR).
- **Headroom:** realistic warrior model kept to backs and distance; 24 fps film source; totals' fifth pillar sits at the frame edge; voice and mix not auditioned.

## STANDING RULE — reuse existing cloud worker sessions; don't create new ones (user, 4 Dec 2026)
*"From next reel onwards no need to spin up new code sessions for parallel processing. Use the already used code sessions: it saves the tokens on downloading and setting up the sandbox every time."*
- **Channel:** `SendMessage`/`ListAgents` cannot reach cloud sessions, but `mcp__Claude_Code_Remote__create_trigger` with `persistent_session_id=<worker session id>` and `run_once_at` (1-2 min ahead) fires a prompt into that existing session (it keeps its checkout, installed OmniVoice/bpy/torch and model caches). `mcp__Claude_Code_Remote__list_sessions` finds them (titles "<REEL> voice: gA-gB", "KAUVA/PETRICHOR/DELIM ..."); `unarchive_session` revives an archived one. Delete the one-shot trigger afterwards if it stays listed.
- **Job prompt must be self-contained:** first `git pull origin claude/reel-generation-h3rno2` (the checkout is stale), then the exact command (voice: `ONLY=gA,gB TOTAL=<s> python3 voice/build_voice.py 1.05`; render: `bash <reel>/tools/render_range.sh A B`), push results to a named `claude/<reel>-<job>` branch with `git add -f`, report briefly. A worker that needs a dependency installs it itself and never stops to ask.
- **Pool bookkeeping:** keep a table of worker session ids + what each has installed in the reel's `script.md` ("Worker pool"); give jobs to idle workers first; only create a session when none is idle, and say why. Don't archive workers at the end of a reel (they are the pool).
- Sparse checkouts: a worker's checkout may lack `scripts/`; reel pipelines must be self-contained (e.g. `voice/pause_rules.py`).

## External reference — `JamesDimachkie/make-the-film` (Apache-2.0, read 5 Dec 2026; user: "new resource for your learning")
A 57-line Agent Skill for making a short film from an open brief with custom code renderers and synthesized sound (no video models, no Blender, no frameworks) plus a `TOOLING.md` of tested facts. Read the text, not vendored (nothing copied). What it adds to this repo's own rules:
- **Subject test:** the film is about something animate where things act, react and change one another; say it in two sentences, "this happens, so that happens" (a before/after the viewer can recognise). Same idea as the storytelling gate; use the two-sentence line as the first line of `script.md`.
- **Proof the biggest doubt first:** one cheap test of the riskiest join or contact point (two sides next to each other) before building the rest; keep the idea unless nothing makes it read.
- **Workprint early:** the whole cut end to end with synced sound at low quality as soon as possible, kept as the baseline to judge later passes. Our overlay-only cut of the Hanuman reel (before the Grok clips) played this role.
- **Look, name, change:** inspect first frame, last frame, both sides of every join, the fastest motion at full size and anything small that must be read; name what a viewer would miss; fix the cause; look at the same place again.
- **Deliver what you saw:** verify the delivered file by measurement (clean decode, exact length, A/V sync, headroom) and by eye on frames decoded from that file; report unheard audio as unheard. Useful commands: `ffmpeg -v error -xerror -i film.mp4 -map 0:v:0 -map 0:a:0 -f null -` (silent when clean), `ffmpeg -i film.mp4 -vf "fps=2,scale=480:-1,tile=6x5" -frames:v 1 sheet.png` (frame sheet), and note that **an encoded AAC track can peak higher than the WAV it came from** — measure the delivered file (we already do with earshot/ebur128).
- **Hardware facts (for a GPU box, not this one):** headless EGL opens the CPU renderer (llvmpipe) unless a vendor JSON for `libEGL_nvidia.so.0` is set via `__EGL_VENDOR_LIBRARY_FILENAMES` and `LD_LIBRARY_PATH=/usr/lib64-nvidia` (0.39 ms vs 66 ms a 1080p frame in their test); a declared-but-unread shader uniform is compiled away and binding it by name fails. Their companion `JamesDimachkie/colab-gpu` rents a Colab GPU for renders (untried here).
- It leaves look, sound and pacing to the maker; it is not a style template, so it does not replace the Lemo style record or our identity rules.

## Subconscious memory (dream pass)
`memory/DIGEST.md` is loaded at session start by a hook (`.claude/settings.json`). It is recall across sessions and branches, not authority. Check its **open contradictions** before acting on either side. Record a durable lesson or decision with `python3 scripts/dream/dream.py note --type lesson "…"` and commit it with your work (this repo is public: repo work only). Never hand-edit generated files; see `memory/README.md` and the `dream-pass` skill.

## STANDING DECISION — Opuscar is cleared for use (user, 26 Dec 2026)
*"Go ahead and use opuscar. No licence issues."* Use the vendored styles in `assets/lemo-styles/` for reels, under the film-style rule above. This replaces the earlier "reference-only" instruction. It records the owner's decision; the vendored licence file is unchanged.

## STANDING RULE — semantic clip QC is a MANDATORY pre-assembly gate (user, 23 Dec 2026)
No clip goes into assembly (page, Blender film, ffmpeg concat, GIF) until it has a **PASS** from `scripts/semantic_clip_qc.py`. Full usage, JSON schema and a tested example: `docs/SEMANTIC-CLIP-QC.md`.
1. **Run it on every clip** (AI-generated, stock, or the creator's own) as soon as the clip arrives: `python3 scripts/semantic_clip_qc.py <clips dir|file> --out reels/<cat>/<reel>/qa/semantic-qc`. It extracts START / MID / END plus the fastest-motion second, builds a labelled contact sheet, runs objective checks (decode, black bars, frozen stretches, jumps) and writes a review prompt.
2. **Review the pictures** (Claude with the image viewer, at 1:1 as well as the sheet, or a person) against the seven checklist items: warped face/hands, floating feet, contact shadows and light direction, physics (gravity/momentum/optics), likeness/logo/text errors, ultrarealism, temporal morphing. Record every answer in `review.json` (a note naming the timestamp is required whenever an item fails), then run the verifier again with `--review`.
3. **Verdicts:** `PASS` = admitted. `RE-ROLL` = the clip must be regenerated or replaced, never "fixed in the edit" to hide the defect; the new file needs a new review (reviews are bound to the file's sha256). `PENDING_REVIEW` = not a pass: the clip stays out until reviewed. Exit code `0` means every clip passed; use it as the gate in build scripts.
4. **Keep the evidence:** commit `qa/semantic-qc/semantic_qc.json` (and the contact sheets when small) with the reel, and quote the PASS count in the delivery message. A reel that used a clip without a PASS is not shippable, whatever the other scores say.
5. A deliberate hold (a clip meant to be nearly still) is passed with `--allow-static` and named in the reel notes; it does not waive the other checks.
6. The script only prepares and records: it never looks at pictures itself, and a PASS is only as good as the review behind it. Do not write a review you did not do.

## STANDING RULE — earshot is trusted for voice QC (user, 23 Dec 2026)
Voice QC by **earshot** is accepted. Do not block a reel on re-auditioning the voice beyond that: run the earshot checks that this environment supports, report their result, and carry on. (Report honestly which earshot commands actually ran; if earshot could not run, say so instead of claiming a result. Voice pronunciation of brand/number lines may still be flagged as a note, but it is not a blocking gate.) This supersedes the older "voice and mix not auditioned, needs a human listen" wording as a *blocker*; keep stating plainly what was and was not measured.

**Tooling (24 Dec 2026):** run it with `python3 scripts/earshot_gate.py <wav|mp4> [--stem]` (see `docs/SEMANTIC-CLIP-QC.md`): it extracts the audio, sets the environment, parses the verdict into JSON, and reports `UNAVAILABLE` (never a pass) when the listening models cannot run. Use `--window` on `scripts/semantic_clip_qc.py` to judge only the part of a clip the cut uses. Tests: `python3 -m unittest discover -s tests -v`. A sweep of 12 finished reels (`docs/qc-sweep-2026-12-24/GATE-REPORT.md`) found 37 RE-ROLL clip files; 15 of them are used in the King (8) and Dune (7) assemblies, none in Cold Supermoon; read it before reusing any of those clips.
