# Voice report — Raman reel (OmniVoice clone, speed 1.0, no tempo change, no word cutting)
Method: every take, including the opening g1, cloned from the channel's accepted opening take (`voice/ref_rbi_g1.wav`); 11 breath groups; Whisper (medium, digits suppressed) coverage gate 0.93–1.08, rate ≤ 3.6 words/s, no gap > 0.75 s, pronunciation TERMS gate on every proper noun/number, WavLM similarity. Pauses: `scripts/pause_inject.py` (room-tone matched), 8 pauses, 2.7 s; voice ends 57.2 s, end card holds over the CTA.
Re-rolls: g3 (rate 3.61 → take 1 at 3.52), g5 (6 takes, 5 failed the term gate for "अणु/सोख", take 5 passed at 3.57), g11 (brand written as Latin ".co" by Whisper → LAT map added, take 0 passed 0.974).

| group | coverage | words/s | similarity | longest silence (s) | gate | Whisper heard (spelling noise is expected) |
|---|---|---|---|---|---|---|
| g1 | 1.0 | 3.19 | 0.969 | 0.13 | ok | समुद्र नीला क्यो हैं? एक भारतिय ने जवाब ढूँड़ा और नोबेल जीता। |
| g2 | 1.0 | 2.9 | 0.972 | 0.4 | ok | साल उन्निस्टो इक्कीस, सीवी रमन जहास से लोट रहे थे, उन्होंने भुमध्य सागर का गहरा नीला रंग द |
| g3 | 1.0 | 3.52 | 0.971 | 0.31 | ok | तब माना जाता था समुद्र बस आस्मान का आइना है, रमन को शक हुआ। |
| g4 | 0.968 | 2.81 | 0.963 | 0.63 | ok | उन्होंने प्रिस्म निकाला और जांचा. नीला सिर्फ आस्मान का अक्स नहीं. |
| g7 | 1.017 | 2.73 | 0.967 | 0.51 | ok | फिर अट्टाइस फर्वरी उन्निस्टो अट्टाइस को रमन और क्रिष्णन ने रोश्णी का नया असर पकड़ा आज उसे  |
| g8 | 1.0 | 3.33 | 0.955 | 0.52 | ok | यह इतना कम्जोर है। दसलाक कणों में सिर्फ एक का रंग बदलता है। जैसे दसलाक चावलों में एक अलग। |
| g9 | 1.0 | 3.48 | 0.971 | 0.43 | ok | उन्निस्टो तीस में रमन को भौतिकी का नोबिल मिला, वे विग्यान में नोबिल पाने वाले पहले एशी आई  |
| g10 | 0.978 | 3.2 | 0.949 | 0.7 | ok | इसी लिए यही दिन राश्ट्री विज्यान दिवस है यह उस दोस्त को भेजिये जिसे विज्यान बोरिंग लगता है |
| g5 | 1.0 | 3.57 | 0.965 | 0.34 | ok | पानी के अणू खुद रोश्णी भिखेरते हैं और लाल रोश्णी सोख भी लेता है इसलिए नीला बचता है |
| g11 | 0.974 | 2.52 | 0.976 | 0.26 | ok | ऐसी कहानिया चाहिये तो लाइक, शेर और सब्सक्राइब करीए nerdlogic .co को |

**Not auditioned by ear** (no audio playback in this environment). Needs one human listen: "नर्ड लॉजिक डॉट सी ओ" (Whisper hears Latin "nerdlogic .co"), the numbers "उन्नीस सौ इक्कीस / अट्ठाईस / तीस", "कृष्णन", "प्रिज़्म", "अणु", "दस लाख".
