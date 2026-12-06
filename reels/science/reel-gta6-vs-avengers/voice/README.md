# Voice-over: method and results

- **Engine:** OmniVoice 0.2.1 (CPU, fp32, language `hi`, 32 steps). Every take is cloned from one liked opening take (`reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`).
- **Script:** 16 lines in 11 breath groups (1–2 sentences each), from `script.json`. The `tts` field carries phonetic respellings: GTA 6 → जी टी ए सिक्स, Take-Two → टेक टू, Endgame → एंडगेम, Hollywood → हॉलीवुड, and dashes become commas.
- **Gate:** each take is transcribed with faster-whisper medium at 16 kHz. It must pass:
  - coverage 0.93–1.08
  - every brand and number term heard
  - rate 2.6–4.2 words/s
  - timbre similarity ≥ 0.90
  - f0 within ±30 Hz of the reference

  A take that fails is re-rolled with a new seed and is never split. All 11 groups passed (`qc.json`; g2 took 2 tries, g8 5 and g10 3).
- **Speed (deviation from the brief):** at speed 1.0 the takes ran at ~4.0 words/s, too fast for the 60 s pace gate and the house rule against rushed reads. Synthesis was therefore slowed to **0.85**. Nothing was time-stretched or sped up afterwards. The measured rate is 2.9–3.9 words/s per group.
- **Pauses:** pauses are injected only inside real silence, filled with room tone (`scripts/pause_rules.py`: comma 0.26 s, sentence end 0.55 s, ? 0.90 s, reveal 0.95 s, ±12 % jitter). Gaps between groups are scaled to fit 60 s (scale 0.646), while the three reveal gaps (after L5, L10 and L13) keep 0.80 s.
- **Result** (`narration.wav`):
  - 60.000 s, 48 kHz, -16 LUFS, -1.5 dBTP
  - speech runs 0.04–59.2 s
  - silence 25–29 %, depending on the meter
  - a stop ≥ 0.4 s every ~4.6 s

  **This is below the house target of ~30 % silence and a stop every ~3 s.** Fitting 173 words into 60 s leaves no room for more pauses without speeding up.
- **Heard-text notes:** Whisper merges or misspells some words (g3 "सबसब बड़ा", g8 "अंडगेम", g9 "हौलिवूद", g10 "कापना"). These are probably Whisper noise, but **the voice has not been auditioned by ear: one human listen is needed**, especially for "एंडगेम" and "हॉलीवुड".

**Re-voice, 6 Dec 2026:**
- **g8 (L11) re-generated** for the creator-approved wording. It passed on its 2nd try: seed 7872, coverage 1.0, ratio 100, similarity .949, 3.37 words/s.
- Whisper wrote "एक अरब इक्कीस करोड़" as digits, so the coverage check was read from the skeleton.
- The line is ~1 s longer. Gaps between groups are now scaled by 0.508: reveal gaps stay at 0.80 s, the other gaps are 0.30 s. Speech ends at 59.32 s.
