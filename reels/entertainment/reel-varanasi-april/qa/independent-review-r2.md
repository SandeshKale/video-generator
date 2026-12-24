# Independent review r2 — reel-varanasi-april/reel.mp4 (delivered file, 47.00 s, 1080x1920, 30 fps)
Reviewer did not build it. Frames extracted from the MP4 (31 frames: frame 0, group start +0.7 s / mid / end -0.15 s, end card; 12-up 360 px phone strip; safe zone x150-918 / y140-1536 and caption band y1344-1476 overlaid). Nobody has listened to this file; Voice capped at 7.

## Scores (8 = ship-ready)
| Axis | r1 | r2 | Why |
|---|---|---|---|
| Hook | 5 | 5 | Frame 0 is composed and voice starts at ~0.03 s, but the picture is a flat calendar + the same word "वाराणसी"; the question lands at 3.1-4.4 s over a static calendar. No live-action pull. |
| Story | 6 | 7 | Clear But/Therefore (official date -> August reports -> makers silent -> budget unknown -> poll). Weak spots: "बैल" spoken with no bull drawn; the ring counts 0->432 days (announcement-to-release span) in a "countdown" grammar, which reads as days remaining (real remaining on 24 Dec 2026 = 104). |
| Motion | 4 | 5 | Fixed vs r1: no static windows (frame diff min 1.14, median 2.0 at 6 fps). But all motion is UI cards, drifting dots and a ticker; nothing that a viewer would call cinematic. |
| Voice | 5 | 7 (cap) | Onset instant, pauses designed, coverage report ok; names/CTA brand unheard. Cap applied. |
| Mix | 6 | 6 | -13.9 LUFS, true peak -0.8 dBFS (notes say -2.0: that is the right channel only; L peak -0.84), LRA 4.2. Voice-over-rest median 27.4 dB / p10 22.9 / min 18.1 (qa/mix-stem-check.json; the older 33.6 figure in NOTES is pre-limiter). L/R correlation 0.966, side/mid -17.7 dB: still near-mono (earshot "nearly mono" not resolved). Low end: 60-120 Hz is ~14 dB under the 250-500 Hz peak band, 20-60 Hz ~25 dB under — thin but present. |
| Polish | 4 | 5 | Caption and label now render and sit in the band; most r1 collisions fixed. New/remaining layout faults below (month strip, timeline labels, ring over caption, trident dots through caption, hard-edged water band). |
| Realism | 2 | 2 | Everything is drawn and honestly labelled; no photoreal or live-action element. |

**Shippable: NO.** Blockers: Realism 2 / Motion 5 / Hook 5 (clips not generated), unheard voice, and the safe-zone faults still present.

## Verification of r1 defects on the delivered file
| r1 defect | r2 status |
|---|---|
| Captions and code-drawn label never rendered | FIXED. Caption present in the band during every speech frame sampled (31/31 incl. 0.0 s); label "कोड से बना चित्र · असली फ़िल्म-फ़ुटेज नहीं" present top-left in every frame until the last ~2 s of the end card (44.5 s no label, no caption: acceptable). Label box starts at x~150, inside the zone. Plain text, no pill. |
| Cast plate struck by ticker | FIXED. Ticker hidden in the cast scene (8.4-13 s). |
| Rings outside the safe zone | FIXED for the cast rings (x ~160-470). |
| Ring label colliding with ring | FIXED in the date scene (label plate sits below the ring). |
| Month strip outside safe zone | NOT FIXED. In the April->August scene (18.6-24.9 s) the strip spans x~40-1002 at 24.9 s and x~76-976 at 19.3 s; AUG tile and its right edge are beyond x918 and APR beyond x150 (visible on the 360 px strip as tiles touching the frame edges). |
| Stamp covering the "7" | FIXED. "NO OFFICIAL CHANGE" now covers only "WEDNESDAY"; the 7 is clear. |
| Bull label with no bull | PARTLY. Label now reads "त्रिशूल का प्रतीक · झलक, रिपोर्ट के मुताबिक़" (trident symbol, honest), but the voice says "उसमें एक बैल है, और उस पर त्रिशूल लिए हीरो" while only a trident is drawn; the label bar also cuts across the trident shaft. |
| Budget bars implying a ranking | MOSTLY FIXED. Three near-equal bars with "?" and "NO FIGURE STATED · SOURCES CONFLICT"; bar heights wobble by ~5-9 % (red is highest at 34.6 s, lowest at 32.8 s), so no stable ranking, but "equal height" is not literally true. |
| Frame-0 calendar clipped | FIXED. Calendar fully in frame, headline from t=0. |
| Mono mix, thin low end | NOT meaningfully fixed (correlation 0.966; see Mix). |

