# FINAL-NOTES · reel-love-and-war

Text-side checklist, synced to the final `script.json` (17 Dec 2026). Counts were computed with Python on `caption.md` and `sources-alt.md`. Nothing here is posted.

## Computed counts

| Item | Result | Limit |
|---|---|---|
| Hashtags, Hindi Instagram caption | 5 (#LoveAndWar #SanjayLeelaBhansali #Bollywood #BollywoodNews #nerdlogic) | exactly 5 |
| Hashtags, English Instagram caption | 5 (same five) | exactly 5 |
| Hashtags, "Hashtags (top 5)" section | 5 (listed once, each with a one-line reason) | exactly 5 |
| Hashtags, Facebook caption / YouTube sheet / sources-alt.md | 0 | none |
| Distinct hashtags in the whole file | 5 | 5 |
| Facebook caption length | 202 characters (204 UTF-16 units) | under 250 |
| Cover alt text | 521 characters | 900 or fewer |
| Video alt text | 848 characters | 900 or fewer |
| Hindi Instagram caption / English Instagram caption | 854 / 1,032 characters (incl. headings and notes) | n/a |

## Ear-check list (every proper noun and number the voice says)

| Spoken | Group | Check |
|---|---|---|
| उन्नीस सौ इकहत्तर (1971) | g1 | "nineteen seventy-one", not "इकहत्तर सौ" or a year-like blur |
| वायु सेना | g2 | final wording (no "एयर फ़ोर्स") |
| समर (Samar) | g2, g9 | two syllables, "sa-mar" |
| करम (Karam) | g2, g9 | "ka-ram" |
| रोज़ी (Rosie / Rozy) | g2 | with the z sound; on screen "Rozy" |
| आमने-सामने भिड़ा दिया | g3 | final wording (no "खड़ा कर दिया") |
| रणबीर (Ranbir) | g4 | |
| आलिया (Alia) | g4 | |
| विक्की (Vicky) | g4 | |
| भंसाली (Bhansali) | g4, g9 | "bhan-saa-lee", three times |
| सांवरिया (Saawariya) | g4 | |
| गंगूबाई (Gangubai) | g4 | |
| तीन सौ पचास से चार सौ पच्चीस करोड़ (350 to 425 crore) | g6 | both numbers, with "रिपोर्ट्स के मुताबिक" before and "ऑफ़िशियल आँकड़ा नहीं दिया" after |
| इक्कीस जनवरी (21 January) | g7 | with "अब कल" before it |
| क्रिसमस, मार्च | g7 | |
| सिनेमा के पर्दे पर है, या दिलों के अंदर | g8 | final wording |
| लाइक, शेयर, सब्सक्राइब | g9 | |
| नर्डलॉजिक डॉट सी ओ (nerdlogic.co) | g9 | spoken over the end card; on screen "nerdlogic.co" |

Not auditioned by ear in this text pass.

## Known caveats

1. **"कल" / 20 Jan:** g7 says "कल". The film releases Thu 21 Jan 2027, so the reel is true only if published on **Wed 20 Jan 2027**. Any other day: change g7 and every "कल / tomorrow" in the captions.
2. **Budget is reported only:** every mention says "रिपोर्ट्स के मुताबिक" / "reportedly", gives the range ₹350-425 crore (never one figure) and says the makers have not confirmed an official figure (tier C in `sources-alt.md`). Direct Variety India and Bollywood Hungama URLs are not in the repo.
3. **Shot 14 swappable, re-roll pending:** `clips/loveandwar-shot14.mp4` (slot 9, rate .6, 0 to 1.7 s only) shows star-roundel planes that are wrong for a 1971 IAF story. Swap steps are in `SHOT14-SWAP.md`; the alt text ("distant planes above clouds") stays valid after a swap.
4. **AI imagery and voice:** every scene is AI-generated (no film or trailer footage, no real cast, no actor on a person in frame); the voice is an AI clone of the creator's voice. Disclosure is in every caption, on screen ("AI दृश्य · असली कलाकार नहीं") and in the platform labels (Instagram AI info; YouTube altered or synthetic content: Yes).
5. **Stale on-screen text to check (not edited here):** `qa/onscreen-text.txt` and the overlay in `site/index.html` (slot 17, "असली जंग / पर्दे पर, या दिलों में?") date from the earlier script. They differ from final g8 ("लेकिन असली लड़ाई, सिनेमा के पर्दे पर है, या दिलों के अंदर?") and the old g2/g3 captions ("एयर फ़ोर्स", "खड़ा कर दिया"). The captions follow `script.json`/`timing.js`, so check that the built MP4 shows the final strings, and decide whether to align the slot-17 plate.
6. **Trailer facts to re-verify on 20 Jan:** exact trailer dialogue wording (slot 18, on screen only), the aerial-combat glimpse, the Rozy vs Rosy spelling on the poster, and that "1971" is still the period the makers state.

## Fix round (22 Dec 2026)
- **Voice:** g2 re-voiced ("दोनों को एक ही लड़की से प्यार: रोज़ी।", 16 words, designed pauses 0.3 + 0.3 s) and g8 re-roll with longer designed pauses (0.4 + 0.35 s). Picker now also requires caption tokens / whole take <= 3.55. Coverage after the round: g1 1.0, g2 0.971, g3 1.0, g4 1.0, g5 0.975, g6 0.941, g7 1.0, g8 1.0, g9 0.97 (all inside 0.93-1.08). **Caveat that remains:** the raw take WAVs still run 3.9 (g2) and 3.7 (g8) caption tokens/s on file length because the designed pauses are inserted at assembly (not inside takes/*.wav). On the assembled voice (span + designed pauses) every group is <= 3.6. The model's own pace is ~4 words/s at speed 1.0 and was never sped up. "सांवरिया" is still heard as "सामर्या"/"Samaria" by Whisper (a respelled "साँवरिया" re-roll made no difference and was reverted): needs one human ear.
- **Captions:** highlight times now come from a DP alignment of caption tokens to the words Whisper heard (tools/make_timing.py), replacing the character-count spread (g6 "मेकर्स ने ऑफ़िशियल" moved from 34.6 s to ~35.3 s, matching the voice). Caption pages break at phrase boundaries (BRK table in site/index.html).
- **Hedges:** the "1971 की जंग" chip now carries "रिपोर्ट्स के मुताबिक", the "आसमान में जंग" chip carries "ट्रेलर की झलक"; the budget plate shows "₹ ··· करोड़" until the figure is spoken, then "अनुमानित, पक्का नहीं". The VOICE still says "1971 की जंग" and "आसमान में जंग" without a hedge (a re-voice of g1/g5 was not done: the hook take is the liked one): sources-alt.md keeps both as tier B.
- **Plates:** budget plate top 192, telegram top 196, question plate x400-930 so the standing man's head is clear; English eyebrows "THE REUNION"/"BUDGET" are now Hindi. Film scratches are off on the end card.
- **Mix:** loudnorm (which can switch to dynamic mode) is replaced by one constant gain + peak limiter (-2.2 dBTP); cut-grid taps/whooshes are skipped where they would sit on a spoken word; the first heartbeat under "दो" is removed; a speech-protection limiter keeps the bed 18 dB under the voice. In-script measure (250 ms windows inside spoken words, before the final limiter): voice over bed median 30.1 dB, p10 23.9, **min 13.0 dB** (47.19 s). **A subtraction check on the delivered mp4 (voice.wav fitted and removed) reads lower (median ~17, min ~7.6 at 47.4 s) because the final peak limiter trims the voice's loudest moments and that residual is counted as bed: it is a measurement artefact of the limiter, not the bed. Both numbers are listed; nothing was auditioned.**
- Delivered file: 1080x1920, 30 fps, 1800 frames, 60.00 s, stereo, -14.2 LUFS, -1.9 dBFS sample peak, 67 MB, decodes clean.
- **Not done / still open:** shot 14 re-roll (prompts in Drive "Love and War" and SHOT14-SWAP.md); voice hedges for "1971"/"आसमान में जंग"; film name never spoken (adding "Love & War" to the voice needs a re-voice of g1/g2); no human listen.
