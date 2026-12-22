# Scorecard · reel-love-and-war (independent review of the delivered reel.mp4)

Reviewer: independent (did not build). Reviewed `reel.mp4` (66,990,865 bytes), HEAD 8bca1674 at review time. Nothing was listened to: no human or model ear heard this reel. Voice and mix are judged from data only. Nothing was edited, committed, pushed or posted.

## Scorecard

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Voice starts at 0.00 s ("दो पायलट। एक लड़की।"), frame 0 is already a full, moving cabaret scene with two pilots' backs and the performer; the plate "दो पायलट। एक लड़की।" is in by 0.7 s; jet take-off at 2.5 s. Minus: plate is not on frame 0 itself, and the first 3 s are atmosphere, not a stake or number. |
| Script / Story | 7 | 0-15 s is clear cause->effect (friends, same girl, love vs friendship). 15-43 s turns into a news rundown: g4 is a 7.5 s name/trivia list, then budget, then postponements; no tension beat. Claims: "1971 की जंग" (g1, chip) and "आसमान में जंग" in the trailer (g5) are voiced as fact; the repo's own notes mark them tier B / "to verify" (one report calls the period unconfirmed; no outlet quoted for aerial combat). Budget is hedged correctly every time. "अब कल, इक्कीस जनवरी" is true only if posted 20 Jan 2027 (flagged in caption.md; fine as a known condition). Hindi reads grammatical; no errors found. |
| Motion | 8 | Frame-difference on the footage band (y 112-1506), per slot mean: all 24 slots 1.5-7.5; no frozen stretch (longest run of frames below 0.25 is 1 frame). Weakest: slot 9, 22.5-25.0 s (mean 1.54, 0.5 s-lag 6.2, shot 14 slowed to .6) and end card slot 23 (1.74). Cuts are 0.14 s cross-fades every 2.5 s, metronomic but clean; overlays animate. |
| Voice | 7 (unheard) | Coverage g1-g9 = 1.00, .946, 1.00, 1.00, .975, .941, 1.00, 1.00, .97 (all inside 0.93-1.08). Rate from timeline (script words / spoken span): g1 3.0, g2 3.5, g3 3.5, g4 3.5, g5 3.4, g6 3.60 (exactly at the 3.6 cap), g7 3.3, g8 3.4, g9 3.3 w/s. No inter-word gap over 0.54 s. Pronunciation (Whisper only, which is weak on Hindi names): Samar, Karam, Rosie/रोज़ी, Gangubai, भंसाली (Bhansali), 1971, तीन सौ पचास / चार सौ पच्चीस, इक्कीस जनवरी, क्रिसमस, मार्च, Samar/Karam all came back recognisably. **सांवरिया (Saawariya) came back as "सामर्या" in qa/coverage.json and "Samaria" in qa/pron_en.json: two independent passes, unresolved.** रणबीर came back "रण्भीर", भिड़ा "भिढा", दिल आया "दिलाया" (probably ASR noise). Voice sample rate 24 kHz source. Cannot confirm timbre, emphasis, whether "आप किसके साथ हो" lands as a question, or the name clarity without a listen. |
| Mix | 7 | ebur128: -14.2 LUFS, LRA 5.2, true peak -1.0 dBFS, no samples above 0.999, no 100 ms window below -48.8 dB. Stereo is essentially dual mono (L/R correlation 0.998). audio/mix-report.json: voice-over-rest median 23.9 dB, p10 16.9, **min 6.8 dB at 25.13 s**; 7 of 179 windows are below 13 dB (25.13, 43.26, 22.37, 21.97, 44.22, 22.25, 18.80). My own subtraction check (final minus scaled voice stem) agrees on the places: cut-grid SFX (tap + crisp whoosh every 2.5 s, plus the big windy whoosh at 22.45) land on word tails at ~22.1-22.5 s ("पहली भंसाली फ़िल्म"), ~34.7 s ("बीच है"), ~44.1 s ("लड़ाई"); voice-to-rest there is about 5-12 dB, under the repo's min >= 13 dB bar. The bed also drops to -48.8 dB at 4.5-4.7 s (an audible hole between g1 and g2). The median is fine; the minimum fails the repo floor. |
| Polish | 7 | Devanagari shaping is clean in every frame viewed (र्ट, ट्र, क्क, फ़, ज़, ऑ, आँ, ₹ all render; spellings match script.json; slot 17 plate matches final g8). Safe zone respected (label x150/y156, plates x150-930, caption pill y1344-1476). Issues: caption splits mid-phrase ("और बीच / में, 1971 की जंग", "दिल / आया"); English eyebrow "THE REUNION" in a Hindi reel; telegram header lines ("ट्रेलर डायलॉग · रिपोर्ट्स के मुताबिक", slot 18) are unreadable at phone size; "दोस्ती या प्यार?" gold text washes out over the helmet (slot 11, ~29.6 s); telegram strip touches the singer's head (slot 16) and the plate overlaps the standing man's head (slot 19, ~48-50 s); the budget plate has an empty gap for ~1.5 s while "बजट" waits for the number (slot 12); footage is a 480x854 source upscaled 2.25x and is visibly soft; thin vertical film-scratch runs through the end-card logo and text; the bottom 21 % of the frame is empty dark band (deliberate, IG UI zone, but reads dead). 2.8 s with no voice (22.55-25.3 s) on the weakest clip. |
| Realism | 6 with shot 14 / 7 without | AI faces and scenes hold together at phone size; no US roundels or legible insignia seen in the jet slots (1, 8) or slot 9; no morph seen inside the used windows. Weak spots: slot 9 (shot 14): tiny jet half-hidden by the AI label and reunion plate, thick black smoke trails in an X with curled ends and a plane that tilts, non-physical for contrails; the take-off jet (slots 1, 8) has odd anatomy (asymmetric gear, long pitot, flame from underside) at 480p-upscaled softness; laughing mouths in slot 2 distort; dancer (slots 5, 22) is mid-leap with feet barely grounded; jet slot 8 re-uses slot 1's clip mirrored. Cast is generic and not captioned as the actors; actor names sit in a caption pill directly above crowd faces in slot 6 (15-17.5 s), mild breach of "no actor name beside a visible person". |

