# Independent review r6: reel-love-and-war-pass-only/reel.mp4

Reviewer: independent, did not build the reel. Read `qa/independent-review-r5.md` first, then checked every claimed fix on the DELIVERED MP4 (1080x1920, 30 fps, 60.00 s, h264 + aac), not on source. Nothing was edited, rendered, committed or posted. Temporary frames: `/tmp/lw/rev6/`.

Method: 72 frames (3 per slot x 24 slots at a+0.3 s, mid, b-0.3 s, cut times from `site/index.html` `CUT`), plus 10 end-card frames (56.7 to 59.8 s), 1:1 crops (mouth at 40.4 s, label/tape at 40.4 s, chip at 49.9 s, buttons at 53.9 s, full frame at 22.7 s), a 360-px-wide phone strip of 9 moments, and audio measured with ffmpeg ebur128/astats and a numpy L/R and band analysis. **Nobody, including me, has listened to this reel. Audio statements are measurements only.**

## Scores (8 = ship-ready)

| Axis | r6 | Verdict |
|---|---|---|
| Hook (first 3 s) | 7 | Full picture at frame 0, film named at 0.04 s; still a title card, not a stake or a question |
| Story | 6 | Unchanged: clear premise in 15 s, then a cast list and a budget stop; payoff is only a question |
| Motion | 6 | Real AI motion plus animated cards, but five clips fill 20 slots and the sky/marquee/wire cards are still near-empty |
| Voice | 6 (hard cap 7) | Unheard. Names (सांवरिया, भंसाली) and the brand "नर्डलॉजिक डॉट सी ओ" were never auditioned by a person |
| Mix | 7 | -14.2 LUFS, -1.9 dBTP, voice over music min 20.6 dB per the builder's stem check; stereo only slightly wider; unheard |
| Polish | 7 | Most r5 defects fixed on the file; remaining: card on the singer's head, buttons over her hairline, a slip crossing the AI label, three weak cards |
| Realism | 5 | Unchanged: 480p source upscaled, glossy/waxy AI faces, soft brocade, floating cloth shapes |

**Verdict: NOT shippable by the "all axes >= 8" bar. Polish and Mix moved up; Realism and Story are the blockers and cannot be fixed in code.** Honesty items (AI label, budget hedge) pass.

## 1. Verification of the builder's claims on the delivered file

