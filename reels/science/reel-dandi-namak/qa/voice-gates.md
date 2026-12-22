# Voice gates — reel-dandi-namak

Engine: OmniVoice clone (language hi), speed 1.0, reference = the liked opening take (`audio/takes/ref.wav`). No take was sped up or time-stretched. Six takes came out of the model faster than 3.6 words/s (3.75–4.55); a natural pause was inserted at a clause or sentence boundary inside each (room tone matched to the take's noise floor, 12 ms fades, words unchanged: `tools/add_pause.py`; originals kept in `audio/takes_pre_pause/`).

| group | script words | speech span s | words/s (≤3.6) | Whisper coverage (0.93–1.08) | gate |
|---|---|---|---|---|---|
| g1 | 15 | 4.35 | 3.45 | 1.029 | OK |
| g2 | 15 | 4.74 | 3.16 | 1.000 | OK |
| g3 | 9 | 2.88 | 3.12 | 1.000 | OK |
| g4 | 20 | 5.71 | 3.50 | 1.000 | OK |
| g5 | 22 | 6.34 | 3.47 | 1.023 | OK |
| g6 | 9 | 2.96 | 3.04 | 1.000 | OK |
| g7 | 14 | 4.00 | 3.50 | 0.971 | OK |
| g8 | 18 | 5.15 | 3.50 | 1.000 | OK |
| g9 | 16 | 4.61 | 3.47 | 1.000 | OK |
| g10 | 18 | 5.18 | 3.47 | 1.057 | OK |
| g11 | 12 | 4.02 | 2.99 | 0.943 | OK |

## Pronunciation (every proper noun and number)
Two independent second opinions per take: Whisper medium forced to English (Roman letters) and Whisper large-v3 Hindi.

| item | English-forced heard | large-v3 Hindi heard |
|---|---|---|
| 60 (साठ) | 60 | 60 |
| 24 (चौबीस) | 24 | 24 |
| 12 March 1930 | 12th March 1930 | 12 मार्च 1930 |
| Sabarmati Ashram | Sabarmati Ashram | साबरमती आश्रम |
| Gandhi | Gandhi | गांधी |
| 78 (अठहत्तर) | 78 | 78 |
| 385 | 385 | 385 |
| Dandi | Dandi | दांडी |
| 5 April | 5th April | पांच अप्रेल |
| 60,000 (साठ हज़ार) | 60,000 | 60,000 |
| nerdlogic | NerdLogic | नर्ड लॉजिक |
| लाइक, शेयर, सब्सक्राइब | like, share and subscribe | लाइक, शेर और सब्सक्राइब (Whisper's spelling of शेयर; English-forced heard "share") |

Heard text per take: `qa/pron_en2.json` (English-forced). Coverage details: `qa/coverage.json`.

## Not done
No human has listened to this voice. Flagged for one listen: "दांडी", "अठहत्तर", "पचासी", "शेयर", "नर्डलॉजिक". The model slurs some consonants (Whisper heard e.g. "भारतिये", "गरीप") which are within normal Hindi-TTS accent drift but are a reason for a human check.
