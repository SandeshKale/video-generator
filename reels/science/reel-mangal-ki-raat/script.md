# Mangal ki raat (Mars opposition): script (staging draft, 19 Dec 2026)

Publish: **Thu 18 Feb 2027 (opposition 19 Feb, closest 20 Feb)**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **157** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–5.09 | अगर साठ की स्पीड से बाइक चलाकर मंगल तक जाएँ, तो कितने साल लगेंगे? | अगर 60 की स्पीड से बाइक चलाकर मंगल तक जाएँ, तो कितने साल लगेंगे? |
| g2 | 5.09–12.86 | जवाब से पहले, कल रात, उन्नीस फ़रवरी को, पूरब की तरफ़ देखिए। | जवाब से पहले, कल रात, 19 फ़रवरी को, पूरब की तरफ़ देखिए। |
|  |  | एक लाल सी चमकती बिंदी दिखेगी। वो मंगल ग्रह है। | एक लाल सी चमकती बिंदी दिखेगी। वो मंगल ग्रह है। |
| g3 | 12.86–17.95 | इस रात धरती, सूरज और मंगल के बीच में होगी। इसे अपोज़िशन कहते हैं। | इस रात धरती, सूरज और मंगल के बीच में होगी। इसे अपोज़िशन कहते हैं। |
| g4 | 17.95–22.71 | सूरज डूबते ही मंगल पूरब में उगेगा, और रात भर आसमान में रहेगा। | सूरज डूबते ही मंगल पूरब में उगेगा, और रात भर आसमान में रहेगा। |
| g5 | 22.71–28.8 | बीस फ़रवरी को वो हमारे सबसे पास होगा। फिर भी दूरी, करीब दस करोड़ चौदह लाख किलोमीटर। | 20 फ़रवरी को वो हमारे सबसे पास होगा। फिर भी दूरी, करीब 10 करोड़ 14 लाख km। |
| g6 | 28.8–34.23 | उसकी रोशनी को भी हम तक आने में, छह मिनट से थोड़ा कम लगता है। | उसकी रोशनी को भी हम तक आने में, 6 मिनट से थोड़ा कम लगता है। |
| g7 | 34.23–38.98 | और बाइक? साठ की स्पीड से, बिना रुके, करीब एक सौ तिरानवे साल। | और बाइक? 60 की स्पीड से, बिना रुके, करीब 193 साल। |
| g8 | 38.98–45.75 | मंगल लाल क्यों? क्योंकि उसकी मिट्टी में लोहे का ज़ंग है। | मंगल लाल क्यों? क्योंकि उसकी मिट्टी में लोहे का ज़ंग है। |
|  |  | दूरबीन से वो छोटा नारंगी गोला दिखता है। | दूरबीन से वो छोटा नारंगी गोला दिखता है। |
| g9 | 45.75–49.83 | उत्तर भारत में कोहरा हो, तो दिखना मुश्किल हो सकता है। | उत्तर भारत में कोहरा हो, तो दिखना मुश्किल हो सकता है। |
| g10 | 49.83–56.6 | छत पर किसी को साथ ले जाइए, और ये वीडियो उन्हें भेजिए। | छत पर किसी को साथ ले जाइए, और ये वीडियो उन्हें भेजिए। |
|  |  | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Mars opposition 19 Feb 2027 about 15:45-15:51 UT; closest 20 Feb about 00:10 UT (about 5:40 AM IST) | A (ALPO) / B (Star Walk, Sky at Night) | https://alpo-astronomy.org/jbeish/2027_MARS.htm |
| Closest distance 0.678 AU = 101,415,244 km; magnitude about -1.3; in Leo | A (ALPO) | https://alpo-astronomy.org/jbeish/2027_MARS.htm |
| Light time 101,415,244 / 299,792 = 338 s = 5 min 38 s | derived | - |
| Bike 101,415,244 / 60 km/h = 1.69 million h = 192.8 years | derived | - |
| Red from iron oxide in the soil | B (textbook) | - |

## Calls for Sandesh

- Mars at -1.3 is NOT the second-brightest thing in the sky (Sirius is brighter), so the script does not say it.
- Shot 12 (telescope disc with polar cap): the voice does not claim the cap is visible; keep the picture or swap to shot 17.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 157, "limit": 165}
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
