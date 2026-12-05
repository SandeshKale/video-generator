# 7-axis scorecard — reel-gta6-vs-avengers (5 Dec 2026)
Independent reviewer (fresh agent, frames + script text only, audio not assessable) — scores on the build BEFORE the last polish pass:
| Axis | Score | Evidence |
|---|---|---|
| Hook | **6** | $3.79 अरब plate and voice start at 0.00 s, but the first 3 s are a dark skyline with a static card; the controller glow only appears at ~2 s. |
| Story | 8 | Clear chain: record → 32.5M units → $3.79B → Endgame $2.94B → +$850M → opening weekend 3.13× → caveat → send + CTA. |
| Motion | **6** | Bars/odometers build on words, but long holds (bars ~20–38 s, man at the curved screen ~38–46 s) are mostly card + caption changes. |
| Voice | 8 | Complete flowing sentences, numbers read correctly in the heard text. NOT auditioned by ear. |
| Mix | not assessable by the reviewer | Measured: −14.0 LUFS, −1.2 dBTP; voice over music+SFX median 27.1 dB, p10 20.1, min 12.2 dB (target min ≥ 13: missed by 0.8 dB). earshot: "close", 0 critical, 1 major (music present in only 58% of 5 s windows; a continuous drone was tried earlier and made it worse). Not auditioned. |
| Polish | **6** | Tiny tags, stacked tag/caption spacing, "GTA 6।" danda, empty bar panel at 29 s. |
| Realism | **6** | Generic AI stock imagery; man facing a blank curved screen means little; pillar heights in the clip are not to ratio (the overlay bars are). |
Reviewer verdict: **DO NOT SHIP**.

## Fixes applied after the review (NOT re-reviewed)
- Source and AI-VIDEO tags 26→30 px with more spacing above the caption; "GTA 6।" caption now ends in a Latin full stop; bar panel keeps the GTA 6 bar full and the labels visible at the g6 swap (no empty-panel frame at ~29 s).
- Sensor Tower (~$2.36B) is from the creator's research file, so it stays; it is labelled as an estimate and is not voiced.
## Still below the ≥ 8 bar (cannot be fixed without new clips or a redesign)
Hook (dark opening clip), Motion (long holds on the cinema and bars clips), Realism (clip content). Mix min 12.2 dB vs 13 target. No take heard by ear; Whisper heard "लाउन" for "लॉन्च" in g2 and "अंट गेम" for "एंडगेम" in g6 — likely Whisper noise, needs one human listen, as does the CTA "नर्डलॉजिक डॉट सी ओ".
## Gates run
`overlay-lint` 0 findings (0.25 s), `tools/pixel-safe.mjs` 0 flagged (x 150–916, y 155–1494), decode check clean, 60.00 s, 1080×1920, 30 fps, H.264, −14.0 LUFS; earshot critique in `qa/earshot-final.txt`; contact sheets `qa/contact-sheet.jpg`, `qa/cuts-sheet.jpg`.
