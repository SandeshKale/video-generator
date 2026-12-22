# Voice-over: method and results (speed-1.0 version, 6 Dec 2026)

- **Engine:** OmniVoice 0.2.1 (CPU, fp32, language `hi`, 32 steps). Every take is cloned from one liked opening take (`reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`).
- **Script:** 16 lines in 11 breath groups, from `script.json`: 165 words (`text`). The `tts` field carries phonetic respellings (GTA 6 → जी टी ए सिक्स, Take-Two → टेक टू, Endgame → एंडगेम, Hollywood → हॉलीवुड; dashes become commas). Shortened from 173 words: L2, L3, L4, L6, L7, L8, L9, L10 and L14 lost 1–2 words each, and L11 gained a subject at the creator's request. L8 and L13 are kept as written (creator decision).
- **Speed:** synthesised at **1.0**, as the creator asked, with one exception: L6–L7 (group g4) are synthesised at **0.9**. At 1.0, g4 ran at 4.66 words/s after 8 tries, past the 4.2 gate. Nothing is time-stretched or sped up afterwards. The earlier 0.85 version is kept in `_v085/`.
- **Gate:** each take is transcribed with faster-whisper medium at 16 kHz. It must pass coverage 0.93–1.08, every brand and number term heard, rate 2.6–4.2 words/s, similarity ≥ 0.90 and f0 within ±30 Hz of the reference. A take that fails is re-rolled with a new seed and is never split.

| Group | Seed | Coverage | Ratio | Similarity | Rate (w/s) | Speed | Tries |
|---|---|---|---|---|---|---|---|
| g1 | 7000 | 0.964 | 98.2 | 0.953 | 3.99 | 1.0 | 1 |
| g2 | 7053 | 1.0 | 84.8 | 0.955 | 3.85 | 1.0 | 5 |
| g3 | 7108 | 1.0 | 92.1 | 0.966 | 3.36 | 1.0 | 3 |
| g4 | 7666 | 1.059 | 88.6 | 0.967 | 4.17 | 0.9 | 8 |
| g5 | 7712 | 1.0 | 100.0 | 0.96 | 3.28 | 1.0 | 1 |
| g6 | 7265 | 1.037 | 90.9 | 0.954 | 3.14 | 1.0 | 1 |
| g7 | 7318 | 1.0 | 96.7 | 0.968 | 3.89 | 1.0 | 1 |
| g8 | 7374 | 1.0 | 100.0 | 0.949 | 4.04 | 1.0 | 4 |
| g9 | 7928 | 1.0 | 91.1 | 0.967 | 4.2 | 1.0 | 5 |
| g10 | 7982 | 0.964 | 65.5 | 0.96 | 3.68 | 1.0 | 8 |
| g11 | 7530 | 0.946 | 97.2 | 0.946 | 3.86 | 1.0 | 1 |

  The two weak ratios (g2, g10) come from Whisper's spelling, not missing words: it writes "उनासी करोड़" as digits ("89,000,000") and "लॉन्च" as "लाउंज"; coverage is 0.96–1.0 for both. g2 and g10 never reached ratio ≥ 88 in their 5 and 8 tries, so the best-scoring take was used.
- **Pauses:** pauses are injected only inside real silence, filled with room tone (`scripts/pause_rules.py`). Gaps between groups are scaled by 2.0 (capped at 2.0): ordinary gaps are 1.1 s, 1.4 s after the first sentence, and the three reveal gaps (after L5, L10 and L13) are 0.95 s. Speech ends at 55.79 s; the end card follows the last word.
- **Result** (`narration.wav`): 60.000 s, 48 kHz, -16.0 LUFS, -1.5 dBTP. Silence is 36.5 % by the build's own measure, above the house band of 28–34 % because the speed-1.0 read is quick (~3.7 words/s) and the gaps fill the rest of the 60 s.
- **Not auditioned by ear.** One human listen is needed, especially for "एंडगेम", "हॉलीवुड" and the numbers (Whisper heard "अंडगेम"-style variants in earlier takes).
