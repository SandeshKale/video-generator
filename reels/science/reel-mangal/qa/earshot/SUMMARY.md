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
