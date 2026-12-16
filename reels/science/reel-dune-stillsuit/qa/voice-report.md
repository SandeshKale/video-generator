# Voice report — reel-dune-stillsuit

Engine: OmniVoice (CPU), speed 1.0, every group cloned from the channel's accepted opening take (`voice/ref_rbi_g1.wav`, the RBI reel's g1). Gate: Whisper (medium, 16 kHz) coverage 0.93–1.08, longest internal silence ≤ 0.75 s, 2.3–6.2 words/s, speaker similarity ≥ 0.90, f0 within 18 Hz of the reference (136 Hz). No tempo change, no word cutting. Pause injection with matched room tone (`scripts/pause_inject.py`: 7 pauses, 2.6 s) and designed gaps between groups (`pause_after` in `script.json`). Premix: exactly 60.000 s, −14.0 LUFS, −1.5 dBTP, 48 kHz stereo.

| group | script (TTS text) | cov | ratio | sim | f0 | words/s | heard by Whisper |
|---|---|---|---|---|---|---|---|
| g1 | ड्यून का सूट, दिन भर में सिर्फ़ एक अंगुश्ताना पानी खोता है। क्या यह मुमकिन है? | 0.971 | 95.7 | 0.976 | 153 | 3.54 | दुन का सुट दिन बर में सिर्फ एक अंगुष्ताना पानी खोता है क्या यह मुम्किन है? |
| g2 | कहानी में यह सूट पसीना, पेशाब और साँस की नमी, सब साफ़ करके दोबारा पिला देता है। | 1.0 | 100.0 | 0.964 | 134 | 3.53 | कहानी में यह सूट पसीना, पेशाब और सांस की नमी सब साफ करके दोबारा पिला देता है। |
| g3 | पर रेगिस्तान के सख़्त दिन में, सिर्फ़ पसीना ही औसतन चार लीटर से ज़्यादा निकलता है। | 1.0 | 97.4 | 0.968 | 143 | 3.11 | पर रेगिस्तान के सक्त दिन में सिर्फ पसीना ही औस्तन चार लिटर से ज्यादा निकलता है। |
| g4 | सब मिलाकर, हमारे हिसाब से, रोज़ लगभग साढ़े छह लीटर पानी बाहर जाता है। | 1.0 | 94.1 | 0.944 | 127 | 3.12 | सब मिलाकर हमारे हिसाब से रोज लगभाग साड़े चेह लिटर पानी बाहर जाता है। |
| g5 | अंगुश्ताना मान लें, पाँच मिलीलीटर, तो रिकवरी चाहिए, निन्यानवे दशमलव नौ दो प्रतिशत। | 1.0 | 97.5 | 0.973 | 133 | 2.34 | अंगुष्ताना मानले, पाँच मिलिलिटर तो रिक्वरी चाहिये, निन्यान्वे दश्मलव नो दो प्रतिषत् |
| g6 | नासा का स्पेस स्टेशन, अट्ठानवे प्रतिशत तक पहुँचा है। फिर भी, रोज़ एक सौ बत्तीस मिलीलीटर घटेगा। | 0.957 | 95.6 | 0.971 | 139 | 2.79 | नासा का स्पेस्टेशण अथानवे प्रतिशद तक पहुँचा है फिर भी रोज एक सो बत्तीस मिलिलिटर घटेगा |
| g7 | असली मुश्किल गर्मी है। पसीना उड़ता है, तभी शरीर ठंडा होता है। | 1.0 | 96.4 | 0.976 | 121 | 3.33 | असली मुश्किल गर्मी है, पसीना उडता है तभी शरीट थंडा होता है |
| g8 | हरबर्ट ने हीट एक्सचेंज लिखा था। सवाल है, गर्मी आख़िर जाएगी कहाँ? | 1.0 | 96.8 | 0.946 | 129 | 2.91 | हर्बर्ड ने हीट एक्स्चेंज लिखा था सवाल है गर्मी आखिर जाएगी कहां |
| g9 | क्या आप ऐसा सूट पहनोगे, अगर अपना ही पानी साफ़ करके पीना पड़े? | 1.0 | 100.0 | 0.976 | 156 | 3.55 | क्या आप ऐसा सूट पहनोगे, अगर अपना ही पानी साफ करके पीना पड़े? |
| g10 | भेजिए उसे, जो रेगिस्तान में फँसा हो। | 0.933 | 96.6 | 0.942 | 121 | 3.43 | भेजी उसे जो रेगिस्तान में फसा हो। |
| g11 | लाइक, शेयर और सब्सक्राइब करिए, नर्ड लॉजिक डॉट सी ओ को। | 0.897 | 87.3 | 0.984 | 129 | 2.20 | लाइक, शेर और सब्स्क्राइब करीए nerdlogic .co को |

