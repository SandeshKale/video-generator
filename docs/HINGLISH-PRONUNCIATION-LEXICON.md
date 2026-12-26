# Hinglish pronunciation lexicon for the OmniVoice clone (22 Nov 2026)

Measured with `videos/entertainment/video-ramayana-prime-focus-bet/voice/lex_test.py`: each word is spoken in the carrier "सुनिए, <word>, बस यही शब्द बोलना है।" with the liked cloned voice, then heard back by Whisper (hi). **Evidence from a transcriber, not a listen by a person.** Raw results: `voice/lex_results.json`.

## Rule of thumb
The model fails on **Urdu-origin nukta clusters** (`र्ज़`, `ख़्व`) and on **aspirated य-clusters** (`ब्याज`). It does well on everyday Hinglish and English loan words. When a word fails, **swap it for the word a Hinglish speaker would actually say** (सैलरी, इंटरेस्ट, लोन) rather than fighting the spelling.

## Table (spoken form `B` to put in the TTS text)
| Word | Write in B | Heard as | Verdict |
|---|---|---|---|
| debt (karz) | **कर्ज़ा** (or कर्जा) | कर्जा, 100% on 2 seeds | use. `कर्ज़` / `क़र्ज़` were heard as "कर्स" on 4 takes: never use |
| expense | ख़र्चा or खर्चा | खर्चा | ok |
| salary | **सैलरी** | सैलरी | use. तनख़्वाह heard "तन्क्वा": avoid |
| interest | **इंटरेस्ट** (ब्याज heard "भ्याज" both spellings) | to verify in the next take | use |
| loss | घाटा / नुक़सान | ok | ok |
| Prime Focus | प्राइम फ़ोकस | ok | ok |
| VFX | वी एफ़ एक्स | VFX | ok |
| percent / revenue | परसेंट / रेवेन्यू | ok | ok |
| garage | गैराज | गेराज | ok |
| Oscar | ऑस्कर | औसकर (75%) | borderline: listen |
| DNEG | **say "डबल नेगेटिव"** (heard "डबल नगेटिव"); डी-नेग was heard "दीनेक", letter-by-letter "दियनी जी" | | on-screen name stays DNEG |
| strike (hadtaal) | हड़ताल heard "हर्ताल" | | prefer "स्ट्राइक" |
| 1995 | उन्नीस सौ पचानवे | numerals | ok |
| big numbers | write every part ("दो हज़ार आठ सौ पचासी"): the clone dropped "सौ" in "अट्ठाईस सौ पचासी" | | spell fully |

