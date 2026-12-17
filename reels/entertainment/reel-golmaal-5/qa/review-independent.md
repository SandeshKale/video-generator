# Independent review, round 2 — Golmaal 5 (reel.mp4)

Voice and Mix are scored from measurements only; nobody listened. Frames extracted to /tmp/review_gm2/.

## Scores
| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 has the "20 साल बाद, वही गैंग! ADMIT 05" ticket over five laughing friends, voice from 0.00 s, and a villain burst by 2.8 s. Whisper timing puts the first word at -0.168 s, so "बीस" may be slightly clipped; this needs a listen. |
| Story/Clarity | 8 | Readable with sound off; each slot's ticket matches its line, and the villain role is hedged or posed as a question. A "गैंग के सामने / अक्षय कुमार" name card sits unhedged for about 1.2 s (26.5-27.7 s) before the "रिपोर्ट्स के मुताबिक" burst. The "AI / symbolic" tag mitigates it. |
| Motion | 8 | A cut every 2.5 s plus ticket entrances and bulbs. The dissolve cuts (14.9, 27.4-27.6, 29.9 s) show about 40-60 % ghosting, which reads as double exposure rather than a clean cut. |
| Voice | 6 | Measured only. g1 is still above the 3.6 w/s cap: 18 words over 4.72 s (Whisper span) is about 3.8 w/s, 3.7 over the 4.84 s take. g2 and g7 sit at about 3.61. Coverage is 0.97-1.00 on all takes, so that gate passes. Forced-English Whisper hears "आथ जन्वरी" in g2, "golem" in g7 and "nurlogic" in g8. g8's own score is 83.5 with its heard text garbled ("शेर", "nurlogic .सी ओ"), so the closing brand read is the main pronunciation risk. |
| Mix | 8 | Measured only. I measured -14.2 LUFS integrated, -1.7 dBTP, LRA 5.7. The mix-report figures (voice over rest median 27.7 dB, p10 22.0, min 14.1) clear the 19 / 13 dB targets, but I did not re-measure them. Music masking cannot be judged without listening. |
| Polish | 7 | The AI label (30 px) is readable, the villain tag now sits on the chest, and the end card is centred, with the logo ring and the three buttons clear. Remaining: dissolve ghosting; the bottom third (about y 1450-1920) is an empty dark gradient on every frame; the tags are still small at 360 px; at 29.9 s the "कॉमिक विलेन?" ticket plus the "प्रतीकात्मक AI" tag land over the car shot mid-dissolve, with the bald man's ghost through the car and sticker. |
| Realism | 7 | Painterly, waxy AI faces and wide laughing mouths throughout. In slot 5 (about 10.5 s) the blue car is tilted about 35 degrees on a slope in dust, which is a physics/contact flag. Later car windows look grounded. Fixing this needs new clips. |

## Mandatory checks
| Check | Result |
|---|---|
| Frame 0 hook ticket | PASS |
| End card: nerdlogic atom logo ring + NERDLOGIC.CO + LIKE/SHARE/SUBSCRIBE, no personal photo | PASS (frames at 57.4, 57.6, 58.5, 59.8 s) |
| No stated-as-fact villain role | PASS with risk. Voice says only "रिपोर्ट्स के मुताबिक" or asks a question. No Bala Bhau, Tripti Dimri, budget, booking or plot. The name card above is the only unhedged moment. |
| AI label visible throughout | PASS (seen top-left in every sampled frame incl. the end card) |
| Devanagari proofread of onscreen-text.txt and caption.md | PASS. No matra errors found. Nit: "छुपी" is colloquial for "छिपी", kept to match the voice. The "? ?" in the onscreen-text dump is a ticket "?" tab, not a typo. "गैंग बनाम विलेन?" now has its question mark. |
| caption.md: exactly 5 hashtags, FB caption < 250 chars, alt text <= 1000 | PASS. Instagram caption has 5 tags; the Facebook caption counts 220 characters including hashtags; alt text counts 954. The YouTube description carries 3 tags, which is a separate field. |
| File specs | PASS. 1080x1920, 30 fps, 60.000 s, one H.264 stream plus one stereo AAC stream, 56.5 MB. |
| Safe zones / overlaps | Mostly PASS. Content and captions sit above y 1460 and inside x 150-918, and no overlaps on the sampled frames except the transient 29.9 s dissolve. The tag and ticket on the car shot are a polish issue, not a safe-zone breach. |

## Verdict
NOT SHIPPABLE. The bar is every axis >= 8; Voice 6, Polish 7 and Realism 7 are below it.

## Single biggest blocker per axis below 8
- **Voice:** g1 at about 3.7-3.8 w/s breaks the 3.6 cap, and there is no human audition. Fix: re-take g1 slower (per-take 0.8) and check the first word isn't clipped. Have a Hindi speaker hear g2 "आठ जनवरी", g7 "गोलमाल" and the closing "नर्डलॉजिक डॉट सी ओ".
- **Polish:** dissolve ghosting at the cuts (and the villain tag/ticket straddling a dissolve into the car shot). Fix: hard-cut or dip cuts, and keep the tag in the same slot as the villain image.
- **Realism:** the tilted car in slot 5 and the AI waxiness need regenerated clips. Re-roll prompt: "Ultrarealistic handheld street shot, blue hatchback and grey sedan drive side by side on a dusty Indian road, all four wheels on the ground, light bumps, no tilt, 6 seconds."

## Residual risks
- The villain name card over a generic bald man, even with its tag, is the most likely complaint.
- The release date and the villain report must be re-checked on 7 Jan.
- The Voice and Mix scores are unaudited.
