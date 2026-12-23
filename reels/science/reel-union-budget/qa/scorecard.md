# Scorecard: Union Budget reel "आपके हिस्से रोज़ ₹99?" (eve build, 31 Jan 2027 post)

Final build: commit recorded in the delivery message. Build only; nothing has been posted, scheduled or sent anywhere.

## Verdict: NOT SHIPPABLE. One axis is below 8: Motion 7. Single blocker: clip variety (new clips owed).

| Axis | Score | Evidence (independent reviewer round 3, plus my own measurements) |
|---|---|---|
| Hook | 8 | Frame 0 is already moving coins with a rolling counter and the voice starts at 0.00 s; the question slip "आपके हिस्से रोज़ कितना?" is on screen from 0.5 s (was 3.5 s). |
| Story | 8 | One cause chain: ₹53 lakh crore ÷ about 148 crore = about ₹36,200 a year = about ₹99 a day, "नकद नहीं", ₹26 of ₹100 to interest, ₹23 capex, Centre only, then the question. Every figure re-checked. |
| Motion | **7** | Every slot moves (motion gate: 0 windows under 1.5, min 2.76), but only 6 clips fill 24 slots on a fixed 2.5 s grid: road 6 slots, coins 7, crowd 6, train 3, calculator 1. A viewer feels the repetition by about 30 s. |
| Voice | 8 | Whisper coverage 0.951-1.0 on all 9 takes, 2.27-3.54 words/s, speed 1.0, never sped up; earshot launch-grade, 0 critical, 0 major. Voice gate passed under the 23 Dec ruling (earshot trusted); no native-listener item is flagged by earshot or Whisper. |
| Mix | 8 | Delivered file: -14.0 LUFS, -1.6 dBTP, LRA 3.8 LU. earshot final mix: launch-grade, score 0.919, 0 critical, 0 major. Minor tips only (realness 0.65, nearly mono, thin low end). |
| Polish | 8 | Plain captions (no pill), 32 px source tags, the ₹36,200 slip fits, the ₹100 to ₹74 strip cross-fades, the end-card logo is fully in at 57.5 s and held 2.5 s. Nits: slips ghost over the next clip for about 0.4 s in dissolves; the lower 25 percent of the frame is empty by design. |
| Realism | 8 | Coins, calculator window, road and night train read as plausible video; no morphing, no State Emblem, no real-person face. The station crowd is the weakest clip (small smeared figures when cropped). |

Earlier rounds: round 1 H7 S8 M6 V7 Mix7 P7 R6; round 2 H7 S8 M7 V7 Mix6 Physics7 R6; this round's visual reviewer (before the last fixes) H7 S8 M8 P7 Physics7 R6; text reviewer H8 S8 V8 Mix8 P7; round 3 (final build) H8 S8 M7 V8 Mix8 P8 R8.

## What changed in the fix round (23 Dec)
- Semantic clip gate (`tools/semantic_clip_qc.py`, from branch claude/semantic-clip-qc 3649ace6): 6 of 12 source clips PASS and are used. RE-ROLL and removed: shot01 and shot22 (AI State Emblem: Emblem Act, morphing lion heads), shot09 (identifiable real woman, legible shelf packaging), shot12 (near-static), shot17 (cow intrusion, distorted children), shot20 (pot morphing, large real-vendor face; my first gate pass was too lenient and the reviewer overrode it). Details per clip in `qa/semantic-qc.json` and `qa/semantic-qc/*/contact-sheet.png`.
- Calculator clip limited to its clean first window (hands fuse after about 1.5 s); hook coin window changed (a hand turned translucent).
- Hook: moving coins and the counter from frame 0, question slip from 0.5 s.
- End card: nerdlogic green-atom logo, no photo, no @handle, fully in by 57.5 s (verified on frames of the delivered file at 57.3, 57.5, 58.5, 59.9 s).
- Captions restyled to plain text (12 Nov standing rule). Source/disclaimer tags 32 px.
- Credits, alt text (883 chars), first comment (1,637 chars, no hashtags), sources and hashtags corrected to the clips used. `#ShastraYaScience` replaced by `#BudgetExplained`; exactly 5 hashtags; Facebook caption 221 characters.
- SFX licence recorded: earshot bank (MIT, code-synthesised).
- FY28 guard test `tools/mode_guard.mjs`: eve and day show no FY28 text or placeholder; post with null values shows red [PLACEHOLDER] boxes; post with values filled shows none. FY28 figures remain placeholders and none appears in this eve build.

## Gates on the delivered file
60.000 s, 1800 frames, 1080x1920, 30 fps, stereo AAC 48 kHz, 80.6 MB (< 100 MB), decodes clean. Motion gate 0 windows under 1.5 (min 2.76). change-cadence 0 stretches over 2 s (longest 0.5 s). Overlay lint: only the two deliberate wide boxes (the ₹100 strip and the end-card text, to x 930). Mix numbers above. Voice-over-rest minimum reads 7.7 dB at 29.9 s, but the voice is silent (-60 dB) in that window: it is a word-span timing artefact, not a masking problem.

## Single blocker and what clears it
New variety clips (prompts in `qa/reroll-prompts.md`, also in the Drive folder "Union Budget - 53 lakh crore"): a tea pour without a face (6), a rickshaw (7a), a metro platform (7b), a farmer's hands counting notes (7c). Each must pass `tools/semantic_clip_qc.py`, then replace road slots 8, 9, 20, 21 and coin slots 18, 19 so no clip sits within two slots of itself; re-render, re-run the gates, one more independent review. Without new clips a reorder alone would only soften the repetition (reviewer estimate 7.5).

## Still true
- "कल" in the hook is only right for a 31 Jan post; for 1 Feb re-take group g2 as "आज" and set `BUDGET.mode` to `day` together.
- The reel is an AI-video illustration of the Budget Estimate, Centre only, not cash, not investment advice; photo-derived clips are credited in the first comment.
- Voice and mix are scored on earshot and Whisper evidence (user ruling 23 Dec 2026); no human listen has taken place.
