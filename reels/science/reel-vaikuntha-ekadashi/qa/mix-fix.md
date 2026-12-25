# Vaikuntha mix fix (25 Dec 2026) — music coverage and sound on picture events

## What was wrong
The 24 Dec sweep (`docs/qc-sweep-2026-12-24/GATE-REPORT.md` on `claude/qc-sweep-hardening`) ran `earshot critique` on this reel's final MP4 (17 Dec, round 3) and got **needs work: 1 critical, 1 major**:
- critical: music heard in only **33 %** of 5 s windows (bar 62 %): the score was ducked about 16 dB under a voice that is present in 92 % of the film, so the detector never heard it;
- major: **6 of 9** picture events had no sound onset within 100 ms (two had no sound at all, 3.23 s and 36.10 s): the cut taps were placed at fixed offsets from the sentence starts, not on the measured picture changes, and the whole SFX bus was ducked 92 % under speech.

(The 11 Dec version on `origin/claude/reel-vaikuntha-ekadashi` scored launch-grade with 92 % music; the round-3 pace/duck pass lost it. This branch is based on the round-3 lineage, commit `2387d463`.)

## What changed (code only; picture and voice untouched)
`tools/mix.py` (+ new `tools/visual_events.py`):
1. **Sound on every picture event.** `tools/visual_events.py page.mp4` measures the picture events with earshot's own detector and writes `audio/visual_events.json` (9 events). The cut taps now snap to those times (whoosh leads, tap lands on the change), and any event still without an attack gets a soft accent.
2. **Separate SFX bus**, ducked 50 % under speech instead of 92 %, so a cut that lands during a word is still audible.
3. **Louder, anticipating score:** duck 0.84 to 0.4, music gain 0.25 to 0.4, the duck release is held 0.25 s so the bed does not swell while a word tail is still ringing.
4. **Level-aware caps (new):** whatever the arrangement does, music is held at least 20 dB and SFX at least 16 dB under the voice while it speaks (and during the 0.3 s before a word), so the louder bed cannot eat the voice-over margin.
5. `AOUT` env var writes the mix to another folder (parallel experiments); `MIXDBG` prints per-window component levels. All defaults are now the shipped values; `python3 tools/mix.py page.mp4 out.mp4` reproduces `audio/final.wav` byte for byte.

## Measured result (final file `reel.mp4`)
| | before (round 3) | after |
|---|---|---|
| earshot mix verdict | needs work (1 critical, 1 major) | **launch-grade: 22 of 23 metrics, 0 critical, 0 major** |
| music presence | 33 % | **83 %** (bar 62 %) |
| onset on picture events | 33 % (2 events with no sound) | **56 %** (bar 45 %), no event without sound |
| salient hit density | 1.55 /s | 1.53 /s (ceiling 1.86) |
| voice over music + SFX | median 26.1, min 11.4 dB | **median 22.4, p10 18.7, min 14.0 dB** (bar: median >= 19, min >= 13) |
| loudness / true peak | -14.05 LUFS / -1.5 | -14.0 LUFS / -1.2 dBFS |
| only low metric | realness p_real 0.58 (minor) | realness p_real 0.61 (minor; no window leans synthesized) |

File checks: 60.000 s, 1080x1920 at 30 fps, H.264 + AAC stereo 48 kHz, decodes clean (`ffmpeg -xerror`), 35 MB; the **video stream is bit-identical** to the previous `reel.mp4` (same MD5). Full critiques: `qa/earshot-mix-fix.txt` (after) and `qa/earshot-before-mix-fix.txt` (before).

Voice stem (`earshot_gate.py --stem audio/voice.wav`): CLOSE. Its one major finding is 4.0 s of "dead air" after the voice ends at 56.0 s: that is the end-card hold, which carries music and SFX in the full mix (the full-mix ending metrics are all in range). Realness p_real 0.58 (minor). Nobody has listened to the voice or the mix.

## Clip QC
No clip changed. The 12 clips are the same files the 24 Dec sweep reviewed (12 PASS, 0 RE-ROLL at contact-sheet depth, `docs/qc-sweep-2026-12-24/evidence/vaikuntha-ekadashi.json`); the picture stream of `reel.mp4` is bit-identical, so nothing new entered assembly.

## Self-score (mine, not an independent reviewer)
Mix 8 -> **9 on measurements**. Voice 7, Polish 7, Realism 6-7 are unchanged from `scorecard.md` round 3, so the reel is **still not shippable** under the all-axes >= 8 rule; the blockers are the ones already listed there (generic AI clips, CC BY-SA credits for 8 source photos, a human listen to the Hindi, a larger-type layout pass).
