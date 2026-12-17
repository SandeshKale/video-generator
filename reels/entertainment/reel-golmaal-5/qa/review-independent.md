# Independent review: Golmaal 5 reel (reel.mp4)

Method: contact sheets, 16 extra ffmpeg frames (frame 0, around the 2.5 s cut, 57.5/58.5/59.9 s, a frame 0.45 s before every cut at 450 px and at full size), a 10 fps frame-diff over all 24 slots, ebur128/ffprobe, text/caption scripts. Voice and Mix are scored from measurements only; I did not listen.

## Mandatory checks
1. Hook ticket at frame 0: PASS. Cream ticket "20 साल बाद, वही गैंग!" with ADMIT 05 stub and marquee bulbs is on frame 0; caption "बीस साल बाद, वही गैंग वापस" is on too.
2. End card: PASS. At 58.5 s the NERDLOGIC atom-in-chevrons ring, "NERDLOGIC.CO", tagline and the three buttons लाइक / शेयर / सब्सक्राइब are shown. No photo of a person.
3. Banned claims: PASS with one flag. No "Bala Bhau", Tripti Dimri, budget, advance booking or plot claims in the voice, on-screen text, script.json or caption.md. Akshay's role is voiced "रिपोर्ट्स के मुताबिक" and the other mentions are questions. Flag: the ticket "गैंग के सामने अक्षय कुमार" (26.5 s) sits on screen about 1.2 s before the "रिपोर्ट्स के मुताबिक" burst (27.7 s). "गैंग बनाम विलेन" (30.0 s) is unhedged.
4. AI label throughout: PASS. "AI दृश्य · असली कलाकार नहीं" is top-left in every frame I sampled, including the end card. It is tiny: about 7 px tall at 360 px wide.
5. Devanagari proofread: PASS. No wrong matras or typos in onscreen-text.txt, caption.md or the delivered frames; conjuncts (क्ष, ष्ट, र्ट, फ़, ज़) shape correctly. Nit: "छुपी" is colloquial, the standard form is "छिपी".
6. Caption: PASS. Exactly 5 hashtags. The Facebook caption is 220 characters including hashtags (limit 250). Alt text is 954 characters (limit 1000).
7. File specs: PASS. 1080x1920, 30 fps, 60.000 s, one h264 stream and one AAC stereo stream, 56.6 MB.
8. Contact-sheet check: PASS with nits. Nothing is inside the right x>918 or bottom y>1536 zones, and the caption band is y1362-1458. Slot 12: the pink "कॉमिक विलेन?" ticket covers the man's eyes and the small tag sits on his face. Slot 9: the yellow "2027" label is low contrast against the facade. Each cut is about a 0.2 s dissolve in which the old ticket and faces ghost over the new clip (double exposure).

## Scores
| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 is fully composed (ticket, bulbs, laughing gang, caption). The voice is audible from 0.0 s but soft (-33 dB at 0.0, -22 dB by 0.1 s), and Whisper puts the first word at -0.168 s, so the onset may be clipped. The promise "gang back after 20 years, new villain?" is clear. |
| Story/Clarity | 8 | Captions cover 100% of the voice and every ticket restates a fact, so it is recoverable muted: date, cast, Sharman's return, reported villain, question. Facts discipline is good. The unverified item is "तीनों लक्ष्मण, पहली बार साथ" (ledger-derived; I could not check it offline). Pairing real actor names with generic AI faces (slots 7, 8, 14) depends on the tiny label. |
| Motion | 8 | The frame-diff shows motion in every slot and 24 cuts at 2.5 s. The weakest are slot 23 (empty cinema, diff 2.9, pills only) and slots 2/3/11 (diff 3.5-4.7, slow push-ins and light beam). No frozen stills. |
| Voice (measured) | 6 | Coverage is 0.97-1.00 on all 8 takes (inside 0.93-1.08). Rate by Whisper spans: g1 18 words / ~4.7 s = 3.8-3.95 w/s, over the 3.6 cap (FAIL). g2 3.6 and g7 3.6 are at the cap. g3 3.25, g4 3.55, g5 3.5, g6 3.3, g8 3.3. g1 has a 0.65 s internal silence (above the 0.55 flow limit). The second-opinion pronunciation check is weak: g8 scored 83.5 (ratio 83.8, terms 87.5) and mangles the brand ("nurlogic"). "आठ" was heard as "आथ" and "रोहित" as "रोहिथ"/"रोहिच". |
| Mix (measured) | 7 | I measured -14.2 LUFS and -1.5 dBTP (mix-report says -14.1 / -2.0). Voice over rest: median 24.7 dB, p10 19.1, min 12.5. The minimum is just under the 13 dB target and the median is well over 19. Not auditioned. |
| Polish | 7 | The typography is clean and the safe zones hold. The deductions are the double-exposed dissolves, the tag and ticket on the villain's face in slot 12, the 12-24 px tags that are unreadable at phone size, the dead dark band y>1536 (about 25% of frame), and a top-heavy end card with the lower 45% empty. |
| Realism | 7 | The faces, hands, crowd shots and shadows are plausible and the glyph garbling is kept out of the 2.5 s windows. The look is smooth and painterly rather than ultrarealistic. Slot 13 has a car tilted about 40° mid-air; slot 22 shows over-wide open mouths. The AI disclosure is present, and the shot09 villain is tagged "प्रतीकात्मक AI दृश्य · असली लुक नहीं", but at about 12 px it is small. |

## Verdict
Not shippable: Voice 6, Mix 7, Polish 7 and Realism 7 are below 8.

## Blockers per axis below 8
- Voice: g1 exceeds the 3.6 w/s cap. Shorten the g1 text (e.g. drop "क्या" / "और इस बार,") and re-take at speed 1.0 until it measures ≤3.6 w/s with no pause over 0.55 s; confirm the first word is not clipped. Respell the brand phonetically ("नर्ड लॉजिक डॉट सी ओ") and re-take g8.
- Mix: lift the minimum from 12.5 to ≥13 dB by ducking the music 1-2 dB more under g1 and the soft word endings.
- Polish: move the slot 11-12 tags and ticket off the man's face. Replace the dissolves with a sequential cut (out in the first half, in in the second). Enlarge the AI and villain tags to at least about 28 px. Fill or centre the end card.
- Realism: not fixable without new clips. Re-roll slot 13 as a car that stays grounded or does a small bump jump, and slot 22 with closed or mid-shout mouths. Optionally swap shot09 after the trailer.

## Residual risks
- A human must listen to g1 (onset and pace), g2 ("आठ", "रोहित"), g6 ("छुपी") and g8 (the brand name) and the whole mix.
- The 7 Jan publish date makes "कल" depend on the release staying 8 Jan; the villain report must be re-checked after the trailer.
- The "तीनों लक्ष्मण" fact has no first-hand source in the folder.
- The villain tag is legible only to careful viewers.
