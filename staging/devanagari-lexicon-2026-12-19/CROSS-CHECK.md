# Devanagari cross-check against the lexicon (19 Dec 2026)

Draft for Sandesh, not a sign-off. Every staged Jan–Feb script, the ten evergreen scripts (1–10) and the eight March top-8 scripts, checked with `tools/devanagari_lint.py` against `docs/devanagari-lexicon.json` on branch `claude/devanagari-lexicon-2026-12-19`, plus the items a lint cannot see (section C). Rules tagged [Dn] follow the recommended option of an open decision and change if another option is picked. Nothing on any reel branch was changed.

**Action key:** *re-render* = the reel is rendered, change the source and render again; *voice re-take* = the words are in the voiced file, re-voice that group; *edit before render / voicing* = text only.

## A. Summary by reel

| Reel | Publish | State | Branch head read | Strings checked | Findings | Of which wait on a decision |
|---|---|---|---|---|---|---|
| perihelion | 2 Jan | rendered | 22984dd5 | 201 | 19 | 16 |
| quadrantids | 3 Jan | rendered | b3b8ea5e | 196 | 17 | 13 |
| golmaal-5 | 7 Jan | rendered | 8b901bd8 | 83 | 8 | 4 |
| makar-sankranti | 13 Jan | rendered | ab52e9dd | 197 | 10 | 6 |
| love-and-war | 20 Jan | rendered | 8810fa8f | 84 | 5 | 3 |
| samvidhan | 25 Jan | voiced, not rendered | 934d949e | 86 | 9 | 3 |
| union-budget | 31 Jan | voiced, not rendered | 03840aee | 106 | 10 | 9 |
| kalpana-24-saal | 31 Jan | voiced, not rendered; revision staged | 85875849 | 93 | 4 | 2 |
| kalpana-revision | 31 Jan | staged text, not voiced | 7bf6ebac | 36 | 2 | 2 |
| grahan-mauni-amavasya | 5 Feb | script only | 7dbd6f11 | 26 | 1 | 1 |
| kumble-perfect-10 | 7 Feb | script only | 3feea9fc | 24 | 2 | 1 |
| basant-guru | 10 Feb | partly voiced (5 files), no render | b3c660da | 23 | 2 | 1 |
| naagzilla | 11 Feb | script only | d54579f6 | 30 | 1 | 1 |
| mangal-ki-raat | 18 Feb | script only | 3bcf9323 | 26 | 2 | 1 |
| mera-naam-azad | 27 Feb | script only | 13454d55 | 26 | 1 | 1 |
| samudra-neela-raman | 28 Feb | script only | 32947388 | 24 | 2 | 1 |

## B. Findings by reel (lint)

### perihelion (2 Jan) · `claude/reel-perihelion` · rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.11.B | voice | उसी वक़्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। | उसी वक्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। | N2 [D3] | keep: already voiced; rule applies from the next voicing |
| 2 | script.json:sentences.11.cap | cap | उसी वक़्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। | उसी वक्त ऑस्ट्रेलिया जैसे दक्षिणी हिस्से में गर्मी होती है। | N2 [D3] | re-render |
| 3 | script.json:sentences.17.B | voice | लाइक, शेयर और सब्सक्राइब करिए — नर्डलॉजिक डॉट को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-1, REG-3 [D1,D2] | keep: already voiced; rule applies from the next voicing |
| 4 | script.json:sentences.17.cap | cap | लाइक, शेयर और सब्सक्राइब करिए — नर्डलॉजिक डॉट को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | PUN-4, BR-1, BR-5, REG-3 [D1,D2,D7] | re-render |
| 5 | site/scenes.js:107 | screen | // फ़र्क़ निकालते हैं | // फ़र्क निकालते हैं | N2 [D3] | re-render |
| 6 | site/scenes.js:121 | screen | ~3.3% पास · जुलाई के मुक़ाबले | ~3.3% पास · जुलाई के मुकाबले | N2 [D3] | re-render |
| 7 | site/scenes.js:125 | screen | जन | जन. · write जन. or जनवरी | DATE-1 | re-render |
| 8 | site/scenes.js:153 | screen | // फ़र्क़ बस इतना | // फ़र्क बस इतना | N2 [D3] | re-render |
| 9 | site/scenes.js:218 | screen | // उसी वक़्त · दक्षिणी हिस्सा | // उसी वक्त · दक्षिणी हिस्सा | N2 [D3] | re-render |
| 10 | site/scenes.js:223 | screen | // उसी वक़्त · दूसरी जगह | // उसी वक्त · दूसरी जगह | N2 [D3] | re-render |
| 11 | site/scenes.js:224 | screen | उसी वक़्त, | उसी वक्त, | N2 [D3] | re-render |
| 12 | site/scenes.js:273 | screen | दूरी / झुकाव ? | दूरी / झुकाव? | PUN-1 | re-render |
| 13 | site/scenes.js:300 | screen | जन | जन. · write जन. or जनवरी | DATE-1 | re-render |
| 14 | caption.md:10 | caption | जनवरी में दूरी ~14.71 करोड़ km, जुलाई में ~15.21 करोड़ km। यानी जुलाई के मुक़ाबले ~50 लाख km (≈ 3.3%) पास, जो धरती के ~125 चक्कर के बराबर है। | जनवरी में दूरी ~14.71 करोड़ km, जुलाई में ~15.21 करोड़ km। यानी जुलाई के मुकाबले ~50 लाख km (≈ 3.3%) पास, जो धरती के ~125 चक्कर के बराबर है। | N2 [D3] | edit caption before posting |
| 15 | caption.md:12 | caption | …िस्सा सूरज से दूर झुका होता है: दिन छोटे, किरणें तिरछी। उसी वक़्त ऑस्ट्रेलिया में गर्मी। जुलाई में सूरज सबसे दूर, फिर भी उत्त… | …िस्सा सूरज से दूर झुका होता है: दिन छोटे, किरणें तिरछी। उसी वक्त ऑस्ट्रेलिया में गर्मी। जुलाई में सूरज सबसे दूर, फिर भी उत्त… | N2 [D3] | edit caption before posting |
| 16 | caption.md:14 | caption | लाइक, शेयर और सब्सक्राइब करिए: nerdlogic.co | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | REG-3 [D2] | edit caption before posting |
| 17 | caption.md:25 | caption | सूरज के सबसे पास: 3 जनवरी, 8:03 AM IST। फिर भी सर्दी? जुलाई से ~50 लाख km पास, रोशनी बस ~17 से… | सूरज के सबसे पास: 3 जनवरी, सुबह 8:03 (IST)। फिर भी सर्दी? जुलाई से ~50 लाख km पास, रोशनी बस ~17 से… | NUM-7 [D6] | edit caption before posting |
| 18 | caption.md:28 | caption | …कार्ड: 3 जनवरी को 14.71 करोड़ km, जुलाई में 15.21 करोड़ km, फ़र्क़ करीब 50 लाख km (~3.3%), यानी धरती के लगभग 125 चक्कर। सूरज क… | …कार्ड: 3 जनवरी को 14.71 करोड़ km, जुलाई में 15.21 करोड़ km, फ़र्क करीब 50 लाख km (~3.3%), यानी धरती के लगभग 125 चक्कर। सूरज क… · one handle everywhere (D8) | N2, BR-3, GR-1 [D3,D8] | edit caption before posting |
| 19 | caption.md:52 | caption | …ा 23.5° झुकाव है। दूरी का असर छोटा है, पर है। लाइक, शेयर और सब्सक्राइब करिए: Sandesh Explains। nerdlogic.co | …ा 23.5° झुकाव है। दूरी का असर छोटा है, पर है। लाइक, शेयर और सब्सक्राइब कीजिए: Sandesh Explains। nerdlogic.co | REG-3 [D2] | edit caption before posting |

