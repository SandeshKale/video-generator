# Independent review r5: reel-love-and-war-pass-only/reel.mp4

Reviewer: independent, did not make the reel, ignored every score in the repo. Method: 72 frames (3 per slot x 24 slots) plus 4 frames inside each drawn card type, 4 end-card frames, 1:1 crops of suspicious frames, a 360 px phone-width strip, the page source (`site/index.html`), `script.json`, `site/timing.js`, `qa/*` measurements. Nothing was edited, rendered, committed or posted. **Nobody (including me) has listened to this reel.** Audio statements below are measurements only.

## Scores (8 = ship-ready)

| Axis | Score | Verdict |
|---|---|---|
| Hook (first 3 s) | 7 | Strong picture, title-read rather than a hook |
| Story | 6 | Clear premise in 15 s, then a cast list and a budget stop; payoff is only a question |
| Motion | 6 | Real AI motion plus animated cards, but 5 clips reused 24 times and three cards are near-empty |
| Voice | 6 (hard cap 7) | Unheard. Names and the brand were never auditioned; Whisper evidence is mixed |
| Mix | 7 | Measured fine (-14.2 LUFS, -2.0 dBTP, voice over music min 20.6 dB); mono and thin; unheard |
| Polish | 6 | A haze artifact over faces, a chip on a face, a card over the singer, redundant text, end card hold is short, 24 px label |
| Realism | 5 | Clips are 480x854 upscaled 2.25x; glossy/waxy AI look; one mouth defect; scarf physics |

**Verdict: NOT shippable (needs all >= 8; none is). Closest to shippable after code-only fixes: Polish, Hook, Mix. Realism and Motion are capped by the five source clips.**

## 1. Semantic clip QC (what is on screen)

Footage actually used (count of uses in `SHOTS`): s22 cabaret from behind 8x (slots 0, 2, 9, 13b, 14, 21, 22, 23), s02 singer 6x (3, 3b, 5, 13, 16, 21b), s05 tram street 4x (4, 7, 8, 20), s17 injured pilot 3x (12, 17, 19), s15 convertible 2x (10, 15). Four drawn cards (1 war radar, 6 marquee, 11 sky radar, 18 telegraph tape).

Defects, with timestamps:

