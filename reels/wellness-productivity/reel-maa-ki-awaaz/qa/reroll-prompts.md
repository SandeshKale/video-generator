# Clips still owed for "Maa ki awaaz" (exact prompts: the people-free, hands-only [S] prompts in `SHOTS.md`)

Why: the 25 Dec batch came from the generic creator-reel list, so the four study scenes have no footage. Generate these at **1080×1920 if the tool allows (the delivered clips are 416×736)** and no on-screen mark.

| Scene | SHOTS.md row | One-line prompt (append the shared suffix [S] from SHOTS.md) |
|---|---|---|
| g2 (24 children scanned) | 3 | Slow push-in on a bright, clean MRI scanner room, empty padded bed sliding gently, no people, soft cool light |
| g4 (mother's voice vs strangers) | 5 | Macro of a ripple spreading across a still water surface, rose-coloured light from a window, drops falling |
| g5 (68 girls, stress test) | 6 | A school corridor with sunlight on a polished floor, a backpack on a bench, dust floating, no people |
| g6 (oxytocin, in person/phone vs text) | 7 | Close-up of a hand holding a phone to an ear, a second hand over a cup of tea, soft window light, no face |
| g3 alt (nonsense words) | 4 | A child's hands resting on a table beside a small speaker, a gentle sound ripple in a glass of water |

Re-roll if a clip shows: readable/gibberish signs, warped hands, eyes that diverge, floating objects, a black first second.
After generating: `python3 tools/semantic_clip_qc.py clips/ --out qa/semantic --review qa/semantic/review.json` (re-review changed files), `bash tools/prep_clips.sh NN`, add the clip to `FOOT` in `site/index.html`, re-render, re-mix, re-score.