### quadrantids (3 Jan) · `claude/reel-quadrantids` · rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.0.cap | cap | नए साल की पहली बारिश — आसमान से। | नए साल की पहली बारिश, आसमान से। | PUN-4 [D7] | re-render |
| 2 | script.json:sentences.1.cap | cap | चार जनवरी — एक घंटे में अस्सी तक टूटते तारे। | चार जनवरी, एक घंटे में अस्सी तक टूटते तारे। | PUN-4 [D7] | re-render |
| 3 | script.json:sentences.2.cap | cap | ये हैं क्वाड्रैंटिड्स — साल की पहली बड़ी उल्का वर्षा। | ये हैं क्वाड्रैंटिड्स, साल की पहली बड़ी उल्का वर्षा। | PUN-4 [D7] | re-render |
| 4 | script.json:sentences.3.cap | cap | अस्सी प्रति घंटा, अँधेरे आसमान में — यानी हर पैंतालीस सेकंड में एक। असल में, कम। | अस्सी प्रति घंटा, अँधेरे आसमान में, यानी हर पैंतालीस सेकंड में एक। असल में, कम। | PUN-4 [D7] | re-render |
| 5 | script.json:sentences.4.cap | cap | पीक सुबह नौ बजे के आसपास है — सूरज निकल चुका होगा। | पीक सुबह नौ बजे के आसपास है, सूरज निकल चुका होगा। | PUN-4 [D7] | re-render |
| 6 | script.json:sentences.6.cap | cap | ठिकाना — रेडिएंट — सप्तऋषि के पास, बूटीज़ तारामंडल में। | ठिकाना, रेडिएंट, सप्तऋषि के पास, बूटीज़ तारामंडल में। | PUN-4 [D7] | re-render |
| 7 | script.json:sentences.8.cap | cap | ये कण किसके? दो हज़ार तीन ई एच वन — एक क्षुद्रग्रह, माना जाता है कभी धूमकेतु। | ये कण किसके? दो हज़ार तीन ई एच वन, एक क्षुद्रग्रह, माना जाता है कभी धूमकेतु। | PUN-4 [D7] | re-render |
| 8 | script.json:sentences.12.cap | cap | जहाज़ — करीब नौ सौ किलोमीटर प्रति घंटा। | जहाज़, करीब नौ सौ किलोमीटर प्रति घंटा। | PUN-4 [D7] | re-render |
| 9 | script.json:sentences.14.cap | cap | दिल्ली से मुंबई — जहाज़ को सवा घंटा, इस कण को अट्ठाईस सेकंड। | दिल्ली से मुंबई, जहाज़ को सवा घंटा, इस कण को अट्ठाईस सेकंड। | PUN-4 [D7] | re-render |
| 10 | script.json:sentences.19.B | voice | लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को। | लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक को। | BR-1 [D1] | keep: already voiced; rule applies from the next voicing |
| 11 | script.json:sentences.19.cap | cap | लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को। | लाइक, शेयर, सब्सक्राइब: nerdlogic.co | PUN-4, BR-1, BR-5 [D1,D7] | re-render |
| 12 | site/scenes.js:55 | screen | // पीक का वक़्त, भारत में | // पीक का वक्त, भारत में | N2 [D3] | re-render |
| 13 | site/scenes.js:127 | screen | // हर जनवरी की मुलाक़ात | // हर जनवरी की मुलाकात | N2 [D3] | re-render |
| 14 | site/scenes.js:157 | screen | ≈ 900 KM/H · उड़ान की रफ़्तार | ≈ 900 km/h · उड़ान की रफ़्तार | NUM-6 | re-render |
| 15 | site/scenes.js:165 | screen | उल्का-कण · 147,600 | उल्का-कण · 1,47,600 | NUM-1 | re-render |
| 16 | site/scenes.js:168 | screen | सीधे पैमाने पर जहाज़ की पट्टी = 0.6 % | सीधे पैमाने पर जहाज़ की पट्टी = 0.6% | NUM-2 | re-render |
| 17 | site/scenes.js:205 | screen | स्रोतों में 11–19 % | स्रोतों में 11–19% | NUM-2 | re-render |

### golmaal-5 (7 Jan) · `claude/reel-golmaal-5` · rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.2.cap | cap | अजय, अरशद, तुषार, श्रेयस और कुणाल, पूरी गैंग फिर एक साथ। और सबसे बड़ी खबर? शरमन जोशी वापस! | अजय, अरशद, तुषार, श्रेयस और कुणाल, पूरी गैंग फिर एक साथ। और सबसे बड़ी ख़बर? शरमन जोशी वापस! | N1 | re-render |
| 2 | script.json:sentences.7.B | voice | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताओ। ये उस दोस्त को भेजो, जो गोलमाल का फ़ैन है। लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताइए। ये उस दोस्त को भेजिए, जो गोलमाल का फ़ैन है। लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-1, REG-3 [D1,D2] | keep: already voiced; rule applies from the next voicing |
| 3 | script.json:sentences.7.cap | cap | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताओ। ये उस दोस्त को भेजो, जो गोलमाल का फ़ैन है। लाइक, शेयर और सब्सक्राइब करिए, nerdlogic.co को। | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताइए। ये उस दोस्त को भेजिए, जो गोलमाल का फ़ैन है। लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-2, REG-1, REG-3 [D1,D2] | re-render |
| 4 | site/index.html:221 | screen | बड़ी खबर! | बड़ी ख़बर! | N1 | re-render |
| 5 | site/index.html:245 | screen | तीन फ़िल्मों तक गायब | तीन फ़िल्मों तक ग़ायब | N1 | re-render |
| 6 | site/index.html:295 | screen | रोहित शेट्टी का पागलपन | (see note) · check the break: move it one word earlier unless the stack is deliberate | LB-1 | re-render |
| 7 | caption.md:34 | caption | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताओ। लाइक, शेयर और सब्सक्राइब करें, Sandesh Explains / nerdlogic.co। | आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? कमेंट में बताओ। लाइक, शेयर और सब्सक्राइब कीजिए, Sandesh Explains / nerdlogic.co। | REG-3 [D2] | edit caption before posting |
| 8 | caption.md:43 | caption | - **Pinned comment:** आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? लाइक, शेयर और सब्सक्राइब करें। Sources and the AI disclosure are in the description. | - **Pinned comment:** आपको क्या लगता है, अक्षय गैंग को हरा पाएँगे? लाइक, शेयर और सब्सक्राइब कीजिए। Sources and the AI disclosure are in the description. | REG-3 [D2] | edit caption before posting |