1. **40.2 to 40.6 s (slot 16, s02 mirrored): mouth smeared into a grey ghost.** Source clip frames at the same moment (src 1.2 to 1.4 s) are clean (checked on `clips/loveandwar-shot02.mp4` and `site/v/s02.webm`). The grey ghost is made by the page's own overlay: `drawStreak()` puts a horizontal anamorphic line plus a radial glow (`h`, r 26 px at 270 px canvas = about 100 px at 1080) on the face. At t = 40.4 it sits exactly on the mouth. The same bright horizontal line crosses the face in slot 3 (about 9 to 10 s) and slot 5 (about 14 s). So this is a code defect, not a clip defect. It reads as a melted mouth.
2. **10.2 to 12.9 s and 13.8 to 14.9 s (s02 close-ups, flipped): a second open hand drifts at the lower-left edge** (slot 5 mid and end frames). Countable fingers, soft. Not a clear extra-finger defect, but it is the weakest hand area in the cut. The QC note about the raised right-edge hand in the source matches (src 3.7 to 5.9 s). Slot 5 uses src 3.0 to 5.5 s, so that raised hand is in the reel, not just the source.
3. **26.3 to 27.4 s (slot 10, s15 mirrored) and 37.6 to 38.9 s (slot 15):** the brown scarf/jacket tail streams horizontally to the *front* of the car in the mirrored slot 10 (flat cloth shape, car nose at lower left), the opposite of trailing behind. Hair blows up, not back. Possible physics defect (momentum/wind direction inconsistent with the apparent travel direction). In slot 15 end (about 39.2 s) the scarf is a flat detached brown shape at the right. Medium confidence.
4. **Likeness risk (flag, not a fail):** the s02 close-up is a recognisable 1970s-glamour archetype with strong styling. It is labelled "रोज़ी" at 8.3 to 10.5 s, while Alia is named in the next breath group. The "AI दृश्य · असली कलाकार नहीं" tag helps, but it is only 24 px (see Polish). The same QC reviewer flagged "may resemble a real singer". I cannot name anyone and did not try to. Keep the rule: never put a person's name next to this face (the 49.9 s "समर या करम" plate sits over the injured-pilot pair; the 50.2 to 55 s CTA buttons sit above the singer's face, no names).
5. **Ultrarealism:** all five clips are 480x854 (confirmed by `semantic_qc.json`) and shown at 1080x1920. At 1:1 skin is glossy and over-smooth, hair is soft, brocade turns to mush in the 22.4 to 25 s and 32.4 to 35 s close-ups. It reads as AI, not photoreal. Best frames: s05 tram street (rain, lights) and s22 cabaret.
6. **Temporal morphing:** between 6 fps samples of the source (rows 3 to 4 of my contact sheet), the singer's face identity wanders (different jaw/nose between about 3 s and 5 s). Slot 16 (src 1.0 to 3.5 s) and slot 21b (2.0 to 3.4 s) mostly stay on one face; slot 5 (3.0 to 5.5 s) is the risky window. The `semantic_qc.json` note says "used windows: slot 3 (src 0.3-2.8) and slot 16 (src 3.2-5.7) clean", but the current shot list uses s02 at 0.3, 3.5, 3.0, 3.2, 1.0, 2.0. **The QC window statement does not match the shot list that was rendered.** The QC needs a re-run on the windows actually used.
7. Contact shadows/feet: no feet visible; the two pilots from behind sit plausibly in the seats; the standing man at the bed has no contact shadow with the floor (dark room, acceptable). No legible stray text or logos in any clip; the licence plate is blank. Good.
8. Repeated footage is itself a defect: slots 13b (s22 flipped, 33.8 to 35.2) and 14 (s22 flipped, 35.2 to 37.6) are the same shot back to back, so it reads as a jump cut to the same moment. The hook frame (s22) returns at 50.2 to 55 and in the end-card backdrop.

Rule check ("only clips that pass, no real likeness implied"): the five clips are the QC-passed ones; no re-roll footage appears. The rule is met on paper, but defect 1 shows a passing clip can still show a damaged face because of the page overlay.

## 2. Proofreading (every on-screen string as rendered)

Page strings (checked on frames): `AI दृश्य · असली कलाकार नहीं`; `1971` kicker; `LOVE & WAR`; `दो पायलट। एक लड़की।`; counter `1900 to 1971`; `1971 की जंग` / `रिपोर्ट्स के मुताबिक`; `समर + करम` / `जिगरी दोस्त`; `एक ही लड़की` / `रोज़ी`; `TELEGRAM · 1971` / `जान से बढ़कर दोस्ती`; `आमने-सामने`; `पहली बार एक साथ` / `रणबीर आलिया विक्की`; `तीन कलाकार, एक फ़िल्म` / `भंसाली के साथ` / `रणबीर सांवरिया के बाद फिर` / `आलिया गंगूबाई के बाद` / `विक्की पहली भंसाली फ़िल्म`; `10 दिसंबर` / `ट्रेलर आ चुका है`; `आसमान में जंग` / `ट्रेलर की झलक`; `दोस्ती या प्यार?`; `बजट` / `रिपोर्ट्स के मुताबिक` / `₹350–425 करोड़` / `अनुमानित, पक्का नहीं` / `मेकर्स: ऑफ़िशियल आँकड़ा नहीं`; `दो बार टली`; `TELEGRAM · RELEASE` / `क्रिसमस` `मार्च` (struck) `21 जनवरी`; `असली लड़ाई` / `सिनेमा के पर्दे पर, या दिलों के अंदर?`; `ट्रेलर डायलॉग · रिपोर्ट्स के मुताबिक` / `“प्यार और जंग में सब जायज़ है… पर दोस्ती में नहीं।”`; `आप किसके साथ?` / `समर या करम`; `कमेंट में बताओ`; `TELEGRAM · URGENT` / `ये रील उसे भेजो` / `जो भंसाली की फ़िल्में मिस नहीं करता`; `लाइक शेयर सब्सक्राइब`; `सिनेमाघरों में` / `21 जनवरी` / `LOVE & WAR`; end: `nerdlogic.co`, `फ़िल्म, विज्ञान और टेक की कहानियाँ`, `लाइक शेयर सब्सक्राइब`.

