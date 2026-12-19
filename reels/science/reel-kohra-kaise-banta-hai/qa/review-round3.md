# Independent review, round 3: "कोहरे में कितना पानी?" (60 s, 1080x1920, Hindi)

Reviewer: independent, did not build it. **No human listened to this audio** (no playback here). Voice and Mix are scored only from `qa/coverage.json`, `qa/earshot-final.txt`, `qa/earshot-narration.txt` and `audio/mix-report.json`. Visuals: 6 contact sheets, ~30 frames extracted from reel.mp4 into /tmp (540x960 and 1080x1920), a 6 fps frame-difference pass, ffprobe. ffprobe: h264 1080x1920, 30 fps (not the 60 fps in the repo contract; unchanged since round 1), 60.000 s, AAC.

## Verdict: NOT SHIPPABLE (Voice 7, Mix 7, one mix blocker, one listen-gate blocker)

The picture side is now at the bar (all visual axes 8). The science framing and `caption.md` are consistent and contain no retracted claim. What stops shipping is audio: the measured min voice-over-rest is below target, music is still absent through the hook and two other spans, and nobody has heard the voice.

## Scores

| Axis | R1 | R2 | R3 | Note |
|---|---|---|---|---|
| Hook | 7 | 7 | **8** | buckets now fill and fog sweeps in over the first 2 s; IMD card present at 2.6 s |
| Story | 7 | 8 | **8** | caption.md fixed; video never states the ~300 m of the 50 L fog |
| Motion | 6 | 7 | **8** | no static stretch (min 1.5 s window diff 2.2, round 2 had 3 stretches at ~1.3); still no parallax |
| Voice (measured only) | 7 | 7 | **7** | coverage 14/14 pass; pace and realness not resolved; no human listen |
| Mix (measured only) | 7 | 7 | **7** | median 20.9 OK, min 8.4 < 13 target; music 58%, sync 42% |
| Polish | 6 | 7 | **8** | dead regions mostly filled, ruler gone, credits present; tiny text, logo not photo |
| Realism | 5 | 7 | **8** | honest labels, arithmetic correct, caption consistent |

## Physics and claim check (independent)
- 100 x 100 x 100 m = 1,000,000 m3; x 0.05 g/m3 = 50 kg = 50 L; 50/18 = 2.78 buckets ("तीन बाल्टी से भी कम" true); 0.05 mL / (pi/6 x 0.02^3 mm3) = 1.19e7 ("एक करोड़ से ज़्यादा" true).
- Kunkel extinction 144.7 x LWC^0.88 /km, V = 2.996 to 3.912 / ext: 0.05 g/m3 gives ~290 to 380 m; V = 50 m needs 0.37 to 0.50 g/m3 = 370 to 500 L (7 to 10x). caption.md states exactly this, labelled "हमारा अनुमान ... माप नहीं".
- Consistency: hook ("और पूरे खेत पर कोहरा"), g4 ("आम कोहरे में"), g12 ("दूर का कुछ साफ़ नहीं दिखता"), the on-screen note at ~50.5 to 52 s ("सबसे घने कोहरे (<50 मीटर) में इससे कई गुना ज़्यादा पानी · हमारा अनुमान · Kunkel (1984) संबंध से, माप नहीं"), caption.md (Hindi and English), script.md honesty frame, the YouTube sheet and the cover ("पूरा खेत 3 बाल्टी?") all agree. grep for "गायब", "50 मीटर आगे", "can't see 50 m" finds only a code comment in site/index.html:151 ("the whole field vanishes", not rendered) and the script.md revision note. **No retracted claim is in anything that gets posted.**
- Round-2 B1 (caption.md retracted claim): **FIXED** (now "इसलिए रोशनी बिखरती है और दूर की चीज़ें धुँधली दिखती हैं").

