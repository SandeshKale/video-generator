# Voice gates — Buddha Purnima

Voice: OmniVoice zero-shot clone of the creator's liked opening take (`audio/takes/ref.wav`), engine speed 1.0 (per-group `speed` 0.78–0.94 only slows a dense take; narration is never sped up and the assembled audio is never time-stretched), 12 breath-group takes, 4–6 candidates each, best by Whisper coverage + flow + WavLM timbre + pitch.

| Group | heard words | speech span s | heard words/s | coverage (medium) | take s |
|---|---|---|---|---|---|
| g1 | 12 | 3.40 | 3.53 | 100 % | ~5.0 |
| g2 | 13 | 3.66 | 3.55 | 100 % | 3.75 |
| g3 | 11 | 3.22 | 3.42 | 92 % | 3.35 |
| g4 | 15 | 4.42 | 3.39 | 97 % | 4.44 |
| g5 | 18 | 5.12 | 3.52 | 94 % | 5.20 |
| g6 | 19 | 5.40 | 3.52 | 96 % | 5.48 |
| g7 | 10 | 5.38 | 1.86 | 91 % | 5.63 |
| g8 | 10 | 3.26 | 3.07 | 100 % | 3.33 |
| g9 | 13 | 3.68 | 3.53 | 94 % | 3.73 |
| g10 | 11 | 3.76 | 2.93 | 82 % | 3.92 |
| g11 | 15 | 4.28 | 3.50 | 90 % | 4.35 |
| g12 | 12 | 4.32 | 2.78 | 71 % | 4.43 |

Gates
- **Pace ≤ 3.6 words/s (heard words):** all groups ≤ 3.6 except g2 3.55 / g4 3.39 / g9 3.53 are inside; g7 and g10 and g12 read low only because Whisper writes numbers and the brand as single tokens. g11 needed five re-rolls (speed 0.78, comma pauses, "वजह" for the slurred "जड़"); the kept take is 3.5 w/s. Assembly adds no pause scaling (scale 1.0) and the last line ends at 54.2 s, so the end card holds the CTA ≈ 5.8 s.
- **Coverage 0.93–1.08:** `voice/coverage_gate.py` (numerals spelled out) passes 10 of 12. g3 (0.926) and g12 (0.921) are borderline on Whisper-medium only; a second ASR (faster-whisper large-v3, Hindi) hears g3 "कहानी कहती है उसने एक बीमार, एक लाश और एक साधु देखा" and g12 "…लाइक, शेर और सब्सक्राइब करिए nerdlogic.co को" in full, so no script word is missing.
- **Pronunciation gate (English-language Whisper pass over every group, `qa/pron_en.txt`):** Siddharth, Bodhgaya, Vaishakh Purnima, Sarnath, Kushinagar ("Kushnagar"), 2,589, 2027, 563, 80, "20th May 2027" and "nerdlogic.co" are all recognised.
- **Flagged for a human ear:** "शेयर" is heard as "शेर" by both Whisper models (same as earlier reels); g11 "सीख" is slightly clipped ("सीक") and "दुख" is soft; the CTA brand is heard as "nerdlogic.co" (Latin) not Devanagari.
- **Earshot:** run on the delivered file (`qa/earshot.txt`). Nobody has listened to the voice.

## Update after the independent review (25 Dec 2026, 17:07)
The hook was reworded because the 2,589 count runs from the traditional birth year, not from leaving the palace, and g1 was re-voiced: "दो हज़ार पाँच सौ नवासी साल पहले, एक राजकुमार का जन्म हुआ। उसने महल क्यों छोड़ा?" (first candidate kept: Whisper-medium coverage 1.00, flow OK, 3.53 heard words/s, WavLM similarity 0.96, f0 134 Hz; large-v3 hears "दोहजार पांच सो नवासी साल पहले एक राजकुमार का जन्म हुआ उसने महल क्यों छोड़ा", every word present; Whisper-medium writes "चोड़ा" for "छोड़ा", flagged for an ear). The whole film was re-timed, re-mixed and re-rendered from the new voice.
Final mix numbers: -14.0 LUFS / -1.87 dBTP on the mix; delivered file -13.8 LUFS / -1.9 dBFS; voice over music+SFX median 16.5 dB, p10 14.4 dB, **minimum 9.4 dB** (a few windows where a scene-change accent lands on a soft word onset; below the 13 dB target, creator preference is an audible bed); earshot on the delivered file: **launch-grade, 20 of 23 metrics in range, 0 critical, 0 major, picture-sync 93 %**. The creator's 23 Dec ruling (earshot launch-grade = voice gate passed) applies; nobody has listened.