- **No spelling, matra or nukta errors found.** `रोज़ी`, `ऑफ़िशियल`, `फ़िल्म`, `ज़`, `आँकड़ा` all carry the right marks. Captions match `script.json` `cap` word for word (pages are hand-split, checked on every sheet).
- **Budget hedge: pass.** `₹350–425 करोड़` appears only inside the card that always shows `रिपोर्ट्स के मुताबिक` above it, plus `अनुमानित, पक्का नहीं`, plus (from about 35 s) `मेकर्स: ऑफ़िशियल आँकड़ा नहीं`. Voice and caption say "रिपोर्ट्स के मुताबिक ... मेकर्स ने ऑफ़िशियल आँकड़ा नहीं दिया". While the figure page is up, the caption alone ("बजट 350 से 425 करोड़", about 32.9 s) has no hedge word, but the hedged card is on screen at the same moment. The placeholder `₹ ··· करोड़` before the figure is a good touch. Note: the figure is a range from two outlets that disagree with each other (₹350 to 425 planned vs about ₹380 incl. marketing), already handled in `sources-alt.md`.
- **Unhedged "1971" repeats:** the hook plate kicker `1971` (0 to 2 s), the large `1971` numeral (1.9 to 4.6 s), `TELEGRAM · 1971` (10.5 to 12.9 s). Only the chip `1971 की जंग / रिपोर्ट्स के मुताबिक` (about 2.9 to 4.6 s) is hedged, and the voice says "उन्नीस सौ इकहत्तर की जंग" flat. `sources-alt.md` row 6 says the period is tier B and one report urges treating it as unconfirmed. **Under-hedged.** Fix: hedge the voice or put the "रिपोर्ट्स के मुताबिक" chip on from 0.3 s and drop the `1971` kicker and the "TELEGRAM · 1971" tag, which invent a period document the film is not shown to have.
- **Counter glitch:** the year counter runs `1900 to 1971`, so a viewer sees `1932` (at 2.2 s) and similar for about 1 s. Harmless, but it looks like a wrong year on a frozen frame.
- **Unverified quote:** the slot 18 telegraph tape (45.2 to 47.4 s, about 2.2 s) prints a "trailer dialogue" in quotation marks. `sources-alt.md` row 12 says the exact wording is "to verify" and the repo never re-checked it. It is not voiced, so a wrong word would be a wrong quote of a real film on screen. Verify or remove.
- **Date logic:** "अब कल, 21 जनवरी" is only true if posted on 20 Jan 2027 (today is 24 Dec 2026). Known publish-day check; if scheduled, fine.
- **Stale doc:** `sources-alt.md` section 2 still says "12 video clips"; this variant uses 5.

## 3. Story

