# Scorecard: Union Budget reel "आपके हिस्से रोज़ ₹99?" (eve build, 31 Jan 2027 post), round 4: motion/traction rescue (24 Dec 2026)

Build only; nothing has been posted, scheduled or sent. **This round was scored by me, not by an independent reviewer** (no subagents were allowed in this session). The last independent review (round 3, 23 Dec) was H8 S8 **M7** V8 Mix8 P8 R8; the changes below were made to lift Motion and Hook, and everything else is re-measured.

## Self-review verdict: all seven axes 8 on my own scoring. Not independently verified, so call it "meets the bar on self-review, independent review owed".

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Voice now opens with the question at 0.00 s ("आपके हिस्से रोज़ कितना आता है?") instead of the dry statistic; the same words are on screen from frame 0 with a "₹ ?" stamp over moving coins; last year's Budget slip lands at the word "पिछले" (1.9 s); the counter rolls to 53 lakh crore on the spoken "53" (4.4 s). The first 3 s are a question plus a visible unknown, the payoff is at 4.4 s (not earlier: a nit). |
| Story | 8 | Unchanged chain (53 lakh crore ÷ about 148 crore = about ₹36,200/year = about ₹99/day, not cash, ₹26 of ₹100 to interest, ₹23 capital, Centre only, question). New: a bar chart compares interest ₹14.04 with capital spending ₹12.22 lakh crore (both PRS Budget Estimate 2026-27); the difference "लगभग ₹1.8 लाख करोड़" is our arithmetic and is labelled. |
| Motion | 8 | The fixed 2.5 s grid is gone: 23 cuts of 1.92 to 3.46 s that land on spoken word onsets (`tools/make_bnd.py`), no clip within two slots of itself, three non-footage interludes (365-day calendar fill, interest-vs-capex bars, outlined ₹99 with pulse rings) every ~10 s, a different crop/mirror/window each reuse. Motion gate: 0 windows under 1.5 (min 1.73 at 37.8 s, a bar-chart hold with a travelling highlight). Still only 4 live clips: a viewer who watches closely will see them return, which is why this is an 8, not a 9. |
| Voice | 8 | New g1 re-voiced at speed 1.0 (clone of the liked opening take); Whisper coverage g1 0.976 and 0.951-1.0 on all 9 takes, 2.29-3.51 words/s, never sped up; pauses injected with room tone. Earshot on the narration alone says "needs work" only because it has no music and sits quiet before the mix; earshot on the final mix is launch-grade. Trusted per the 23 Dec ruling; no human listen has happened. |
| Mix | 8 | Delivered file -14.0 LUFS (ebur128 reads -14.1), true peak -1.9 dBTP, sample peak -1.7 dBFS. Earshot final mix: launch-grade 0.914, 0 critical, 0 major (first attempt was "close", 1 major: salient hits 1.88/s, fixed by softening the cut SFX). Minor tips left: realness 0.61, nearly mono, thin low end. Voice-over-rest: median 26.5 dB, p10 19.7, min 10.4 dB at the first cut (2.31 s), below the 13 dB target for that one window. |
| Polish | 8 | Plain captions, 32 px source tags, the AI tag hides on chart interludes, hook stamp and number no longer overlap (fixed after a frame check), end-card logo (nerdlogic green atom, no photo, no handle) fully in at 57.5 s and held 2.5 s, checked on frames of the delivered file. Nits: slips ghost over the next clip for ~0.4 s in dissolves; the lower quarter of every frame is caption space only. |
| Realism | 8 | Only PASS clips; coin clip windows now stop at 5.3 s because the fingers fuse after ~5.5 s (found on frames this round); no emblem, no faces; the chart interludes are graphics, labelled by their source line. |

## Gates on the delivered `reel.mp4`
60.000 s, 1800 frames, 1080x1920, 30 fps, stereo AAC 48 kHz, 76.0 MB, decodes clean. Motion gate 0 windows under 1.5 s (min 1.73). Overlay lint: only line-height boxes inside the same slip and the ₹100 strip / end card at x 930 (ledger cards may reach 930); `tools/mode_guard.mjs` OK (eve/day: no FY28 text; post with null values: red placeholders; post filled: none). Earshot: see `qa/earshot-final-v3.json` (final mix) and `qa/earshot-narration-v3.json`. Frames of the delivered file viewed at frame 0, 1.0, 2.0, 3.5, 4.7, every cut +/-0.12 s (46 frames), 44-59.9 s and the end card.

## What changed in round 4
- `tools/make_bnd.py` + `site/bnd.js`: variable cuts on word onsets, constrained by per-clip window limits and by the spoken words each overlay hangs on (`tools/_keys.mjs` dumps them to `site/keys.json`); `tools/finish.py` puts the cut SFX on those cuts.
- Slot order rebuilt so no clip repeats within three slots; three data/type interludes (`VIZ` in `site/index.html`, pure functions of t).
- Hook re-voiced (script g1) and its overlays re-cued: question slip from frame 0, "₹ ?" stamp, last year's Budget slip on "पिछले", counter on "53".
- Windows re-checked on frames; coin clip limited to 5.3 s; slot windows clamped in the page.

## Still true
- "कल" in the hook line g2 is only right for a 31 Jan post; for 1 Feb re-take g2 as "आज" and set `BUDGET.mode` to `day` together. FY28 figures are placeholders (none appears in this eve build).
- Not advice, Centre only, AI-video illustration of the Budget Estimate; credits in the first comment. No human listen has taken place; earshot and Whisper are the evidence (user ruling 23 Dec).
- Owed to reach a solid 9 on Motion: the new variety clips in `qa/reroll-prompts.md` (a faceless tea pour, a rickshaw, a metro platform, a farmer's hands counting notes), each through the semantic gate.
