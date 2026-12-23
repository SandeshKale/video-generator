# Earshot voice gate (23 Dec 2026 ruling: earshot is trusted for voice; launch-grade = voice gate passed)

Run on the final mix (`audio/final.wav` with `reel.mp4` as picture) and on the cloned takes, 23 Dec 2026. Tool: `earshot critique|realness|describe` (no human listened).

## Final mix (voice + score + SFX)
- VERDICT: launch-grade - 21 of 23 scored metrics in range (weighted 95%), 0 critical and 0 major issues.
- fix-first notes (all minor): realness 0.57 (code-made score/SFX), thin sub bass; 3 of 22 visual events without a sound (0:21.13, 0:26.13, 0:35.97).
- Full report: `critique-final.txt`.

## Per-take realness (p_real; >= 0.77 = real or pro-produced, <= 0.17 = synthetic)
| take | p_real |
|---|---|
| g1 | 0.85 |
| g3 | 0.88 |
| g5 | 0.80 |
| g9 | 0.88 |
| g10 | 0.84 |
| g11 | 0.772 |

All numbers/brand takes of concern (g3 distance, g5 years, g9 Brihaspati, g11 brand) read as real/pro voice (0.88 / 0.80 / 0.88 / 0.772 — g11 is at the 0.77 threshold). Whisper-based coverage and prompted-ASR number checks are in `../voice-gates.md`.

## Caveats (stated, not hidden)
- Earshot hears how a sound sounds; it does not read the words, so the spoken-number evidence is still the Whisper coverage gate and the prompted-ASR check, not earshot.
- `critique-voice-only.txt` (bare voice track without score) reports 'needs work' only because it has no music, is mono and has a 5 s tail; that file is not the deliverable and is kept for reference.
- No human has listened. Under the 23 Dec ruling the Voice axis is scored from earshot launch-grade + the gates above, not capped for being unheard.

## Full-narration check (23 Dec 2026, `realness-full-narration.txt`)
`earshot realness audio/voice.wav --start 0 --end 54.9` (the whole assembled narration, no music): **uncertain, p_real 0.64** (mean of 14 four-second windows; file thresholds lo 0.4 / hi 0.77, weak calibration). One window leans synthesized (0:04–0:08, p_real < 0.5); none is at or below the 4 s-window synthetic threshold of 0.17; the most real-sounding window (0:00–0:04) scores 0.84. Reading: not flagged as synthetic anywhere, but the assembled track as a whole does not reach the 0.77 "real" mark; the per-take scores (0.77–0.88) and the launch-grade verdict on the final mix stand. Candidate re-take if a human listener finds 4–8 s (g2) stilted.
