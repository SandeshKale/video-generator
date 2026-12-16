# Text audit, reel-quadrantids (reel.mp4 60.00 s)

Method: every drawn string in site/scenes.js compared with script.json / script.md / caption.md. 60 frames (fps=1, full size) plus 12-up contact sheets in /tmp/audit-text/ were viewed. About 14 full-size frames were read closely: hook, 80 dial, clock, window, radiant, 2003 EH1, 164x, Delhi to Mumbai, Moon, quiz and end card.

Verdict: NOT CLEAN. The end card shows the wrong handle, and the written CTA drops the "सी ओ". Everything else in Devanagari is spelled correctly.

## Defects

| # | Where | On screen / in file (wrong) | Should be | Severity |
|---|-------|-----------------------------|-----------|----------|
| 1 | End card, about 54.5 to 60 s (e.g. frame 57); site/scenes.js:227 | `@sandesh_explains` in 64 px serif, above `nerdlogic.co` | Handle must be `nerdlogic.co` only. Delete the `@sandesh_explains` line, or replace it with `nerdlogic.co`, and make the mono `nerdlogic.co` line the single handle. At present the old handle is the dominant text and the brand handle is secondary. | BLOCKER (brand rule) |
| 2 | caption.md "Alt text" paragraph | "...with the handle @sandesh_explains and Like, Share and Subscribe buttons." | "...with the handle nerdlogic.co ..." | Defect |
| 3 | script.md line 51, table row g10 | "end card (photo, @sandesh_explains, LIKE·SHARE·SUBSCRIBE)" | "end card (nerdlogic logo, nerdlogic.co, ...)" The "photo" wording is also stale, since the logo has replaced it. | Doc defect |
| 4 | Last caption chunk, about 56 to 59 s (s20 in script.json "cap", script.md g10) | `लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को।` | `नर्डलॉजिक डॉट सी ओ` (the brand rule is "nerd logic dot C O"). As written, "डॉट को" reads as the Hindi postposition "को", so the handle is not conveyed. The spoken take was generated from this same text, so the voice also needs checking. Whisper heard "डॉट को". Caption and voice must say the same thing, so fix both together. | Defect (CTA) |
| 5 | Radiant-height scene, about 21.5 to 24 s (frame 23 and the last frame of the scene); site/scenes.js:111 and the `bars` array | The right-hand bar label stays at `45°` while the footnote beneath says `ऊँचाई ≈ 17° → 27° → 46°` | The bar must settle at `46°` (`bars` array holds 46; the counter does not reach it before the scene ends at 22.5 to 24 s). Either let the count finish, or change the footnote. The ledger (script.md:78) says 46°. | Defect (number mismatch) |
| 6 | "Window" scene, about 17 s (frame 17, `sunt` and `sunm`, scenes.js:73-74) | Label `सूरज 7:14` is struck through by its own yellow triangle marker: the marker tip sits on the digits "7:14" | Move the label up about 20 px, or raise the marker. The text is legible but visibly collides. | Minor, overlap |
| 7 | Quadrantids title scene, 5 to 8 s (frame 6; scenes.js:38) | `(1922 की आधिकारिक सूची में नहीं, नाम रह गया)` is partly hidden by the meteor streak at 5 to 6 s, and it only appears fully at 8 s | Cosmetic: the line is correct and fully shown at 8 s. | Cosmetic |
| 8 | Caption chunking: s3 to s4 (frames 6 to 8) | Caption splits "ये हैं क्वाड्रैंटिड्स — साल की पहली / बड़ी उल्का" then the next chunk begins with the orphan "वर्षा।" | Allow "उल्का वर्षा।" on the same chunk, or chunk at the em dash. The words are correct; only the line breaking reads awkwardly. | Minor |

## Checked and correct (no change needed)

- **Hook and counters:** "नए साल की पहली बारिश — आसमान से।", the 80 dial, "हर 45 सेकंड में एक" and "तारे / घंटा · ZHR" are correct. "4 JAN · सोमवार" is right: 4 Jan 2027 is a Monday. Hook caption words match the voice.
- **Devanagari spelling:** क्वाड्रैंटिड्स, उल्का वर्षा, अँधेरे and आसमान (chandrabindu), साढ़े, पौने, रेडिएंट, बूटीज़ तारामंडल, सप्तऋषि, क्षुद्रग्रह, धूमकेतु, रफ़्तार, जहाज़, ज़्यादा and घड़ी. No nukta or conjunct errors found. The ड्र and ट्स conjuncts in the big title render correctly.
- **Numbers and units:** 41 km/s, ×3,600 s, 104,369 climbing to 147,600 km/h (the ledger gives 147,600; the Indian-grouping "1,47,600" appears only in caption.md prose, not on screen, which is fine). Also correct: 164×, 900 km/h, 1,150 km, 77 min (1,150 ÷ 900), "28 सेकंड", 12 km, 0.3 s, Everest 8.8 km, airliner ≈ 11 km and 12 %. "सीधे पैमाने पर जहाज़ की पट्टी = 0.6 %" is right (900 ÷ 147,600 ≈ 0.61 %). "≈ 48 सेकंड" is right (12 km ÷ 900 km/h ≈ 48 s).
- **Dates and times:** "खोज: 6 मार्च 2003", "1795 के तारामंडल से" and the 1922 note match the script.md ledger. 7:14 sunrise, 8:55 peak, the 3:30 → 5:45 window ("2 घंटे 15 मिनट") and the "सुबह 4 बजे" quiz line are all consistent.
- **Captions versus voice:** every caption chunk matches script.json s1 to s20 word for word. The spoken "दो हज़ार तीन ई एच वन" is shown as "2003 EH1" on screen, and "2003 EH₁" in the title.
- **Quiz scene:** the four rows, the "सुबह 4 बजे उठेंगे?" chip and "↗ दोस्त को टैग/भेजें" are correct.
- **"AI क्लिप · सांकेतिक" tags:** present on every generated-clip scene. The asteroid scene carries the "कलाकार की कल्पना · 2003 EH1 की तस्वीर नहीं" disclosure.
- **Safe zone:** all text lies inside x 150 to 918 and y 140 to 1536, with the captions around y 1320 to 1480. The top ruler sits at y 165 to 230. No truncated text was found.
- **End card logo:** shows the nerdlogic neon-lime atom-in-brackets mark in a round orange ring, not a personal photo. site/profile.jpg is the logo (git log 8a5472cf). Buttons LIKE · SHARE · SUBSCRIBE are present. site/profile_creator.jpg exists in site/ but is not referenced by scenes.js.
- **caption.md:** hashtags are exactly 5 and the Facebook caption is under 250 characters. The caption's own sign-off uses `nerdlogic.co`; only the alt-text paragraph still has the old handle (defect 2).

## Fix list (minimum to pass)

1. scenes.js:227: drop `@sandesh_explains`, keep `nerdlogic.co` as the handle line. Re-render the end-card slice only.
2. Change the CTA to "...नर्डलॉजिक डॉट सी ओ" in script.json s20, script.md g10 and the g10 caption. Re-record take g10, or accept the spoken take only if a listen confirms it already says "सी ओ".
3. Make bar 3 reach 46° (or change the footnote to 45°).
4. Fix the alt text in caption.md and the end-card note in script.md (the doc defects, 2 and 3).
