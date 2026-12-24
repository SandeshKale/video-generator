# Scorecard — "माँ को कॉल करो" (Maa ki awaaz, Mother's Day Sun 9 May 2027) — DRAFT with PROXY visuals

**Status: DRAFT, NOT SHIPPABLE as a finished Reel.** Reason (single blocker): the 12 Grok clips in `SHOTS.md` do not exist yet, so every picture is a drawn proxy (marked on screen: "DRAFT · PROXY VISUALS · क्लिप्स बाकी"). Build-only: nothing posted, scheduled or uploaded.
**Scores are the builder's SELF-SCORES, not independent** (this assignment forbade new sessions/subagents, so no independent reviewer ran). Realism is N/A until clips exist.

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 composed (text bubble vs voice-note pill, "पढ़ना या सुनना?"), voice starts at 0.00 s, question payoff by 5 s |
| Story / Script | 8 | One question, two studies (Stanford PNAS 2016: 24 children 7–12; Seltzer 2012: 68 girls), honest-limits beat ("दो छोटे अध्ययन, बच्चियों पर, कोई पक्का नियम नहीं"), callback to the opening, one action (call for 5 min). Zero maths beyond the study sizes. |
| Motion | 8 | Motion gate: min 1.70 (35.2 s), median 3.38, **0 windows < 1.5**. Narration waveform ribbon is the through-line; drifting sound-lines, scan rings, token dots, call timer, end-card ripples/bars/sweep. Proxy motion, not footage. |
| Voice | 8 | OmniVoice clone from the one liked opening take, per-group speed 0.82–0.95 only (never above 1.0): Whisper coverage 0.962–1.026 on all 10 groups, per-sentence rates 2.96–3.60 w/s (all ≤ 3.6), English-forced pronunciation check read (Stanford, 24, 7–12, oxytocin, Mother's Day 9 May, nerdlogic heard correctly). Pauses designed in (`pause_after`), no pause injection. **No human listen** (earshot/Whisper only, per the 23 Dec ruling). |
| Mix | 8 | −14.1 LUFS integrated (delivered file −14.2), true peak −1.6 dBFS (file) / −2.0 (mix), voice over music+SFX median 23.1 dB, p10 18.3, **min 14.9** (≥13 target). Earshot: launch-grade, 19/22 metrics, **0 critical, 0 major**, music presence 75%. SFX = earshot-made (MIT). |
| Polish | 7 | Plain 40 px captions inside the band, safe zones clean (`overlay-lint` 0 findings at 0.25 s), Devanagari proofread on the audit + delivered frames, nerdlogic end card verified on frames 57.5 s and 59.8 s (atom logo, never a personal photo, ≥2.5 s). Drags: g4/g5/g7 mid-frame bands are sparse (large empty area between header and waveform ribbon), small mono tags (≈23 px), proxy look. |
| Realism | N/A | No footage. When clips arrive: run `tools/semantic_clip_qc.py` (PASS only), then re-score. |

**Gates**
- Delivered `reel.mp4`: 1080×1920, 30 fps, **60.000 s**, stereo AAC, 39.7 MB (< 100 MB), clean decode.
- Coverage gate (Whisper, 0.93–1.08): all 10 OK (`qa/coverage.json`). Rate gate ≤ 3.6 w/s: OK (`audio/timeline.json`).
- Overlay lint: 0. Motion gate: 0 windows under 1.5. Earshot: `qa/earshot.txt`.
- Cover: `cover.png`, 3 words ("माँ को कॉल करो"), purpose-built (not a frame grab), checked at 3:4 grid crop and phone size.
- Hindi CTA rule: voice says like/share/subscribe + nerdlogic dot co; end card shows LIKE · SHARE · SUBSCRIBE.

**Swap-in plan** (HANDOFF.md): put the 12 clips in `clips/`, run the semantic gate, `tools/prep_clips.sh`, set `HAVE` in `site/index.html`, drop the DRAFT tag, re-render + re-mix + re-score.

**Publish-day checks**: Mother's Day = second Sunday of May = 9 May 2027 (computed; confirm); two studies are small (girls ~7.5–12 in the second) and stated as such on screen; confirm no other session published a Mother's Day Reel.
**Known weak spots**: the on-screen "बँटवारा/ऊँचाई प्रतीकात्मक" labels are small; a 40-px caption plus 23-px tags are the smallest text; voice not heard by a human.
