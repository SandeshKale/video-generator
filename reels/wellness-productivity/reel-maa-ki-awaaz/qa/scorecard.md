# Scorecard v4 — "माँ को कॉल करो" (Maa ki awaaz, Mother's Day Sun 9 May 2027) — with the Mother's Day folder clips

Build-only; nothing posted, scheduled or uploaded. All scores are **my own self-scores**: the independent-reviewer subagent was blocked by auto mode earlier in this session and I did not work around it. **No human has heard the audio** (Voice and Mix rest on Whisper, earshot and measurements; per the 23 Dec ruling earshot is trusted for voice, but the 25 Dec Maa note also asked for a native Hindi listen, so that is listed below).

## What changed since v3 (commit 969d1911)
- Footage now comes from the Drive folder **"Mothers Day - 19710 baar khana"** (12/12, 25 Dec): mother-and-child scenes that fit the story, far better than the earlier creator-reel B-roll. Semantic gate (`qa/semantic-qc.md`): **9 PASS / 3 RE-ROLL** (08 tiffin geometry changes, 09 finger fusion, 11 real-actress likeness + Christmas table). Only PASS clips are assembled.
- **9 of 10 content scenes now carry footage**: g1 03 (mother wakes child), g2 01 (mother feeds child), g3 earlier 07 (sound wave), g4 04 (mother's balm), g6 07 (son hugs mother), g7 earlier 08 (family with phones), g8 06 (mother waits at the door), g9 12 (sunrise courtyard), g10 earlier 12 (walking out with the phone). g5 (68 girls) stays a drawn grid. The DRAFT/PROXY tag is replaced by "EXPLAINER · AI VIDEO + DIAGRAMS"; the series line says "AI VIDEO · जेनेरिक दृश्य" while footage is on.
- Earshot stayed launch-grade; the page was re-rendered once (about 25 minutes).

## Scores
| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | frame 0 is composed over real footage (a mother waking her child) with the headline and a voice-note card; voice starts at 0.00 s |
| Story / Script | 8 | one chain: text vs voice → 24 children → nonsense words → brain → 68 girls → oxytocin → honest limits → a call on 9 May; two small studies stated as such |
| Motion | 8 | motion gate: min 2.50 (24.3 s), median 7.60, 0 windows below 1.5; every footage scene moves |
| Voice | 8 | Whisper coverage 0.96–1.03 on all ten takes, every take at or under 3.6 w/s, nothing sped up (some takes slowed to 0.82–0.95); not heard by a human |
| Mix | 8 | −14.2 LUFS, TP −1.6 dBFS, voice over music+SFX median 23.1 / p10 18.3 / min 14.9 dB; earshot launch-grade (0 critical, 0 major; minor: near-mono, thin low end); not heard by a human |
| Polish | 8 | overlay lint 0 findings; end card = nerdlogic atom logo + LIKE · SHARE · SUBSCRIBE checked on frames at 57.5, 58.5, 59.8 s; Devanagari audited. g5 is the sparse scene; two short fade dips at 11.5 s and 40.3 s |
| Realism | **7** | the footage is mother-and-child scenes that passed the gate and moves naturally, but the sources are **416×736** (2.6× upscale, soft) and sit under a paper wash of ~0.6–0.8 so the text stays legible, so the picture reads hazy; g5 has no footage |

## Decision (user, 25 Dec 2026)
**Ship as-is: the user accepts Realism 7 and said not to regenerate the clips.** The Reel is therefore cleared by the user's decision, not by the all-≥8 bar (Realism stays 7). No re-render was done after this decision. Posting is not done here: Muse schedules it. The open items below (native listen, independent review, the 19710-baar-khana overlap, publish-day checks) are unchanged and were not part of that decision.

## Verdict
**Not shippable by the all-≥8 bar: single blocker Realism 7.** The fix is generation-side: re-roll the nine used clips at 1080×1920 (the tool's output here is 416×736) so the wash can come down to ~0.4. `qa/reroll-prompts.md` has the optional prompts (g5 corridor, tiffin, hands). Everything else passes.

## Gates on the delivered `reel.mp4`
1080×1920 · 30 fps · **60.000 s** · stereo AAC · 37.6 MB · clean decode · −14.2 LUFS, TP −1.6 dBFS · overlay lint 0 · motion gate 0 windows < 1.5 · earshot launch-grade · semantic gate PASS-only · end card verified on frames · cover "माँ को कॉल करो" (3 words) · `caption.md`: Hindi + English, exactly 5 hashtags, Facebook caption 180 characters, alt text 368 characters, YouTube sheet, sources, AI-footage disclosure.

## Still open before posting
1. Native Hindi listen (g2 "स्टैनफ़र्ड", g6 "ऑक्सीटोसिन", g9 "नौ मई", g10 "नर्डलॉजिक डॉट सी ओ"). 2. Independent visual review. 3. **Overlap:** the Drive folder "Mothers Day - 19710 baar khana" holds a different script for the same date (meals a mother cooks, 19,710); decide which Mother's Day Reel ships on 9 May (publish 8 May per that folder's note). 4. Publish day: confirm 9 May 2027 is Mother's Day and re-check the Abrams 2016 / Seltzer sources.
