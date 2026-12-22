# Golmaal 5 — Film Reel (nerdlogic.co, Hindi, 60 s)

Publish **Thu 7 Jan 2027**; film releases **Fri 8 Jan 2027**. Entertainment-first, pure story, zero maths. Build only: nothing posted.

## Facts ledger (re-checked 13 Dec 2026 against the brief's sources and fresh news searches)
| Claim on screen / in voice | Status | Source |
|---|---|---|
| Release 8 Jan 2027, cinemas | maker-announced | Rohit Shetty / Ajay Devgn posts, as reported by Bollywood Hungama, TOI, NDTV (see `src/brief-draft.md`) |
| Rohit Shetty comedy, started 2006 | fact | *Golmaal: Fun Unlimited*, 14 Jul 2006 |
| Ajay, Arshad, Tusshar, Shreyas, Kunal return | confirmed cast | Dec 2026 cast lists |
| Sharman Joshi back, Laxman in the first film, absent from the three sequels | confirmed | March 2026 announcement video, cast lists |
| "तीनों लक्ष्मण, पहली बार एक साथ" | follows from the cast: Sharman (2006), Shreyas (from *Returns*), Kunal (from *Golmaal 3*) | brief facts |
| Akshay Kumar joins | confirmed casting | Shetty, March 2026 |
| Akshay as comic villain | **reported only** — no longer voiced at all after 22 Dec; the voice says only that he is absent from the trailer | Variety India via NDTV, TOI, Moneycontrol, Outlook India |
| "कहानी अभी छुपी है" | makers keep storyline under wraps | brief |

Never voiced or shown: the character name reported on Wikipedia, Tripti Dimri casting, budget / advance booking / franchise-total figures, plot claims.

## Changes on 22 Dec 2026 (trailer fix; the 18 Dec trailer is out and Akshay Kumar is NOT in it)
Facts from the creator's brief of 22 Dec (official trailer, Rohit Shetty Productions, 18 Dec, https://www.youtube.com/watch?v=lb8FebGKTIg, 3:18): the title bills Ajay, Arshad, Tusshar, Kunal, Shreyas and Sharman; release 8 Jan 2027; Akshay Kumar is not in the title, poster or trailer scrub (only the #AkshayKumar hashtag in the description). Villain / comic-villain / "Bala Bhau" stay reported-only and are never voiced or captioned as fact. The one antagonist-type name in the trailer dialogue ("Mantra", about 1:45) is not attributed to Akshay and is not used.
- **g1** "और इस बार, क्या सामने है एक नया विलेन?" -> "और इस बार, चर्चा है एक रहस्यमयी एंट्री की।" (reported / mystery entry, no unconfirmed "new villain"). Slot-1 burst "नया विलेन?" -> "रहस्यमयी एंट्री?". The 0.85 per-take slow-down is removed: g1 is generated at speed 1.0.
- **g5** (was: "और गैंग के सामने इस बार, अक्षय कुमार। रिपोर्ट्स के मुताबिक, एक कॉमिक विलेन के रोल में।") -> "ट्रेलर आया, पर अक्षय कुमार उसमें दिखे ही नहीं। मेकर्स ने उन्हें छुपा रखा है।" Slot-10 card "गैंग के सामने / अक्षय कुमार" -> "ट्रेलर में नहीं दिखे / अक्षय कुमार"; slot-11 burst "रिपोर्ट्स के मुताबिक" -> "मेकर्स ने छुपा रखा", ticket "कॉमिक विलेन?" -> "ट्रेलर में नहीं!". Nothing says the trailer revealed his role.
- **g7** (was: "कल सिनेमाघरों में पता चलेगा, अक्षय दोस्त हैं, दुश्मन हैं, या सबसे बड़ा गोलमाल!") -> "ट्रेलर आ गया, अक्षय गायब! दोस्त, दुश्मन, या सबसे बड़ा गोलमाल?" (past tense, no "trailer is coming" wording). Slot-16 chip "कल से सिनेमाघरों में · JAN 08" -> "ट्रेलर आ गया / अक्षय गायब! · JAN 08". There was no literal "Trailer — 18 Dec" chip on this branch; this chip is the one that carried the stale "tomorrow" wording.
- **g8** open question reframed around the withheld Akshay: "...अक्षय गैंग को हरा पाएँगे?" -> "आपको क्या लगता है, अक्षय को ट्रेलर से क्यों छुपाया गया?" (slot-18 ticket "अक्षय को ट्रेलर से क्यों छुपाया?"); the rest of g8 (comment, send, like/share/subscribe, nerdlogic.co) is unchanged. The like/share/subscribe pills re-cue to the new word indices.
- **Review-driven page fixes (22 Dec, second pass):** honesty tag now on slot 2 and on all of slots 11-12 (34 px); the "अक्षय कुमार" name card moved below the placeholder man's face; overlays end 0.02 s before every cut (no ghosts); shot05 windows 0.7-3.2 s; end card fades in from 57.0 s so it holds about 2.6 s; AI label 34 px. Not done: tickets over some faces, dead bottom third, g2 3.64 words/s, pill lag.
- **Kept as they were** (voice takes untouched): g2 (8 जनवरी, 2006), g3 (gang + Sharman वापस), g4 (Sharman Laxman, three films missing), g6 (तीनों लक्ष्मण).
- **Extra changes beyond the brief:** slot 4 (car chaos) now uses the grounded window of shot05 (1.0-3.4 s) instead of 0.2-2.7 s where the car is airborne at the start, and slot 12 (mirrored) uses the same 1.0-3.4 s instead of 1.8-4.3 s, which ran into the tilt from 3.5 s; the unhedged slot-12 ticket "गैंग बनाम विलेन?" became "अक्षय कहाँ हैं?"; scene cuts are near-hard (0.05 s) instead of 0.14 s dissolves, which ghosted the previous ticket and face. Shot09 remains the generic placeholder with its on-screen tag; it is never captioned as Akshay's look.