## Round 1 / Round 2 findings: status
| Finding | Status | Evidence |
|---|---|---|
| R1 B1 / R2 B1 water vs visibility, caption.md | FIXED | see above |
| R1 F1 invented 9 C chip | FIXED | frames 17.5 s, contact-2 |
| R1 F2 IMD card 1,000 m | PARTLY (MINOR) | chip "IMD 18.12.2025: रीडिंग 0 मीटर · गिनती प्रतीकात्मक" and "प्रतीकात्मक पैमाना" label added, but at 3.0 s the card says "IMD ... दृश्यता 1,000 मीटर" before the chip arrives (~3.2 s) |
| R1 F3 hero in bottom third, scene H | FIXED | f_24.5, f_27: diamond y ~540 to 1300, centred |
| R1 F4 diamond touching credit | FIXED | |
| R1 F5 / R2 dead blocks B, C, F | MOSTLY FIXED | scene B still has empty card interior (y ~740 to 890) and empty y 1100 to 1280; ladder now centred in contact-1 |
| R1 F6 photos too dark in calc scenes | PARTLY | Humayun's tomb scene (29.6 to 34 s) still a dark smear (contact-4); palm and temple read |
| R1 F7 / R2 scene E flat | FIXED | green ground with perspective grid lines; cloud still "descends" while radiation fog forms in place (MINOR, matches the voice "उतरा बादल") |
| R1 F8 arrows through chips | FIXED | contact-2 |
| R1 F9 / R2 F-C scene M ruler | FIXED (ruler removed, note box clear of credit; contact-6) |
| R1 F10 end-card tagline contrast | FIXED | off-white with shadow, f_59.9 |
| R1 F11 / R2 F-D empty cut frame 2.4 to 2.9 s | FIXED | f_2.6 shows the IMD card |
| R1 F12 counter vs "1 करोड़" | FIXED | contact-5: "1 करोड़+" at the word |
| R1 F13 credits and "संपादित" | FIXED | every credit line ends "संपादित"; names in caption.md first-comment list |
| R1 F14 eyebrow implies photo is that day | FIXED | "आगरा · फ़ोटो प्रतीकात्मक" |
| R2 F-A music presence (critical) | PARTLY | earshot verdict improved "needs work" to "close", 0 critical, 2 major; music 58% (target >= 62%); still none at 0 to 10, 15 to 25, 50 to 55 s |
| R2 F-B silent visual events | PARTLY | 1 event with no sound (43.8 s) instead of 4; sync 42% (< 45%) |
| R2 F-E onscreen-text.txt stale | FIXED (regenerated; contains the Kunkel note and the current strings) |
| R2 F-F human listen to voice spots | STILL OPEN (cannot be done here) |
| R1 N1 eyebrow dot on first glyph | FIXED | f_0.0, c.jpg: dot has a gap |
| R1 N2 30 vs 60 fps | STILL OPEN (MINOR) | ffprobe 30/1 |
| R1 N3 duplicated hook line | FIXED / acceptable | f_1.2: headline "3 बाल्टी पानी", sub-line replaced by the caption |
| R1 N4 ladder not to scale | STILL OPEN (MINOR) | contact-1/2: no "not to scale" note on the 1000 / 50-199 / <50 ladder |
| R1 N6 plain send card | UNCHANGED (MINOR) | rounded card on palm photo, held 52.6 to 55.4 s |
| R2 N-A g4 and g6 at ~4 words/s | STILL OPEN | g4 8 words in 1.86 s = 4.3 w/s; g6 18 words in 4.57 s = 3.9 w/s |
| R2 N-B "कई गुना" vs 7 to 10x | STILL OPEN (MINOR) | caption gives 370 to 500 L; the video says only "कई गुना" |
| R2 N-C video never states ~300 m for the 50 L fog | STILL OPEN (MINOR) | caption.md does ("लगभग 300 मीटर"); the reel does not |

## Findings below 9 (with timestamps and fixes)