### makar-sankranti (13 Jan) · `claude/reel-makar-sankranti` · rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.7.B | voice | यह क्षण हर वर्ष लगभग छह घंटे विलंब से आता है। लीप वर्ष में वापस लौटता है। इस वर्ष रात में पड़ा, इसलिए त्योहार पंद्रह जनवरी। | यह क्षण हर वर्ष लगभग छह घंटे विलंब से आता है। लीप वर्ष में पीछे लौट आता है। इस वर्ष रात में पड़ा, इसलिए त्योहार पंद्रह जनवरी। | GR-2 | voice re-take (GR-2) |
| 2 | script.json:sentences.7.cap | cap | यह क्षण हर वर्ष लगभग 6 घंटे विलंब से आता है। लीप वर्ष में वापस लौटता है। इस वर्ष रात में पड़ा, इसलिए त्योहार 15 जनवरी। | यह क्षण हर वर्ष लगभग 6 घंटे विलंब से आता है। लीप वर्ष में पीछे लौट आता है। इस वर्ष रात में पड़ा, इसलिए त्योहार 15 जनवरी। | GR-2 | change only with the voice re-take |
| 3 | script.json:sentences.9.B | voice | आपके घर त्योहार चौदह जनवरी को मनेगा या पंद्रह? कमेंट में बताओ, और पतंग उड़ाने वाले दोस्त को भेजो। | आपके घर त्योहार चौदह जनवरी को मनेगा या पंद्रह? कमेंट में बताइए, और पतंग उड़ाने वाले दोस्त को भेजिए। | REG-1 [D2] | keep: already voiced; rule applies from the next voicing |
| 4 | script.json:sentences.9.cap | cap | आपके घर त्योहार 14 जनवरी को मनेगा या 15? कमेंट में बताओ, और पतंग उड़ाने वाले दोस्त को भेजो। | आपके घर त्योहार 14 जनवरी को मनेगा या 15? कमेंट में बताइए, और पतंग उड़ाने वाले दोस्त को भेजिए। | REG-1 [D2] | keep: subtitle mirrors the voiced words |
| 5 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | REG-3 [D2] | keep: already voiced; rule applies from the next voicing |
| 6 | script.json:sentences.10.cap | cap | लाइक, शेयर और सब्सक्राइब करिए · nerdlogic.co | लाइक, शेयर और सब्सक्राइब कीजिए · nerdlogic.co | REG-3 [D2] | keep: subtitle mirrors the voiced words |
| 7 | site/index.html:180 | screen | सूरज मकर में 14 की रात | (see note) · check the break: move it one word earlier unless the stack is deliberate | LB-1 | re-render |
| 8 | caption.md:17 | caption | आपके घर त्योहार 14 जनवरी को मनेगा या 15? कमेंट में बताओ, और पतंग उड़ाने वाले दोस्त को भेजो। लाइक, शेयर और सब्सक्राइब करिए, nerdlogic.co को। | आपके घर त्योहार 14 जनवरी को मनेगा या 15? कमेंट में बताइए, और पतंग उड़ाने वाले दोस्त को भेजिए। लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-2, REG-1, REG-3 [D1,D2] | edit caption before posting |
| 9 | caption.md:19 | caption | वीडियो में दिखे क्लिप AI से बनाए गए हैं (असली फुटेज नहीं)। आँकड़े दिल्ली के हैं; मकर-प्रवेश का समय पंचांग स्रोत… | वीडियो में दिखे क्लिप AI से बनाए गए हैं (असली फ़ुटेज नहीं)। आँकड़े दिल्ली के हैं; मकर-प्रवेश का समय पंचांग स्रोत… | N1 | edit caption before posting |
| 10 | caption.md:57 | caption | लाइक, शेयर और सब्सक्राइब करें — nerdlogic.co | लाइक, शेयर और सब्सक्राइब कीजिए — nerdlogic.co | REG-3 [D2] | edit caption before posting |

### love-and-war (20 Jan) · `claude/reel-love-and-war` · rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.3.cap | cap | रणबीर, आलिया और विक्की, पहली बार एक साथ। रणबीर सांवरिया के बाद फिर भंसाली के साथ, आलिया गंगूबाई के बाद, और विक्की की पहली भंसाली फ़िल्म। | रणबीर, आलिया और विक्की, पहली बार एक साथ। रणबीर साँवरिया के बाद फिर भंसाली के साथ, आलिया गंगूबाई के बाद, और विक्की की पहली भंसाली फ़िल्म। | C1 | re-render |
| 2 | script.json:sentences.8.B | voice | आप किसके साथ हो, समर या करम? कमेंट में बताओ। ये रील उसे भेजो, जो भंसाली की फ़िल्में मिस नहीं करता। लाइक, शेयर, सब्सक्राइब। नर्डलॉजिक डॉट सी ओ। | आप किसके साथ हैं, समर या करम? कमेंट में बताइए। ये रील उसे भेजिए, जो भंसाली की फ़िल्में मिस नहीं करता। लाइक, शेयर, सब्सक्राइब। नर्डलॉजिक। | BR-4, REG-1, REG-2 [D1,D2] | voice re-take (REG-2) |
| 3 | script.json:sentences.8.cap | cap | आप किसके साथ हो, समर या करम? कमेंट में बताओ। ये रील उसे भेजो, जो भंसाली की फ़िल्में मिस नहीं करता। लाइक, शेयर, सब्सक्राइब। nerdlogic.co | आप किसके साथ हैं, समर या करम? कमेंट में बताइए। ये रील उसे भेजिए, जो भंसाली की फ़िल्में मिस नहीं करता। लाइक, शेयर, सब्सक्राइब। nerdlogic.co | REG-1, REG-2 [D2] | change only with the voice re-take |
| 4 | site/index.html:272 | screen | सांवरिया के बाद फिर | साँवरिया के बाद फिर | C1 | re-render |
| 5 | caption.md:9 | caption | कमेंट में बताओ: समर या करम, आप किसके साथ? ये रील उसे भेजो, जो भंसाली की फ़िल्में मिस नहीं करता। 👇 | कमेंट में बताइए: समर या करम, आप किसके साथ? ये रील उसे भेजिए, जो भंसाली की फ़िल्में मिस नहीं करता। 👇 | REG-1 [D2] | edit caption before posting |

### samvidhan (25 Jan) · `claude/reel-samvidhan` · voiced, not rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.1.cap | cap | कल गणतंत्र दिवस है, और इस किताब की सबसे खास बात है, इसकी लिखावट। | कल गणतंत्र दिवस है, और इस किताब की सबसे ख़ास बात है, इसकी लिखावट। | N1 | edit before render |
| 2 | script.json:sentences.8.B | voice | सोचो, छह महीने रोज़ आठ सौ शब्द, हाथ से, कर पाओगे? कमेंट में बताओ, और ये उस दोस्त को भेजो जिसकी लिखावट सबसे सुंदर है। लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | सोचो, छह महीने रोज़ आठ सौ शब्द, हाथ से, कर पाओगे? कमेंट में बताओ, और ये उस दोस्त को भेजो जिसकी लिखावट सबसे सुंदर है। लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | keep: already voiced; rule applies from the next voicing |
| 3 | script.json:sentences.8.cap | cap | सोचो, 6 महीने रोज़ 800 शब्द, हाथ से, कर पाओगे? कमेंट में बताओ, और ये उस दोस्त को भेजो जिसकी लिखावट सबसे सुंदर है। लाइक, शेयर और सब्सक्राइब करिए, nerdlogic.co को। | सोचो, 6 महीने रोज़ 800 शब्द, हाथ से, कर पाओगे? कमेंट में बताओ, और ये उस दोस्त को भेजो जिसकी लिखावट सबसे सुंदर है। लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-2, REG-3 [D1,D2] | edit before render |
| 4 | site/index.html:266 | screen | सबसे खास बात? | सबसे ख़ास बात? | N1 | edit before render |
| 5 | site/index.html:277 | screen | दिल्ली · खुशनवीस यानी सुलेखक | दिल्ली · ख़ुशनवीस यानी सुलेखक | N1 | edit before render |
| 6 | site/index.html:291 | screen | बस एक शर्त... | बस एक शर्त… | PUN-3 | edit before render |
| 7 | site/index.html:409 | screen | सोचो... | सोचो… | PUN-3 | edit before render |
| 8 | caption.md:13 | caption | गणतंत्र दिवस की शुभकामनाएँ! लाइक, शेयर और सब्सक्राइब करें — nerdlogic.co | गणतंत्र दिवस की शुभकामनाएँ! लाइक, शेयर और सब्सक्राइब कीजिए — nerdlogic.co | REG-3 [D2] | edit caption before posting |
| 9 | script.json:sentences.5.cap | cap | मतलब औसतन रोज़ करीब 800 शब्द, और कॉपी-पेस्ट का ज़माना नहीं था। | (see note) · keep subtitle; add the hyphen to the voice text too (no audible change) | CV-1 | edit before render |

