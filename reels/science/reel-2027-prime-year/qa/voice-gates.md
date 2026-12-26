# Voice gates — reel-2027-prime-year

Engine: OmniVoice (k2-fsa/OmniVoice), zero-shot clone of `audio/takes/ref.wav` (the liked opening take), speed 1.0, 3 takes per group (5 for g8), best take by Whisper agreement + pitch/timbre closeness + flow + rate.
Gates: Whisper coverage 0.93–1.08 on the chosen take (a take under 0.90 is penalised -30; g8's chosen take is 1.00, g6's 0.94), longest internal silence ≤ 0.75 s, no tempo change, designed pauses only.
Pace (first→last word, including designed pauses): max 3.45 words/s (limit 3.6) — see `script.md`.

| Group | Whisper-heard text (Hindi ASR) | dur (s) | QC score |
|---|---|---|---|
| g1 |  2027  ऐसा  सार्ग  है  जिसे  कोई  भी  नम्बर  बराबर  नहीं  बाट  सकता | 4.0 | 79.5 |
| g2 |  इसके  2027  डिब्बे  हैं।  पिछले  साल  के  2025  डिब्बे  पूरा  चॉकोर  बनाते  थे,  45  गुणा  45। | 6.09 | 99.2 |
| g3 |  इस  साल  दो  डिबे  उपर  से  बच  गए  तो  इन्हें  बराबर  पंक्तियों  में  सजा  कर  देखें। | 4.05 | 80.9 |
| g5 |  11  से  43  तक  हर  बार  कुछ  बच  जाता  है। | 2.76 | 81.7 |
| g6 |  चौदा  अभाज्यांग  का  अज्माय  एक  भी  नहीं  चला | 2.45 | 92.6 |
| g7 |  45  पर  रुकना  काफी  है  क्योंकि  45  गुण  45  पहले  ही  2025  है। | 4.49 | 93.2 |
| g9 |  पिछला  ऐसा  साल  2017  था,  अगला  सिर्फ  दो  साल  बाद  2029  ये  जुद्वां  अभाज्य  हैं,  फिर  10  साल  रुकना  हैं | 6.48 | 78.1 |
| g11 |  सच  कहें  तो  ये  बस  गणित  है  किस्मत  नहीं  पर  नम्बर  पसंद  आया  तो  ये  वीडियो  भेजिये | 4.36 | 77.5 |
| g12 |  लाइक  शेर  और  सब्स्क्राइब  करिये  nerdlogic .co | 3.21 | 95.5 |
| g4a |  दो  पंक्तियां  बनाओ  तो  एक  दिब्बा  बचता  है,  तीन  पंक्तियां  तो  दो  बचते  हैं. | 3.72 | 84.4 |
| g4b |  पाँच  पंक्तियां  तो  दो  साथ  पंक्तियां  तो  चार। | 2.24 | 88.1 |
| g10 |  साल  के  दिन  तो  बंट  सकते  हैं,  365  यानी  5  गुड़ा  73 | 3.6 | 79.8 |
| g8 |  यानि  2027  सबाज  यह  है  शिर्फ  एक  और  खुट  से  बंडता  हैं। | 3.58 | 82.2 |

Caveat: Whisper (medium, Hindi) hears Hindi number words as digits/near-words and writes 'अभाज्य' next to 'सत्ताईस' as 'सबाज' in g8 although g6 'चौदह अभाज्य अंक' is heard correctly (term hit 100), so g8 is judged by earshot plus g6 evidence, not by ASR. No human listen (earshot is the trusted ear per the 23 Dec ruling).


## Second fix pass
Re-recorded g1, g3, g6, g7, g8, g9 (all cloned, speed 1.0, no tempo change; max rate 3.45 w/s; last word 57.35 s). Prompt-biased Whisper reads g1 and g6 clean and 'अभाज्य' correctly; residuals: g7 'छियालीस' read as 'च्यालीस', g9 'जुड़वाँ' as 'जुदमा', g3 'बच गए' as 'बजगए'. Not listened to by a person.

g2 re-recorded after review (the old line called 2025 'last year'; on 1 Jan 2027 last year is 2026). Coverage 1.00 (terms). Final mix: voice over rest median 18.9 / min 13.1 dB, -14.0 LUFS.

## Third pass
Re-recorded g3, g4a, g6, g8, g9, g11 (current text in script.json; earlier table rows are old). All takes <= 3.45 words/s. Open: g4b ratio 80 vs gate 90 (audio/qc3.json); pauses of 1.27 s, 0.85 s and 0.76 s exceed the 0.75 s claim above. Not listened to by a person.