| Claim | Result on the MP4 |
|---|---|
| Streak glow removed from faces | **FIXED.** 1:1 crop at 40.4 s (the r5 melted-mouth frame): mouth is clean, no grey ghost, no horizontal line. Faces in slots 3, 5, 13, 16, 21 show no haze band. |
| Comment chip moved off a head | **FIXED.** At 49.5 to 50.2 s the chip `कमेंट में बताओ` sits at the lower left of the bed, beside the pilot's chest, not on his head or temple. (It still duplicates the caption `कमेंट में बताओ।`.) |
| Reunion card lowered so the singer is visible | **PARTLY.** Card now sits at y about 290 to 670 in slot 9. At 22.7 s (frame viewed full size) the card **still covers the singer's head and shoulders**: only her body and mic stand show under it, which reads as a headless figure. Her face clears the card by about 23.5 to 23.8 s as the clip pulls back. So about 1.1 s of decapitated singer remains (22.4 to about 23.6 s). |
| "1971" hedged (kicker/tag removed, counter starts 1960) | **MOSTLY FIXED.** Hook plate no longer shows a `1971` kicker; the `TELEGRAM · 1971` tag is now `TELEGRAM` (10.5 to 12.9 s shows `जान से बढ़कर दोस्ती` with no year); counter starts at 1960 (frame at 2.2 s shows 1965, then 1971). The chip `1971 की जंग / रिपोर्ट्स के मुताबिक` is on from 1.9 s. **Residual:** the big numeral `1971` is unhedged by itself, and the voice and the caption `और 1971 की जंग।` state it flat (`sources-alt.md` row 6 calls the period tier B). Needs a person to decide (see c.1). |
| Unverified trailer quote replaced by our own question | **FIXED.** 45.2 to 47.4 s now shows `TELEGRAM · सवाल / कौन सही: दोस्ती या प्यार?` (our question, no quotation marks, no attribution). But `दोस्ती या प्यार?` now appears **four times** (11.4 plate at 29.3 s, 29.9 s question plate, the 45.2 s slip, voice) which is a repetition problem, see 3. |
| Disclosure label 30 px | **FIXED.** 1:1 crop: label is legible, about 30 px, dark backing. At 360 px width it is readable (not a smudge). It is partly overlapped by the Telegram release slip at 40.0 to about 43.5 s (label sits on the slip's torn top edge; still readable). |
| Plates 768 px wide | **FIXED.** Reunion card, budget card, release plate right edges at about x = 918 (frame at 22.7 s: right edge 917). No safe-zone breach found on 72 frames. |
| Slot 14 swapped to another clip | **DONE but creates its own repeat.** 35.2 to 37.6 s is now s05 tram (budget card still up), after s02 and s22 in slot 13. The back-to-back duplicate s22 is gone. Tram now fills slots 4, 7, 8, 14, 20 (about 11 s), and slots 7 and 8 (17.9 to 22.4 s) are the same tram street back to back (mirrored, then tight crop): a near jump-cut on the same moment. |
| End card moved earlier to 56.6 s, hold about 3.4 s | **OVERSTATED.** Backdrop and logo are on from 56.6 s, but the card builds: URL appears at about 57.1 s, tagline and buttons at about 57.3 s, all three buttons fully lit at about 57.7 s. Complete card is visible about **2.3 s (57.7 to 60.0)**; URL alone about 2.9 s. This is just under the 2.5 s rule for a complete card. There is no voice after about 54.6 s, so the last 5 s are music only. |
| Stereo widened and a sub layer added | **SMALL CHANGE.** L/R correlation is 0.980 (was 1.00); side RMS is about 20 dB below mid overall (side/mid -20 to -25 dB between 80 Hz and 8 kHz), so still near-mono. Share of energy 20 to 60 Hz is -31.8 dB, 60 to 120 Hz -17.0 dB (low end exists now, but is modest). Unheard. |

## 2. Semantic clip QC and physics on the delivered frames

Slot-by-slot semantic read (what is actually on screen): 0 cabaret + two pilots from behind; 1 radar card; 2 two pilots at the table; 3 singer wide then flipped close-up; 4 tram street; 5 singer close-up (flipped); 6 marquee card; 7, 8 tram street; 9 cabaret; 10 convertible; 11 sky radar card; 12 injured pilot + visitor; 13 singer close-up then cabaret; 14 tram; 15 convertible; 16 singer close-up (flipped); 17 injured pilot; 18 telegraph card; 19 injured pilot; 20 tram; 21 cabaret then singer close-up; 22 cabaret; 23 blurred end backdrop.

Defects, with timestamps:

1. **Singer's head hidden by the reunion card, 22.4 to about 23.6 s (slot 9).** Described above. It is the one moment the viewer should see her.
2. **CTA buttons on the singer's hairline, 53.6 to 54.8 s (slot 21 close-up cut).** Crop at 53.9 s: the three buttons sit over the top of her hair and forehead line; eyes and mouth stay clear, so it reads as a hat of buttons rather than a covered face. In the earlier wide shot (52.2 to 53.6 s) they sit clear in the smoke. Minor, but a repeat of the r5 note.
3. **Floating hand, 11.5 to 12.9 s (slot 5).** A second open hand rises at the lower left edge of the close-up (mid frame) while the mic hand is at centre; in the last frame both hands are in front of the chest. Plausible as her free hand, soft and unclear; unchanged from r5, medium risk.
4. **Cloth shapes (slots 10 and 15, 26.3 to 27.4 s and 37.6 to 39.7 s):** the brown scarf is a flat ribbon trailing to the right while the hair rises. It now trails behind the apparent travel direction (the r5 reverse-scarf in slot 10 is no longer visible: the shot has a new window), but the ribbon is a single flat detached shape with no attachment at the collar. AI look, low severity.
5. **Face quality:** at 1:1 the singer's face is smooth/glossy with soft edges, brocade turns to mush, slight asymmetry around the nose and lip (crop at 40.4 s). Reads as AI, not photoreal. No warped mouth anymore.
6. **Repetition:** five clips fill 20 live slots; s22 cabaret about 7 uses, s02 singer 5, s05 tram 5 (11 s), s17 injured pilot 3, s15 convertible 2. After 30 s the same rooms return.
7. **Likeness/naming:** the singer is captioned `एक ही लड़की रोज़ी` (8.3 to 10.5 s) and then the cast (Alia etc.) is named at 22 to 25 s. The AI tag helps, and no real name is attached to the face; keep it that way. The release plate and CTA do not name anyone over a face. No stray text or logos in any clip; licence plates blank.
8. **Physics/contact:** no feet visible. The pilots from behind sit plausibly; standing visitor at the bed has no contact shadow (dark room). No gravity or direction defects found beyond item 4.

## 3. Proofreading and honesty

- **Devanagari strings:** checked every on-screen string against the frames and `script.json` captions: `AI दृश्य · असली कलाकार नहीं`, `दो पायलट। एक लड़की।`, `1971 की जंग / रिपोर्ट्स के मुताबिक`, `समर + करम / जिगरी दोस्त`, `एक ही लड़की / रोज़ी`, `TELEGRAM / जान से बढ़कर दोस्ती`, `आमने-सामने`, `पहली बार एक साथ / रणबीर आलिया विक्की`, `तीन कलाकार, एक फ़िल्म / भंसाली के साथ / रणबीर सांवरिया के बाद फिर / आलिया गंगूबाई के बाद / विक्की पहली भंसाली फ़िल्म`, `10 दिसंबर / ट्रेलर आ चुका है`, `आसमान में जंग / ट्रेलर की झलक`, `दोस्ती या प्यार?`, `बजट / रिपोर्ट्स के मुताबिक / ₹350–425 करोड़ / अनुमानित, पक्का नहीं / मेकर्स: ऑफ़िशियल आँकड़ा नहीं`, `दो बार टली`, `TELEGRAM · RELEASE / क्रिसमस, मार्च (struck), 21 जनवरी`, `असली लड़ाई / सिनेमा के पर्दे पर, या दिलों के अंदर?`, `TELEGRAM · सवाल / कौन सही: दोस्ती या प्यार?`, `आप किसके साथ? / समर या करम`, `कमेंट में बताओ`, `TELEGRAM · URGENT / ये रील उसे भेजो / जो भंसाली की फ़िल्में मिस नहीं करता`, `सिनेमाघरों में / 21 जनवरी / LOVE & WAR`, `nerdlogic.co / फ़िल्म, विज्ञान और टेक की कहानियाँ / लाइक शेयर सब्सक्राइब`. **No typos, matra or nukta errors found.** Captions read as clean word-by-word highlights; at 360 px they are legible.
- **AI label:** on every frame including the end card.
- **Budget hedge: pass.** `₹350–425 करोड़` is always inside the card that carries `रिपोर्ट्स के मुताबिक` and `अनुमानित, पक्का नहीं`, plus `मेकर्स: ऑफ़िशियल आँकड़ा नहीं` from the second half of the card's run. Placeholder `₹ ··· करोड़` before the figure (31.9 s) is fine. The caption alone at 32.5 to 35 s ("बजट 350 से 425 करोड़") has no hedge word, but the hedged card is on screen at the same moment.
- **1971:** see table: card/kicker fixed, voice and big numeral not hedged.
- **"अब कल, 21 जनवरी" / "कल":** true only if posted on 20 Jan 2027 (today is 24 Dec 2026). Publish-day check.
- **Safe zone:** AI label y 150 to 215, plates right edge about 918, caption band clear in every frame, buttons inside x 150 to 918 and above y 1536. No collisions with the caption band found. The Telegram release slip and the AI label overlap (40.0 to about 43.5 s), but the label is drawn on top and stays readable.
- **Redundancy:** plate and caption repeat in slots 8 (cast card vs caption), 17 (plate vs caption at 45 s), 19 and 20. `दोस्ती या प्यार?` occurs on screen four times.

## 4. Story

- Hook: film name at 0 s, voice at 0.04 s ("लव एंड वॉर। दो पायलट। एक लड़की।"), the picture is full at frame 0. Strong as a title; not a question or a loss.
- But/therefore: g1 premise, g2 characters, g3 the only "but". 15 to 24 s is a cast list and reunion card (about a quarter of the voice), then a trailer teaser with no trailer, a budget stop, a delay beat, a question. No payoff; honest, but a news summary.
- Loop/CTA: the voice CTA runs to about 54.6 s; end card starts at 56.6 s so there is about 2 s of music-only bridge, which is better than r5 (2.6 s). The final frame is the end card (does not loop into the hook).

## 5. Audio (measurements only; unheard)

- `ffmpeg ebur128` on the delivered file: integrated -14.2 LUFS, LRA 4.3 LU, true peak -1.9 dBFS. Channel peaks -1.95 / -2.05 dBFS, RMS -17.69 dB both.
- L/R correlation 0.980; side RMS -37.6 dB vs mid -17.7 dB (almost mono). Energy shares (mid): 20 to 60 Hz -31.8 dB, 60 to 120 Hz -17.0 dB, 120 to 500 Hz -2.1 dB, 500 to 4 kHz -4.4 dB, above 4 kHz -23.9 dB (dull top, thin bottom for a "film trailer" feel). Level over time: 0 to 0.3 s -13.7 dB, 54 to 56.6 s -20.3 dB, last 0.5 s -38 dB (fades out).
- Voice over music + SFX: I did not re-measure stems (no stems available to me); `qa/mix-stem-check.json` (builder) reports 179 voiced windows, median 30.7 dB, p10 23.9, min 20.6 dB. Treat as the builder's number, not verified by me.
- Whisper evidence in `qa/pron_en.json` (not a pronunciation audit): g4 heard "Ranbir Samaria, Bhanchali", g9 heard "Bhansali" and "nerdlogic.co" correctly, g5 heard "camera ki roshni" for scripted "कैबरे की रोशनी" (caption says कैबरे). **Names and the brand are unheard by any human.** Voice is capped at 7 for that gate; 6 given the g4/g5 doubts.

## 6. Remaining defects

### (a) Fixable in code or mix, no new clips
1. **22.4 to about 23.6 s (slot 9):** card over the singer's head. Give the s22 slot an `oy` of about +200 to 240, or start the card 1 s later, or show it only after the camera has pulled back (about 23.6 s). Re-check at 22.7 s.
2. **53.6 to 54.8 s (slot 21 close-up):** buttons on her hairline. Move the button row up to y about 250 to 330 (above the head) or lower it below the chin, or drop the x-cut close-up scale from 1.5 to 1.3.
3. **40.0 to about 43.5 s (slots 16/17):** move the `TELEGRAM · RELEASE` slip down by about 40 px or move the AI label above it; the label must never share pixels with another element.
4. **End card:** build everything in by 57.2 s (URL at 56.8 s, buttons at 57.0 s) so the complete card holds at least 2.8 s; shorten the logo-only 0.5 s.
5. **Weak cards (still placeholders next to the AI shots):** slot 6 marquee (15.1 to 17.9 s, empty curtain middle), slot 11 sky radar (27.4 to 29.9 s, two dots), slot 18 wire (45.2 to 47.4 s, lower half empty). Add content that moves: contrails and two jet silhouettes, a pulsing contact ring, `LOVE & WAR` lit in the marquee middle, scrolling tape text. Make the slot 12 question plate opaque (29.9 s plate is translucent and hard to read).
6. **Redundancy:** drop one of plate/caption in slots 8, 17, 19, 20; show `दोस्ती या प्यार?` at most twice.
7. **Tram twice in a row (17.9 to 22.4 s):** swap slot 8 to s15 (0 to 4.4 s window) or s22.
8. **Mix:** widen the music/ambience further (side/mid about -12 dB), raise the 40 to 90 Hz bed under hits, and re-measure; give music a gentle lift in the last 3 s so the end card is not silent. Add a hit or whoosh on picture-only events (35.2 s, 50.2 s) as earshot flagged.
9. **Docs:** `sources-alt.md` section 2 still lists 12 clips; the semantic QC note must list the windows actually rendered.

### (b) Needs new clips
1. Higher-resolution sources (at least 720x1280) for faces; the 480p upscale is the main realism limit.
2. More variety: a second cabaret angle, a cockpit or sky shot to replace the radar cards, a hospital insert, a street/tram alternative so no clip appears more than 3 times.
3. A singer clip with a stable identity across 5 s (the current one drifts after about 3 s).

### (c) Needs a human
1. Listen to the voice: "सांवरिया", "भंसाली" (g4 vs g9), "कैबरे" (g5), the budget numbers in g6, "अब कल", and "नर्डलॉजिक डॉट सी ओ".
2. Decide whether to keep voice-stating "1971 की जंग" (a rephrase or hedge needs a new take) and whether `रोज़ी` as a face label is acceptable.
3. Publish-day checks: release date and "कल" only if posted on 20 Jan 2027, budget wording, release date still 21 Jan 2027.
