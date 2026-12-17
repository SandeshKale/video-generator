# Text proof (site/index.html, cover.html, caption.md vs script.json) — nothing edited in site/ or cover.html

Checked: Devanagari spelling and matras, numerals, English strings, on-screen text vs `cap`, spoken `B` vs on-screen.

## No blocking errors. Findings (all minor, for the owner of site/ to decide)
1. site/index.html:369 — slip reads "के बीच" (label, above) then "220–250 पन्ने". In reading order that is "between 220–250 pages" with the postposition first; grammatical Hindi would be "220–250 पन्नों के बीच" or just "220–250 पन्ने". The agreed spec says "के बीच / 220–250 पन्ने", so left as specified; consider "220–250 पन्नों के बीच" if the layout allows. Voice (script.json g7 B) says "दो सौ बीस से ढाई सौ पन्ने"; `cap` says "220 से 250 पन्ने": all three are the same range, wording differs slightly (से vs en dash), acceptable.
2. Missing nukta, consistent with script.json (so not a mismatch, only a spelling nicety): "खुशनवीस" (site:275, :277; script.json g3 B/cap) is usually written "ख़ुशनवीस"; "खास" (script.json g2 B/cap, voiced) is usually "ख़ास". "आख़िरी" and "फ़ीस" do carry the nukta. Changing either needs script.json and the voice takes to stay in step, so leave unless the owner wants it.
3. site/index.html:324 — label "करीब" above the 1,45,000 counter; script.json g5 cap has "करीब 1,45,000 शब्द". Consistent.
4. site/index.html:355 "1,45,000 ÷ 182 दिन" and :357 "करीब 800 शब्द" match caption.md (÷ करीब 182 दिन, करीब 800 शब्द) and g6 cap. Consistent.
5. site/index.html:410 "6 महीने", ":800 शब्द" vs g9 cap "6 महीने रोज़ 800 शब्द": consistent.
6. site/index.html:375 "अनुच्छेद" counter (395 in g7 cap) and :377 "8 अनुसूचियाँ": the 8 schedules are on-screen only by design (script.md g7). Spelling correct.
7. site/index.html:128 tags "प्रतीकात्मक AI दृश्य", "AI दृश्य · असली किताब नहीं", "AI दृश्य · असली केस नहीं": spelling fine, match script.md.
8. site/index.html:446/475 "लाइक / शेयर / सब्सक्राइब" match g9 spoken words. End card "nerdlogic.co" (:513, g9 cap) correct; spoken "नर्डलॉजिक डॉट सी ओ" is a phonetic spelling, fine.
9. cover.html:3, :29 — "संविधान / हाथ से लिखा था!" = 4 words, matches caption.md Cover section. No typo.
10. caption.md — Hindi block uses "रायज़ादा", "आख़िरी", "फ़ीस" correctly; "करीब 1,45,000 शब्द" kept; page range appears only as "दो सौ बीस से ढाई सौ पन्ने" / "220–250" (first comment) and "roughly 220 to 250 pages" (English caption). No stray numerals or matra errors found.

Not found anywhere in caption.md: a weight, case gas, nib count, exact page count, signing date, chief guest.
