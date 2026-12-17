# Love & War · reel-love-and-war

Entertainment-first, pure story, zero maths. Publish **Wed 20 Jan 2027**, film releases **Thu 21 Jan 2027** (so the VO says "कल").
60.00 s, 1080×1920, 30 fps, stereo, -14 LUFS. Built in the repo's six-step order below.
Staged on 13 Dec 2026; the voice was built in the finishing session and the script table below is synced to the final `script.json` (`B` / `cap`) of 17 Dec 2026. Render, QA and scorecard: see `qa/` and HANDOFF.md.

## 1. Script

Voice text lives in `script.json` (`B` = what OmniVoice reads, `cap` = what the caption shows). Nine breath groups, about 150 words, speed 1.0. The end card (nerdlogic logo, nerdlogic.co, @sandeshexplains, LIKE / SHARE / SUBSCRIBE) closes the reel; g9 says "नर्डलॉजिक डॉट सी ओ" over it.

| Group | Slot window (s) | Voice (B) | Caption differs |
|---|---|---|---|
| g1 | 0.0–4.4 | दो पायलट। एक लड़की। और बीच में, उन्नीस सौ इकहत्तर की जंग। | 1971 |
| g2 | 4.6–10.4 | समर और करम, वायु सेना के जिगरी दोस्त। दोनों का दिल आया, एक ही लड़की पर: रोज़ी। | |
| g3 | 10.6–15.0 | दोस्ती जान से बढ़कर थी। पर प्यार ने दोनों को आमने-सामने भिड़ा दिया। | |
| g4 | 15.2–25.0 | रणबीर, आलिया और विक्की, पहली बार एक साथ। रणबीर सांवरिया के बाद फिर भंसाली के साथ, आलिया गंगूबाई के बाद, और विक्की की पहली भंसाली फ़िल्म। | |
| g5 | 25.2–30.9 | ट्रेलर में बस झलक है: कैबरे की रोशनी, आसमान में जंग, और एक सवाल। दोस्ती या प्यार? | |
| g6 | 31.1–38.2 | रिपोर्ट्स के मुताबिक, बजट तीन सौ पचास से चार सौ पच्चीस करोड़ के बीच है। मेकर्स ने ऑफ़िशियल आँकड़ा नहीं दिया। | 350 / 425 |
| g7 | 38.4–43.0 | फ़िल्म दो बार टली। पहले क्रिसमस, फिर मार्च, और अब कल, इक्कीस जनवरी! | 21 जनवरी |
| g8 | 43.2–46.4 | लेकिन असली लड़ाई, सिनेमा के पर्दे पर है, या दिलों के अंदर? | |
| g9 | 46.6–57.3 | आप किसके साथ हो, समर या करम? कमेंट में बताओ। ये रील उसे भेजो, जो भंसाली की फ़िल्में मिस नहीं करता। लाइक, शेयर, सब्सक्राइब। नर्डलॉजिक डॉट सी ओ। | nerdlogic.co |

Hook in the first second: "दो पायलट। एक लड़की।" over two pilots and the performer. Loop: slot 21 echoes the hook shot.

### Facts ledger (from src/brief-draft.md, checked there 12 Dec 2026)

| Claim on screen or in voice | Status | Source (brief) |
|---|---|---|
| Release Thu 21 Jan 2027 | Maker-announced | Bhansali Productions; ET, News18 |
| Trailer out 10 Dec 2026 | Confirmed | The Hindu, HR India |
| Samar (Ranbir), Karam (Vicky), Rozy (Alia); IAF pilots, best friends, both fall for Rozy | Trailer + trade reports | HR India, ET |
| 1971 war backdrop | Majority trade reporting; one report calls exact period unconfirmed | HR India, News18 |
| Ranbir back with Bhansali after Saawariya; Alia after Gangubai; Vicky's first Bhansali film; first time all three together | Trade reports | HR India |
| Budget ₹350–425 cr | **Reported only**, always "रिपोर्ट्स के मुताबिक"; makers gave no official figure | Variety India, Bollywood Hungama via Times Now, News18 |
| Postponed: Christmas 2025 → Mar 2026 → 21 Jan 2027 | Maker announcements | ET |
| Trailer dialogue "प्यार और जंग में सब जायज़ है… पर दोस्ती में नहीं" (on screen only, labelled "रिपोर्ट्स के मुताबिक") | Reported wording | brief |

Never voiced or shown: profit-share, non-theatrical recoveries, advance booking, runtime, who "wins" Rozy or any plot outcome, "sabse mehngi film".

## 2. Visual strategy