### union-budget (31 Jan) · `claude/reel-union-budget` · voiced, not rendered

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.5.B | voice | अब असली ट्विस्ट। हर सौ रुपये के ख़र्च में, छब्बीस रुपये सिर्फ़ पुराने कर्ज़ का ब्याज है। | अब असली ट्विस्ट। हर सौ रुपये के ख़र्च में, छब्बीस रुपये सिर्फ़ पुराने कर्ज़ा का इंटरेस्ट है। · voice only; subtitle keeps कर्ज़; voice only; subtitle keeps ब्याज | VO-1 | voice re-take (VO-1, VO-1) |
| 2 | script.json:sentences.6.B | voice | साल भर का ब्याज, चौदह लाख करोड़। ये नया काम नहीं, पुरानी उधारी की क़ीमत है। | साल भर का इंटरेस्ट, चौदह लाख करोड़। ये नया काम नहीं, पुरानी उधारी की कीमत है। · voice only; subtitle keeps ब्याज | N2, VO-1 [D3] | voice re-take (VO-1) |
| 3 | script.json:sentences.6.cap | cap | साल भर का ब्याज, 14 लाख करोड़। ये नया काम नहीं, पुरानी उधारी की क़ीमत है। | साल भर का ब्याज, 14 लाख करोड़। ये नया काम नहीं, पुरानी उधारी की कीमत है। | N2 [D3] | edit before render |
| 4 | script.json:sentences.8.B | voice | रोज़ के निन्यानवे रुपये, आपको लगता है उतना मिलता है? कमेंट में बताओ। उसे भेजो, जो बजट की ख़बर देखता है। लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक डॉट को। | रोज़ के निन्यानवे रुपये, आपको लगता है उतना मिलता है? कमेंट में बताइए। उसे भेजिए, जो बजट की ख़बर देखता है। लाइक, शेयर, सब्सक्राइब, नर्डलॉजिक को। | BR-1, REG-1 [D1,D2] | keep: already voiced; rule applies from the next voicing |
| 5 | script.json:sentences.8.cap | cap | रोज़ के 99 रुपये, आपको लगता है उतना मिलता है? कमेंट में बताओ। उसे भेजो, जो बजट की ख़बर देखता है। लाइक, शेयर, सब्सक्राइब, nerdlogic.co | रोज़ के 99 रुपये, आपको लगता है उतना मिलता है? कमेंट में बताइए। उसे भेजिए, जो बजट की ख़बर देखता है। लाइक, शेयर, सब्सक्राइब, nerdlogic.co | REG-1 [D2] | keep: subtitle mirrors the voiced words |
| 6 | site/index.html:305 | screen | ₹74बाक़ी ख़र्च | ₹74बाकी ख़र्च | N2 [D3] | edit before render |
| 7 | site/index.html:336 | screen | पुरानी उधारी की क़ीमत | पुरानी उधारी की कीमत | N2 [D3] | edit before render |
| 8 | site/index.html:357 | screen | बाक़ी सब | बाकी सब | N2 [D3] | edit before render |
| 9 | caption.md:17 | caption | 👉 कमेंट में बताओ: आपको लगता है रोज़ के ₹99 जितना मिलता है? ये उसे भेजो जो बजट की ख़बर देखता है। ये निवेश सलाह नहीं है। | 👉 कमेंट में बताइए: आपको लगता है रोज़ के ₹99 जितना मिलता है? ये उसे भेजिए जो बजट की ख़बर देखता है। ये निवेश सलाह नहीं है। | REG-1 [D2] | edit caption before posting |
| 10 | caption.md:21 | caption | लाइक, शेयर और सब्सक्राइब करें: nerdlogic.co | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | REG-3 [D2] | edit caption before posting |

### kalpana-24-saal (31 Jan) · `claude/reel-kalpana-24-saal` · voiced, not rendered; revision staged

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.17.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक। | REG-3 [D2] | keep: already voiced; rule applies from the next voicing |
| 2 | script.json:sentences.17.cap | cap | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5, REG-3 [D1,D2] | edit before render |
| 3 | script.json:sentences.1.cap | cap | दूसरी बार वो लौट नहीं पाई। | दूसरी बार वो लौट नहीं पाईं। | CV-1 | edit before render |
| 4 | script.json:sentences.3.cap | cap | चंडीगढ़ के पंजाब इंजीनियरिंग कॉलेज से पढ़ाई की, फिर अमेरिका गई। | चंडीगढ़ के पंजाब इंजीनियरिंग कॉलेज से पढ़ाई की, फिर अमेरिका गईं। | CV-1 | edit before render |

### kalpana-revision (31 Jan) · `claude/feb-2027-script-review (staging/feb-2027-scripts/kalpana-revision)` · staged text, not voiced

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.17.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक। | REG-3 [D2] | edit B before voicing |
| 2 | script.json:sentences.17.cap | cap | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5, REG-3 [D1,D2] | edit before render |

### grahan-mauni-amavasya (5 Feb) · `claude/reel-grahan-mauni-amavasya` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.12.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |

### kumble-perfect-10 (7 Feb) · `claude/reel-kumble-perfect-10` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.11.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |
| 2 | script.json:sentences.9.cap | cap | और रिपोर्ट्स के मुताबिक, आज महिला प्रीमियर लीग (WPL) का फ़ाइनल है। | (see note) · keep: WPL is the Latin acronym of the spoken महिला प्रीमियर लीग | CV-1 | edit before render |

### basant-guru (10 Feb) · `claude/reel-basant-guru` · partly voiced (5 files), no render

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.3.B | voice | दूरी? क़रीब पैंसठ करोड़ बीस लाख किलोमीटर। | दूरी? करीब पैंसठ करोड़ बीस लाख किलोमीटर। | N2 [D3] | edit B before voicing |
| 2 | script.json:sentences.9.B | voice | बाइनोक्युलर से उसकी चार बड़ी चाँद दिख सकती हैं, जिन्हें गैलीलियो ने देखा था। | बाइनोक्युलर से उसके चार बड़े चाँद दिख सकते हैं, जिन्हें गैलीलियो ने देखा था। | GR-3 | edit B before voicing |

### naagzilla (11 Feb) · `claude/reel-naagzilla-saanp-ka-sach` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.14.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |

### mangal-ki-raat (18 Feb) · `claude/reel-mangal-ki-raat` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.12.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |
| 2 | script.json:sentences.5.cap | cap | 20 फ़रवरी को वो हमारे सबसे पास होगा। फिर भी दूरी, करीब 10 करोड़ 14 लाख km। | 20 फ़रवरी को वो हमारे सबसे पास होगा। फिर भी दूरी, करीब 10 करोड़ 14 लाख किलोमीटर। · D5 | CV-1 | edit before render |

### mera-naam-azad (27 Feb) · `claude/reel-mera-naam-azad` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.12.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |

### samudra-neela-raman (28 Feb) · `claude/reel-samudra-neela-raman` · script only

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.11.cap | cap | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | BR-5 [D1] | edit before render |
| 2 | script.json:sentences.1.cap | cap | सितंबर 1921। इंग्लैंड से लौटते जहाज़ पर, सी. वी. रमन समुद्र को देख रहे थे। | (see note) · keep subtitle; initials take dots on screen | CV-1 | edit before render |

### Evergreen 1–10 (Drive doc `evergreen-shastra-ya-science-2026-12-19`, copy `reel-scripts/evergreen-shastra-ya-science-2026-12-19.md`)

Unit symbols in the on-screen chip lines (EG03 km/s, EG07 nm) are fine as chips and are left out.

#### EG01

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 55 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG02

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 125 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG03

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 197 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 2 | script.json:md line 216 | cap | सुधार नहीं तो: ~10 km/दिन गलती | सुधार नहीं तो: ~10 km/दिन ग़लती | N1 | edit before render |

