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

## Final invitation video (render/)

The footage edition composites eleven supplied clips with compact text pages (kept off faces), physics petals, a damped toran and the
supplied sitar track. 58.0 s, 1080x1920, 30 fps, H.264 + AAC stereo.

```
bun build-footage.mjs                      # text pages + plates -> footage/  (exact wording check: footage/verify-footage.json)
python3 render/make_audio.py <music.wav> <out>            # beat-gridded excerpt, fades, -14 LUFS
python3 render/render_final.py <clips_dir> <out>/timing.json <out>
ffmpeg -i <out>/video-noaudio.mp4 -i <out>/final-audio.wav -map 0:v:0 -map 1:a:0 -vf hqdn3d=3:2:6:4.5 -c:v libx264 -preset medium -crf 23 \
  -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart final/harshal-kajal-wedding-invitation-final.mp4
python3 render/qa_final.py <final.mp4> <out>/timing.json <qa_dir>
```

- **Order and clips:** invocation shot01, deities shot02, couplet shot05-reroll, groom shot03, bride shot04, muhurat shot06,
  साखरपुडा shot11, हळदी shot07, शुभ मंगल सावधान shot08-reroll3 (phere), venue shot10, closing shot09-reroll. The two pre-events come
  before the wedding scene, in date order (matches the edit order in the family's updated prompt sheet).
- **shot11 is used only up to 3.42 s,** slowed to fill its 4.7 s scene: after about 3.6 s a second, pin-like ring appears in the
  bride's other hand.
- **`shot08` and `shot08-reroll` are not usable:** both have a cloth partition between the couple.
- **Music:** Chanakya (Rishab Rikhiram Sharma, live). The first 35 s of the file is spoken introduction, so the excerpt starts at 50.8 s
  and ends on the quiet passage near 109 s. The track is commercial: get a licensed copy or permission before posting it publicly.
- **Spellings:** cross-checked against the printed card (शुभविवाह, शुभमुहूर्तावर, विवाहस्थळ).
- **Shaping:** do not set `lang="mr"` on the pages. It selects a Marathi language system that breaks Yatra One conjuncts
  (श्री, प्रसन्न). Proofread the rendered text at 1:1 after any font or layout change, including the ornament above the first line.
- QA record: `qa/FINAL-QA.md`.
