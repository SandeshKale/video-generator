# Wedding invitation overlays: Harshal and Kajal (text placement, Devanagari)

Transparent 1080×1920 overlays for a wedding-invitation video (Marathi/Devanagari). Ten scenes, one idea each.
This folder holds **overlays only**: no footage, no music, no end card. Drop them over the invitation footage in any editor.
Category note: `reels/personal/` is a new category (personal family work, not an @nerdlogic.co content series); the repo's three existing categories do not fit.

## Look
Maroon plaque with a double gold border, gold-gradient headings, cream body text, a drawn marigold-and-mango-leaf toran at the top,
a medallion on the plaque edge (lotus / diya / rings / marigold), diya row with a marigold chain at the bottom, scattered petals,
interlocked rings on the celebration and closing scenes. Fonts (all vendored in `assets/fonts/`, OFL): Rozha One (headings), Yatra One,
Tiro Devanagari, Mukta 700 (body). The plaque is 90 % opaque maroon so the text reads on dark or bright footage (checked on both).
The family's separators ("—", ";") are kept as small gold marks.

## Files
| path | what |
|---|---|
| `overlays/NN-name.png` | final composite per scene (ornament + text), 1080×1920 RGBA |
| `layers/text/…`, `layers/deco/…` | the same scene split: text only / ornament only, so text can rise and shimmer separately |
| `sprites/*.png` | petals (3), marigold bloom, glow, sparkle, shimmer band for the motion in the spec |
| `placement-spec.json`, `ANIMATION-SPEC.md` | scene order, in/out times, per-overlay motion and compositing notes |
| `brief-text.json` | the family's wording, verbatim: the single source of truth |
| `build.mjs`, `scenes.html` | generator (`bun build.mjs`) and the page it renders (HTML/SVG, Playwright Chromium, HarfBuzz shaping) |
| `tools/preview.py`, `preview/` | contact sheets (`contact-dark.png`, `contact-light.png`) and each scene over dark and light stand-ins |
| `tools/verify.py`, `qa/verify.json` | gate: wording, forbidden-word check, PNG geometry and safe zone |

## Rebuild and check
```bash
cd reels/personal/wedding-harshal-kajal-overlays
bun build.mjs && python3 tools/preview.py && python3 tools/verify.py   # last one must print "issues: 0"
```
To change a word: edit `brief-text.json` **and** the matching line in `build.mjs`; `verify.py` fails if they disagree.

## Safe zone
Everything visible sits inside x 150–918 and y 140–1536 (Instagram UI and phone crop). Lowest ornament ends at y 1523. Text is at least 42 px (names 64–120 px).
