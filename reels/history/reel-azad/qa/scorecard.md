# Azad reel scorecard — fix round 23 Dec 2026 (independent strict reviewer on the final reel.mp4)
Hook 8 | Script/Story 8 | Motion 8 | Voice 7 | Mix 6 | Polish 7 | Realism 7 | Physics 8
Shippable: NO (Voice, Mix, Polish, Realism < 8).

Rulings applied: earshot is the voice/mix evidence (no "not auditioned" cap). Evidence: full mix qa/earshot-final.json = needs work 0.838 (critical music_frac 42% vs floor 62%; major final_lu −4.7 LU); voice stem qa/earshot-voice.json = needs work 0.757, p_real 0.61 (stem) / 0.69 (mix) vs 0.77 for "real or produced"; no 4 s window flagged synthetic inside speech. Earshot is therefore NOT launch-grade, so the voice gate is not passed.
Why the mix is not fixed: music_frac (music audible in ≥62% of 5 s windows) conflicts with the standing bar voice-over-music min ≥ 13 dB. Ten mixes tried (qa/earshot-v1..v10.json): the "close" ones (0.86) had min 12.5 dB; every mix with min ≥ 13 dB (final: 14.0 dB, median 24.4, −14.0 LUFS, −1.2 dBTP) lost music presence (42%). A glockenspiel layer made it worse (25%).
Single blocker: earshot critical music_frac (and, behind it, p_real < 0.77 for the cloned voice, 480p source softness).
Gates passed: semantic clip QC 12/12 PASS (qa/semantic-qc), all takes ≤ 3.53 words/s at speed 1.0 (never sped up), Devanagari proofread (vow card now matches voice), end card nerdlogic logo checked on frames, 1080×1920, 30 fps, 60.000 s, stereo, 85.9 MB, decode clean, 5 hashtags, Facebook 177 chars.
Owed: (1) music decision — accept voice-over-music min ~12.5 dB for earshot "close", or real recorded music (Openverse) instead of the synth bed; (2) Grok re-rolls at native 1080×1920 for the soft clips (courtroom, jail cell, empty bench): qa/reroll-prompts.md.

---
## Update 24 Dec 2026 — music rescue (self re-score, NOT an independent reviewer; no new subagent per instruction)
Final `reel.mp4` (candidate K): 1080x1920, 30 fps, 60.000 s, stereo, ~86 MB, -14.1 LUFS / -1.3 dBTP. Picture = same 12 semantic-QC PASS clips; changes: end-card logo pulse at 57.3 s. Mix = arranged synth bed (`tools/arrange.py`, defaults in `tools/finish.py`). Full candidate table: `qa/music-rescue.md`.
- **earshot (final mix K): launch-grade 0.914, 0 critical, 0 major** (was needs work 0.838); final_lu +5.1 LU, end_lu +1.8 LU after the tail swell was cut to x0.45; music presence 100 % of windows (was 42 %); voice over music min 14.1 / median 24.1 dB; crest 3.5 LU (in range); final_lu +5.1 LU (in refs) and end_lu +1.8 LU (minor).
- Voice: earshot voice stem "needs work" 0.757, p_real 0.61–0.69 (< 0.77, minor; cloned voice). Under the user's 23 Dec ruling the voice gate is judged on earshot; it is not launch-grade on the isolated stem, so Voice stays 7.
- Self re-score (previous independent scores in brackets): Voice 7 (7), Mix 8 (7: launch-grade, margin met; ending +2.2 LU above body, not within ~1 LU), Polish 7.5 (7: end-card pulse and embers; 480p-source softness remains), Realism 7 (7: AI clips at 480p source; unchanged). Hook 7, Story 7, Motion 7 unchanged. **Not independent; not all >= 8 → not shippable.** Blockers unchanged: native-1080 clip re-rolls (`qa/reroll-prompts.md`), voice p_real.
Nothing posted. Voice and mix measured by earshot, not heard by a person.