#### EG04

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 265 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG05

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 330 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG06

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 397 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG07

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 467 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG08

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 535 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG09

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 606 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |

#### EG10

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:md line 671 | voice | पर विशेषज्ञ कहते हैं, ये इसलिए हैं, क्योंकि पानी में बैक्टीरिया भी बहुत हैं। और गंदगी, नदी की ये ताक़त कमज़ोर करती है। | पर विशेषज्ञ कहते हैं, ये इसलिए हैं, क्योंकि पानी में बैक्टीरिया भी बहुत हैं। और गंदगी, नदी की ये ताकत कमज़ोर करती है। | N2 [D3] | edit B before voicing |
| 2 | script.json:md line 673 | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 3 | script.json:md line 691 | cap | बिना उबला: < 3 घंटे में हैज़ा खत्म | बिना उबला: < 3 घंटे में हैज़ा ख़त्म | N1 | edit before render |
| 4 | caption.md:1 | caption | …ने देखा: बिना उबला गंगाजल 3 घंटे से कम में हैज़े के कीटाणु खत्म करता था। राज़ था बैक्टीरियोफ़ेज। पर नदी का पानी बिना साफ़ क… | …ने देखा: बिना उबला गंगाजल 3 घंटे से कम में हैज़े के कीटाणु ख़त्म करता था। राज़ था बैक्टीरियोफ़ेज। पर नदी का पानी बिना साफ़ क… | N1 | edit caption before posting |

### March top-8 (Drive grok clips/march-2027-top8-scripts-2026-12-19.md; folders reel-scripts/march-2027-top8/<slug>/, landed 18:05 UTC)

In these eight scripts `cap` holds the on-screen chip line (for example 61 साल • 24 दिन • रोज़ ≈ 16 km), not a word-for-word subtitle as in the Jan–Feb reels, so the subtitle-mirror check (CV-1) and the subtitle-unit rule (UNIT-1) are left out. The build session needs to know which field drives the subtitles for March (see section C, C19).

#### reel-eid-holi-calendar (Tue 9 Mar 2027 (Eid expected 9 or 10 Mar))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.0.cap | cap | होली: वही मौसम • ईद: हर साल लगभग 11 दिन पहले। क्यों? | होली: वही मौसम · ईद: हर साल लगभग 11 दिन पहले। क्यों? | PUN-7 | edit before render |
| 2 | script.json:sentences.2.B | voice | चाँद के बारह महीने, लगभग तीन सौ चौवन दिन। सूरज का साल, तीन सौ पैंसठ। फ़र्क़, ग्यारह दिन। | चाँद के बारह महीने, लगभग तीन सौ चौवन दिन। सूरज का साल, तीन सौ पैंसठ। फ़र्क, ग्यारह दिन। | N2 [D3] | edit B before voicing |
| 3 | script.json:sentences.2.cap | cap | चाँद के 12 महीने ≈ 354 दिन • सूरज का साल ≈ 365 दिन • फ़र्क़ ≈ 11 दिन | चाँद के 12 महीने ≈ 354 दिन · सूरज का साल ≈ 365 दिन · फ़र्क ≈ 11 दिन | N2, PUN-7 [D3] | edit before render |
| 4 | script.json:sentences.4.cap | cap | ईद 2026: 21 मार्च • ईद 2027: 9 या 10 मार्च (चाँद दिखने पर) | ईद 2026: 21 मार्च · ईद 2027: 9 या 10 मार्च (चाँद दिखने पर) | PUN-7 | edit before render |
| 5 | script.json:sentences.7.B | voice | फ़र्क़ लगभग एक महीना होते ही, एक महीना जोड़ दिया जाता है। अधिक मास। | फ़र्क लगभग एक महीना होते ही, एक महीना जोड़ दिया जाता है। अधिक मास। | N2 [D3] | edit B before voicing |
| 6 | script.json:sentences.7.cap | cap | फ़र्क़ ≈ 1 महीना → जुड़ता है अधिक मास | फ़र्क ≈ 1 महीना → जुड़ता है अधिक मास | N2 [D3] | edit before render |
| 7 | script.json:sentences.8.cap | cap | 2026 में अधिक मास • होली: 4 मार्च 2026 → 23 मार्च 2027 | 2026 में अधिक मास · होली: 4 मार्च 2026 → 23 मार्च 2027 | PUN-7 | edit before render |
| 8 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 9 | script.json:sentences.10.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 10 | captions draft, item 1 of this reel | caption | - **Facebook** (109 characters incl. hashtags, limit 250): ईद हर साल लगभग 11 दिन पहले, होली वही मौसम में. दोनों चाँद से, बस हिसाब अलग! ईद मुबारक 🌙 #Eid #Holi #nerdlogic | - **Facebook** (109 characters incl. hashtags, limit 250): ईद हर साल लगभग 11 दिन पहले, होली वही मौसम में। दोनों चाँद से, बस हिसाब अलग! ईद मुबारक 🌙 #Eid #Holi #nerdlogic | PUN-2 | edit caption before posting |
| 11 | captions draft, item 2 of this reel | caption | …ईद हर साल खिसकती है, और अधिक मास से होली मौसम के साथ रहती है. ⏎ #EidMubarak #Holi #Calendar #ShastraYaScience #nerdlogic | …ईद हर साल खिसकती है, और अधिक मास से होली मौसम के साथ रहती है। ⏎ #EidMubarak #Holi #Calendar #ShastraYaScience #nerdlogic | PUN-2 | edit caption before posting |

#### reel-kailash-achhoota (Fri 5 Mar 2027 (Maha Shivaratri is Sat 6 Mar))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.1.cap | cap | एवरेस्ट 8,848.86 मी • कैलाश लगभग 6,638 मी | एवरेस्ट 8,848.86 मी · कैलाश लगभग 6,638 मी | PUN-7 | edit before render |
| 2 | script.json:sentences.2.B | voice | फ़र्क़ लगभग दो हज़ार दो सौ मीटर, यानी सात सौ मंज़िल से भी ज़्यादा। | फ़र्क लगभग दो हज़ार दो सौ मीटर, यानी सात सौ मंज़िल से भी ज़्यादा। | N2 [D3] | edit B before voicing |
| 3 | script.json:sentences.2.cap | cap | फ़र्क़ ≈ 2,211 मी ≈ 700+ मंज़िल | फ़र्क ≈ 2,211 मी ≈ 700+ मंज़िल | N2 [D3] | edit before render |
| 4 | script.json:sentences.4.cap | cap | हिंदू • बौद्ध • जैन • बॉन | हिंदू · बौद्ध · जैन · बॉन | PUN-7 | edit before render |
| 5 | script.json:sentences.5.cap | cap | 2. इजाज़त नहीं • 2001: स्पेनिश टीम को मना | 2. इजाज़त नहीं · 2001: स्पेनिश टीम को मना | PUN-7 | edit before render |
| 6 | script.json:sentences.7.cap | cap | परिक्रमा: लगभग 53 km • आम तौर पर 3 दिन | परिक्रमा: लगभग 53 km · आम तौर पर 3 दिन | PUN-7 | edit before render |
| 7 | script.json:sentences.8.cap | cap | ≈ 18 km रोज़ • 5,650 मी तक की ऊँचाई | ≈ 18 km रोज़ · 5,650 मी तक की ऊँचाई | PUN-7 | edit before render |
| 8 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 9 | script.json:sentences.10.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 10 | captions draft, item 1 of this reel | caption | …्ट से लगभग 2,200 मीटर छोटा है, फिर भी चोटी पर कोई नहीं पहुँचा. क्यों? महाशिवरात्रि पर एक झलक. #Kailash #nerdlogic | …्ट से लगभग 2,200 मीटर छोटा है, फिर भी चोटी पर कोई नहीं पहुँचा। क्यों? महाशिवरात्रि पर एक झलक। #Kailash #nerdlogic | PUN-2 | edit caption before posting |
| 11 | captions draft, item 3 of this reel | caption | - **First comment:** स्रोत: Wikipedia 'Mount Kailash'; PeakVisor (ऊँचाई); Al Jazeera, 8 दिसंबर 2020 (एवरेस्ट की ऊँचाई). मेसनर वाली बात रिपोर्ट्स पर आधारित है. | - **First comment:** स्रोत: Wikipedia 'Mount Kailash'; PeakVisor (ऊँचाई); Al Jazeera, 8 दिसंबर 2020 (एवरेस्ट की ऊँचाई). मेसनर वाली बात रिपोर्ट्स पर आधारित है। | PUN-2 | edit caption before posting |