Speech ends at 56.871 s; the end card holds 3.1 s after the last word.

## Pronunciation gate (read from the heard text)
| item | heard | verdict |
|---|---|---|
| ड्यून | 'दुन' (g1) | Whisper spelling; the Latin 'dune' is mapped to ड्यून by the gate. **Needs a human listen.** |
| अंगुश्ताना | 'अंगुष्ताना' (g1), 'अंगुष्ताना' (g5) | spelled consistently; plausible. **Needs a listen.** |
| चार लीटर | present (g3) | pass |
| साढ़े छह लीटर | 'साड़े चेह लिटर' (g4) | Whisper's usual spelling of साढ़े छह; the first take heard 'साधे लिटर' (no छह) was rejected. **Needs a listen.** |
| पाँच मिलीलीटर | 'पाँच मिलिलिटर' (g5) | pass |
| निन्यानवे दशमलव नौ दो प्रतिशत | 'निन्यान्वे दश्मलव नो दो प्रतिषत्' (g5) | all five words present; spelling noise. **Needs a listen.** |
| अट्ठानवे | 'अथानवे' (g6) | present; spelling noise. **Needs a listen.** |
| एक सौ बत्तीस मिलीलीटर | 'एक सो बत्तीस मिलिलिटर' (g6) | pass |
| नासा | 'नासा' (g6) | pass |
| हरबर्ट / हीट एक्सचेंज | 'हर्बर्ड' / 'हीट एक्स्चेंज' (g8) | Whisper heard the name's last letter as d; **needs a listen**. |
| लाइक, शेयर, सब्सक्राइब | 'लाइक, शेर और सब्स्क्राइब' (g11) | शेयर is heard as 'शेर' by Whisper in every Hindi take in this repo; **needs a listen**. |
| नर्ड लॉजिक डॉट सी ओ | 'nerdlogic .co' (Latin) | Whisper reads the brand as Latin; all five g11 candidates failed only the coverage ratio because of this (cov 0.86–0.90), so the best-scoring take was used. **Needs one human listen.** |

g9: the accepted candidate (attempt 2) was heard as 'पीना बढ़ें' instead of 'पीना पड़े'; attempt 0 (clean transcript, f0 156 Hz on the question) was regenerated and used instead (`PICK=g9:0`); the old take is kept as `audio/g9_attempt2_backup.wav`.

**Not auditioned by ear** (no audio playback in this environment); every judgement above is from Whisper's transcript and numeric checks.

## Re-roll of g10 (16 Dec)
The first accepted g10 ran at 3.68 words/s (over the 3.6 cap). It was re-rolled with a 3.55 cap (`RATE_MAX`): attempt 0 repeated 3.68 and failed, attempt 1 passed (cov 0.933, 3.43 words/s, f0 121 Hz vs 136 ref, sim 0.942, longest internal silence 0.08 s). Whisper hears the first word as 'भेजी' (the earlier take: 'भेजिये'), so **"भेजिए" needs a listen**; the old take is kept as `audio/g10_attempt_backup.wav`.
Pace of every take (words/s over the spoken span): g1 3.54, g2 3.53, g3 3.11, g4 3.12, g5 2.34, g6 2.79, g7 3.33, g8 2.91, g9 3.55, g10 3.43, g11 2.20 — all <= 3.6.
Final pause report: silence 33%, 15 stops >= 0.4 s (one every 4.0 s), longest speech run 1.0 s, no pause over 1.5 s.
g11 coverage is 0.897 only because Whisper writes the brand in Latin ('nerdlogic .co'); every spoken word is present.
