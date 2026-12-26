# "Mera naam Azad": Chandrashekhar Azad, 96 saal: script (staging draft, 19 Dec 2026)

Publish: **Sat 27 Feb 2027 (96th martyrdom anniversary)**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **148** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–5.34 | पंद्रह साल के एक लड़के से अदालत में नाम पूछा गया। जवाब मिला: आज़ाद। | 15 साल के एक लड़के से अदालत में नाम पूछा गया। जवाब मिला: आज़ाद। |
| g2 | 5.34–8.56 | पिता का नाम? स्वतंत्र। घर का पता? जेल। | पिता का नाम? स्वतंत्र। घर का पता? जेल। |
| g3 | 8.56–14.6 | ये थे चंद्रशेखर आज़ाद। उन्नीस सौ इक्कीस में, असहयोग आंदोलन के दौरान, वो पकड़े गए थे। | ये थे चंद्रशेखर आज़ाद। 1921 में, असहयोग आंदोलन के दौरान, वो पकड़े गए थे। |
| g4 | 14.6–19.24 | जन्म, तेईस जुलाई उन्नीस सौ छह, मध्य प्रदेश के भाभरा गाँव में। | जन्म, 23 जुलाई 1906, मध्य प्रदेश के भाभरा गाँव में। |
| g5 | 19.24–22.81 | उसी दिन से ये नाम उनके साथ रहा: आज़ाद। | उसी दिन से ये नाम उनके साथ रहा: आज़ाद। |
| g6 | 22.81–28.85 | रिपोर्ट्स के मुताबिक, उन्होंने कसम खाई थी कि अंग्रेज़ उन्हें कभी जीते जी नहीं पकड़ पाएँगे। | रिपोर्ट्स के मुताबिक, उन्होंने कसम खाई थी कि अंग्रेज़ उन्हें कभी जीते जी नहीं पकड़ पाएँगे। |
| g7 | 28.85–35.25 | सत्ताईस फ़रवरी उन्नीस सौ इकत्तीस। इलाहाबाद, यानी आज का प्रयागराज, अल्फ़्रेड पार्क। | 27 फ़रवरी 1931। इलाहाबाद, यानी आज का प्रयागराज, अल्फ़्रेड पार्क। |
|  |  | पुलिस ने उन्हें घेर लिया। | पुलिस ने उन्हें घेर लिया। |
| g8 | 35.25–39.53 | रिपोर्ट्स के मुताबिक, वो आख़िर तक लड़े, और अपनी कसम निभाई। | रिपोर्ट्स के मुताबिक, वो आख़िर तक लड़े, और अपनी कसम निभाई। |
| g9 | 39.53–45.92 | तब उनकी उम्र थी सिर्फ़ चौबीस साल सात महीने। इतनी उम्र में लोग कॉलेज ख़त्म करते हैं। | तब उनकी उम्र थी सिर्फ़ 24 साल 7 महीने। इतनी उम्र में लोग कॉलेज ख़त्म करते हैं। |
| g10 | 45.92–50.2 | आज वो पार्क उन्हीं के नाम पर है: चंद्रशेखर आज़ाद पार्क। | आज वो पार्क उन्हीं के नाम पर है: चंद्रशेखर आज़ाद पार्क। |
| g11 | 50.2–56.6 | इसे उस दोस्त को भेजिए, जिसने ये कहानी नहीं सुनी। | इसे उस दोस्त को भेजिए, जिसने ये कहानी नहीं सुनी। |
|  |  | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Born 23 July 1906, Bhabra, MP; died 27 Feb 1931, Alfred Park, Prayagraj; at 15 gave name Azad, father Swatantra, address jail (1921 non-cooperation) | A (PIB New India Samachar) | https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2022/Feb/2nd/English/files/basic-html/page54.html |
| Park now named Chandra Shekhar Azad Park by the UP government | B (Wikipedia) | https://en.wikipedia.org/wiki/Chandra_Shekhar_Azad_Park |
| Vow not to be caught alive; fought to the end | C, hedged "रिपोर्ट्स के मुताबिक" | - |
| Age 24 years 7 months (date arithmetic) | derived | - |

## Calls for Sandesh

- How he died is left unsaid beyond "fought to the end and kept his vow", both hedged. Say if you want more or less.
- Category folder: I put it under reels/entertainment; move it if your anniversary reels live elsewhere.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 148, "limit": 165}
PASS  S2_speed  {"bad": []}
PASS  S3_spelled  {"bad": []}
PASS  S4_pace  {}
PASS  S5_windows  {"last_end": 56.6, "end_limit": 57.0}
PASS  S6_lexicon  {"missing": [], "forbidden_found": [], "terms": 10}
PASS  S7_hedge  {"bad": [], "hedged": ["g6", "g8"]}
PASS  S8_screen  {"bad": []}
PASS  S9_cta  {}
VO GATE: PASS
```