## Remaining defects with timestamps
### (a) Code-fixable now
1. 18.6-24.9 s: month strip outside safe zone (x~40-1002). Shrink/re-centre to x150-918 (5 tiles <= ~150 px each).
2. 5.4-8.4 s: timeline labels outside the zone: "Rajamouli announces" starts x~20-30, "30 JAN 2026" x~70, "7 APR 2027 / release date" ends x~988.
3. 8.4-12.8 s (g3): third (red) ring bottom at y~1400 sits inside the caption band; caption text is drawn over the ring (8.4-8.6 s and 12.6 s clearly). Move rings up/shrink 12 %.
4. 13.1-18.3 s (g4): trident shaft and the marigold step-dots run through the caption band y1344-1476, dots sit on the caption text ("को हैदराबाद" at 13.8 s, "त्रिशूल" at 18.1 s). Stop the shaft/dots above y1330.
5. 13.1-18.3 s: a lighter purple water rectangle with a hard bottom edge at y~1710 (visible on the phone strip, tiles 4-5).
6. 0-4.5 s: "वाराणसी" headline left edge at x~150 touches the zone line; ticker (y~1200-1260) touches the bottom of the "राजामौली की अगली फ़िल्म" chip. Ticker text is unreadable at phone size (~13 px) and its "DATE OFFICIAL" is unattributed; either enlarge, shorten, or drop it.
7. Ring semantics 5.4-8.4 s: add a label such as "432 days between announcement and release" or count down to 7 Apr from the post day; as drawn it reads as days remaining.
8. Poll 35.8-39.2 s: card B stays empty ~3.5 s while A shows its text; reveal B's text on its own word or show both texts early.
9. Date-plate (5.4-8.4 s) shows ghost text behind its translucent edges ("DA..TE" from the ticker); make the plate opaque.
10. End card 41-47 s: lower half (y~900-1340) is empty forest silhouette; add content or enlarge the logo block. Add a 1-line source credit if desired.
11. Mix: widen the stereo image (side/mid -17.7 dB now) and raise 60-120 Hz by ~4 dB; re-measure true peak from the final file (-0.8 dBTP, not -2.0 as the notes claim; keep <= -1.0).
12. NOTES.md corrections: peak figure; stem-check numbers (median 27.4 / min 18.1 after the re-mix, not 33.6 / 24.8); "month strip replaced by a timeline" is true only for the date scene.

### (b) Needs clips
- Realism 2 and the hook: all six slots in clip-prompts.md (e.g. ghat at night, a bull and trident silhouette, calendar on a desk) are still code-drawn. Without footage nothing here reads as a film reel; a Varanasi-ghat clip behind 0-4.5 s and the trident/bull shot for 13-18 s are the highest-value swaps. Any generated clip must be labelled AI and pass semantic QC; the current "code-drawn" label must then be updated.