## Script (spoken = shown, 158 words, OmniVoice speed 1.0)
See `script.json` (B = text sent to the voice, cap = caption). Numbers are spoken in words (पाँच, आठ, दो हज़ार छह) and shown as digits in captions; "nerdlogic.co" is spoken नर्डलॉजिक डॉट सी ओ.

## Shot list (24 × 2.5 s, all footage, overlays on top)
| # | time | clip @ offset | overlay |
|---|---|---|---|
| 1 | 0.0 | shot01 @0.0 (gang on one bike) | ticket "20 साल बाद, वही गैंग!" with marquee bulbs |
| 2 | 2.5 | shot09 @3.4, darkened (placeholder villain) | burst "रहस्यमयी एंट्री?" |
| 3 | 5.0 | shot02 @0.3 (old cinema) | ticket "गोलमाल 5", chip "8 जनवरी को रिलीज़" |
| 4 | 7.5 | shot20 @0.3 (audience) | ticket "रोहित शेट्टी · 2006 से" |
| 5 | 10.0 | shot05 @1.0 (car chaos, grounded window 1.0-3.4 s) | cast-list ticket, names light up as spoken |
| 6 | 12.5 | shot03 @0.3 (slapstick) | burst "पूरी गैंग फिर साथ!" |
| 7 | 15.0 | shot07 @0.0 (homecoming hug) | burst "बड़ी खबर!", ticket "शरमन जोशी वापस!" |
| 8 | 17.5 | shot15 @0.2 (jeep) | ticket "पहली गोलमाल · लक्ष्मण · 2006" |
| 9 | 20.0 | shot14 @0.2 (bungalow, no people) | timeline 2006 ● 2008 × 2010 × 2017 × 2027 ●, "तीन फ़िल्मों तक गायब" |
| 10 | 22.5 | shot07 @3.0 mirrored punch-in | ticket "20 साल बाद फिर गैंग में" |
| 11 | 25.0 | shot09 @0.3 (placeholder villain) | card "ट्रेलर में नहीं दिखे · अक्षय कुमार" + tag "प्रतीकात्मक AI दृश्य · असली लुक नहीं" |
| 12 | 27.5 | shot09 @2.9 mirrored punch-in | burst "मेकर्स ने छुपा रखा", ticket "ट्रेलर में नहीं!", same tag |
| 13 | 30.0 | shot05 @1.0 mirrored punch-in (grounded window) | ticket "अक्षय कहाँ हैं?" |
| 14 | 32.5 | shot12 @0.2 (three lookalikes) | ticket "गोलमाल के तीनों लक्ष्मण ×3", burst "पहली बार साथ" |
| 15 | 35.0 | shot17 @0.2 (dinner chaos) | burst "रोहित शेट्टी का पागलपन" |
| 16 | 37.5 | shot03 @3.0 mirrored | tickets "कहानी: छुपी", "हंगामा: पक्का" |
| 17 | 40.0 | shot20 @3.0 mirrored | ticket "ट्रेलर आ गया · अक्षय गायब! · JAN 08" |
| 18 | 42.5 | shot14 @3.0 push-in | tickets "दोस्त?", "दुश्मन?", "या गोलमाल?" |
| 19 | 45.0 | shot12 @3.0 mirrored | ticket "अक्षय को ट्रेलर से क्यों छुपाया?" |
| 20 | 47.5 | shot17 @3.0 mirrored | burst "कमेंट में बताओ" |
| 21 | 50.0 | shot15 @3.2 mirrored | ticket "दोस्त को भेजो · जो गोलमाल का फ़ैन है" |
| 22 | 52.5 | shot22 @0.0 (loop echo) | rubber stamp "8 जनवरी · GOLMAAL 5" |
| 23 | 55.0 | shot02 @3.0 mirrored | pills लाइक · शेयर · सब्सक्राइब light on their words |
| 24 | 57.5 | shot01 @0.2 blurred | end card: nerdlogic logo (site/nerdlogic-logo.jpg), nerdlogic.co, buttons |