### BLOCKERS
- **B1. Mix does not meet the stated target and is incomplete (Mix 7).** `audio/mix-report.json`: voice-over-rest median 20.9 dB (OK, target >= 19), p10 15.7, **min 8.4 dB (target >= 13)**, which the builder attributes to deliberate scene-cut tap/whoosh SFX. earshot-final: music present in only 58% of 5 s windows (ref >= 62%, flagged **major**), with **no music at 0:00 to 0:10, 0:15 to 0:25 and 0:50 to 0:55**; sync with visual events 42% (ref >= 45%, **major**), 7 of 12 events without an onset within +-100 ms, nothing at 43.8 s; realness p_real 0.55 (minor), lowest windows 0:40 to 0:48 and 0:56 to 1:00 (0.37, 0.21). Stop-downs 14/min against a ref 0 to 9.1. earshot's note: the audio-only mix has 75% music presence, so the final mux/ducking lowers the bed. Fix: (1) duck/shorten the cut taps and whooshes so voice-over-rest min >= 13 dB (a 4 to 5 dB cut on the SFX bus at the worst windows suffices); (2) keep the music bed audible (even about -25 dB under the voice) through 0 to 10 s, 15 to 25 s and 50 to 55 s; (3) add a whoosh peak on the cut at 43.8 s; (4) re-run earshot and mix-report and require min >= 13 dB, music >= 62%, sync >= 45%. Audio-only remix, no re-render of picture beyond the mux.
- **B2. Voice has not been auditioned by anyone (Voice 7).** The measured gate passes (coverage 14/14, cov 0.94 to 1.04) but it cannot see: (a) **g1 first word "तीन"**: timing.js has w0 = -0.166 and ends at 0.09 s, so at most 0.09 s of it lies in the file; earshot puts first sound at 0.00 s, so the onset may be clipped; (b) **pace**: 177 words in about 49 s of speech (3.6 words/s over the whole reel; g4 4.3 and g6 3.9 w/s against about 2.7 in the repo note) plus 14 stop-downs/min, so it may feel hurried; (c) Whisper heard "ओस बिंदु" as "उस बिंदू" (g6), "बीसवाँ" as "बीसमा" (g10), "कोहरे" as "कोरे/कोह्रा" (g10, g4): the central physics term and the key fraction word must be checked by a native Hindi ear; (d) voice realness 0.55 (uncertain, 4 of 15 windows lean synthesized). Fix: one native-Hindi listen to g1, g4, g6, g8, g10, g11; re-take any that fail and slow g4 and g6 by trimming words or lengthening pauses (no tempo change, repo rule). Until then Voice cannot be scored above 7.

### MINOR
- M1. **End card identity (Polish).** 55.4 to 60.0 s (about 4.6 s): the nerdlogic.co logo mark (96 px at 540 = about 190 px at 1080), "nerdlogic.co" text and LIKE / SHARE / SUBSCRIBE pills sit at y about 340 to 900, inside the safe zone, all three buttons visible from ~55.6 s. There is **no profile photo and no @handle** (the CLAUDE.md rule asks for @sandesh_explains + photo; this series uses the nerdlogic.co brand and the spoken CTA names nerdlogic.co). Confirm this is the intended brand for this channel; if the creator wants the photo, add it beside the mark.
- M2. **Tiny on-screen text at phone size (Polish).** Photo credit lines are about 22 px at 1080 wide (about 7 px on a 360 px phone), the IMD chip and the "रीडिंग 0 मीटर" chip about 18 to 20 px, the calc footnote at 33 to 37 s ("1 बाल्टी ≈ 18 लीटर (माना) · 10,00,000 x 0.05 ग्राम = 50 किलो") about 20 px, the Kunkel note's second line about 18 px. Credits are legally required and fine small, but the assumption footnote ("माना") and the Kunkel note's disclaimer carry honesty weight: raise them to >= 28 px.
- M3. **IMD card at 3.0 s presents "IMD ... 1,000 मीटर" before the "गिनती प्रतीकात्मक" chip appears (~3.2 s)** and the card interior is empty below the number (y 740 to 890). Bring the chip in with the card, or start the count in the card from 0 m.
- M4. **Video never states the visibility of the 50 L fog (~300 m);** only caption.md does. Adding "दृश्यता लगभग 300 मीटर (हमारा अनुमान)" to the scene-M note closes the stake-to-answer loop, and "लगभग 7 से 10 गुना" is exact where "कई गुना" is vague.
- M5. **Relative date:** "पिछले साल अठारह दिसंबर" (g2, spoken and captioned) is true only if posted before 31 Dec 2026; the card says 18 दिसंबर 2025. Post within 2026 or say "दिसंबर 2025".
- M6. No parallax/camera drift beyond a slow scale on the photos; transitions are fades; the Humayun's Tomb scene (29.6 to 34 s) stays a dark smear; the cloud in scene E "descends" while the diagram teaches radiation cooling in place. Polish, not blocking.
- M7. 30 fps vs the 60 fps render contract (acceptable for Reels; say so in the notes). Ladder (1000 / 50-199 / <50) is not labelled "not to scale".
- M8. Stale code comment `site/index.html:151` ("the whole field vanishes") and a pseudo-string "कोहरा 0123" in onscreen-text.txt (it is the font-preload string, not on screen); harmless, but tidy.