## References for the Hindi side
- क़र्ज़ has two dictionary pronunciations, /kəɾz/ and /qəɾz/ (Persian قرض; Wiktionary mirror, 2023); finance sites also write it *karza*/*karj*.
- Nukta letters (क़ ख़ ग़ ज़ फ़) come from Arabic/Persian loans; everyday speakers often drop the dot, and schwa deletion changes the real sound (Wikipedia: Nuqta; Hindustani orthography; UT Austin Hindi resource).

---

# Part 2. On-screen Devanagari lexicon and style guide (19 Dec 2026; decisions accepted 20 Dec 2026)

**Status: house rules. Sandesh accepted all nine decisions (D1–D9) on 20 Dec 2026. This is not a ship sign-off for any reel.** Built from the Jan–Feb proofread sweep of 19 Dec (Claude Doc "Devanagari proofread sweep, Jan–Feb 2027 reels") and a word-by-word pass over every staged script: 15 reel branches, the staged Kalpana revision on `claude/feb-2027-script-review`, the 10 evergreen Shastra ya Science scripts and the 8 March top-8 drafts. Rules tagged **[Dn]** come from those decisions (list at the end).

Part 1 above stays the source for **what the voice reads** (`B`). Part 2 is for **what the viewer reads**: subtitles (`cap`), every string on the page (`site/`), the cover, and the captions and first comment.

**Machine-readable rules:** `docs/devanagari-lexicon.json`. **Lint:** `python3 tools/devanagari_lint.py <reel folder>` prints each finding with file and line. It is a report, not a gate, and it does not shape text with the fonts or look at frames: the frame check still decides how a line really looks.

## 1. Layers and the mirror rule

| Layer | Where | Rule |
|---|---|---|
| Voice | `script.json` `B` | Part 1 spellings. Numbers in words. May swap a word the clone mispronounces (कर्ज़ → कर्ज़ा, ब्याज → इंटरेस्ट). |
| Subtitles | `script.json` `cap` | **Mirror the voice word for word.** Only three differences are allowed: numbers as digits, the brand as `nerdlogic.co`, initials with dots (सी. वी. रमन). A Part 1 voice swap is undone on screen (voice कर्ज़ा, screen कर्ज़). |
| On-page text | `site/*.js|html`, `cover.html` | Part 2 spellings. Chips and charts may use Latin unit symbols (km/s, %, °). |
| Captions | `caption.md`, `sources-comment.md` | Part 2 spellings. Same CTA verb and register as the voice. |

## 2. Preferred spellings (house forms in use across the slate)

| Use | Not | Note |
|---|---|---|
| ख़बर, ख़ास, ख़ुद, ख़त्म, ख़ाली, ख़र्च, ख़ुशनवीस | खबर, खास, खुद, खत्म, खाली, खर्च, खुशनवीस | N1 |
| ग़लत, ग़ायब, ग़लती | गलत, गायब, गलती | N1 |
| फ़िल्म, फ़ुटेज, फ़ैन, फ़रवरी, फ़र्क, सिर्फ़, रफ़्तार, ऑफ़िशियल | फिल्म, फुटेज, फैन, फरवरी, सिर्फ, रफ्तार | N1 |
| ज़्यादा, ज़िंदा, आवाज़, हज़ार, रोज़, आज़ाद, जहाज़, अंग्रेज़ | ज्यादा, जिंदा, आवाज, हजार, रोज, आजाद | N1 |
| करीब, मुताबिक, कीमत, वक्त, बाकी, मुलाकात, मुकाबले | क़रीब, मुताबिक़, क़ीमत, वक़्त, बाक़ी | N2 [D3] |
| फिर | फ़िर | N3: फिर never takes a nukta |
| नर्डलॉजिक | नर्डलोजिक, नर्ड लॉजिक | ऑ for the "o" of *logic* |
| वीडियो (masculine: का वीडियो), सेकंड, मिनट, किलोमीटर, डिग्री, प्रतिशत (voice) / % (screen) | विडियो, सेकेंड, मिनिट | L1 |
| चाँद, पाँच, गाँव, आँख, हाँ, यहाँ, कहाँ, शुभकामनाएँ, अनुसूचियाँ | चांद, पांच, गांव, आंख, हां | C1 |
| संविधान, संक्रांति, सांकेतिक, पंचांग, मुंबई, अंतरिक्ष, हिंदी | संक्रान्ति, सान्केतिक, हिन्दी | C2 |
| ज़ंग (rust) | जंग (war) | different words; Mangal uses ज़ंग correctly, Love & War uses जंग correctly |
| रिपोर्ट्स के मुताबिक | रिपोर्ट के मुताबिक़, रिपोर्ट्स के अनुसार | Sandesh's attribution phrase, fixed wording |

## 3. Nukta

- **N1.** ज़ and फ़ always take the nukta in Urdu, Persian and English loans (ज़्यादा, फ़िल्म, फ़ुटेज, सिर्फ़). ख़ and ग़ also take it (ख़बर, ग़लत), which is what most of the slate already does.
- **N2 [D3].** क़ is written as plain क: करीब, मुताबिक, कीमत, वक्त. Reason: in what viewers see or hear, करीब appears 70 times in 18 scripts and मुताबिक 30 times in 7 (including the fixed phrase रिपोर्ट्स के मुताबिक), against 8 words with क़ in 6 scripts. Dropping क़ is the smallest change and keeps the attribution phrase as written.
- **N3.** No nukta where Hindi has none: फिर, फल, जल, जंग (war), इलाज, शक.
- **N4.** Voice text may drop or swap a nukta word when Part 1 says the clone fails on it. The subtitle keeps the screen spelling.

## 4. Anusvara (ं) and chandrabindu (ँ)

- **C1.** Chandrabindu for a nasal vowel when nothing sits above the line: चाँद, पाँच, गाँव, आँकड़े, पहुँचीं, उल्काएँ, जाएँगे. The whole slate already follows this.
- **C2.** Anusvara when a vowel sign sits above the line (में, नहीं, हैं, गईं, पाईं, लौटीं) and for the nasal before a consonant in Sanskrit-origin words (संविधान, संक्रांति, सांकेतिक, अंतरिक्ष). Prefer ं over the half-letter form: हिंदी, संबंध, not हिन्दी, सम्बन्ध.
- **C3.** Film titles follow the official Hindi poster. Check: Love & War writes सांवरिया; the usual Hindi title spelling is साँवरिया. Confirm against the poster before changing.

## 5. Honorifics and agreement

- **H1.** A woman named with respect takes the plural verb in every line after her name: कल्पना … गईं, पहुँचीं, थीं, लौटीं. Never mix गई and लौटीं on one plate.
- **H2.** One viewer register per reel: **आप** with बताइए, भेजिए, सोचिए, कीजिए [D2]. Never आप with हो (आप किसके साथ **हैं**), never आप in one sentence and बताओ / भेजो in the next.
- **H3.** Gender of common nouns: वीडियो, चाँद, ग्रह, सूरज are masculine (चार बड़े चाँद दिख सकते हैं); संक्रांति, रोशनी, धरती are feminine (संक्रांति रात में पड़ी).
- **H4.** Keep one noun through a thought: बच्ची … उस बच्ची तक, or बच्चे … उस बच्चे तक, not one then the other.

## 6. Numbers, dates and units

| Rule | Use | Not |
|---|---|---|
| NUM-1 Indian grouping | 1,47,600 · 1,45,000 · 49,95,889 | 147,600 · 4,995,889 |
| Big numbers with a scale word | ₹53 लाख करोड़, 148 करोड़, 450–460 करोड़ साल | 53,00,000 करोड़ |
| NUM-2 percent | 12%, 0.6% | 12 %, 0.6 % |
| NUM-3 rupee | ₹99, ₹0 | ₹ 99 |
| NUM-4 ranges | 220–250, 25–80 (en dash, no spaces) | 220-250, 220 - 250 |
| Financial year | 2026-27 (hyphen, the government's own form) | 2026–27 |
| NUM-5 digits | 0–9 on screen | ० १ २ (Devanagari digits) |
| Contested figures | always a range (Sandesh's rule) | one number |
| Approximate | करीब in sentences; `~` in chips. Use ≈ only after a glyph check, since Perihelion's fonts lack it | |
| Voice | every part in words: दो हज़ार आठ सौ पचासी; years as उन्नीस सौ इकहत्तर | digits in `B` |
| DATE-1 months | full name in sentences (3 जनवरी); abbreviations only in tight labels, always with a dot: जन. फ़र. मार्च अप्रै. मई जून जुला. अग. सित. अक्टू. नव. दिस. | जन (reads as "people"), जुल |
| NUM-7 time [D6] | सुबह 8:03 (IST), शाम 7:30 | 8:03 AM IST in a Hindi line |
| Metres | मीटर in words, m in a chip | मी (Kailash draft) |
| UNIT-1 units [D5] | subtitles in words (किलोमीटर, किलोमीटर प्रति सेकंड, घंटे, मिनट); chips and charts may use km, km/s, km/h, °, % | KM/H, 10h 19m, 365 d + 6 घं |

## 7. English loanwords and acronyms

- **L1.** Write loans the way a Hindi speaker says them, one spelling everywhere: लाइक, शेयर, सब्सक्राइब, कमेंट, रील, वीडियो, क्लिप, फ़ुटेज, ट्रेलर, फ़िल्म, बजट, इंजीनियरिंग, ऑफ़िशियल, रिलीज़, फ़ाइनल, कॉपी-पेस्ट. Use ऑ for the open "o" (डॉट, कॉलेज, ऑक्साइड, ऑफ़िशियल).
- **L2.** Acronyms stay Latin on screen (AI, UV, WPL, IST, VFX) and are said in Devanagari letters only when the voice needs it (वी एफ़ एक्स). A Hindi expansion can sit beside them: महिला प्रीमियर लीग (WPL), पराबैंगनी (UV).
- **L3 AI label.** One wording family across the slate: **AI दृश्य · सांकेतिक** as the base, with a second part only where needed (AI दृश्य · असली कलाकार नहीं; AI दृश्य · असली फ़ुटेज नहीं). Today the slate has five variants: AI क्लिप · सांकेतिक, AI दृश्य · …, प्रतीकात्मक AI दृश्य, AI वीडियो · सांकेतिक दृश्य. Prefer सांकेतिक over प्रतीकात्मक. [D9]

## 8. Names (as written on screen)

| Reel | Names |
|---|---|
| Brand | नर्डलॉजिक (Devanagari); `nerdlogic.co` (Latin) on screen |
| Golmaal 5 | गोलमाल 5, रोहित शेट्टी, अजय, अरशद, तुषार, श्रेयस, कुणाल, शरमन जोशी, अक्षय कुमार |
| Love & War | Love & War (Latin title on screen), संजय लीला भंसाली, रणबीर, आलिया, विक्की, गंगूबाई, साँवरिया (check C3), समर, करम, रोज़ी |
| Samvidhan | प्रेम बिहारी नारायण रायज़ादा, ख़ुशनवीस, नेहरू, शांतिनिकेतन |
| Kalpana | कल्पना चावला, करनाल, हरियाणा, चंडीगढ़, पंजाब इंजीनियरिंग कॉलेज, टेक्सास, आर्लिंगटन, कोलोराडो, पीएच.डी., कोलंबिया |
| Kumble | अनिल कुंबले, फ़िरोज़शाह कोटला, जिम लेकर, एजाज़ पटेल, महिला प्रीमियर लीग (WPL) |
| Azad | चंद्रशेखर आज़ाद, भाभरा, अल्फ़्रेड पार्क, प्रयागराज (तब इलाहाबाद) |
| Raman | सी. वी. रमन (screen), सी वी रमन (voice), रमन इफ़ेक्ट |
| Grahan | मौनी अमावस्या, सूतक, चिली, अर्जेंटीना, घाना, नाइजीरिया |
| Naagzilla | नागज़िला, इच्छाधारी, रसेल वाइपर, करैत, झाड़-फूँक |
| Sky reels | क्वाड्रैंटिड्स, गुरु (बृहस्पति), मकर संक्रांति, लोहड़ी, पोंगल, उत्तरायण |

Person names: initials take a dot and a space on screen (सी. वी. रमन), none in the voice. Places: the current official name first, the old name in brackets if the story needs it (प्रयागराज (तब इलाहाबाद)).

## 9. Science terms

| Use | Meaning | Note |
|---|---|---|
| धरती | Earth | default; पृथ्वी only in formal labels (Basant g5 uses पृथ्वी in the voice: fine, keep one per reel) |
| सूरज / सूर्य | Sun | सूरज in speech and subtitles; सूर्य in compounds and scripture (सूर्यास्त, सूर्य ग्रहण, सूर्य के सात घोड़े) |
| चाँद | Moon | masculine; चंद्रमा only in formal labels |
| कक्षा, झुकाव, ग्रह, धूमकेतु | orbit, tilt, planet, comet | |
| उल्का, उल्का वर्षा, उल्कापिंड, कण | meteor, meteor shower, meteorite, particle | उल्का-कण with a hyphen in labels |
| प्रकाश वर्ष | light year | two words, no hyphen |
| गुरुत्व | gravity (as used in EG03, EG05) | |
| दूरबीन / बाइनोक्युलर | telescope / binoculars | Basant writes बाइनोक्युलर; keep one spelling |
| अणु, तरंग | molecule, wave | |
| ग्रहण, सूतक, पंचांग, अधिक मास | eclipse, sutak, almanac, extra month | |
| बैक्टीरिया, वायरस, बैक्टीरियोफ़ेज (फ़ेज), कीटाणु | | EG10 |
| आयरन ऑक्साइड = ज़ंग | rust | nukta |

## 10. Brand and CTA [D1, D2]

| Layer | Recommended form |
|---|---|
| Voice | लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक को। |
| Subtitle | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co |
| Caption | लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co |
| Comment prompt | कमेंट में बताइए … उस दोस्त को भेजिए, जो … |

Never on screen: नर्डलॉजिक डॉट को (reads as the word को), nerdlogic.co को. Already-voiced January reels keep their voice; only their subtitles change.

## 11. Punctuation

- **PUN-1.** No space before ? ! । , : (दूरी / झुकाव?), one space after.
- **PUN-2.** A Hindi sentence ends with । (danda), not a full stop. Dots are kept for abbreviations (पीएच.डी., जन.) and initials (सी. वी.).
- **PUN-3.** Ellipsis is the single character … (बस एक शर्त…), not three dots.
- **PUN-4 [D7].** No em dash in subtitles or the CTA: use a comma, or a colon before the brand. Quadrantids has ten em dashes in its subtitles.
- **PUN-5.** Colon is `:`, never the visarga `ः`.
- **PUN-6.** The danda is `।`, never a pipe `|`.
- **PUN-7.** Chip separator is the middle dot `·` (Jan–Feb reels), not the bullet `•` (March drafts).
- Quotes: curly “ ” around quoted speech on screen. Hyphen in reduplicated and paired words: धीरे-धीरे, आमने-सामने, झाड़-फूँक, कॉपी-पेस्ट (subtitle and voice the same).

## 12. On-screen line breaks

- **LB-1.** A line does not start with a postposition, auxiliary or punctuation (का की के को में से ने तक है हैं था थी थे भी ही । ? ! , :). Move the break one word earlier. A stacked headline (रोहित शेट्टी / का पागलपन) is a deliberate exception only if the designer chose it.
- **LB-2.** Never split a number from its unit or scale word: ₹53 लाख करोड़, 41 km/s, 23.5°, 3 जनवरी.
- **Keep together on one card:** रिपोर्ट्स के मुताबिक, AI दृश्य · सांकेतिक, a person's full name, a film title, a sentence end. Subtitle chunking must not put रिपोर्ट्स के on one card and मुताबिक on the next (Golmaal 27–28.5 s).
- **Letter-spacing 0** on any Devanagari run. Spacing pulls the aksharas apart and the word gaps disappear (Quadrantids 11.6 s).
- **Marks above the line** (ै ौ ॉ ँ ं and reph) need top padding inside tight blocks, or they are clipped.
- **Never hyphenate** a Devanagari word across lines and never break inside a conjunct.
- A caveat chip stays on screen at least 2 s (Quadrantids caveat was 0.5 s).

## 13. Common-error pairs

| Wrong | Right | Why |
|---|---|---|
| अंतरिक्ष गई। लौटीं सिर्फ़ एक बार। | अंतरिक्ष गईं। लौटीं सिर्फ़ एक बार। | H1 |
| आप किसके साथ हो? | आप किसके साथ हैं? | H2 |
| आपको क्या लगता है? कमेंट में बताओ। | आपको क्या लगता है? कमेंट में बताइए। | H2 |
| 60 सेकंड की वीडियो | 60 सेकंड का वीडियो | H3 |
| उसकी चार बड़ी चाँद दिख सकती हैं | उसके चार बड़े चाँद दिख सकते हैं | H3 |
| संक्रांति … रात में पड़ा | संक्रांति … रात में पड़ी | H3 |
| लीप वर्ष में वापस लौटता है | लीप वर्ष में पीछे लौट आता है | doubled meaning |
| ऑस्ट्रेलिया के बीच पर | ऑस्ट्रेलिया के समुद्र तट पर | बीच also means "middle" |
| कि / की | "कि" joins a clause (कहा कि); "की" is possessive (धरती की उम्र) | |
| है / हैं | singular / plural or आप | |
| जंग / ज़ंग | war / rust | |
| जन / जन. | "people" / January (with dot) | DATE-1 |
| डॉट को / nerdlogic.co | | BR-1 |
| 147,600 / 1,47,600 | | NUM-1 |
| दूरी / झुकाव ? / दूरी / झुकाव? | | PUN-1 |
| बस एक शर्त... / बस एक शर्त… | | PUN-3 |
| रोज़ के ₹99 / उतना मिलता है? | आपको रोज़ ₹99 मिलते हैं? | a card must read whole on its own |

## 14. Decisions (all accepted by Sandesh, 20 Dec 2026)

| # | Question | Accepted | Options not taken |
|---|---|---|---|
| D1 | Brand in the voice and on screen | Voice नर्डलॉजिक; screen `nerdlogic.co`, no को after it | Voice नर्डलॉजिक डॉट सी ओ everywhere (+2 words; Samudra at 164 words would fail the 165 gate) |
| D2 | Viewer register and CTA verb | आप + बताइए / भेजिए / कीजिए | Keep तुम forms (बताओ / भेजो) with करो, dropping आप |
| D3 | Nukta on क | Plain क (करीब, मुताबिक, कीमत, वक्त) | Full nukta: about 100 edits (करीब 70 in 18 scripts, मुताबिक 30 in 7), including रिपोर्ट्स के मुताबिक़ |
| D4 | Kalpana | गईं, पाईं throughout | none recommended |
| D5 | Units in subtitles | Words (किलोमीटर) in subtitles; Latin symbols in chips | Latin symbols everywhere |
| D6 | Time in Hindi lines | सुबह 8:03 (IST) | 8:03 AM IST |
| D7 | Em dash in subtitles | none; comma or colon | allow — |
| D8 | Instagram handle on screen | one handle everywhere: @sandesh.explains (check the live profile at the next build) | @sandesh_explains, @sandeshexplains are both in use |
| D9 | AI disclosure label | AI दृश्य · सांकेतिक (+ असली कलाकार / फ़ुटेज नहीं where needed) | keep per-reel wording |
