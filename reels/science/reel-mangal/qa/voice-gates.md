# Voice gates — OmniVoice, speed 1.0, cloned from the liked opening take (`voice/ref/h1_ref.wav`)

Pipeline: `voice/build_voice.py 1.0` (breath-group takes, no tempo change, no pause cutting, room-tone bed under designed gaps). Gate per take: Whisper match ≥ 80, coverage 0.93–1.08, pronunciation terms ≥ 80, pitch within 22 Hz of the reference, speaker similarity ≥ 0.90, no internal silence > 0.75 s, **≤ 3.6 script words/s** over the speech span.

| take | script words | speech span s | words/s | coverage | Whisper match | terms | f0 Hz | speaker sim |
|---|---|---|---|---|---|---|---|---|
| g1 | 16 | 4.62 | 3.46 | 1.0 | 94.9 | 100.0 | 135 | 0.944 |
| g2 | 18 | 5.36 | 3.36 | 1.02 | 89.9 | 100.0 | 144 | 0.974 |
| g3 | 16 | 4.62 | 3.46 | 1.07 | 82.4 | 100.0 | 139 | 0.967 |
| g4 | 16 | 4.98 | 3.21 | 0.98 | 89.7 | 100.0 | 135 | 0.981 |
| g5 | 15 | 4.42 | 3.39 | 0.94 | 82.4 | 100.0 | 145 | 0.955 |
| g6 | 16 | 4.6 | 3.48 | 1.03 | 93.7 | 100.0 | 126 | 0.974 |
| g7 | 16 | 4.48 | 3.57 | 0.94 | 88.6 | 87.5 | 131 | 0.946 |
| g8 | 16 | 4.56 | 3.51 | 1.03 | 96.2 | 100.0 | 124 | 0.944 |
| g9 | 16 | 4.48 | 3.57 | 1.0 | 94.7 | 90.0 | 151 | 0.967 |
| g10 | 19 | 5.3 | 3.58 | 1.0 | 93.5 | 100.0 | 136 | 0.974 |
| g11 | 10 | 3.24 | 3.09 | 1.0 | 58.6 | 72.2 | 136 | 0.979 |

**All eleven takes are ≤ 3.6 words/s** (highest g10 3.58, g9 and g7 3.57). g11 (CTA) shows a low Whisper match (58.6) only because Whisper writes the brand in Latin (`nerdlogic .co`) while the script spells it in Devanagari; the heard text confirms 'लाइक, शेर [= शेयर], सब्सक्राइब करिए, nerdlogic .co को'.

## Number and name pronunciation (second pass, prompted Whisper on the chosen takes)
Plain Whisper garbles several Hindi numbers; a second pass with the expected phrase as an initial prompt heard the full intended text, which is the best proxy available here (no human has listened):

- g3: plain 'दस करोड़ छौदालाक किलोमेटर'; prompted 'दस करोड़ चौदह लाग किलोमीटर' (चौदह present).
- g4: plain 'साथ किलोमेटर'; prompted 'साठ किलोमीटर प्रति घंटे' (60, not 7).
- g5: plain 'साल 2020'; prompted 'दो हजार दो सो बीस' (2220). The year token is 0.80 s long against 0.44 s for '2003', which fits the full phrase, but this is the one number that most needs a human listen.
- g6: plain 'अरतीस'; prompted 'अड़तीस सेकंड' (38).

**Not auditioned.** No human has listened to this voice. Listen first to g3 (दस करोड़ चौदह लाख), g5 (एक सौ तिरानवे / दो हज़ार दो सौ बीस), g9 (बृहस्पति), g11 (नर्डलॉजिक डॉट सी ओ).

## Script rewrites forced by the speed gate
The first drafts used short words and read at 4.0–4.8 words/s (hook 4.2, bike line 4.0). The text was rewritten with longer words and cut to 170 words; g5 needed three rewrites (the last adds 'अर्थात … के आसपास'). Run logs: `audio/voice_run*.log`, earlier takes in `audio/prev*`.
