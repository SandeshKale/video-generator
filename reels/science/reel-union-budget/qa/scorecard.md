# Scorecard: Union Budget reel

**Not scored yet.** Nothing has been rendered or voiced. The finishing session scores the delivered `reel.mp4` independently, from frames and audio of the final file, not from this staging.

| Axis | Score (/10) | Evidence |
|---|---|---|
| Hook | | |
| Story | | |
| Motion | | |
| Voice | | |
| Mix | | |
| Polish | | |
| Realism | | |

## Checks done at staging (13 Dec 2026)
- Page logic run headless in jsdom across 0–60 s every 0.25 s: no script errors, an overlay visible in every slot, counters land on ₹53,47,315 / ₹36,200 / ₹14,03,972, captions page correctly. Not a visual check.
- `post` mode test: the three `[PLACEHOLDER]` boxes show when FY28 values are `null`.
- Music-only mix through `tools/finish.py`: -14.3 LUFS integrated, -1.1 dBTP (no voice).
- Every on-screen Devanagari string proofread as written in `site/index.html`; "≈" avoided (no font has it).
- Safe zones checked by coordinates, not by eye.
- Clip gate: `qa/clip-gate.md`.