Overall mean: 7.1 with shot 14 (8+7+8+7+7+7+6 = 50/7). Without shot 14 (slot 9 replaced by a clean clip): Realism 7, Polish 7 (the plate/label no longer fight a plane), Motion 8 (slot 9 diff rises), others unchanged: mean 7.3.

**Ship bar (every axis >= 8): NOT met. Five axes are below 8 even if shot 14 were clean.** Shot 14 is not the blocker; it moves Realism by about 1 point only.

## With vs without shot 14
- With (current): Hook 8, Story 7, Motion 8, Voice 7, Mix 7, Polish 7, Realism 6.
- Without (slot 9 clean, or `SHOT14_MODE='fallback'` repeat of the tram clip): Hook 8, Story 7, Motion 8, Voice 7, Mix 7, Polish 7, Realism 7.
- The fallback needs no new clip but repeats s05 (already in slots 4 and 7); a true re-roll helps more.

## Fixes for each axis under 8 (single most effective)
| Axis | Single most effective fix | Without new clips? |
|---|---|---|
| Story 7 | Cut g4's list to one beat and spend the freed 3-4 s on a stake/tension line (e.g. "दोस्ती या प्यार: दोनों में एक ही चुनना है"), hedge "1971" and the trailer glimpse as "रिपोर्ट्स के मुताबिक / ट्रेलर में"; requires re-voicing g4/g5. | Yes (script + voice only) |
| Voice 7 | Someone must listen once; regenerate g4 with a phonetic respelling of सांवरिया ("साँवरिया"/"सावरिया") and re-run `voice/pron_check.py`; keep g6 at <=3.6 w/s (it is exactly at 3.60). | Yes |
| Mix 7 | Move the grid SFX off voiced frames (mute tap/whoosh where a word is active; drop the 22.45 windy whoosh from .35 to ~.12), fill the 4.5-4.7 s bed hole, then re-check min >= 13 dB on voiced frames. | Yes |
| Polish 7 | Break captions at phrase boundaries, enlarge/replace the telegram header, add a scrim behind "दोस्ती या प्यार?", nudge the slot 16/19 plates off the heads, remove the film-scratch from the end card, drop the English "THE REUNION". | Yes |
| Realism 6 | Re-roll shot 14 (prompts in SHOT14-SWAP.md) and, if possible, re-roll s07 (take-off jet) at higher resolution. Partial without clips: fallback mode for slot 9 (+1) but softness remains. | Only partly |

