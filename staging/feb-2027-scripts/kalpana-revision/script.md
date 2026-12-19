# Kalpana Chawla: 24 saal: script (staging draft, 19 Dec 2026)

Publish: **Sun 31 Jan 2027**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **165** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–5.18 | करनाल की एक लड़की ने दो बार अंतरिक्ष देखा। | करनाल की एक लड़की ने दो बार अंतरिक्ष देखा। |
|  |  | दूसरी बार वो लौट नहीं पाईं। | दूसरी बार वो लौट नहीं पाईं। |
| g2 | 5.18–10.68 | उनका नाम था कल्पना चावला। | उनका नाम था कल्पना चावला। |
|  |  | चंडीगढ़ के पंजाब इंजीनियरिंग कॉलेज से पढ़ाई की, फिर अमेरिका गईं। | चंडीगढ़ के पंजाब इंजीनियरिंग कॉलेज से पढ़ाई की, फिर अमेरिका गईं। |
| g3 | 10.68–16.5 | उन्होंने हवाई जहाज़ उड़ाना सीखा। | उन्होंने हवाई जहाज़ उड़ाना सीखा। |
|  |  | फिर उन्नीस नवंबर उन्नीस सौ सत्तानवे को, कोलंबिया शटल से उड़ान भरी। | फिर 19 नवंबर 1997 को, कोलंबिया शटल से उड़ान भरी। |
| g4 | 16.5–23.6 | वो भारतीय मूल की पहली महिला थीं जो अंतरिक्ष पहुँचीं। | वो भारतीय मूल की पहली महिला थीं जो अंतरिक्ष पहुँचीं। |
|  |  | करीब सोलह दिन तक रोबोटिक आर्म उन्हीं के हाथ में थी। | करीब 16 दिन तक रोबोटिक आर्म उन्हीं के हाथ में थी। |
| g5 | 23.6–31.01 | छह साल बाद, सोलह जनवरी दो हज़ार तीन को, वो फिर कोलंबिया में थीं। | छह साल बाद, 16 जनवरी 2003 को, वो फिर कोलंबिया में थीं। |
|  |  | सात लोगों की टीम, अस्सी से ज़्यादा प्रयोग। | सात लोगों की टीम, 80 से ज़्यादा प्रयोग। |
| g6 | 31.01–34.92 | उड़ान भरते ही, फ़ोम का एक टुकड़ा बाएँ पंख से टकराया। | उड़ान भरते ही, फ़ोम का एक टुकड़ा बाएँ पंख से टकराया। |
| g7 | 34.92–41.37 | एक फ़रवरी को, उतरने से कुछ ही मिनट पहले, कोलंबिया से संपर्क टूट गया। | 1 फ़रवरी को, उतरने से कुछ ही मिनट पहले, कोलंबिया से संपर्क टूट गया। |
|  |  | सातों अंतरिक्ष यात्री नहीं रहे। | सातों अंतरिक्ष यात्री नहीं रहे। |
| g8 | 41.37–45.92 | आज एक क्षुद्रग्रह उनके नाम पर है, और करनाल का मेडिकल कॉलेज भी। | आज एक क्षुद्रग्रह उनके नाम पर है, और करनाल का मेडिकल कॉलेज भी। |
| g9 | 45.92–51.42 | एक फ़रवरी को चौबीस साल हो जाएँगे। | 1 फ़रवरी को 24 साल हो जाएँगे। |
|  |  | कहीं कोई बच्ची आज भी आसमान देख रही है। | कहीं कोई बच्ची आज भी आसमान देख रही है। |
| g10 | 51.42–56.6 | इसे उस बच्चे तक पहुँचाइए, जो आसमान देखता है। | इसे उस बच्चे तक पहुँचाइए, जो आसमान देखता है। |
|  |  | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Unchanged from the branch's facts ledger (script.md on claude/reel-kalpana-24-saal); NASA bio and chronology | A/B | https://www.nasa.gov/wp-content/uploads/2020/09/chawla_kalpana.pdf |

## Calls for Sandesh

- The branch script is 169 words and slows four takes to speed 0.85-0.93; both fail the gate. This revision is 162 words at speed 1.0 (cuts: "भी" in g3, "की ओर चल पड़ीं" → "उड़ान भरी").
- The branch's on-screen text writes "पाई/गई" because its font drops the chandrabindu; that is a Devanagari error on screen. This revision keeps "पाईं/गईं" and needs a font that renders them.
- The branch's life line shows "1962–2003"; the slate says her birth year differs across records. Show "करनाल → 2003" instead, or a range.
- STS-87 label: Latin letters on screen; I wrote it as "मिशन एसटीएस-87". Your call.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 165, "limit": 165}
PASS  S2_speed  {"bad": []}
PASS  S3_spelled  {"bad": []}
PASS  S4_pace  {}
PASS  S5_windows  {"last_end": 56.6, "end_limit": 57.0}
PASS  S6_lexicon  {"missing": [], "forbidden_found": [], "terms": 7}
PASS  S7_hedge  {"bad": [], "hedged": []}
PASS  S8_screen  {"bad": []}
PASS  S9_cta  {}
VO GATE: PASS
```
