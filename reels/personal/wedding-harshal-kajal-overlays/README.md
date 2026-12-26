# Wedding invitation overlays: Harshal and Kajal (text placement, Devanagari)

Transparent 1080×1920 overlays for a wedding-invitation video (Marathi/Devanagari). Ten scenes, one idea each.
This folder holds **overlays only**: no footage, no music, no end card. Drop them over the invitation footage in any editor.
Category note: `reels/personal/` is a new category (personal family work, not an @nerdlogic.co content series); the repo's three existing categories do not fit.

## Look ("Royal Paper-Cut Arch", v2)
Mined from the repo's strongest reels: reel-dev-deepawali's stacked paper sheets at real depth with baked soft shadows and warm backlight bleed,
reel-vaikuntha-ekadashi's diya on a scalloped gold rule, reel-sone-ki-lanka's metal-reading gold and grain pass, reel-surya-tilak's marigold garlands.
- **Layered arches:** an ivory jaali sheet behind a deep-maroon brocade sheet, both cusped (ogee) arches with a baked drop shadow between them.
- **Materials:** true gold-foil gradients (multi-stop, with hard specular bands) on the border, medallion, rings and all gold text; maroon silk with a fine brocade pattern, edge vignette, top-light and a grain pass; ivory with a faint jaali engraving.
- **Ornament:** foil border + ivory hairline + pearl line following the arch, corner filigree volutes with a jewel, lotus flourish between gold rules, a medallion (lotus / diya / rings / marigold) at the arch tip, scalloped rule with glowing diyas and a marigold chain, a marigold-and-mango-leaf toran.
- **Depth:** petals in two tiers (far = small and crisp, near = large and soft-focus), warm halo and diya glow.
- **Type:** Rozha One (names, headings), Yatra One, Tiro Devanagari, Mukta 700 (body); honorific on its own smaller line above each name; diamond-rule dividers; the family's "—" kept as a gold mark between rules. Smallest text 40 px.

## Files
| path | what |
|---|---|
| `overlays/NN-name.png` | final composite per scene (ornament + text), 1080×1920 RGBA |
| `layers/<name>/…` | the same scene split into 8 layers (glow, back, frame, toran, petals-back, lights, petals-front, text) plus `deco` (all but text), for parallax |
| `sprites/*.png` | petals (3), marigold bloom, glow, sparkle, shimmer band for the motion in the spec |
| `placement-spec.json`, `ANIMATION-SPEC.md` | scene order, in/out times, per-overlay motion and compositing notes |
| `brief-text.json` | the family's wording, verbatim: the single source of truth |
| `build.mjs`, `scenes.html` | generator (`bun build.mjs`) and the page it renders (HTML/SVG, Playwright Chromium, HarfBuzz shaping) |
| `tools/preview.py`, `preview/` | contact sheets (`contact-dark.png`, `contact-light.png`) and each scene over dark and light stand-ins |
| `tools/motion_preview.py`, `preview/motion-proof-*.mp4` | runnable proof of the spec (unfurl, toran drop, wipe reveal, shimmer, parallax, petals) |
| `tools/verify.py`, `qa/verify.json` | gate: wording, forbidden-word check, PNG geometry and safe zone |

## Rebuild and check
```bash
cd reels/personal/wedding-harshal-kajal-overlays
bun build.mjs && python3 tools/preview.py && python3 tools/verify.py   # last one must print "issues: 0"
```
To change a word: edit `brief-text.json` **and** the matching line in `build.mjs`; `verify.py` fails if they disagree.

## Safe zone
Everything visible sits inside x 150–918 and y 140–1536 (Instagram UI and phone crop). Lowest ornament ends at y 1523. Text is at least 40 px (names up to 112 px). Build also fails if any text line touches a corner ornament.
