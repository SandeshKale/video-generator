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
