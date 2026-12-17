# Voice gates (OmniVoice clone of the liked opening take, speed 1.0, one take per breath group)

Round 3 (15 Dec, director's pace fix): g1, g7, g9, g10 were re-rolled (12 seeds each, best passing take by pace then score). Rate = Whisper word count / (first word start to last word end). Nothing was sped up, slowed or time-stretched. For g7 and g10 no seed reached 3.6 on its own (best 3.64 and 3.69), so one natural pause (room tone matched to the take's own noise floor, cut in a genuine quiet gap, no word changed) was inserted: g7 +0.32 s after "कहा जाता है," and g10 +0.45 s after "चाहिए?" (`tools/add_pause.py`). g7 and g10 also lost words in the script: g7 dropped "उन्होंने", g10's send line is now "ये लोक संगीत वाले दोस्त को भेजो।" (was "ये उस दोस्त को भेजो, जो लोक संगीत सुनता है।").

| group | take | Whisper coverage (gate 0.93–1.08) | speaking rate w/s (≤3.6) | longest internal silence s | similarity to reference |
|---|---|---|---|---|---|
| g1 | seed 2 of 12 | 1.00 PASS | **3.45** PASS | 0.27 | 0.937 |
| g2 | seed 0 | 1.00 PASS | 3.50 PASS | 0.06 | 0.949 |
| g3 | seed 0 | 1.00 PASS | 3.15 PASS | 0.07 | 0.960 |
| g4 (day-11 figure) | seed 3 | 0.96 PASS (standalone; build gate 1.04) | 3.46 PASS | 0.06 | 0.944 |
| g5 | **17 Dec: 15 Dec alt take 2 + 0.30 s pause after "है,"** (replaces seed 1 of 8; see Round 4) | 1.00 PASS | **3.41** PASS | 0.06 | **0.975** |
| g6 | seed 0 | 1.02 PASS | 3.56 PASS | 0.06 | 0.939 |
| g7 | seed 2 of 12 + 0.32 s pause | 1.00 PASS | **3.38** PASS (3.64 before the pause) | 0.09 (+0.32 inserted) | 0.949 |
| g8 | seed 0 | 1.00 PASS | 3.50 PASS | 0.25 | 0.970 |
| g9 | seed 1 of 12 | 0.98 PASS | **3.49** PASS | 0.09 | 0.976 |
| g10 | seed 0 of 12 + 0.45 s pause | 1.00 PASS | **3.41** PASS (3.69 before the pause) | 0.11 (+0.45 inserted) | 0.969 |
| g11 | seed 2 | 1.00 PASS (build gate; standalone Hindi Whisper writes "डॉट" as a dot: 0.90) | 2.47 PASS | 0.17 | 0.979 |

All 11 takes: coverage inside 0.93–1.08, rate ≤3.6, similarity 0.937–0.979.

## Pronunciation gate (Whisper forced to English letters; every proper noun and number)

- g1: Raj Kapoor's offer is rejected, but why? (Raj Kapoor heard correctly)
- g2: The film is based on the story of an actor who left cinema and chose a stage.
- g3: In the film, Shraddha Kapoor has become Vithabai, who is known as the drama queen of Pandharpur.
- g4: The film crossed 91 crore in 11 days.
- g5: In the stories, it is said that from childhood, Ghumantu Mandli sang, Goongaun Ghumi, Dholki Baji, Gungru Baje, Bheed Ruk Gai.
- g6: It is shown in the film that they rejected big offers because the livelihood of dozens of families was run by the same mind.
- g7: It is said that in the war of 1962, it was presented to the youth at the Barfilis border. (1962 heard correctly)
- g8: But the family says that some things were shown wrong. The producer says that he is inspired by the events of the film book.
- g9: The court didn't stop the release, but who will tell the story of the artist who made the final decision on the allegations and how? (English-forced Whisper scrambled the clause order; the Hindi transcript matches the script in order)
- g10: If the family does not agree, should such a film be made? Tell us in the comments. Send this to your music lover friend.
- g11: Like, share and subscribe to nerdlogic.co