shot01 and shot22 use only the first 2.5 s of the clip: from about 2.6 s the background shop signs (shot01) and the bike fairing (shot22) start to show gibberish glyphs. A persistent small label "AI दृश्य · असली कलाकार नहीं" sits top-left the whole reel; no person on screen is ever captioned as a cast member.

## Swapping the shot 09 placeholder after the 18 Dec trailer
The villain clip is a generic bald man in a black suit, never Akshay Kumar's real look. To swap: put the new clip at `clips/golmaal-shot09.mp4` (480×854 or larger, ≥6 s), delete `site/v/s09.webm`, run `tools/prep_clips.sh`, re-render. Slots 2, 11 and 12 pick it up from the `SHOTS` table at the top of `site/index.html` (offsets 3.4, 0.3, 2.9). If the new clip shows his real look, the "प्रतीकात्मक AI दृश्य · असली लुक नहीं" tag in slots 11–12 must stay true or be reworded.

## Build steps
1. `tools/prep_clips.sh` (24→30 fps, lanczos 1080×1920, VP9 for headless Chromium).
2. Voice: `python3 voice/build_voice.py 1.0` → `audio/voice.wav` + `audio/timeline.json`; `python3 voice/coverage_gate.py` (0.93–1.08); `python3 voice/pron_check.py`.
   Until the voice exists, `tools/est_timeline.py` writes a provisional `audio/timeline.json` so the page has word timings.
3. `python3 tools/make_timing.py` → `site/timing.js`.
4. `bun ../../../scripts/render.mjs site out/page.mp4` (60 fps capture).
5. `python3 tools/finish.py out/page.mp4 reel.mp4` (score + SFX, ducking, -14 LUFS, 30 fps, 60.00 s, faststart).
