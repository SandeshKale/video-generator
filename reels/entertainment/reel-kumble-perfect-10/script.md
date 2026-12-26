# Kumble ka Perfect 10, aur WPL final ka din: script (staging draft, 19 Dec 2026)

Publish: **Sun 7 Feb 2027 (28 years since 7 Feb 1999)**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **147** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–5.41 | एक गेंदबाज़, एक पारी, दस के दस विकेट। सात फ़रवरी उन्नीस सौ निन्यानवे, दिल्ली। | एक गेंदबाज़, एक पारी, दस के दस विकेट। 7 फ़रवरी 1999, दिल्ली। |
| g2 | 5.41–11.18 | आज ठीक अट्ठाईस साल पहले, फ़िरोज़शाह कोटला में अनिल कुंबले ने ये कर दिखाया था। | आज ठीक 28 साल पहले, फ़िरोज़शाह कोटला में अनिल कुंबले ने ये कर दिखाया था। |
| g3 | 11.18–16.23 | सामने वाली टीम को जीत के लिए चार सौ बीस रन चाहिए थे। | सामने वाली टीम को जीत के लिए 420 रन चाहिए थे। |
| g4 | 16.23–22.0 | कुंबले ने एक सौ उनसठ गेंदें डालीं, सिर्फ़ चौहत्तर रन दिए, और दसों विकेट लिए। | कुंबले ने 159 गेंदें डालीं, सिर्फ़ 74 रन दिए, और दसों विकेट लिए। |
| g5 | 22.0–25.26 | यानी करीब हर सोलह गेंद पर एक विकेट। | यानी करीब हर 16 गेंद पर एक विकेट। |
| g6 | 25.26–33.17 | उनसे पहले टेस्ट में ये सिर्फ़ एक बार हुआ था, उन्नीस सौ छप्पन में, इंग्लैंड के जिम लेकर ने किया था। | उनसे पहले टेस्ट में ये सिर्फ़ एक बार हुआ था, 1956 में, इंग्लैंड के जिम लेकर ने किया था। |
| g7 | 33.17–36.08 | दोनों के बीच तैंतालीस साल का फ़ासला। | दोनों के बीच 43 साल का फ़ासला। |
| g8 | 36.08–45.42 | अब तक टेस्ट क्रिकेट में ये सिर्फ़ तीन बार हुआ है। | अब तक टेस्ट क्रिकेट में ये सिर्फ़ 3 बार हुआ है। |
|  |  | तीसरी बार, दो हज़ार इक्कीस में, मुंबई में, न्यूज़ीलैंड के एजाज़ पटेल ने किया। | तीसरी बार, 2021 में, मुंबई में, न्यूज़ीलैंड के एजाज़ पटेल ने किया। |
| g9 | 45.42–49.76 | और रिपोर्ट्स के मुताबिक, आज महिला प्रीमियर लीग का फ़ाइनल है। | और रिपोर्ट्स के मुताबिक, आज महिला प्रीमियर लीग (WPL) का फ़ाइनल है। |
| g10 | 49.76–56.6 | तो बताइए, आज कौन सा रिकॉर्ड बनेगा? जवाब कमेंट में लिखिए। | तो बताइए, आज कौन सा रिकॉर्ड बनेगा? जवाब कमेंट में लिखिए। |
|  |  | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Kumble 26.3-9-74-10, India v Pakistan 2nd Test, Feroz Shah Kotla, 4-7 Feb 1999; chase of 420; second all-ten after Laker 10/53 (1956) | A (BCCI) | https://www.bcci.tv/news/article/anils-perfect-ten |
| Ajaz Patel 10 wickets v India, Mumbai, Dec 2021: third ever | A (Sky Sports, ICC) | https://www.icc-cricket.com/news/stars-aligned-for-me-to-do-it-in-mumbai-ajaz-patel-on-historic-10-wicket-haul |
| WPL 2027 runs 14 Jan-7 Feb 2027; final date inferred from the end date; venue reports differ (Brabourne vs Wankhede) | C, hedged | https://www.deccanchronicle.com/sports/vadodara-mumbai-to-host-wpl-2027-from-january-14-to-february-7-2001711 |
| 159 balls / 10 = one wicket per 16 balls; 1999-1956 = 43 years | derived | - |

## Calls for Sandesh

- Laker's figures: BCCI page says 10/56 per the slate, but the widely recorded figure is 10/53. I put 10/53 on screen; confirm before render.
- Pakistan is not named in the voice ("सामने वाली टीम") to keep it about the record. Name them if you prefer.
- "आज ठीक 28 साल पहले" and the WPL line are true only for a 7 Feb publish.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 147, "limit": 165}
PASS  S2_speed  {"bad": []}
PASS  S3_spelled  {"bad": []}
PASS  S4_pace  {}
PASS  S5_windows  {"last_end": 56.6, "end_limit": 57.0}
PASS  S6_lexicon  {"missing": [], "forbidden_found": [], "terms": 10}
PASS  S7_hedge  {"bad": [], "hedged": ["g9"]}
PASS  S8_screen  {"bad": []}
PASS  S9_cta  {}
VO GATE: PASS
```