#### reel-dandi-roz-16-km (Fri 12 Mar 2027 (97 years))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.0.cap | cap | 61 साल • 24 दिन • रोज़ ≈ 16 km • एक मुट्ठी नमक | 61 साल · 24 दिन · रोज़ ≈ 16 km · एक मुट्ठी नमक | PUN-7 | edit before render |
| 2 | script.json:sentences.1.cap | cap | 12 मार्च 1930 • सुबह 6:30 • साबरमती आश्रम • 78 साथी | 12 मार्च 1930 · सुबह 6:30 · साबरमती आश्रम · 78 साथी | PUN-7 | edit before render |
| 3 | script.json:sentences.2.cap | cap | मंज़िल: दांडी • दूरी ≈ 385–390 km | मंज़िल: दांडी · दूरी ≈ 385–390 km | PUN-7 | edit before render |
| 4 | script.json:sentences.5.B | voice | और अंग्रेज़ी क़ानून में नमक बनाने का हक़ सिर्फ़ सरकार का था, ऊपर से टैक्स। | और अंग्रेज़ी कानून में नमक बनाने का हक़ सिर्फ़ सरकार का था, ऊपर से टैक्स। | N2 [D3] | edit B before voicing |
| 5 | script.json:sentences.5.cap | cap | नमक बनाने का हक़: सिर्फ़ सरकार • ऊपर से टैक्स | नमक बनाने का हक़: सिर्फ़ सरकार · ऊपर से टैक्स | PUN-7 | edit before render |
| 6 | script.json:sentences.6.cap | cap | 5 अप्रैल: दांडी • 6 अप्रैल सुबह 8:30: नमक की डली | 5 अप्रैल: दांडी · 6 अप्रैल सुबह 8:30: नमक की डली | PUN-7 | edit before render |
| 7 | script.json:sentences.7.B | voice | क़ानून टूट गया। देश भर में लोग नमक बनाने लगे, और हज़ारों लोग जेल गए। | कानून टूट गया। देश भर में लोग नमक बनाने लगे, और हज़ारों लोग जेल गए। | N2 [D3] | edit B before voicing |
| 8 | script.json:sentences.7.cap | cap | देश भर में नमक बना • हज़ारों जेल गए | देश भर में नमक बना · हज़ारों जेल गए | PUN-7 | edit before render |
| 9 | script.json:sentences.8.cap | cap | एक मुट्ठी नमक • 97 साल | एक मुट्ठी नमक · 97 साल | PUN-7 | edit before render |
| 10 | script.json:sentences.9.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 11 | script.json:sentences.9.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 12 | captions draft, item 1 of this reel | caption | …ashtags, limit 250): 61 की उम्र, 24 दिन, रोज़ लगभग 16 km पैदल. एक मुट्ठी नमक और हिल गया साम्राज्य. दांडी यात्रा के 97 साल.… | …ashtags, limit 250): 61 की उम्र, 24 दिन, रोज़ लगभग 16 km पैदल। एक मुट्ठी नमक और हिल गया साम्राज्य। दांडी यात्रा के 97 साल.… | PUN-2 | edit caption before posting |

#### reel-aryabhata-pi (Sun 14 Mar 2027 (Pi Day))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.3.cap | cap | आर्यभट • आर्यभटीय • लगभग 499 ईसवी | आर्यभट · आर्यभटीय · लगभग 499 ईसवी | PUN-7 | edit before render |
| 2 | script.json:sentences.5.cap | cap | घेरा 62,832 • चौड़ाई 20,000 | घेरा 62,832 · चौड़ाई 20,000 | PUN-7 | edit before render |
| 3 | script.json:sentences.9.cap | cap | 14 मार्च • पाई डे | 14 मार्च · पाई डे | PUN-7 | edit before render |
| 4 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 5 | script.json:sentences.10.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |

#### reel-holi-rang-mein-seesa (Sun 21 Mar 2027 (two days before Holi))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.1.cap | cap | कोलकाता की एक स्टडी • 200 सैंपल • सूखे रंग | कोलकाता की एक स्टडी · 200 सैंपल · सूखे रंग | PUN-7 | edit before render |
| 2 | script.json:sentences.2.cap | cap | 40 जगह • लाल गुलाबी बैंगनी हरा पीला | 40 जगह · लाल गुलाबी बैंगनी हरा पीला | PUN-7 | edit before render |
| 3 | script.json:sentences.6.cap | cap | डब्ल्यूएचओ: सीसे की कोई मात्रा पूरी तरह सुरक्षित नहीं • बच्चों के लिए ख़ासतौर पर | डब्ल्यूएचओ: सीसे की कोई मात्रा पूरी तरह सुरक्षित नहीं · बच्चों के लिए ख़ासतौर पर | PUN-7 | edit before render |
| 4 | script.json:sentences.7.cap | cap | खुजली • त्वचा • आँखें | खुजली · त्वचा · आँखें | PUN-7 | edit before render |
| 5 | script.json:sentences.8.cap | cap | एक शहर, एक स्टडी • हर रंग ख़राब नहीं | एक शहर, एक स्टडी · हर रंग ख़राब नहीं | PUN-7 | edit before render |
| 6 | script.json:sentences.9.cap | cap | आँख में रंग? रगड़िए मत • साफ़ पानी से धोइए • डॉक्टर को दिखाइए | आँख में रंग? रगड़िए मत · साफ़ पानी से धोइए · डॉक्टर को दिखाइए | PUN-7 | edit before render |
| 7 | script.json:sentences.10.B | voice | होली खेलिए, पर सुरक्षित। लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | होली खेलिए, पर सुरक्षित। लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 8 | script.json:sentences.10.cap | cap | होली खेलिए, सुरक्षित • लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | होली खेलिए, सुरक्षित · लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 9 | captions draft, item 1 of this reel | caption | …एक स्टडी: 25–42 mg/kg, अमेरिकी कॉस्मेटिक मानक से लगभग 2 गुना. रंग सोच-समझकर! #Holi #nerdlogic | …एक स्टडी: 25–42 mg/kg, अमेरिकी कॉस्मेटिक मानक से लगभग 2 गुना। रंग सोच-समझकर! #Holi #nerdlogic | PUN-2 | edit caption before posting |
| 10 | captions draft, item 2 of this reel | caption | …ज़रूरी बात 🎨 कोलकाता की एक स्टडी में 200 सैंपल में सीसा मिला. आँख में रंग जाए तो रगड़िए मत, साफ़ पानी से धोइए. ⏎ #Holi202… | …ज़रूरी बात 🎨 कोलकाता की एक स्टडी में 200 सैंपल में सीसा मिला। आँख में रंग जाए तो रगड़िए मत, साफ़ पानी से धोइए। ⏎ #Holi202… | PUN-2 | edit caption before posting |

