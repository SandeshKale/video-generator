# Voice gates — reel-basant-guru (Hindi, OmniVoice cloned from `audio/takes/ref.wav`, speed 1.0)

Method: one take per breath group (g1–g11), cloned from the liked opening take; no tempo change after generation (never sped up). Pauses were injected into genuine quiet gaps with matched room tone (`tools/add_pause.py`: 8 insertions, 0.15–0.55 s) only to bring words-per-second under 3.6; takes before the pause pass are kept in `audio/bak_prepause/`.

| group | script words | span (s) | words/s (script words) | words/s (Whisper tokens) | coverage | pron (large-v3 hi) |
|---|---|---|---|---|---|---|
| g1 | 12 | 3.41 | 3.52 | 3.52 | 1.000 OK | आज रात का सबसे चमकीला तारा असल में तारा है ही नहीं |
| g2 | 13 | 3.76 | 3.46 | 3.46 | 1.000 OK | वो गुरु है यानि ब्रहस्पती और कल 11 फरवरी को बसंत पंचमी है |
| g3 | 20 | 5.84 | 3.42 | 3.60 | 1.000 OK | 10 और 11 फरवरी की रात धरती सूरज और गुरू के बीच आ जाती है, यानि गुरू हमारे सबसे करीब. |
| g4 | 19 | 5.36 | 3.54 | 3.54 | 1.000 OK | दूरी करीब 65 करोड 20 लाग किलोमेटर जो रोशनी आप देखेंगे वो 36 मिनट पहले गुरू से चली थी |
| g5 | 15 | 4.60 | 3.26 | 3.26 | 1.000 OK | और आकार पृत्वी से 11 गुना चोड़ा इसके अंदर लगबग 1300 पृत्वियां समा जाएं |
| g6 | 13 | 3.89 | 3.34 | 3.60 | 0.963 OK | सूरत जलते ही वो पूरब में उकता है, आधी रात को सबसे उपर. |
| g7 | 10 | 3.06 | 3.27 | 3.59 | 1.000 OK | जो सबसे चमकीला है और टिम्टि माता नहीं वही गुरू है |
| g8 | 14 | 4.04 | 3.47 | 3.47 | 0.941 OK | बाइनोक्यूलर से उसकी चार बड़ी चांद दिख सकती हैं जिनने गैलीलियो ने देखा था |
| g9 | 18 | 5.04 | 3.57 | 3.57 | 0.973 OK | जोतिश में गुरु को ज्ञान का कारक माना जाता है और बसन पंचमी ज्ञान की पूजा का दिन |
| g10 | 11 | 3.11 | 3.54 | 3.54 | 0.960 OK | तो आज रात छट पर चाय ले कर जाईए और उपर देखिए |
| g11 | 14 | 4.36 | 3.21 | 3.44 | 0.947 OK | ऐसे ही आस्मान के राज के लिए लाइक, शेयर और सब्सक्राइब कीजिए नर्ड लॉजिक को |

Max words/s (script words) = 3.57 (limit 3.6). Whisper-token rate is at most 3.60 as well (build-time metric, tokens can differ from script words by ±1–2).
Coverage range 0.941–1.000 (gate 0.93–1.08): all 11 pass.

## Pronunciation gate (proper nouns and numbers)
Three recognisers per take: Whisper small (build), Whisper medium forced to English (`qa/pron_en2.json`, how a Roman-script reader would hear it) and Whisper large-v3 in Hindi (`qa/pron_lv3.json`, table above).
- बृहस्पति: Brihaspati (medium-en), ब्रहस्पती (large-v3) ✔
- बसंत पंचमी: g2 ✔ in all three; g9 (second mention) large-v3 wrote "बसन पंचमी" → **flag for human ear**
- ग्यारह / दस फ़रवरी: "11th February" / 10 और 11 ✔
- पैंसठ करोड़ बीस लाख: "65 करोड 20 लाग" in large-v3 (small: "लाग") — the numbers are right; the final syllable of "लाख" is heard as "लाग" → **flag for human ear** (4 re-rolls of g4 never changed this)
- छत्तीस → 36 ✔; तेरह सौ → 1300 ✔; ग्यारह गुना → 11 ✔
- बाइनोक्युलर → बाइनोक्यूलर ✔; गैलीलियो ✔; ज्योतिष → जोतिश (variant spelling, same word) ✔
- सब्सक्राइब ✔, नर्डलॉजिक → "नर्ड लॉजिक" ✔ (English-forced: "NerdLogic")

**Not auditioned by a human.** All of the above is machine transcription. The creator should listen once to "लाख", "बसंत पंचमी" (second mention) and "नर्डलॉजिक" before posting.
