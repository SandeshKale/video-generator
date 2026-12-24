# Semantic clip QC — reel-meerut-1857 (24 Dec 2026)

**There are no video clips in this build.** Every picture is a code-drawn proxy graphic (3D paper cartridge, dots for soldiers, cards, a schematic route). So there is nothing to run `scripts/semantic_clip_qc.py` on, and nothing was faked: no stills, no Ken Burns, no AI footage, and no drawn people.

What was checked instead, on frames of the delivered file (`qa/sheets/r1-A..C.jpg`, `qa/frames/`):
| Checklist item | Result for the graphics |
|---|---|
| warped face/hands | none: no human figures at all |
| floating feet / contact shadows | the cartridge rests on a ground plane with a soft contact shadow; dots are abstract |
| physics | cartridge tip tears and falls under gravity with a settle; red dots rush out through the gate; no object passes through another |
| likeness / logo / text errors | no likeness of any real person (the emperor is an empty seat under an arch); no logos but nerdlogic's own; all text proofread (`qa/onscreen-text.txt`, `qa/text-audit.txt`) |
| ultrarealism | **FAIL by design**: this is a graphic workprint, not ultrarealistic footage (see scorecard, Realism) |
| temporal morphing | none (all motion is a pure function of t) |

When the 8 clips arrive (`script.md` A1-A8, `qa/reroll-prompts.md`), each must be run through `semantic_clip_qc.py` and only PASS windows enter assembly. Period traps learned from Dandi are in the prompts: no modern clothing, no concrete, wires, poles or vehicles, no legible text, no faces held in close-up.
