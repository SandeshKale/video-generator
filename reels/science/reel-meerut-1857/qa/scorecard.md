# Scorecard — reel-meerut-1857 "एक कारतूस" (24 Dec 2026)

**Self-scored from frames and measurements of the delivered `reel.mp4`. No independent reviewer was used (this assignment said no subagents).** The user ruled on 23 Dec that earshot stands in for a human listen; nobody has listened to this audio, and this file never claims otherwise.

## Measured on the delivered file
| Check | Result |
|---|---|
| Format | 1080x1920, 30 fps, **60.000 s**, h264 + AAC stereo, 55.9 MB, faststart |
| Loudness | **-14.0 LUFS**, true peak -1.4 dBFS |
| Decode | clean (`ffmpeg -xerror`, video + audio) |
| Motion gate | 0 windows below the 1.5 diff threshold (min 1.57 at 35.2 s, median 2.71) |
| Earshot critique | **launch-grade**, 21 of 23 metrics in range, 0 critical, 0 major (`qa/earshot.txt`); music present in 92 % of windows; remaining minor notes: thin sub-bass, "realness" 0.73 vs 0.77 line |
| Text audit | 84 strings, 1 flagged overlay (the FREED / REVOLT stamp, a deliberate overlay on its own card) |
| Voice gates | coverage 0.949-1.025 on all 11 takes, every take <= 3.6 heard words/s, similarity 0.94-0.98 (`qa/voice-gates.md`); g3/g6 generated at 0.90/0.93 (slowed, never sped up) |
| Cover | `cover.png`, 3 words ("MEERUT · 1857" tag + "एक कारतूस") |
| Caption | Hindi + English, exactly 5 hashtags, Facebook 205 chars, alt text 939 chars, YouTube Shorts sheet (`caption.md`, `qa/caption-check.txt`) |
| End card | nerdlogic logo ring, nerdlogic.co, LIKE / SHARE / SUBSCRIBE (checked by eye on frame `qa/frames/f_56.png` and the sheet) |

## Scores (strict, against the all-axes-8 bar)
| Axis | Score | Why |
|---|---|---|
| Hook | 8 | frame 0 is composed (headline, 1→85→1 chain, rotating 3D cartridge), voice starts at 0.00 s on "एक कारतूस", loop back to the same frame at the end |
| Story | 8 | one object, one cause chain with a reversal (the rumour), dates and numbers on every beat, honest ending ("not the only cause, but the spark"), loop |
| Motion | 7 | something moves all the time (gate 0 windows), but it is graphic motion: a 3D cartridge, dot formations, cards; no footage and the camera is locked |
| Voice | 8 | measured gates all pass and earshot launch-grade (per the 23 Dec ruling); g3 "बात फैली कि" is the weakest take |
| Mix | 8 | -14.0 LUFS, voice over music median 16 dB (min 12.7), continuous score with drum drop-out and rush at the gate, 75 event SFX |
| Polish | 8 | clean card layout inside the safe zone, small labels legible, cover and end card branded; one deliberate stamp overlay |
| Realism | **5** | **proxy graphics, no ultrarealistic footage at all** |

**NOT SHIPPABLE as a final reel.** Single blocker: the 8 real clips (A1-A8) are not made; this build is a labelled workprint ("PROXY GRAPHIC · REAL FOOTAGE TO COME" is burned into the top tag). Exact prompts, period constraints and swap steps: `script.md` (A1-A8) and `qa/reroll-prompts.md`.

## Also owed
- Tier-A sources: every fact is Wikipedia (tier B); PIB / Britannica / archive.org are unreachable here (`research/sources.md`).
- A person should hear "बात फैली कि" (g3), "मेरठ" (g4) and the brand in the CTA (heard as "nerd logic").
- Re-time `site/timing.js` if any take is re-rolled; re-run `tools/make_timing.py`, `tools/events.mjs`, `tools/mix.py`.
- Drive: no Drive folder was provided for this reel, so the prompts are in the branch only.
