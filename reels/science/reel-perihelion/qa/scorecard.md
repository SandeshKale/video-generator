# qa/scorecard.md — reel-perihelion ("सूरज के सबसे पास — फिर भी ठंड?")

**Shippable: NO.** Ship bar is every axis ≥ 8 and the voice/mix actually heard. Four axes are below 8 (Hook 7, Polish 7, Realism 7 by the independent review, plus Voice/Mix capped at 7 because nobody can listen in this environment). No blockers were left open. Nothing has been posted.

## Delivered file
`reels/science/reel-perihelion/reel.mp4` — 1080×1920, 30 fps, **60.000 s (1800 frames)**, H.264 CRF 18 yuv420p, AAC stereo 48 kHz, faststart, ~95 MB, decodes clean.
- Loudness (measured on the delivered file, ebur128): **−14.0 LUFS integrated, sample peak −1.4 dBFS**; mix script's own oversampled true-peak estimate −1.5 dBTP.
- Voice over music + SFX (voiced 250 ms windows, `audio/mix-report.json`): median 25.5 dB, p10 20.2 dB, minimum 15.4 dB (targets ≥19 median, ≥13 min).
- `earshot critique` of the final mix: launch-grade, 21 of 23 metrics in range (weighted 95%), 0 critical / 0 major; one minor note: thin sub-bass (−23.3 dB share). Realness 0.72 vs the 0.77 line, expected for a cloned voice (no window leans synthetic).

## Independent 7-axis review (fresh reviewer, frames + numbers, round 2)
| Axis | Score | Note |
|---|---|---|
| Hook | 7 | Voice starts at 0.00 s but "कल" is clipped/abrupt (fixed after review with a 40 ms fade-in, not re-scored); the villager clip has no Sun link |
| Story | 8 | one cause chain, one example through every stage, myth-bust and recap |
| Motion | 8 | no static second (frame diff), ~25 cuts, `change-cadence` 0 stretches over 2 s |
| Voice | 7 (cap) | unheard; Whisper coverage 0.958–1.062 on all 13 breath groups, large-v3 confirms every number |
| Mix | 7 (cap) | unheard; numbers above; reviewer warns a 25 dB median gap may leave the music almost inaudible |
| Polish | 7 | small chips were ~22 px (raised to 27–28 px after review, not re-scored) |
| Realism / honesty | 7 | campfire flames blown out; Earth clip shows the wrong lit side for 08:03 IST (tagged); hook valid only for a 2 Jan post |

Round 1 (earlier render) found a **blocker**: the tilt diagram had the lit and dark halves of Earth reversed. Fixed (Sun left, dark half right, "उत्तर" on the axis) and verified by round 2, together with: English strings in the hook/HUD → Devanagari, orphan "है।" caption chunks, the Earth clip tag, the end-card empty dashed box.

## Fixed after round 2 (frames re-checked, NOT re-scored)
AI-clip tags 24→28 px and eyebrows 25→27 px; Earth tag shortened to "AI क्लिप · सांकेतिक · हिस्सा समय से अलग"; end-card line "सर्दी की वजह = झुकाव" → "मुख्य वजह = झुकाव" (keeps "distance has a small effect" honest); end-card sheen band softened; 40 ms audio fade-in on the first word.

## Gates run (real, on frames or files)
- **Voice:** one take per breath group, speed 1.0, no tempo change, designed room-tone pauses only (17 pauses, 2.6 s). `qa/coverage.json` all within 0.93–1.08; `qa/asr_large_v3.json` pronunciation proxy (numbers, ऑस्ट्रेलिया, नर्डलॉजिक डॉट को all recovered). Whisper-medium hears "सूरज" as सूरच/सूरत and large-v3 also hears "सूरत" in g8/g9b; "धरती" as "दर्ती", "ठंड" as "थंड", "शेयर" as "शेर" in g11. These need a native ear.
- **Layout:** `tools/overlay-lint.mjs` (remaining hits are deliberate: falling snow behind "ठंड", the transition transient at 3.0 s, a right-aligned number box vs its minus sign, and the "एक ही दूरी" badge straddling the two split cards); `change-cadence` 0 stretches (longest gap 2.00 s). `pixel-safe.mjs` is vacuous for this page (looks for `#ov/#sv` layers); safe zone was judged on frames at full size and by the reviewers.
- **Frames of the delivered MP4:** 32 frames at 0.3–59.9 s, frames inside cuts, full-size end card at 54.5, 56, 57.5, 59.9 s: nerdlogic green-atom logo, @sandesh_explains, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, never the creator's photo.
- **Motion/realism:** frame-diff on every clip scene (min 8.8, none frozen); `qa/physics-gate.md`.
- **Devanagari proofread:** every string literal in `site/scenes.js`, the spoken text in `script.json` and `caption.md` read; no typos found by me or two reviewers.

## Known gaps and honest caveats
1. **Voice and mix have not been heard by anyone.** The 7 caps stand until the creator listens (especially the g11 CTA "नर्डलॉजिक डॉट को", "सूरज", "धरती", "साढ़े तेईस").
2. **Spoken length 184 words** vs the ~165 budget (voice never sped up). The 156-word cut left a 14 s end card, so a myth-bust and recap were added.
3. **s22 is not used** (the echo scene was removed); 11 of 12 clips used.
4. **Hook "कल" is for a 2 Jan post only.** If it slips to 3 Jan: re-take g1 as "आज", then re-time and re-render (see HANDOFF.md).
5. Brief's mention of a `reel-render-guardrails` skill: not present in this environment; the repo's CLAUDE.md gates were used.
6. Not done: Instagram performance data refresh; the creator's pre-post checks (peak time, distances) on 2 Jan.
7. Remaining nits from the reviewers, left as is: ~25 cuts read busy; a few ~1 frame cream gaps inside cuts; split scene sparse for ~1 s while cards blur in; the 8:11 / 8:27 clock times differ by 16 s but the voice and the label say ~17 s (exact 16.7 s); campfire flames blown out; sources lines are small at phone size.
8. `reel.mp4` is ~95 MB (CRF 18); GitHub warns above 50 MB. Re-encode at higher CRF for sharing if needed.