- **Hook:** the first frame is already a full picture (two pilots from behind, singer in smoke, title plate) and the voice starts at 0.04 s with "लव एंड वॉर। दो पायलट। एक लड़की।". The film is named at 0 s. It is a tagline, not a question or a stake, but it is clear and pretty. 7.
- **But/therefore:** g1 premise, g2 characters, g3 "दोस्ती ... पर प्यार ने भिड़ा दिया" is the only real "but". After 15 s the reel becomes "and then": a 9 s cast and reunion list (15.3 to 24.4 s, 24 percent of the voice), a trailer teaser with no trailer footage, a 6 s budget beat that is the least visual and least emotional, a delay beat, then a question. There is no payoff beyond the question, and nothing is revealed about "who wins". Honest, but it is a news summary, not a story. 6.
- **Hedging:** the budget is hedged well. "1971 की जंग" is under-hedged (above). Plot is stated only as the trailer premise and never as outcome; "आमने-सामने भिड़ा दिया" is the makers' framing, fine.
- **Film named early:** yes (0 s) and again at 55 s.
- **Loop/CTA:** the voice CTA ("कमेंट में बताओ ... भेजो ... लाइक, शेयर, सब्सक्राइब। nerdlogic.co") runs 47.4 to 54.6 s, which is long (7 s) and partly a repeat of the slot 19 and 20 text cards. The end card arrives at 57.2 s, 2.6 s after the voice finished, so the brand and buttons are shown with no voice. The loop echo (s22 at start and at the end backdrop) works visually; the last frame is an end card, so it does not loop into the hook.
- **Pacing/grid repetition:** cuts are off-grid (1.9 to 3.5 s) and land on phrases, an improvement. But five clips for 24 slots means the viewer sees the same cabaret pilots 8 times and the same singer 6 times in 60 s, and the hospital pair three times. After 30 s it feels looped.

## 4. Polish

- **Safe zone:** AI label, plates and chips are in y 140 to 1536. **Plates and the CTA rows are `left:150px; width:780px`, so their right edge is x = 930, 12 px past the 918 limit** (reunion card, budget card, plate slot 22, buttons row slot 21, wire/telegram tapes at 170 to 910 are inside). Visible, not harmful.
- **Caption collisions:** caption band y 1344 to 1476 stays clear in every sheet frame; caption text is 44 px Hindi, readable at 360 px. No caption-content collisions found. **But the caption and a card often say the same thing twice** in two places (slot 17 plate `सिनेमा के पर्दे पर, या दिलों के अंदर?` vs caption at 45.2 s; slot 19 chip `कमेंट में बताओ` vs caption `कमेंट में बताओ।`; slot 20 telegram vs caption; slot 8 reunion card vs caption "आलिया गंगूबाई के बाद,"). That is clutter, not information.
- **Plate over content, line-box overlaps:**
  - **49.5 to 50.2 s (slot 19 end):** the chip `कमेंट में बताओ` (`left:600; top:590`) sits on the standing man's head and temple. Defect.
  - **22.4 to 25.2 s (slot 9):** the reunion card covers the singer's head and shoulders (see sheet 2, row 2 start frame). The only person the viewer is meant to look at is hidden for 2.8 s.
  - **31.0 to 31.4 s:** at the slot 12 to 13 handover the budget card starts unfolding (scaleY .2) over the question plate that is still fading, giving a ghost box with unreadable text on the hospital frame (mid frame, sheet 3 row 1).
  - Reunion card rows (`text 36 to 40 px`) have tight line boxes and the unlit rows at 12 percent opacity look like garbled text for the first 2 s.
  - The CTA buttons at 52.2 to 55 s sit right above the singer's hairline/forehead (touching in the end frame) and read as covering her face at phone size.
- **Phone width (360 px):** body text and captions are readable. The "AI दृश्य · असली कलाकार नहीं" label (24 px) is a smudge at 360 px; plate kickers (22 to 28 px), reunion-card right column and `रिपोर्ट्स के मुताबिक` (34 px) are small. The disclosure label is the one thing that must be legible; it is not.
- **Haze over faces:** the anamorphic streak crosses faces (slots 3, 5, 13a, 16, 21b) every few seconds; at 40.2 to 40.6 s it wrecks the mouth (see defect 1).
- **Drawn cards:**
  - Slot 1 war radar (4.6 to 7.0 s): decent, with sweep, dashed arcs and lit tracks; lower half empty.
  - Slot 6 marquee (15.1 to 17.9 s): bulb ring and spotlight cones are pleasant, but it is a big empty curtain with three names at the top, nothing in the middle for 2.8 s.
  - Slot 11 sky radar (27.4 to 29.9 s): two dots on a faint compass, nothing says "war in the sky"; the weakest frame of the reel (the question `दोस्ती या प्यार?` appears at 29.3 as a dark translucent plate that is hard to read).
  - Slot 18 telegraph tape (45.2 to 47.4 s): a generic stripe pattern behind a paper slip; bottom 60 percent empty.
  All four cards are legible but read as placeholders next to the AI shots.