#### reel-tb-har-do-minute (Wed 24 Mar 2027 (World TB Day))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.5.cap | cap | इलाज है • सरकारी अस्पतालों में मुफ़्त | इलाज है · सरकारी अस्पतालों में मुफ़्त | PUN-7 | edit before render |
| 2 | script.json:sentences.8.cap | cap | दवा बीच में मत छोड़िए • अधूरा इलाज = ज़िद्दी टीबी | दवा बीच में मत छोड़िए · अधूरा इलाज = ज़िद्दी टीबी | PUN-7 | edit before render |
| 3 | script.json:sentences.9.cap | cap | 24 मार्च • विश्व टीबी दिवस • शेयर करें | 24 मार्च · विश्व टीबी दिवस · शेयर करें | PUN-7 | edit before render |
| 4 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 5 | script.json:sentences.10.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 6 | captions draft, item 1 of this reel | caption | …htags, limit 250): भारत में टीबी से लगभग हर 2 मिनट में एक जान. पर इलाज सरकारी अस्पतालों में मुफ़्त है. 2 हफ़्ते से खाँसी?… | …htags, limit 250): भारत में टीबी से लगभग हर 2 मिनट में एक जान। पर इलाज सरकारी अस्पतालों में मुफ़्त है। 2 हफ़्ते से खाँसी?… | PUN-2 | edit caption before posting |
| 7 | captions draft, item 2 of this reel | caption | …िश्व टीबी दिवस 🫁 टीबी का इलाज है, सरकारी अस्पतालों में मुफ़्त. दवा बीच में मत छोड़िए. ये वीडियो उस तक पहुँचाइए जिसे लंबी ख… | …िश्व टीबी दिवस 🫁 टीबी का इलाज है, सरकारी अस्पतालों में मुफ़्त। दवा बीच में मत छोड़िए। ये वीडियो उस तक पहुँचाइए जिसे लंबी ख… | PUN-2 | edit caption before posting |

#### reel-bhagat-singh-ek-din-pehle (Tue 23 Mar 2027 (Shaheed Diwas, also Holi), or Mon 22 Mar with 'कल')

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.1.cap | cap | भगत सिंह • राजगुरु • सुखदेव • लाहौर जेल • 1931 | भगत सिंह · राजगुरु · सुखदेव · लाहौर जेल · 1931 | PUN-7 | edit before render |
| 2 | script.json:sentences.3.cap | cap | 8 अप्रैल 1929 • दिल्ली, असेंबली • मक़सद जान लेना नहीं (उनके शब्दों में) | 8 अप्रैल 1929 · दिल्ली, असेंबली · मक़सद जान लेना नहीं (उनके शब्दों में) | PUN-7 | edit before render |
| 3 | script.json:sentences.6.cap | cap | 23 मार्च 1931 • शाम ≈ 7 से 7:30 के बीच | 23 मार्च 1931 · शाम ≈ 7 से 7:30 के बीच | PUN-7 | edit before render |
| 4 | script.json:sentences.7.cap | cap | तीन नौजवान • एक दिन पहले | तीन नौजवान · एक दिन पहले | PUN-7 | edit before render |
| 5 | script.json:sentences.8.cap | cap | शहीद दिवस • 96 साल | शहीद दिवस · 96 साल | PUN-7 | edit before render |
| 6 | script.json:sentences.9.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 7 | script.json:sentences.9.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 8 | captions draft, item 1 of this reel | caption | …: तय तारीख़ 24 मार्च थी, पर एक दिन पहले, 23 मार्च 1931 की शाम. भगत सिंह, राजगुरु, सुखदेव को नमन. #ShaheedDiwas #nerdlogic | …: तय तारीख़ 24 मार्च थी, पर एक दिन पहले, 23 मार्च 1931 की शाम। भगत सिंह, राजगुरु, सुखदेव को नमन। #ShaheedDiwas #nerdlogic | PUN-2 | edit caption before posting |
| 9 | captions draft, item 3 of this reel | caption | …24 मार्च 2025); पर्चे का हिंदी पाठ: marxists.org हिंदी संग्रह. फाँसी का समय स्रोतों में 7:15 और 7:30 बताया गया है. | …24 मार्च 2025); पर्चे का हिंदी पाठ: marxists.org हिंदी संग्रह। फाँसी का समय स्रोतों में 7:15 और 7:30 बताया गया है। | PUN-2 | edit caption before posting |

#### reel-ipl-ek-gend-49-lakh (Fri 26 Mar 2027 (eve of reported IPL start))

| # | Where | Layer | As it is now | Correct to | Rule | Action |
|---|---|---|---|---|---|---|
| 1 | script.json:sentences.0.B | voice | आईपीएल में फेंकी गई एक गेंद। इसकी क़ीमत? औसतन लगभग उनचास लाख रुपये। | आईपीएल में फेंकी गई एक गेंद। इसकी कीमत? औसतन लगभग उनचास लाख रुपये। | N2 [D3] | edit B before voicing |
| 2 | script.json:sentences.3.cap | cap | 2023–2027 • 5 सीज़न • ₹48,390 करोड़ | 2023–2027 · 5 सीज़न · ₹48,390 करोड़ | PUN-7 | edit before render |
| 3 | script.json:sentences.6.cap | cap | ₹118 करोड़ ÷ 240 = लगभग ₹49 लाख / गेंद • लगभग ₹3 करोड़ / ओवर | ₹118 करोड़ ÷ 240 = लगभग ₹49 लाख / गेंद · लगभग ₹3 करोड़ / ओवर | PUN-7 | edit before render |
| 4 | script.json:sentences.7.B | voice | डॉट बॉल हो या छक्का, इस हिसाब में क़ीमत बराबर। | डॉट बॉल हो या छक्का, इस हिसाब में कीमत बराबर। | N2 [D3] | edit B before voicing |
| 5 | script.json:sentences.8.cap | cap | रिपोर्ट्स के मुताबिक: 27 मार्च से • इस डील का आख़िरी सीज़न | रिपोर्ट्स के मुताबिक: 27 मार्च से · इस डील का आख़िरी सीज़न | PUN-7 | edit before render |
| 6 | script.json:sentences.10.B | voice | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक डॉट सी ओ को। | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। | BR-4, REG-3 [D1,D2] | edit B before voicing |
| 7 | script.json:sentences.10.cap | cap | लाइक • शेयर • सब्सक्राइब • नर्डलॉजिक | लाइक · शेयर · सब्सक्राइब · nerdlogic.co | PUN-7, BR-5 [D1] | edit before render |
| 8 | captions draft, item 2 of this reel | caption | …गेंद, लगभग ₹49 लाख 🏏 मीडिया राइट्स का पूरा हिसाब, एक मिनट में. रिपोर्ट्स के मुताबिक नया सीज़न 27 मार्च से. ⏎ #IPL2027 #Cri… | …गेंद, लगभग ₹49 लाख 🏏 मीडिया राइट्स का पूरा हिसाब, एक मिनट में। रिपोर्ट्स के मुताबिक नया सीज़न 27 मार्च से। ⏎ #IPL2027 #Cri… | PUN-2 | edit caption before posting |
| 9 | captions draft, item 3 of this reel | caption | - **First comment:** स्रोत: BCCI मीडिया राइट्स घोषणा (15 जून 2022); ESPNcricinfo. तारीख़ें रिपोर्ट्स पर आधारित, BCCI शेड्यूल अभी आना बाक़ी. प्रति गेंद का आँकड़ा औसत है. | - **First comment:** स्रोत: BCCI मीडिया राइट्स घोषणा (15 जून 2022); ESPNcricinfo. तारीख़ें रिपोर्ट्स पर आधारित, BCCI शेड्यूल अभी आना बाकी। प्रति गेंद का आँकड़ा औसत है। | N2, PUN-2 [D3] | edit caption before posting |

## C. Items the lint cannot see (checked by hand at the same branch heads)