## File-level gates
| Gate | Result | Evidence |
|---|---|---|
| 1080x1920 | PASS | ffprobe |
| 30 fps, 1800 frames | PASS | r_frame_rate 30/1, nb_frames 1800 |
| 60.00 s | PASS | video and audio both 60.000000 |
| Stereo AAC | PASS (dual mono in content) | 2 ch, 48 kHz; L/R corr 0.998 |
| -14 LUFS | PASS | -14.2 LUFS integrated; TP -1.0 dBFS |
| < 100 MB | PASS | 66,990,865 bytes (about 67 MB) |
| Nerdlogic atom-bracket logo end card | PASS | viewed 57.6/58.4/59.2/59.9 s; matches site/nerdlogic-logo.jpg (green atom between brackets on navy), not a personal photo |
| Handle @sandeshexplains, nerdlogic.co, like/share/subscribe | PASS | on end card (57.5-60 s) and in slot 21 (52.5-55 s) |
| Budget hedged every appearance | PASS | "रिपोर्ट्स के मुताबिक" in plate header (slots 12-14 and in the cross-fade into 15), caption words and voice; "मेकर्स: ऑफ़िशियल आँकड़ा नहीं" present; range, never one figure |
| Motion every slot | PASS | see Motion row |
| Safe zone | PASS | label and plates inside x150-930, y>=150; captions y1344-1476; end card handle at y~1265 |
| cover.png exists, <= 5 words, not overflow | PASS | 1080x1920; "1971" + "दो पायलट, एक लड़की" = 5 tokens; viewed; "1971" slightly overlaps the two caps but is readable; title and label stay inside the 3:4 centre crop (y 240-1680) |
| Hindi IG caption: exactly 5 hashtags | PASS | #LoveAndWar #SanjayLeelaBhansali #Bollywood #BollywoodNews #nerdlogic |
| English IG caption: exactly 5 hashtags | PASS | same five |
| Facebook caption < 250 chars incl. hashtags | PASS | 202 code points (204 UTF-16), 0 hashtags |
| Alt texts <= 1000 chars | PASS | cover 521, video 848 |
| Ear check / voice and mix auditioned | NOT DONE | nobody has listened |
| Repo mix floor (voice over rest min >= 13 dB) | FAIL | min 6.8 dB at 25.13 s; 7 windows below 13 |

## Blocking items (timestamped)
1. Mix: voice-over-rest below 13 dB at 25.13, 43.26, 22.37, 21.97, 44.22, 22.25, 18.8 s (cut-grid SFX on word tails); bed hole at 4.5-4.7 s.
2. Voice: सांवरिया (g4, ~18.2-18.5 s) heard as "सामर्या"/"Samaria" in two Whisper passes; whole voice unheard.
3. Realism: slot 9, 22.5-25.0 s, shot 14 (X smoke trails, tilting plane hidden under label and plate), plus soft 480p-upscaled footage generally.
4. Story: 15-43 s reads as a fact rundown; "1971" and the aerial-combat trailer line are voiced unhedged against tier B / unverified notes.
5. Polish items listed above (caption breaks, unreadable telegram header, slot 11/16/19 overlays).

## Could not verify
- Any audio quality: timbre, clarity of names, whether "आप किसके साथ हो" sounds like a question, music level feel, the 4.5-4.7 s hole as heard.
- True pronunciation of सांवरिया, भंसाली, रणबीर (Whisper spelling is not proof).
- Trailer content (aerial combat, dialogue wording), budget sources, release date (no network re-check); the "कल" claim depends on posting on 20 Jan 2027.
- Frames were sampled (24 slots x 3, 23 cut triplets, end card, frame 0), not every frame; mix-report numbers were re-derived only approximately (stem subtraction, since the final has processing on the voice).