## Polish checklist
- Safe zone: eyebrow at x about 150, y about 162; headlines x 238 to 824; captions y about 1400; credits y about 1292; nothing in the bottom 20%, nothing beyond x 918 except full-bleed photos. Pass.
- Overlaps: none seen in 36 contact frames and ~30 extra frames (scene M note box clear of credit, chips clear of arrows, diamond clear of credit).
- Devanagari typos: none found in `qa/onscreen-text.txt` or the frames ("दृश्यता", "ओस बिंदु", "धूल/धुएँ", "बीसवाँ", "हिसाब", "बँटी" all correct); caption.md and script.md match the voice lines.
- Credits: seven Commons photos each credited on screen (author, licence, Commons, "संपादित") while visible; names and licences in caption.md first-comment list; fonts OFL; no third-party audio.
- 2-second rule: frame-difference windows (1.5 s, rows y 150 to 1200) never drop below 2.2 mean abs diff; no static stretch.
- Loop: last frame palm + tagline "3 बाल्टी पानी = पूरे खेत का कोहरा" returns to frame 0's palm and headline. Good.

## Mute test (silent video, captions treated as part of the picture)
- 0.0 to 2.2 s: headline "3 बाल्टी पानी", three buckets filling on a ledge, a foggy palm and field; fog sweeps in, sub-headline "1 हेक्टेयर खेत का कोहरा", caption "तीन बाल्टी पानी, और पूरे खेत पर कोहरा!". Claim recoverable: three buckets of water vs fog over a hectare.
- 2.6 to 6.5 s: IMD card, "आगरा · कानपुर, 18 दिसंबर 2025", count 1,000 to 0 m, chip "रीडिंग 0 मीटर · गिनती प्रतीकात्मक". Recoverable: Agra and Kanpur reported 0 m.
- 6.9 to 10.6 s: vertical IMD scale, "1000 मीटर से कम", "घना कोहरा 50 to 199 मीटर", "बहुत घना 50 मीटर से कम". Recoverable.
- 11.0 to 12.8 s: "आम कोहरे में कितना पानी?" over a drop with "?". Recoverable question.
- 13.5 to 19.2 s: night field, cloud lowering onto ground, "साफ़ आसमान", "शांत हवा", heat arrows rising, "ज़मीन गर्मी छोड़ती है → ठंडी". Recoverable: fog forms on clear, calm cold nights.
- 19.7 to 24.1 s: thermometer falling to "ओस बिंदु", vapour dots gathering on a dust speck ("धूल/धुएँ का कण ~0.0002 मिमी"), "प्रतीकात्मक चित्र · अनुपात सही नहीं". Recoverable.
- 24.6 to 29.2 s: isometric hectare, "100 मीटर" x 2, cube grows to "100 मी ऊँचा माना". Recoverable assumptions.
- 29.6 to 34.1 s: counter to "10,00,000 घन मीटर कोहरा", unit cube "हर 1 घन मीटर में 1/20 ग्राम पानी", source "0.05 ग्राम/घन मीटर (Wikipedia)". Recoverable.
- 34.7 to 37.6 s: "50 लीटर", two full buckets and a third nearly full, "तीन बाल्टी से भी कम!", "1 बाल्टी ≈ 18 लीटर (माना)". Recoverable.
- 38.4 to 43.3 s: "1/20 ग्राम ≈ 1 बूँद", a drop falls into the cube, "हर घन मीटर में बस एक बूँद". Recoverable.
- 44.0 to 47.1 s: one drop bursts into particles, counter to "1 करोड़+", "हर एक ~0.02 मिमी". Recoverable.
- 47.6 to 52.1 s: headlight beam, scattered sparkles, "रोशनी बिखर जाती है", note on densest fog holding "कई गुना ज़्यादा पानी, हमारा अनुमान". Recoverable, except that the visibility of the 50 L fog (~300 m) is never shown.
- 52.6 to 55.4 s: "उस दोस्त को भेजो जो कोहरे में बाइक चलाता है", send icon. Recoverable.
- 55.4 to 60.0 s: nerdlogic.co mark, LIKE / SHARE / SUBSCRIBE, tagline. Recoverable.
Result: every claim is recoverable from picture plus captions; the only gap is M4.

## Shipping gate
All axes >= 8 and no blockers are required. Voice 7, Mix 7, blockers B1 and B2: **NOT SHIPPABLE**. Path to SHIPPABLE: remix with SFX ducked (min >= 13 dB) and a continuous music bed, re-run earshot and mix-report, get one native-Hindi listen (and re-take g1/g4/g6/g10 if they fail), optionally fix M1 to M5 (text only). No re-render of the visuals is required for B1 beyond the final mux. Nobody has listened to this audio.
