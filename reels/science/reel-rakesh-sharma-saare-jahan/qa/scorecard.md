# Scorecard — April 01 "सारे जहाँ से अच्छा · 43 साल" (rehearsal cut with proxies)

**Reviewer:** Claude build session, **self-review, NOT independent** (the assignment forbade subagents). No human has listened to the audio or watched on a phone; earshot is the voice gate (user ruling 23 Dec).
**Verdict: NOT SHIPPABLE.** Single blocker: ten of the twelve figures are line-drawing proxies; the Grok clips are owed (exact prompts in `proxy-map.md`). Everything else is built, measured and pushed.

| Axis | Score | Why |
|---|---|---|
| Hook (0–3 s) | 7 | Frame 0 is composed (question headline, real NASA Earth turning in a porthole, India outlined on "भारत", voice at 0.00 s, caption + chip visible); the famous answer is held until ~18 s as an open loop. Held back by the drawn frame instead of live footage. |
| Script / story | 8 | One cause chain about a national memory (question → man → exchange → answer stamp → 190 h → 41-year wait → next Indian → 6.7 lakh km/day → next mission → question handed to the viewer). Disputed phone-call detail avoided; every number tiered (`research/sources.md`). |
| Motion | 7 | Every figure moves (thrust and lift-off, docking approach, fan and CRT scan, drifting pen and clock, calendar flips, sunrise and odometer, searchlights, moving dot with sonar rings, rotating globe + satellite); semantic gate's motion check passes on all windows after three fixes. Drawn motion, not footage. |
| Voice | 8 | OmniVoice clone of the liked opening take at speed 1.0; Whisper coverage 0.91–1.03 (primed second pass only when the unprompted pass was spelling noise); proper nouns heard; every take ≤ 3.6 words/s (g5, g10, g11 and g11b split to get there); no speed-up. Earshot: takes real/pro 0.82–0.92 (g11b 0.75 "uncertain"), whole narration "uncertain" p_real 0.67 with one window (0:44–0:48) leaning synthesized. Pronunciation of "नर्डलॉजिक डॉट सी ओ" and "सैल्यूत" heard as intended by Whisper only. |
| Mix | 7 | −14.1 LUFS, −1.0 dBFS, stereo; voice over music+SFX median 17.2 dB (p10 12.6) but min ~2 dB on soft word tails; earshot critique "close" (0 critical, 1 major: salient-hit density 2.07/s vs 1.86 limit; minor: realness 0.50 on the synth-heavy end card, thin sub, narrow stereo). Several real CC0 samples mixed in. |
| Polish | 8 | overlay-lint 0 findings (1 s step), two safe-zone overflows found and fixed, Devanagari proofread (all 16 caption groups equal the script word for word; scene strings NFC), cover ≤ 5 words, end card with the nerdlogic roundel verified by eye. |
| Realism | 4 | By design: only the two Earth globes use real data; ten figures are drawings and fail the ultrarealism item of the semantic gate (`semantic-qc.md`). |

**All axes ≥ 8?** No (Hook 7, Motion 7, Mix 7, Realism 4).

## Exact next steps
1. Generate shots 02–11 from `qa/proxy-map.md` (Grok Imagine, 480p, 9:16, 6 s, ultrarealistic video, no text/logos/likeness) — owed by the creator; nothing was generated or bought here.
2. Run `scripts/semantic_clip_qc.py` on each clip; only PASS clips enter assembly; replace the proxy `figure()` builders in `site/scenes.js` with clip slits (as in `reel-mangal`).
3. Re-run `tools/mix.py`, render (`tools/render.sh`), overlay-lint, earshot, review; target all ≥ 8.
4. Publish-week checks (13 Mar → 3 Apr 2027): flight facts vs a primary source, Gaganyaan status wording, spoken brand pronunciation.

## Gate record
- Container: 60.000 s, 1080×1920, 30 fps, h264 + aac stereo, 13.8 MB, clean decode.
- Voice gates per take: `audio/qc3.json`; earshot: `qa/earshot/`; semantic QC: `qa/semantic-qc/`; lint: overlay-lint 0.
- Cover: `cover.png` (4 words; checked on the 3:4 grid crop and a 110×196 tile); caption sheet: `caption.md`.

## Round 4 (parked: code-side fixes only, no clips, no spend)
Self-review again, **not independent**. April 01 is **parked until the ten clips exist**; nothing was generated or sent.

| Change | Before | After |
|---|---|---|
| Mix dip at soft word tails (voice-activity duck was too insensitive to quiet tails; hat bus ducked only 25 %) | voice over music+SFX min 1.9 dB, median 17.2, p10 12.6 | **min 7.1 dB, median 18.1, p10 13.6** (−14.0 LUFS, −1.0 dBFS) |
| Hook (0–3 s): a counter ticks 0 → 43 beside the headline, "साल पुराना" under it, landing on the spoken "43" | no number in the first 4 s | a number-anchored open loop; frame-to-frame motion up; still a drawn frame, no footage |
| Earshot on the final MP4 (with picture) | close, 0 critical, 1 major (salient hits 2.07/s) | close, 0 critical, 1 major (2.03/s); music presence 83 %; narration "uncertain" p_real 0.67, one window (0:44–0:48) leaning synthesized |
| Semantic gate on the re-cut windows | 3 PASS / 10 RE-ROLL | 3 PASS / 10 RE-ROLL (the ten proxies) |
| overlay-lint (0.5 s step, 120 samples) | 0 | 0 |

Scores after round 4: Hook 7, Script 8, Motion 7, Voice 8 (earshot only; **no human has listened**), Mix 7 (earshot's one major, salient-hit density, remains), Polish 8, **Realism 4**. **NOT SHIPPABLE**; the single blocker is unchanged: ten Grok clips (`proxy-map.md`). Hook and Motion cannot reach 8 without real footage; I did not try to game them with extra motion.
