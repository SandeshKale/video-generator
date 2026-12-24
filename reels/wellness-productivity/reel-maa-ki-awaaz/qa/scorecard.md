# Scorecard v2 (after the polish pass) — "माँ को कॉल करो" (Maa ki awaaz, Mother's Day Sun 9 May 2027)

**Status: DRAFT with PROXY visuals — NOT SHIPPABLE.** Blockers: (1) the 12 Grok clips in `SHOTS.md` do not exist, so there is no footage and Realism cannot be scored; (2) **Voice and Mix are NOT cleared**: no human has heard the audio (including a native Hindi listen), only Whisper/earshot/measurements; (3) scores below are **self-scores**: the independent-reviewer subagent was blocked by auto mode, so no independent review ran. Build-only; nothing posted, scheduled or uploaded. No generation spend: the traction gate (Polish ≥ 8) is met only on a self-score and must be confirmed by an independent reviewer before any spend.

## What the polish pass changed (all in `site/index.html`)
- **Empty middle band:** g3 chips 30→58 px with dashed placeholders until each word and the voice pill moved up; g4 brains enlarged and two region meters (सुनना / भावना, labelled symbolic) added under each; g5 dot grid enlarged (r 25, 12×6) with a stress frame, splitting into two pink/steel clusters of the same size, chips moved up to sit under them; g7 chips 42→56 px in three dashed slots plus a "message ✓" bubble that answers "नहीं"; g9 phone card now appears at the start (dim) instead of 3 s late.
- **Small tags:** `.tagl` 26→30 px, g4/g5/g6/g8 tags 22–26→28–30 px (shortened to fit), DRAFT tag 21→25 px, series line 22→24 px.
- Two real collisions found by the lint and fixed (g3 tag vs wrapped chips; g4 tag vs headline).

## Scores (self-scored, **not independent**)
| Axis | Score | Note |
|---|---|---|
| Hook | 8 | Frame 0 composed, voice at 0.00 s, question answered by 5 s |
| Story / Script | 8 | One question, two small studies, honest limits, one action; unchanged |
| Motion | 8 | Motion gate min 1.69 (35.2 s), median 3.45, 0 windows under 1.5; proxy motion, not footage |
| Voice | **not cleared** (measured: coverage 0.96–1.03, all ≤ 3.6 w/s, nothing sped up) | unheard by a human / native speaker |
| Mix | **not cleared** (measured: −14.2 LUFS, TP −1.6 dBFS, voice over rest median 23.1 / min 14.9 dB; earshot launch-grade, 0 critical / 0 major) | unheard by a human |
| Polish | 8 (self) | middle band filled in g3–g5, g7, g9; legible tags. Remaining: bottom of g3 and g10's first ~1 s are still airy, mono micro-labels (DRAFT line, date line, ribbon tag) are 24–30 px, a few mid-scene gaps of ~150–200 px above the waveform ribbon |
| Realism | N/A | no footage; semantic clip gate (`tools/semantic_clip_qc.py`) waits for clips |

## Gates on the delivered `reel.mp4`
- 1080×1920, 30 fps, **60.000 s**, stereo AAC, 39.3 MB, clean decode.
- Loudness: −14.2 LUFS (file), true peak −1.6 dBFS.
- Earshot: launch-grade, 19/22 metrics, 0 critical, 0 major, music presence 75%.
- Overlay lint: 0 findings (240 samples @ 0.25 s). Motion gate: 0 windows < 1.5.
- Hindi on-screen text re-audited (`qa/onscreen-text.txt`) and read on delivered frames; no spelling defects found by me (not a native check).
- End card: nerdlogic atom logo, nerdlogic.co, LIKE · SHARE · SUBSCRIBE, held ≥ 2.5 s; verified on frames at 57.5 s, 58.5 s and 59.8 s (never a personal photo).

## Open before this can ship
1. 12 clips (`SHOTS.md`) → semantic gate → swap-in (`HANDOFF.md`) → re-render, re-mix, re-score.
2. A human listen (native Hindi): g1, g2 "स्टैनफ़र्ड", g6 "ऑक्सीटोसिन", g9 "नौ मई", g10 "नर्डलॉजिक डॉट सी ओ".
3. An independent review of the visuals (the only review so far is mine).
4. Publish day: confirm Mother's Day = 9 May 2027 and that no other session covers it.