IDs in brackets refer to this morning's proofread table (Claude Doc "Devanagari proofread sweep, Jan–Feb 2027 reels"). Status is what the branch shows now.

| # | Reel · where | As it is now | Correct to | Priority · action |
|---|---|---|---|---|
| C1 | Kalpana · site/index.html:195 opening plate [K1] | दो बार<br>अंतरिक्ष गई। (next plate: लौटीं सिर्फ़ एक बार।) | दो बार<br>अंतरिक्ष गईं। | High · edit before render. Still on the branch; the staged revision has no site/ |
| C2 | Kalpana · script.json s1, s3 cap [K2] | …पाई … / …फिर अमेरिका गई। (voice already says पाईं / गईं) | पाईं / गईं | Medium · already fixed in the staged revision; the finishing session must take the revision's script.json |
| C3 | Kalpana · s15–s16 voice + cap, site:369 [K4] | कहीं कोई बच्ची … / इसे उस बच्चे तक पहुँचाइए, जो आसमान देखता है। | इसे उस बच्ची तक पहुँचाइए, जो आसमान देखती है। (site: उस बच्ची तक<br>पहुँचाइए) — or बच्चा in both lines | Low · edit the revision before voicing; still in the revision |
| C4 | Kalpana · site:217 Karnal card [K3] | कल्पना की पहली आसमान-देखती गली | जहाँ से कल्पना ने आसमान देखना शुरू किया | Low · edit before render |
| C5 | Kalpana + revision · CTA s17 | लाइक, शेयर और सब्सक्राइब करिए, नर्डलॉजिक। | voice: …सब्सक्राइब कीजिए, नर्डलॉजिक को। · subtitle: …सब्सक्राइब कीजिए: nerdlogic.co | Low · D1/D2; the revision is re-voiced anyway |
| C6 | Union Budget · voice g6 (script.json sentences.5.B) | …छब्बीस रुपये सिर्फ़ पुराने कर्ज़ का ब्याज है। | voice: …सिर्फ़ पुराने कर्ज़े का इंटरेस्ट है। · subtitle keeps कर्ज़ का ब्याज | **High · voice re-take g6.** The voiced file's transcript (audio/qc3.json, g6) heard "कर्च का भ्याज", the two failures Part 1 of the lexicon warns about. Transcriber evidence, not a listen. g7 "साल भर का ब्याज" was heard correctly, so the lint's g7 row can wait for the next voicing |
| C7 | Union Budget · site:378 slot 19 card [U1] | रोज़ के ₹99 / उतना मिलता है? | आपको रोज़ ₹99 मिलते हैं? (use the range if the cover thread's ₹99–103 is adopted) | Medium · edit before render |
| C8 | Perihelion · scenes.js:72 Earth clip tag [P2] | AI क्लिप · सांकेतिक · हिस्सा समय से अलग | AI दृश्य · सांकेतिक · असली समय का नज़ारा नहीं | Medium · re-render |
| C9 | AI label family (D9) | Perihelion, Quadrantids: AI क्लिप · सांकेतिक · Union Budget: AI वीडियो · सांकेतिक दृश्य · Samvidhan: प्रतीकात्मक AI दृश्य · Golmaal: प्रतीकात्मक AI दृश्य · असली लुक नहीं · Kalpana: AI दृश्य · असली फ़ुटेज नहीं | AI दृश्य · सांकेतिक (+ a second part only where needed: असली कलाकार नहीं / असली फ़ुटेज नहीं) | Low · only if D9 is picked; for rendered reels only when they are re-rendered anyway |
| C10 | Makar · index.html:218, 220, 317, 373 [M3] | 10h 19m, 10h31m · 365 d + 6 घं · −18 घं | 10 घंटे 19 मिनट · 10 घंटे 31 मिनट · 365 दिन + 6 घंटे · −18 घं. | Low · re-render |
| C11 | Love & War · g9 voice + cap [L1] | आप किसके साथ हो, समर या करम? | आप किसके साथ हैं, समर या करम? | Medium · voice re-take g9 and re-render; or leave both as they are (they match) |
| C12 | Love & War · s3 cap, site:272 [L3] | सांवरिया | साँवरिया, if the film's Hindi poster spells it so | Low · check the poster first |
| C13 | Letter-spacing on Devanagari [X3] | Perihelion site/index.html .04em, .06em · Quadrantids site/index.html .04em, .05em, .07em; scenes.js .06em (mono eyebrows and chips) | letter-spacing: 0 on every class that carries Devanagari | Medium · re-render |
| C14 | Subtitle chunking [X4] | Golmaal 27–28.5 s रिपोर्ट्स के / मुताबिक · Perihelion 18–21 s एक सौ / पच्चीस · Quadrantids 7.5 s card opens with वर्षा। · Golmaal 0–1.5 s वापस / आ रही है! | keep the attribution, a number and a sentence end inside one card | Medium · re-render (chunker change) |
| C15 | Quadrantids · caveat chip 11.5–12 s [Q1] | visible about 0.5 s | hold at least 2 s | Medium · re-render |
| C16 | Quadrantids · subtitle s9 [Q5] | दो हज़ार तीन ई एच वन | 2003 EH1 | Low · re-render. Quadrantids spells every number in words in its subtitles (चार जनवरी, अस्सी); the mirror rule would show digits. Only worth changing if it is re-rendered anyway |
| C17 | Samvidhan, Union Budget · counters [S4, U3] | करीब 0 शब्द · 0 अनुच्छेद · ₹ 0 / साल at frame 0 | end frame must land on 1,45,000 · 395 · ₹ value with no space after ₹ | Handoff · check the end frame after render |
| C18 | Handle on screen and in captions (D8) [X6] | Perihelion end card and alt text: @sandesh_explains · Love & War caption.md:15: @sandeshexplains | one handle everywhere | Medium · Sandesh to confirm |
| C19 | March top-8 · script.json `cap` | `cap` holds chip lines (61 साल • 24 दिन • रोज़ ≈ 16 km), while the Jan–Feb reels and the voice guide use `cap` as the word-for-word subtitle | Either rename the March field (for example `chip`) and build subtitles from `B` with the mirror rule, or confirm the March template shows no subtitles | Medium · next Code session, before the first March build |
| C20 | March top-8 · chips | मी for metres (Kailash: 8,848.86 मी) · ≈ in most chips | मीटर in words, or m in a chip · keep ≈ only after the font shows it (Perihelion's fonts lack ≈) | Low · edit before render; glyph check at render |
| C21 | March top-8 · caption drafts | Hindi sentences end with a full stop (होली वही मौसम में. …) | end with । (rows in section B) | Low · edit captions before posting |

**Rechecked and no longer at the branch head:** Makar caption gender switch [M1] and Love & War "आवाज़ मेरी AI-क्लोन है" [L4]; both lines now read differently in caption.md.

## D. Not checked, and why

- **March top-8:** landed at 18:05 UTC and is included (section B, last part). Its voice text was linted; its chips were linted for spelling, numbers and punctuation only.
- **Evergreen 11–20:** a new doc landed at 18:06 UTC (evergreen-11-20-2026-12-19); outside this task's scope (evergreen 1–10). Run the lint on it when it is picked.
- **April:** only a slate (Drive april-2027-reel-slate.md, picks pending), no scripts.
- **King, Dunesday, Dune stillsuit, Cold Supermoon, Eetha, Vaikuntha:** December reels, outside the Jan–Apr scope.
- **Basant / Guru:** subtitles and on-page text are English (the Feb review flags that as S8); only the voice and the cover line were checked.
- **Fonts and frames:** this pass did not re-shape text or look at frames; this morning's sweep did, with no missing glyphs. Any new string needs the frame check after render.
- **Facts and numbers:** not checked here (January fact recheck owns them).