Heard correctly: Raj Kapoor, Shraddha Kapoor, Vithabai, Pandharpur, Ghumantu, dholki, Barfeeli (बर्फ़ीली), "91 crore", "11 days", 1962, nerdlogic.co.
**Soft spot (flagged for the director's ear):** the ghungroo word in g5. The first take (spelled घुँघरू) was heard by English-forced Whisper as "ghumru". On 15 Dec all 8 seeds of g5 were re-rolled with the spoken form घुंघरू (anusvara; the on-screen caption keeps घुँघरू). Hindi Whisper still hears "गुंगु" in every seed (it drops the final syllable), and English-forced Whisper heard "Gungru" in only one seed (seed 1), "ghumru"/"ghumgru" in the others. Seed 1 is the one shipped. This is as good as ASR can tell: please listen once to "घुंघरू बजे" (about 20 s) and to "नर्डलॉजिक डॉट सी ओ" (g11). The standalone coverage script shows g11 at 0.90 only because Hindi Whisper writes "डॉट" as a bare dot; the build gate (number-aware) had it at 1.00 and the English-forced pass heard "nerdlogic.co" correctly. No tempo change, no pause cutting after generation; designed pauses only (0.4–1.1 s) with a room-tone bed. For the 15 Dec re-voice, g4's pause was shortened (0.407 s) and g5's lengthened (0.854 s) so that every later cue stays where it was.

**Second attempt (director fix pass, 15 Dec):** 6 more g5 tries with four spellings in the text sent to the TTS (घुंघरू, घुंगरू, घुँघरू, घुघरू). Hindi Whisper did not write a घुँघरू-like word in any of them (it writes "गुंगु" / "गुमन्तु"), so none beat the kept take, whose English-forced reading is "Gungru". **Still unresolved by machine check: the director must listen to this word (about 20 s).**

Voice and mix were **measured, not auditioned by ear** (no playback in this environment).

**Rate note:** every take is now at or under 3.6 words/s. The narration was never sped up and never slowed in synthesis (speed 1.0).
## Round 4 (17 Dec, fix pass for Voice 7)
- **Second opinion on pronunciation.** The small Hindi Whisper used by the build gate is weak on aspirated/nasal clusters. `faster-whisper large-v3` (int8, CPU) was added as a second ASR for the flagged words only (a stronger recogniser is evidence, not an ear test).
- **घुँघरू (g5, ~20.6 s) — improved, still unauditioned.** Shipped before: small Whisper wrote "गुंगु", large-v3 wrote "घुंगुरू". Re-chosen from the 15 Dec tries: **alt take 2**, where *both* ASRs write **"घुंगरू"** (the standard nasal spelling of घुँघरू), and the full sentence is heard correctly by large-v3 ("…ढोलकी बजी घुंगरू बजे भीड़ रुक गई"). The take was 3.6 words/s on its own, so one natural 0.30 s room-tone pause was inserted after "है," (`tools/add_pause.py g5 2 4 0.3`; no re-synthesis, no tempo change): **3.41 words/s**, WavLM similarity to the opening take **0.975** (was 0.958). Coverage by the build gate unchanged (script words, number-aware).
- **ठुकराया (g1 hook).** large-v3 writes "राज कपूर का ओफर ठुकराया ऐसा कहा जाता है पर क्यों?" — ठुकराया is correct (the small Whisper's "थुकराया" was its own error).
- **"नर्डलॉजिक डॉट सी ओ" (g11).** large-v3 writes "लाइक, शेयर और सब्सक्राइब करिए nerdlogic.co को" — heard as the domain.
- Re-assembled with `voice/build_voice.py 1.0`: groups after g5 moved by ≈ +0.33 s (g5 ends 21.83 s; g11 ends 56.53 s; 60.0 s total), the page re-timed from the same `timeline.json` (`tools/make_timing.py`, `tools/events.mjs`), mix re-run: **−14.02 LUFS, −1.95 dBTP**, voice over music+SFX median 19.2 dB, min 14.1 dB.
- **Rates (all ≤ 3.6):** g1 3.45, g2 3.50, g3 3.15, g4 3.46, g5 **3.41**, g6 3.56, g7 3.38, g8 3.50, g9 3.49, g10 3.41, g11 2.47.
- **Still not heard by a person.** घुंगरू, ठुकराया and the website line pass two recognisers, which is better evidence than before but not an audition; the director's ear remains the final gate for those three words.

_Note: `qa/coverage.json` is the 15 Dec snapshot and still lists the replaced g5 take (small-Whisper "गुंगु"); the current g5 evidence is in the Round 4 section above._
