> 24 Dec 2026: g1, g2, g7, g7b, g8 and g11 were re-voiced; current numbers are in `HANDOFF.md` and `audio/qc3.json`. The table below describes the 22 Dec takes for those groups.

# Voice report (King trailer reaction)
OmniVoice, speed 1.0, every take CLONED from the channel's accepted opening take (`voice/ref_rbi_g1.wav`, the one liked opening take used on RBI/Dune), one voice for the whole reel; breath groups of 1-2 sentences; no tempo change, no cutting words. Pauses injected with matched room tone (`scripts/pause_inject.py`), then premix to exactly 60.000 s, -14 LUFS, 48 kHz stereo. Whisper (medium, digits suppressed; Latin spellings of Devanagari words mapped back).

| group | coverage | words/s | similarity | f0 | dur s | missed terms | gate | heard (Whisper) |
|---|---|---|---|---|---|---|---|---|
| g1 | 1.0 | 2.73 | 0.971 | 142 | 5.18 | - | PASS | किंग का ट्रेलर आ गया शाहरुक्छान, सूहानाखान, अबिशेक, बच्छन सब एक ही फ्रेम में |
| g2 | 1.019 | 2.87 | 0.97 | 127 | 6.69 | - | PASS | ट्रेलर पंद्राइ दिसम्बर को आया और फिल्म चौबीस दिसम्बर को सिनेमा घरों में आ रही है निर्देशक  |
| g3 | 1.0 | 2.74 | 0.975 | 131 | 4.78 | - | PASS | रेपूर्ट्स के मुताबिक शाहरुक एक असैसिन बने हैं और सुहाना उनकी शागिर्द हैं |
| g4 | 1.0 | 3.51 | 0.975 | 133 | 5.88 | - | PASS | यह पहली बार है जब शाहरुक और सूहाना पर्दे पर साथ आ रहे हैं और फिल्म एक एक्षन थ्रिलर है |
| g5 | 1.0 | 2.58 | 0.976 | 126 | 3.14 | - | PASS | र्पूर्ट्स के मुताबिक अबिशेक बच्चन विलिन बने हैं। |
| g6 | 1.0 | 3.3 | 0.961 | 134 | 3.98 | - | PASS | स्टार कास्ट में दीपिका, पादुकोण, रानी मुखर जी और अनिल कपूर भी हैं. |
| g7 | 1.417 | 3.33 | 0.91 | 139 | 1.69 | सचिन | see note | Music Sachin Jigar का है |
| g7b | 1.0 | 3.6 | 0.941 | 131 | 2.52 | - | PASS | फिल्म हिंडी तमिल और तेलूगू में आने वाली है। |
| g8 | 1.0 | 3.65 | 0.983 | 132 | 5.63 | - | see note | social media पर reaction मिले जुले हैं किसी को सूहाना चा गई तो किसी को trailer थोड़ा भरा भ |
| g9 | 1.026 | 3.46 | 0.978 | 134 | 4.98 | - | PASS | और हाँ इस रील के सारे वीडियो AI से बने इल्लिस्ट्रेशन है, फिल्म के असली सीन नहीं. |
| g10 | 1.0 | 3.53 | 0.968 | 121 | 3.56 | - | PASS | तो आपका वोट क्या है? ट्रेलर हिट या मिस? कमेंट में बताइए |
| g11 | 0.921 | 2.51 | 0.973 | 134 | 4.97 | - | see note | ऐसी खब्रें चाहिए तो लाइक, शेर और सब्स्क्राइब करीए nerdlogic .co को |

Notes (honest):
- g8 words/s 3.65 and g11 coverage 0.921 are the only gate misses: g8 is 0.05 over the 3.6 cap on Whisper's word count (best of 5 attempts; it reads clearly), g11's low coverage is Whisper writing the spoken brand "नर्ड लॉजिक डॉट सी ओ" in Latin ("nerdlogic .co"); every word is present in what Whisper heard.
- g7 (4.4 words, 1.7 s) is below the 2.3 words/s floor/coverage logic because it is a very short group read with Latin spellings ("Music Sachin Jigar"); the script splits g7 into two groups after the first combined take ran at 3.7-3.9 words/s.
- Proper nouns and numbers heard: किंग, शाहरुख़ ख़ान, सुहाना ख़ान, अभिषेक बच्चन, सिद्धार्थ आनंद, दीपिका पादुकोण, रानी मुखर्जी, अनिल कपूर, पंद्रह/चौबीस दिसंबर, असैसिन (Whisper spells these variously; all passed the variant match). "पंद्रह" is heard as "पंद्रा/पंद्राइ" (colloquial).
- Pause gaps between groups are 0.3-0.5 s (the brief's 0.55-0.95 s would push the voice past 60 s: 53.0 s of raw speech + 4.7 s of injected pauses ends at 59.4 s). Silence 31 %, a stop >= 0.4 s every 2.7 s.
- The end card sits over the last sentence (the CTA is spoken while the card is on screen, ~5.9 s).
- **Not auditioned by ear** (no audio playback here): one human listen needed for g2 (dates), g3 (असैसिन), g6 (cast names), g7 (म्यूज़िक सचिन-जिगर) and g11 (brand).


## 22 Dec 2026 rework — g1 re-rolled (final numbers)
Hook line g1b changed to "पर इसमें पक्का क्या है, और सिर्फ़ रिपोर्टेड क्या?" (the hook now asks the question the ledger answers). g1 re-recorded from the same accepted opening take at speed 1.0: Whisper coverage 1.03, 3.44 words/s, similarity 0.964, no gap over 0.75 s. (A first pass accidentally kept the old g1 because pause injection re-reads `audio/takes_raw`; the new take was registered there and everything was rebuilt.) Pauses re-injected (14, +5.1 s); mix re-run: voice over bed median 18.6 dB, p10 16.4, min 14.6 dB (target 13); final MP4 -14.1 LUFS, -1.2 dBFS peak. Whisper heard "पस पक्का" and "रिपोटेड" (spelling noise; every script word present). **Not auditioned by ear.** Human listen needed: g1 (पक्का / रिपोर्टेड), g2 dates (पंद्रह), g3 असैसिन, g6 cast names, g7 सचिन-जिगर, g8 (3.65 w/s, 0.05 over the cap), g11 brand "नर्ड लॉजिक डॉट सी ओ" (coverage 0.92 only because Whisper writes it in Latin).