### (c) Needs a human
- Listen to the whole track: वाराणसी (Whisper hears "वारान्सी"), राजामौली ("राजा मौली"), तारीख़ ("तारिक"), "नर्डलॉजिक डॉट सी ओ" (Whisper writes "nerdlogic.co"), plus the g5 "5 या 12 अगस्त" delivery and pacing (3.0-3.5 w/s, fast for Hindi on a phone).
- Re-open every source on the day of posting; the date story can change in hours.
- Decide whether a proxy cut with no footage should be posted at all (Realism/Motion/Hook below 8).

## Honesty and wording against the sources
- Nothing looks like real footage: label on every frame, honest trident-only symbol, "ILLUSTRATIVE"-style tags ("AS REPORTED", "REPORTED · अटकलें"). No budget figure appears. PASS.
- Date wording is attributed: "तारीख़ ख़ुद राजामौली ने बताई थी" (source: director's 30 Jan 2026 post, relayed by DT Next/Deccan Herald/IANS/Hans India; CLAIM.md admits the post itself was not opened — so on-screen "AS REPORTED" is the right hedge). August is "ट्रेड रिपोर्ट्स ... खिसक सकती है / अटकलें" with a red "REPORTED · अटकलें" tag: fair to THR India / Outlook / Pinkvilla ("may shift"), and it does not overstate the Sacnilk "reportedly locked 12 Aug" or Telugu360 "POSTPONED" posts. The "5 or 12 August" pair is correctly shown as unresolved (Siasat says 5, Sacnilk 12).
- Slightly generous: "ट्रेड रिपोर्ट्स" covers mainstream entertainment press (Pinkvilla, Outlook) as well as trade (Sacnilk); acceptable but "मीडिया रिपोर्ट्स" would be more exact. The CLAIM/sources-alt notes mention the counter-signal (Hans India: no postponement; official page: post-production in full swing, dubbing yet to begin) which the reel omits; not required, but the reel only presents the pro-delay side plus "makers silent".
- "मेकर्स ने बदलाव की कोई घोषणा नहीं की है" and the stamp "NO OFFICIAL CHANGE": hedged by the plate "आधिकारिक बदलाव की घोषणा नहीं" and the ticker "MAKERS: NO CHANGE ANNOUNCED", but it is a negative claim established from search-result-level reading only (CLAIM.md). The stamp wording alone ("NO OFFICIAL CHANGE") is firmer than the voice ("no announcement"): prefer "NOT ANNOUNCED". Re-check on posting day. "तारीख़ वही, जब तक वे ख़ुद न बदलें" is fair editorial framing.
- Ticker "DATE OFFICIAL" is unattributed on screen (the plate carries the attribution); low risk.
- Facts spot-checked: 7 Apr 2027 is a Wednesday (correct), 30 Jan 2026 -> 7 Apr 2027 = 432 days (ring ends on 432, correct; alt text in sources-alt.md says 432). "15 नवंबर 2025" appears on screen; the voice omits the year (fine). Hyderabad/Globe Trotter event is consistent with the source list.

## Typos / Devanagari
Compared every on-screen Devanagari string with script.json (captions for g1-g9, plates "तारीख़ ख़ुद राजामौली ने बताई", "पहली झलक · 15 नवंबर 2025", "त्रिशूल का प्रतीक · झलक, रिपोर्ट के मुताबिक़", "आधिकारिक बदलाव की घोषणा नहीं", "बजट: रिपोर्ट्स आपस में मेल नहीं खातीं", "पहले दिन देखोगे", "तारीख़ पक्की होने पर", "REPORTED · अटकलें"): no typos found. Plate "…ने बताई" drops the spoken "थी" (deliberate shortening). Cast names correct (प्रियंका चोपड़ा जोनस, पृथ्वीराज सुकुमारन). English strings: "Rajamouli announces" etc. fine.

## Audio numbers (ffmpeg on reel.mp4)
Integrated -13.9 LUFS; LRA 4.2 LU; true peak -0.8 dBFS (L -0.84, R -1.97 sample peak); L/R correlation 0.966; side/mid -17.7 dB; decodes clean (`-xerror`). Voice onset within the first 50 ms. Not auditioned.