- **End card (57 to 60 s):** nerdlogic atom logo (354 px ring), `nerdlogic.co`, `LIKE · SHARE · SUBSCRIBE` (Hindi), tagline, blurred backdrop, rays. Good brand look. **Hold is too short:** the card starts at 57.2 s, but the URL appears at about 57.6 to 58.0 s and the buttons at about 57.7 to 58.4 s, so the complete card is visible about 1.6 to 2.0 s, not "2.8 s". CLAUDE.md asks for at least 2.5 s. The lower 45 percent of the card is empty. The first frame of the card (57.5 s) is just the logo.
- **Scratch/grain/weave** are subtle; no bad flashes at cuts found on the 72 frames.

## 5. Audio (measurements only; unheard)

- `ffmpeg ebur128` on the delivered file: integrated -14.2 LUFS, LRA 4.5 LU, true peak -2.0 dBFS. Matches `qa/earshot/final-reel.txt`.
- `qa/mix-stem-check.json`: voice over music + SFX on 179 voiced 250 ms windows, median 30.7 dB, p10 23.9 dB, min 20.6 dB (at 13.79 s), comfortably above the 19 / 13 dB bar.
- Earshot: "launch-grade 92 percent, 0 critical, 0 major"; minors: realness 0.71 (uncertain, windows 32 to 36 s and 40 to 44 s lean synthesised), **almost mono** (side -32.6 dB vs mid; L/R correlation 1.00), thin bottom (sub share -38 dB), two visual events with no sound (35.23 s, 50.10 s).
- Voice evidence from `qa/pron_en.json` (Whisper translated/transcribed, it is not a pronunciation audit):
  - g6 budget line heard correctly ("350 to 425 crores", "makers did not give the official figures").
  - g9 heard "Bhansali's films", "Like, share, subscribe, nerdlogic.co": a good sign for the brand and Bhansali (as spoken in g9).
  - g4 heard "Ranbir Samaria, then Bhanchali" and "Alia after Gangubai and Vicky's first Bhanchali film": suggests "सांवरिया" may be spoken as "सामरिया" and "भंसाली" as "भंचाली" in g4, but the same word is heard correctly in g9. Mixed.
  - g5 heard "**camera ki roshni**" for the scripted "कैबरे की रोशनी". The word may be said as "कैमरे". On screen the caption says कैबरे. Needs a listen.
  - g3 heard "love made both of them fall in love face to face" and g8 heard "cover of the cinema" for "पर्दे": garbled English, may be only Whisper noise.
  - g7 "apkal" is "अब कल", fine.
- Names (Sanvariya, Bhansali, Ranbir, Alia, Vicky) and the closing "नर्डलॉजिक डॉट सी ओ" pronunciation are **unheard by any human**. Voice cannot score above 7 under that gate; with the "camera/कैबरे" doubt and the heard "Bhanchali" I give 6.
- Mix: -14.2 LUFS and the measured ratios are fine on paper; mono and a thin low end will sound small on a phone speaker. 7, unheard.

## 6. Prioritised fix list

### (a) Fixable in code, page or mix, no new clips

