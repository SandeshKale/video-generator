# Naagzilla aa rahi hai, par asli saanp ka sach: script (staging draft, 19 Dec 2026)

Publish: **Thu 11 Feb 2027 (film release reported Fri 12 Feb 2027)**. Build-only: nothing is voiced, rendered, posted or scheduled. Hindi voice, Devanagari on screen, 60 s, village audience at 10th-pass level.

Spoken words: **161** (cap 165). Speed 1.0 on every sentence. Static VO gate result is at the end of this file.

| Group | Window (s) | Spoken Hindi (B) | On screen (cap) |
|---|---|---|---|
| g1 | 0.0–4.68 | क्या सच में इच्छाधारी नाग होते हैं? कल फ़िल्म नागज़िला आ रही है। | क्या सच में इच्छाधारी नाग होते हैं? कल फ़िल्म नागज़िला आ रही है। |
| g2 | 4.68–11.33 | पर विज्ञान कहता है, इच्छाधारी नाग जैसा कुछ नहीं होता। | पर विज्ञान कहता है, इच्छाधारी नाग जैसा कुछ नहीं होता। |
|  |  | असली साँप की कहानी, फ़िल्म से कहीं बड़ी है। | असली साँप की कहानी, फ़िल्म से कहीं बड़ी है। |
| g3 | 11.33–20.95 | एक बड़ी स्टडी के मुताबिक, दो हज़ार से दो हज़ार उन्नीस तक, भारत में साँप के काटने से करीब साढ़े दस से बारह लाख लोगों की जान गई। | एक बड़ी स्टडी के मुताबिक, 2000 से 2019 तक, भारत में साँप के काटने से करीब 10.7 से 12 लाख लोगों की जान गई। |
| g4 | 20.95–25.3 | यानी हर दिन, करीब एक सौ पैंतालीस से एक सौ पैंसठ लोग। | यानी हर दिन, करीब 145 से 165 लोग। |
| g5 | 25.3–30.64 | इनमें करीब चौरानवे प्रतिशत गाँवों में थे, और आधी मौतें बरसात के चार महीनों में। | इनमें करीब 94% गाँवों में थे, और आधी मौतें बरसात के 4 महीनों में। |
| g6 | 30.64–37.95 | सबसे ज़्यादा जानें गईं रसेल वाइपर, करैत और नाग के काटने से। | सबसे ज़्यादा जानें गईं रसेल वाइपर, करैत और नाग के काटने से। |
|  |  | करैत का तो कई बार निशान भी नहीं दिखता। | करैत का तो कई बार निशान भी नहीं दिखता। |
| g7 | 37.95–44.28 | अगर साँप काटे, तो घबराइए मत। | अगर साँप काटे, तो घबराइए मत। |
|  |  | हाथ या पैर को हिलने मत दीजिए, अंगूठी, घड़ी, जूते उतार दीजिए। | हाथ या पैर को हिलने मत दीजिए, अंगूठी, घड़ी, जूते उतार दीजिए। |
| g8 | 44.28–49.29 | बाँधिए मत, काटिए मत, चूसिए मत। | बाँधिए मत, काटिए मत, चूसिए मत। |
|  |  | झाड़-फूँक में समय मत गँवाइए, सीधे अस्पताल जाइए। | झाड़-फूँक में समय मत गँवाइए, सीधे अस्पताल जाइए। |
| g9 | 49.29–56.6 | फ़िल्म देखिए, पर साँप काटे तो अस्पताल। | फ़िल्म देखिए, पर साँप काटे तो अस्पताल। |
|  |  | ये बात गाँव के ग्रुप में भेजिए। | ये बात गाँव के ग्रुप में भेजिए। |
|  |  | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |

Lines marked with "रिपोर्ट्स के मुताबिक" are claims I could not confirm from a primary source.

## Facts ledger

| Fact | Tier | Source |
|---|---|---|
| Naagzilla release 12 Feb 2027 (makers' announcement) | A, recheck publish week | https://www.hollywoodreporterindia.com/amp/story/features/insight/naagzilla-kartik-aaryan-creature-comedy-pushed-to-february-2027 |
| About 12 lakh snakebite deaths 2000-2019, range 10.68-12.04 lakh; 94% rural; half in June-Sept; Russell's viper 43%, krait 18%, cobra 12% of identified | A | https://pmc.ncbi.nlm.nih.gov/articles/PMC7340498 |
| 145-165 deaths a day = range / 20 years / 365 | derived | - |
| First aid: reassure, immobilise the limb, remove rings/watch/shoes, go to hospital fast; no tourniquet, no cutting or sucking, no traditional remedies; krait bites may leave no marks | A (MoHFW/NCDC Standard Treatment Guideline) | https://ncdc.mohfw.gov.in/uploads/pdf/Standard-Treatment-Guidelines-for-Management-of-Snake-Bite.pdf |

## Calls for Sandesh

- The g3 on-screen source tag: keep "मिलियन डेथ स्टडी, 2020" or drop it for a cleaner frame.
- Anti-venom being free in government hospitals is NOT claimed: the guideline I read does not say so. Add it only if you have a state source.
- Film date line g1 ("कल") is true only for an 11 Feb publish; recheck the release date the week before.

## Static VO gate (`python3 -I tools/vo_gate.py`)

```
PASS  S1_words  {"value": 161, "limit": 165}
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
