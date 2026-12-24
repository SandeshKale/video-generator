# Scorecard — RBI surplus transfer ("लाख करोड़ दे दिए। पैसा कहाँ से?"), dated 22 May 2026

Build-only. Nothing posted. **Self-scored: no independent reviewer was possible** (this assignment barred subagents), so a fresh independent review is still advised before posting.

## Final file
`reel.mp4`: 1080×1920, 30 fps, exactly 60.000 s, stereo AAC, 19.9 MB, decodes clean with `-xerror`, −14.2 LUFS, sample peak −1.4 dBFS.

## Scores (self)

| Axis | Score | Evidence / limit |
|---|---|---|
| Hook | 8 | Frame 0 already shows the RBI → government link with a counting ₹ figure and "22 मई 2026 · RBI की 623वीं बोर्ड बैठक"; the voice starts at 0.00 s on the number. The question "ये पैसा आया कहाँ से?" closes the first 5.8 s. |
| Story | 8 | One cause chain: record transfer → RBI is not a shop, yet earned ₹4.28 lakh crore → forex (₹1.69 lakh crore) → bond interest (₹1.07 lakh crore) → what is left after costs and buffer → three years compared → why it swings → "not new money" → share CTA. Every number on screen is spoken. |
| Motion | 8 | `change-cadence`: 0 stretches over 2 s (longest 1.5 s). Per-scene motion: counter, link arc with coins, bars growing, ledger rows, dial, money rail with coin stream, dashed skeleton slots before words land. |
| Voice | 8 (earshot-trusted) | OmniVoice speed 1.0 cloned from the liked opening take; no tempo change, designed pauses only. Whisper coverage 0.93–1.08 on every line after number normalisation; first-to-last-word pace 2.85–3.60 w/s (g9 is 3.60). Earshot on the final MP4: launch-grade, 21/23, 0 critical, 0 major. Nobody has listened. |
| Mix | 8 | Earshot launch-grade (weighted 95%). Voice over music + SFX: median 18.9 dB, p10 15.1 dB, min 10.0 dB (SFX on a word, about 10.4 s / 44 s). The median is just under my 19 dB target and the minimum is under my 13 dB target. |
| Polish | 8 | `mlint` (safe zone x 148–920, caption band, top 150, text overlaps, `__fitBad`) 0 issues at 0.5 s steps; frames viewed at 22 times and in phone-size contact sheets; Devanagari proofread zoomed; Noto Sans Devanagari throughout. |
| Realism | 7 | **There is no footage.** Every scene is code-drawn data animation, labelled on screen "डेटा एनिमेशन · असली फ़ुटेज नहीं". Numbers are from RBI's press release and press reports (tiers in `research/facts.md`). The brief asked for ultrarealistic video where clips exist; none were supplied, so realism is limited to honest data graphics. |

**Shippable?** No, not at all-≥8: Realism 7, because the reel has no real footage. It is a clean, honest data-animation cut; the six hero b-roll prompts in `clip-prompts.md` are the owed re-rolls. If data animation is acceptable for this slot, ship after an independent review.

## Gates
- **Semantic clip QC:** zero clips in this reel; nothing to gate. Rendered frames were reviewed instead.
- **Safe zone / overlap lint:** 0 issues (after fixing the scene-A figure, scene-F label and end-card wordmark overflows).
- **End card:** nerdlogic logo ring (`site/img/nerd.jpg`), nerdlogic.co, LIKE / SHARE / SUBSCRIBE, three recap rows; no handle, no personal photo. Held from about 46 s. Verified by eye on frames at 47 s and 55 s.
- **Cover:** `cover.png`, 5 words ("₹2.87 / लाख करोड़ / कहाँ से?").
- **Caption:** Hindi and English with exactly 5 hashtags each; Facebook caption 204 characters; alt text 670 characters.

## Known defects
- Earshot minor: realness p_real 0.63 (the music and SFX are synthesized); "very wide" stereo side level.
- Earshot tip: two visual events (15.8 s, 45.8 s) get no sound.
- Mix minimum 10.0 dB at SFX-on-word windows.
- Earlier Whisper reads of the three decimal lines (g3, g4, g6) are noisy; coverage was judged on stored transcripts, not on a listen.

## Needs a human
- Listen once to "एक दशमलव छह नौ लाख करोड़", "एक दशमलव शून्य सात लाख करोड़" and "नर्डलॉजिक डॉट सी ओ".
- Check the numbers against RBI's own press release on posting day (`rbi.org.in` is blocked from here; figures come from AIR's full text and press reports).
- The publish note in `script.json` says to swap the FY27 figure if RBI announces it in late May.

## Independent review round, 24 Dec (fresh read-only subagent, 21 frames; cannot listen)
Pre-fix scores: Hook 7, Story 8, Motion 7, Voice 8, Mix 8, Polish 7, Realism 6. SHIPPABLE: NO. Blocker: no footage (Realism 6, "the self-score of 7 was generous"); Hook, Motion and Polish also 7.
Fact check: no mismatch against research/facts.md (split sums ₹4 crore off, disclosed on screen; forex share and +26% labelled "our calculation"; F1 and F6-F9 are tier B).
Defects fixed after the review: the hook counter now reaches the spoken figure by 0.7 s (it started at ₹1.4 lakh crore); the "बँटवारा" scene shows dashed card slots and labels from its first frame instead of a lone bar; source and footnote lines raised from 22 px to 26 px; the "दुकान नहीं" label and awning moved clear of the source line. Re-rendered, remuxed (60.000 s, same audio), lint 0 issues; frames at 0.1, 0.5, 9.5, 21.2, 24 and 48 s checked. The fixes were not re-reviewed.
Not fixed: no footage; caption pill briefly shows only "करोड़।" at ~11 s; end card is mostly static; mix minimum 10.0 dB.
Earshot on the narration stem (voice.wav): "needs work", 13/22, all stem artefacts (no music, mono, level, silence after 49 s) except realness p_real 0.70 (windows 36-44 s: 0.58-0.64). Full mix stays launch-grade (21/23).
Standing (self, after fixes): Hook 8, Story 8, Motion 8, Voice 8, Mix 8, Polish 8, Realism 6-7. NOT shippable: no real footage.