1. **Streak glow on faces** (`drawStreak`, site/index.html): remove the radial glow `h` and the horizontal line, or lower alpha to under .08 and keep both off the face band (skip slots 3, 5, 13a, 16, 21b, or gate by y). Check 40.0 to 40.8 s and about 9 to 10 s and 14 s on frames. This is the single most visible artifact.
2. **49.5 to 50.2 s chip over the standing man's head (slot 19):** move `chip('कमेंट में बताओ')` from `left:600; top:590` to `left:150; top:420` or delete it (the caption and plate already say it).
3. **22.4 to 25.2 s reunion card over the singer (slot 9):** give slot 9's s22 an `oy:+160` (as slot 13/14 use `oy:140` plus `dark:.18`) so the singer sits under the card, or shrink the card for slot 9 and show rows 2 to 3 only.
4. **31.0 to 31.4 s ghost box:** end the question plate earlier (`t2 = WS('g6',0) - .3`) or start the budget card `.15 s` after it ends; also fade the budget card in with opacity before scaleY so no squashed text shows.
5. **End card hold:** move `CUT[23]` from 57.2 to about 56.4 (or drop the slot 22 stamp to 1.4 s) and shorten the URL/buttons entrance (`t0+.2 / t0+.3`) so the complete card is visible at least 2.8 s. Show the URL at t0 (not t0+.35).
6. **Under-hedged 1971:** show the `रिपोर्ट्स के मुताबिक` chip from 0.3 s of slot 1 (it currently starts at about 2.9 s), delete the `1971` kicker in the hook plate and the `TELEGRAM · 1971` tag (relabel it `TELEGRAM`), start the counter at 1960 so no random year shows; (voice-side fix in (b)/(c)).
7. **Unverified quote (45.2 to 47.4 s):** open the trailer and confirm the exact line, or replace the slip with a non-quote card (for example `सवाल: दोस्ती या प्यार?`). Until verified, remove.
8. **Redundant text:** drop one of each pair (plate or caption) in slots 8, 17, 19, 20; use the freed space for a second element only if it carries new information.
9. **Disclosure label legibility:** `#ai` font 24 px to 30 to 32 px with a slightly opaque backing; check at 360 px.
10. **Safe-zone right edge:** all `width:780px` plates and rows at `left:150` to `width:768px`; re-run `tools/overlay-lint.mjs` and `tools/pixel-safe.mjs`.
11. **Repetition:** replace slot 14 (s22 flipped, a continuation of 13b) with s05 (tram, off about 4.0) or s15 (0 to 4.4 s window) so the budget card never sits on the same shot twice; vary crops for the third and fourth s22 uses; check the s02 windows actually used (slot 5 uses src 3.0 to 5.5 s, which holds the raised-hand frames) against the source, and re-run `tools/semantic_clip_qc.py` on those windows (the QC note refers to windows that are not in the rendered shot list).
12. **Weak cards (drawn in code):** slot 11: add contrails and two small jet silhouettes chasing along the arcs and a pulsing "contact" ring, and make the question plate opaque; slot 6: add a lit "LOVE & WAR" marquee text in the empty middle; slot 18: scroll the tape text across the card's lower half. These are code-only and raise Motion/Polish.
13. **Convertible scarf (slot 10, 26.3 to 27.4 s):** use the non-mirrored shot, or pick a window where the scarf is not horizontal; slot 15 window start about 0.2 to 1.6 s avoids the detached scarf.
14. **Mix (finish.py):** widen the music/ambience stereo, add a sub layer under the hits (earshot: sub share -38 dB), and put a whoosh or hit on 35.23 s and 50.10 s. Re-measure with `mix_stem_check.py` and earshot; keep voice over music min >= 13 dB.
15. **Doc:** update `sources-alt.md` (5 clips, not 12) and the semantic QC note to match the rendered windows.

### (b) Needs new clips (not in scope now)

1. Higher-resolution source (at least 720x1280, ideally 1080x1920) for the singer and for faces; the 480p upscale is the main realism limit.
2. New close-up and wide shots so no clip repeats more than 3 times (a second cabaret angle, a street/tram insert, a pilot's profile, a cockpit or sky shot to replace the radar card in slot 11, a hospital insert).
3. A stable face for the singer across the whole window (current clip drifts in identity after about 3 s).

### (c) Needs a human (not possible here)

1. Listen to the voice: "सांवरिया", "भंसाली" (g4 vs g9), "कैबरे" (Whisper heard "camera"), the numbers in g6, "अब कल", and the closing "नर्डलॉजिक डॉट सी ओ". Until then Voice stays at most 7 and the reel carries the "unheard" caveat.
2. Decide whether to say or soften "1971 की जंग" in the voice (a new take or a rephrase; code cannot fix the voice).
3. Re-check release date, budget wording, "Rozy/Rosy" and the 21 Jan "कल" on 20 Jan 2027.
