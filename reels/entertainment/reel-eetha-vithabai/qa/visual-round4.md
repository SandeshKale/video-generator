# Visual round 4 (16–17 Dec) — fixes for the round-3 review (Hook 7, Polish 7, Realism 7)

| Round-3 finding | Fix (site/index.html) |
|---|---|
| Hook: frame 0 dark, hooded faceless dancers; ticket repeated the caption words; ticket covered the close-up dancer's eyes | Opens on the bright s07 face close-up (top-origin scale 1.3, slow drift, brightness lift) with the eyes below the ticket; second beat is the blue-saree stage dancer (s22) on "पर क्यों?". Ticket text is now "एक ‘ना’ के पीछे की वजह?" (no longer the caption words); the "कहा जाता है" chip is in place from frame 0 |
| Tickets over faces (≈6.5 s ईथा ticket, ≈26 s house card) | g2 now shows the night-stage wide (s17) and a wide lavani frame (s01, ticket clear of the faces); the g6 house card is a single row of 44 px icons that stays above the dancer; the g10 slips, "?" and the end-card ring sit over person-free or empty areas |
| Teal ox horns 16.5–17.8 s | New grade-corrected clip `site/v/s03g.webm` (cyan/blue pulled toward warm neutral, re-encoded VP9) replaces the CSS saturate filter; cart is used only in g5 |
| Repeated clips (studio gate 3×, tanpura crowd 3×, unrelated devotee under "court", seated women under "दोनों की बात") | Re-cut: every use has a different window/flip/crop. g8 is a split screen with no people (family side = ghungroo feet in rose, makers' side = film camera in indigo) instead of the seated women; the court beat is the film camera at the studio gate (fits "release", no unrelated devotee); the tanpura crowd now appears for "भीड़ रुक गई" only; the end-card backdrop is the person-free studio shot |
| Dholki/ghungroo words over the wrong shot | Re-timed to the words: dholki drum on ढोलकी (19.8 s), ghungroo feet on घुँघरू (20.5 s), crowd on भीड़ |
| Chip at 11.3–12.9 s said "फ़िल्म में" over a "कहा जाता है" claim | Cast chips keep "फ़िल्म में" (cast names), then switch to the teal "कहा जाता है" chip on "तमाशा सम्राज्ञी" |
| "बड़े ऑफ़र ठुकराए" stamp pop-in overshoot to x≈121 | `transform-origin:0 50%` (as the 1962 stamp), so it grows rightwards |
| Gaps | The g8 ?-mark moved to x 745, y 930 / comment-send slips to y 1170 so nothing sits on the dispute faces |

**New clips needed?** None. Reuse of the 12 clips is unavoidable in 60 s, but no two uses now share window + crop + flip + grade. (If a director wants even more variety, the one worth re-rolling is a genuinely different *court/legal-process* shot; there is none in the 12 clips and the film camera is the nearest honest stand-in.)