New identity for this reel, **"Deco Romance & War Telegram"** (no reuse of an earlier reel's look):
- Palette: oxblood #3A0A12, antique gold #D4A24C, ivory #F3E6CC, steel blue #7FA3B8, ink #140508.
- Components: art-deco plates (chamfered corners, gold shell, inner hairline rule), telegram paper strips with torn edges and a Special Elite header, thin gold-outline chips with diamond bullets, deco sunburst end card with rotating rays.
- Background, all driven by t: thin gold letterbox rules (y 112/122 and 1506/1516), anamorphic light streak, film grain, gate weave, vertical film scratches.
- Type: Rozha One (display), Martel 600/800 (chips and body), Bodoni Moda (Latin title "LOVE & WAR"), Special Elite (telegram headers, Latin only), Noto Sans Devanagari 700 (captions). Headlines 72 px or less, chips 36–44 px.
- Safe zones: overlays x 150–930, y 150–1480; caption pill y 1344–1476; persistent "AI दृश्य · असली कलाकार नहीं" label top-left.
- Footage in every slot; a cut every 2.5 s; every overlay moves (unfold, slide, rise, row reveals on spoken words).

### Shot list (24 × 2.5 s; `SHOTS` table at the top of site/index.html)

| Slot | Time (s) | Clip @ offset | Overlay |
|---|---|---|---|
| 0 | 0.0–2.5 | s01 @0.0 | Plate "1971" kicker: "दो पायलट। एक लड़की।" |
| 1 | 2.5–5.0 | s07 @0.0 | Title "LOVE & WAR" + chip "1971 की जंग" |
| 2 | 5.0–7.5 | s03 @0.2 | Chip "समर + करम · जिगरी दोस्त" |
| 3 | 7.5–10.0 | s02 @0.3 | Chip "एक ही लड़की · रोज़ी" |
| 4 | 10.0–12.5 | s05 @0.2 | Telegram "जान से बढ़कर दोस्ती" (g3 now ends "आमने-सामने भिड़ा दिया") |
| 5 | 12.5–15.0 | s12 @0.0 | Chip "आमने-सामने" |
| 6 | 15.0–17.5 | s20 @3.2 marquee punch-in | Plate "पहली बार एक साथ": रणबीर · आलिया · विक्की lit on the words |
| 7–9 | 17.5–25.0 | s05 @3.3 mirrored, s07 @0.15 mirrored, **s14 @0.0 rate .6 (swap slot)** | Reunion plate "भंसाली के साथ", three rows lit on the words |
| 10 | 25.0–27.5 | s15 @3.2 mirrored | Plate "10 दिसंबर": play motif + "ट्रेलर आ चुका है" |
| 11 | 27.5–30.0 | s09 @0.0 | Chip "आसमान में जंग", then "दोस्ती या प्यार?" (into slot 12) |
| 12–14 | 30.0–37.5 | s03 @3.2 mirrored, s01 @3.2, s22 @3.2 mirrored | Budget plate: "रिपोर्ट्स के मुताबिक" first, then "₹350–425 करोड़ · बजट", then "मेकर्स: ऑफ़िशियल आँकड़ा नहीं" |
| 15 | 37.5–40.0 | s15 @0.2 | Chip "दो बार टली" |
| 16 | 40.0–42.5 | s02 @3.2 mirrored | Telegram date journey: क्रिसमस (struck), मार्च (struck), 21 जनवरी |
| 17 | 42.5–45.0 | s17 @0.2 | Plate for g8: "असली लड़ाई · सिनेमा के पर्दे पर, या दिलों के अंदर?" (the built overlay in `site/index.html` still reads "पर्दे पर, या दिलों में?": align it) |
| 18 | 45.0–47.5 | s09 @0.0 mirrored punch-in | Telegram trailer dialogue (reported), then "आप किसके साथ? समर या करम" |
| 19 | 47.5–50.0 | s17 @3.3 mirrored | Question continues + chip "कमेंट में बताओ" |
| 20 | 50.0–52.5 | s20 @0.3 | Telegram "ये रील उसे भेजो · जो भंसाली की फ़िल्में मिस नहीं करता" |
| 21 | 52.5–55.0 | s22 @0.0 (loop echo) | लाइक · शेयर · सब्सक्राइब lit on the words |
| 22 | 55.0–57.5 | s12 @0.0 mirrored | Stamp "सिनेमाघरों में · 21 जनवरी · LOVE & WAR" |
| 23 | 57.5–60.0 | s01 @0.2 blurred | End card: nerdlogic profile logo in a deco sunburst, nerdlogic.co, tagline, buttons |

## 3. Character consistency

- Generic AI people only, no actor likeness. Samar, Karam and Rozy are never captioned on a person; actor names appear only on the marquee punch-in (slot 6) and the reunion plate over tram, jet and sky (slots 7–9), where no face is in frame. Eyes-on check required.
- The two pilots and the performer stay the same "types" across s01/s03/s09/s12/s17/s22 (olive flight suits, red or gold-green gown). The question card names characters, not people in frame.
- Persistent AI label top-left in every frame; cover carries the same label.

## 4. Ultra realism

- All footage is photoreal Grok video; overlays sit on top, never replace footage. Grade per slot (multiply tint), vignette, grain, gate weave. Clips upscaled 480×854 → 1080×1920 lanczos + light unsharp (tools/prep_clips.sh).
- No fake film frames, no posters, no logos. Trailer and budget are motion-graphic cards, clearly not footage.

## 5. Physics (clip windows)

From the frame-by-frame gate (qa/clip-gate.md). Every slot stays inside these windows, including the 0.14 s cross-fade tail:
- s07 0.0–2.8 s (jet morphs into a twin-tail jet with US-style star roundels from ~3.2 s).
- s09 0.0–2.6 s (helmet clip pops in ~2.8 s).
- s12 0.0–2.6 s (smoke appears from nowhere ~2.8 s).
- s14 0.0–1.7 s only, via rate .6 (planes tiny, roundels not legible). Re-roll pending.

## 6. QA

Done at staging: clip spec, hard-cut scan, eyes-on contact sheets, glyph coverage for every on-screen and caption string, Devanagari proofread, script syntax check. Not done (no browser, no voice models here): overlay-lint, pixel-safe, text-audit, motion gate, frame review, ear check, scorecard. See HANDOFF.md.
