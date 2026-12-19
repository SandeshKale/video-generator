# Grahan wali Mauni Amavasya: script (staging draft, 19 Dec 2026)

Publish: **Fri 5 Feb 2027 (eclipse and amavasya Sat 6 Feb 2027)**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **151** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–6.72 | कल, छह फ़रवरी को, सूरज पर आग का छल्ला बनेगा। | कल, 6 फ़रवरी को, सूरज पर आग का छल्ला बनेगा। |
|  |  | पर भारत में ये किसी को नहीं दिखेगा। | पर भारत में ये किसी को नहीं दिखेगा। |
| g2 | 6.72–12.03 | उसी दिन मौनी अमावस्या भी है, और सूर्य ग्रहण होता ही अमावस्या को है। | उसी दिन मौनी अमावस्या भी है, और सूर्य ग्रहण होता ही अमावस्या को है। |
| g3 | 12.03–15.24 | तो हर अमावस्या को ग्रहण क्यों नहीं होता? | तो हर अमावस्या को ग्रहण क्यों नहीं होता? |
| g4 | 15.24–23.36 | क्योंकि चाँद का रास्ता करीब पाँच डिग्री झुका हुआ है। | क्योंकि चाँद का रास्ता करीब 5° झुका हुआ है। |
|  |  | ज़्यादातर बार चाँद, सूरज के ऊपर या नीचे से निकल जाता है। | ज़्यादातर बार चाँद, सूरज के ऊपर या नीचे से निकल जाता है। |
| g5 | 23.36–30.78 | और छल्ला क्यों? इस बार चाँद थोड़ा दूर है, इसलिए छोटा दिखता है, और सूरज को पूरा ढक नहीं पाता। | और छल्ला क्यों? इस बार चाँद थोड़ा दूर है, इसलिए छोटा दिखता है, और सूरज को पूरा ढक नहीं पाता। |
| g6 | 30.78–38.9 | ये छल्ला कहीं-कहीं करीब आठ मिनट तक दिखेगा, चिली और अर्जेंटीना से लेकर घाना और नाइजीरिया तक। | ये छल्ला कहीं-कहीं करीब 8 मिनट तक दिखेगा, चिली और अर्जेंटीना से लेकर घाना और नाइजीरिया तक। |
|  |  | भारत में तब रात होगी। | भारत में तब रात होगी। |
| g7 | 38.9–44.22 | सूतक माना जाए या नहीं, इस पर पंचांग के जानकार अलग-अलग राय देते हैं। | सूतक माना जाए या नहीं, इस पर पंचांग के जानकार अलग-अलग राय देते हैं। |
| g8 | 44.22–50.58 | पर एक बात पक्की है: सूरज को कभी सीधी आँख से मत देखिए, ग्रहण में भी नहीं। | पर एक बात पक्की है: सूरज को कभी सीधी आँख से मत देखिए, ग्रहण में भी नहीं। |
| g9 | 50.58–56.6 | ये उस दोस्त को भेजिए, जो कल ग्रहण ढूँढेगा। | ये उस दोस्त को भेजिए, जो कल ग्रहण ढूँढेगा। |
|  |  | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Annular eclipse 6 Feb 2027, greatest 15:59:36 UT (about 9:30 PM IST); longest ring 7 min 53.5 s; path Chile, Argentina, Uruguay, Brazil sliver, Cote d'Ivoire, Ghana, Togo, Benin, Nigeria; not visible from India | A (NASA GSFC) / B (Space.com) | https://eclipse.gsfc.nasa.gov/SEpath/SEpath2001/SE2027Feb06Apath.html |
| Magha (Mauni) Amavasya Sat 6 Feb 2027 (New Delhi) | B (PanchangBodh) | https://panchangbodh.com/amavasya-date-timings/2027 |
| Moon orbit tilt about 5 degrees (5.14) | B (textbook) | - |
| Annular because the Moon is far, so its disc is smaller than the Sun's | B (textbook) | - |

## Calls for Sandesh

- Mention of Prayagraj/Magh Mela is kept to the picture only (shot 02); no bathing advice and no snan date in the voice. OK?
- g7 sutak line stays neutral as the slate advised. Drop it if you would rather not touch sutak at all.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 151, "limit": 165}
PASS  S2_speed  {"bad": []}
PASS  S3_spelled  {"bad": []}
PASS  S4_pace  {}
PASS  S5_windows  {"last_end": 56.6, "end_limit": 57.0}
PASS  S6_lexicon  {"missing": [], "forbidden_found": [], "terms": 9}
PASS  S7_hedge  {"bad": [], "hedged": []}
PASS  S8_screen  {"bad": []}
PASS  S9_cta  {}
VO GATE: PASS
```
