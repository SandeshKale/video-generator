# Samudra neela kyon? — C. V. Raman, National Science Day (publish Sun 28 Feb 2027)

**Two-sentence story:** A man on a ship doubts the textbook reason the sea is blue, tests it with a prism, and the habit of asking that question grows into a Nobel Prize. So the sea's colour became the start of "Raman effect", the discovery India celebrates on 28 February.

## Benchmark to beat
Previous vertical benchmark by this channel: `reel-king-trailer-reaction` (below-bar: sparse chips, AI likeness animations, no data objects). This reel must beat it in at least: (1) a bespoke data object in every scene (route, mirror diagram, scattering field, depth gauge, calendar+flask, dot field), (2) a meaning-coded through-line (spectrum rail) that changes with the story, (3) the first light (not dark) palette with a physically motivated look (backlit table), (4) footage kept inside a framed slide so 480p clips read as transmitted film, not as upscaled full-bleed.

## Style record (Lemo)
- **Style:** `archive-lighttable` (adapted); runner-up `scratch-film`.
- **Why it fits:** a story told through objects lit from below, a loupe-like frame around each piece of footage, one signal colour system, catalogue-style source lines.
- **Invariants kept:** (1) light comes from below: cool near-white table, slides read as transmitted images with dark bezel; (2) one signal colour system meaning-coded (blue = scattered/sea, red = absorbed, amber = Raman-shifted / new colour); (3) catalogue truth: each scene carries one source line and a date or number from the record.
- **Adapted:** the "objects" are AI-generated clips (labelled), not scans of real archive items (not available); no loupe dive (one corner-mark loupe frame instead); photographs are not opened into depth.
- **Not Raman's lab, not a bio-pic:** no real-person likeness except the clearly labelled 1930 photo animation.

## Identity (distinct from every earlier reel)
Light table `#e8eef3`, ink `#0f1b2d`, spectrum rail violet→red as through-line, prism-cut panels (30° corner cut) instead of rounded rectangles. Fonts: Yatra One (Devanagari headlines), Hind 600 (captions, plain ink, no box), Chivo Mono (numbers/labels). Lime only on the end card ring/handle. Cover in Anton.

## Six-step build order (this reel)
1. **Refined script** (this file + `script.json`): 169 spoken words, 19 sentences in 11 breath groups, every number sourced in `research/sources.md`.
2. **Visual strategy:** scene table below (one question, one bespoke object, footage window).
3. **Character consistency:** only one person is ever shown (Raman, shot 9, 1930, labelled AI-animated archive photo); shot 3's man is seen from behind in period dress and is never named; all other people are generic students/friends. No cartoon people.
4. **Ultra realism:** footage only in the slide (no stills, no Ken Burns); clips graded to one table-light look; 480p clips shown at 800 px wide inside a bezel (1.67× upscale instead of 2.25× full-bleed).
5. **Laws of physics:** per-clip gate (`qa/clip-gates.md`); diagram objects obey optics (reflection angle in scene 5, scattering in all directions in 7, red absorbed first in 8; the amber Raman ray is shifted, the unchanged rays keep the beam's colour).
6. **Deep QA:** `lint.mjs` 0, `motion_audit.py` PASS, frames of every scene and cut from the delivered MP4, independent reviewer, 7-axis scorecard.

## Scene table
| # | Voice | Question the scene answers | Window | Bespoke object (works on mute) | Families |
|---|---|---|---|---|---|
| 1 | समुद्र नीला क्यों है? | what is asked | clip 01 sea | spectrum rail lights blue | AI video, kinetic type |
| 2 | एक भारतीय ने जवाब ढूँढा, नोबेल जीता | where it leads | clip 15 medal | "सवाल से नोबेल" headline | AI video |
| 3 | साल 1921… जहाज़ से लौट रहे थे | when/where | clip 02 steamship | route England→Bombay with travelling dot | AI video, SVG route |
| 4 | भूमध्य सागर का गहरा नीला रंग | what he saw | clip 03 man at railing | colour swatch | AI video |
| 5 | तब माना जाता था, समुद्र आसमान का आईना… शक | the old idea | diagram | sky/sea mirror, reflected ray, "शक?" stamp | bespoke diagram |
| 6 | प्रिज़्म निकाला, जाँचा: सिर्फ़ अक्स नहीं | how he tested | clip 05 prism | spectrum rail full, "सिर्फ़ अक्स नहीं" ✗ | AI video |
| 7 | पानी के अणु ख़ुद रोशनी बिखेरते हैं | what water does | diagram | H2O molecules + blue scatter rays | bespoke diagram |
| 8 | लाल सोख लेता है, नीला बचता है | why blue survives | clip 14 underwater | depth gauge: red bar shortest | AI video + gauge |
| 9 | 28 फ़रवरी 1928… रमन प्रभाव | the discovery | diagram | calendar, flask, amber "new colour" ray, THIS IS CALLED card | bespoke diagram |
| 10 | दस लाख में एक | how rare | clip 12 rice | counter to 10,00,000, one amber dot in a field | AI video + counter |
| 11 | 1930 नोबेल, पहले एशियाई | the prize | clip 09 Raman | chip "विज्ञान में पहला एशियाई" | AI-animated photo |
| 12 | यही दिन राष्ट्रीय विज्ञान दिवस | why 28 Feb | clip 17 students | calendar plate FEB 28 | AI video |
| 13 | दोस्त को भेजिए | the ask | clip 20 chai | paper plane + send arrow | AI video |
| 14 | (closing breath) | echo of the hook | clip 22 sea | date 28 फ़रवरी 2027 | AI video |
| 15 | CTA | follow/like/share/subscribe | end card | logo, handle typed, three buttons, quiz card (red or blue?) | brand, kinetic type |

Asset families used: **9** — AI video (11 clips), bespoke SVG/canvas diagrams, kinetic type, route/gauge/counter data objects, brand logo end card, paper/prism-cut component system, spectrum rail, synthetic score + event SFX, cloned voice. (The Blender family is not used: the brief fixed the Grok-clips route; stated deviation from the repo's Blender-first rule.)

## Deviations / known gaps (stated, not hidden)
- **Shot 07 (lab) FAILED the clip gate** (a legible "F" on a bottle label for the whole clip, computer printout, 1960s-looking lab). It is **not used**; scene 9 is a diagram card instead. Re-roll prompt in `qa/reroll-prompts.md` and in the Drive folder.
- The Drive folder had no brief or script: script, facts and layout are original to this build.
- Hook is a question (no number); the first fact (1921) lands at ~4 s.
- Voice and mix are not auditioned by ear (no playback in this environment).
