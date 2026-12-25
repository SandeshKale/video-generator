# Raman mid-reel re-layout (25 Dec 2026): scenes 5, 7 and 9 off the paper slide

## What changed (code only; no new clips, picture/voice track untouched)
The three diagram scenes were a paper card inside a framed slide window on the light table: the "slides in a window" look that held Polish and Motion down in every earlier review. They are now **full-bleed pictures** that fill the top 1290 px like the footage scenes:
- **Scene 5 "क्या समुद्र आईना है?" (10.9-15.4 s):** the sky above, the sea below, and the mirror made visible: the sky's clouds and the sun are flipped into the water (dimmer with depth, with a glitter column under the sun), the sun-to-sea-to-eye ray draws itself with photons and ripples, a slow push-in, the "शक?" stamp on the doubt.
- **Scene 7 "पानी के अणु" (19.5-21.2 s):** deep-water backdrop with caustic ribbons, 12 larger H2O molecules (red oxygen, two hydrogens) that pop in and scatter blue rays when the beam arrives.
- **Scene 9 "28 फ़रवरी 1928" (25.1-33.6 s, the longest diagram):** calendar counting up to a circled 28, a glass of liquid with a beam through it, the unchanged rays, the rare pink ray, and a new **spectrum reader**: one bright "पुरानी रोशनी" line, a faint pink "नई रेखा" appearing beside it, a scan cursor. The "THIS IS CALLED: रमन प्रभाव" card follows the chip.
- Shared: `inkBack()` backdrop (drifting ribbons and motes), `pushIn()` slow zoom on the art only (labels stay crisp and in the safe zone), `FULLS` now includes 5, 7, 9 so the eyebrow, tag and source line use the full-bleed chrome. The honesty tags (ILLUSTRATIVE DIAGRAM, source lines) are kept.
- `tools/audio_mix.py`: SFX layer softened (0.42 to 0.36) because the new picture events changed earshot's hit count (1.87 /s, ceiling 1.86).
- Tried and reverted: a real CC0 ring-out under the end card and a wider stereo spread. Both raised the hit density above the ceiling (1.93 /s), so they were dropped.

## Gates on the final `reel.mp4`
- 60.000 s, 1080x1920, 30 fps, H.264 + AAC stereo 48 kHz, decodes clean (`ffmpeg -xerror`), 37.7 MB, -14.0 LUFS, -1.4 dBFS peak.
- `tools/lint.mjs 0.25`: 0 findings (205 samples). `tools/motion_audit.py`: PASS.
- **earshot critique (`qa/earshot-final-relayout.txt`): launch-grade, 21 of 23 metrics, 0 critical, 0 major.** Music 83 %, picture-event sync 94 %, salient hits 1.80 /s (ceiling 1.86). Two minors remain: realness p_real 0.73 (the last 4 s, a code-made tail, score 0.08) and a near-mono stereo image (-21.7 dB side vs mid). Nobody has listened.
- Semantic clip QC: no clip or window changed (scenes 5, 7 and 9 never used a clip), so the cut still uses only the 8 PASS clips recorded in `qa/semantic-qc.json`; the four failed clips (02, 07, 15, 17) are not in it.
- Frames checked on the final MP4 at every changed scene start and end (`qa/relayout-sheet.png`), including the spectrum-band cuts.

## Self-score (mine, NOT an independent reviewer)
| Axis | Round 7 (independent) | Now (self) |
|---|---|---|
| Hook | 6 | 7 (opening rescue from `qa/hook-rescue.md`; still no live opening clip) |
| Story / Script | 8 | 8 |
| Motion | 7 | 8 (diagram scenes now move continuously; footage scenes are slow push-ins on 480p clips) |
| Voice | 8 | 8 (Whisper + earshot only; nobody has listened) |
| Mix | 7 | 8 (earshot launch-grade) |
| Polish | 7 | 8 (no slide window left in the diagram scenes; lower-third tracker) |
| Realism | 7 | 7 |
Verdict: **not shippable under the all-axes >= 8 rule.** Blockers that code cannot remove: Hook (needs the livelier opening clip, prompt in `qa/reroll-prompts.md`) and Realism (480p AI source). Portrait licence still unverified (see `caption.md`).
