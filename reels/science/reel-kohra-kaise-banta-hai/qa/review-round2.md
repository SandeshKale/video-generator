# Independent review, round 2: "कोहरे में कितना पानी?" (60 s, 1080x1920, Hindi)

Reviewer: independent, did not build it. Nobody listened to the audio (no playback here), so Voice and Mix come only from the measurement files. I looked at all 6 contact sheets and about 30 individual frames (540x960, so y values below are 2x for the 1080x1920 canvas). I also ran ffprobe and a low-resolution frame-difference pass over reel.mp4 (analysis only, no render).

## Verdict: NOT SHIPPABLE as it stands

The science framing inside the video is now honest. The blocker is the posted text: `caption.md` still carries the claim the round-1 review made them retract. Four axes are also below 8 (Motion, Voice, Mix, Polish), and Hook is borderline.

| Axis | Score | Reaches 8 after |
|---|---|---|
| Hook | 7 | a moving hook, the IMD card present at the cut |
| Story | 8 | (passes, see note) |
| Motion | 7 | camera/parallax pass, fill dead regions |
| Voice (measured only) | 7 | a human listen to 4 specific takes |
| Mix (measured only) | 7 | continuous music bed, or a deliberate sign-off on the earshot critical flag |
| Polish | 7 | caption.md fix plus the layout leftovers below |
| Realism | 7 (8 once caption.md is fixed) | fix caption.md |

## Physics check (done independently)

Arithmetic, all correct:
- 1 ha = 100 x 100 m; x 100 m deep = 1,000,000 m3.
- x 0.05 g/m3 = 50,000 g = 50 kg, about 50 L.
- 50 / 18 = 2.78 buckets, so "तीन बाल्टी से भी कम" is true.
- 0.05 mL = 50 mm3. One 0.02 mm sphere is pi/6 x 8e-6 = 4.19e-6 mm3. Ratio = 1.19e7, so "1 करोड़+" is true.

Visibility (Kunkel extinction 144.7 x LWC^0.88 per km; V = 2.996 to 3.912 / extinction):

| LWC (g/m3) | extinction (/km) | visibility |
|---|---|---|
| 0.05 | 10.4 | 289 to 377 m |
| 0.37 | 60.3 | 50 to 65 m |
| 0.50 | 78.6 | 38 to 50 m |

Inverting for V = 50 m gives LWC = 0.367 to 0.497 g/m3, which is 367 to 497 L over the field. This matches the builder's note: the densest fog holds 7 to 10x more. "कई गुना" is true, and the on-screen note says "हमारा अनुमान ... माप नहीं". The droplet-optics cross-check also agrees: 1.2e7 droplets/m3 of 20 µm gives an extinction of about 7.5e-3 per m, so V is about 520 m.

Is the revised framing honest and consistent on screen?
- Hook ("और पूरे खेत पर कोहरा!"), question ("आम कोहरे में"), the on-screen note in scene M (f49_51.64), and the g12 voice ("दूर का कुछ साफ़ नहीं दिखता") are all consistent with about 300 m visibility at 0.05 g/m3. No scene says the field vanishes or that 50 L explains 0 m. The causal "50 मीटर" claim is gone.
- Remaining soft spot: g3 sets up "<50 m = बहुत घना", g4 pivots to "आम कोहरा", and the reel never says what visibility the 50 L fog actually gives (about 300 m). The viewer is left to infer it. Adding "≈ 300 मीटर दृश्यता" to the note would close the loop, but it is not required.
- **Not consistent: `caption.md`.** The Hindi paragraph says "इसलिए रोशनी बिखरती है और 50 मीटर आगे भी कुछ नहीं दिखता". The English one says "so light scatters and you can't see 50 m ahead". That is the same retracted claim: at 0.05 g/m3 you would see about 300 m. Two paragraphs later the same file states that 50 m visibility needs 370 to 500 L. The file contradicts itself, and it is the text that will be posted.

## Fresh review, by axis

### Hook: 7
- f00 (0.00 s): headline, three buckets on a ledge, foggy palm, caption "तीन बाल्टी पानी," all composed at frame 0. The voice starts at 0.03 s per earshot. No greeting. Good.
- The hook is calm. The buckets are small and the only motion is a water slosh and drifting fog. The words "पूरे खेत पर कोहरा" produce no visual event (f05_01.91): the sub-headline just changes colour. The same words also sit in the caption directly below (see N3).
- `timing.js` g1 first word "तीन" has w0 = -0.166 and ends at 0.087, so at most 0.09 s of it is inside the file. Earshot says first sound at 0.03 s, so the onset may be shaved. Not verifiable without listening.
- f06_02.50 (0.1 s into scene B) shows only fog, an eyebrow, a credit and a caption. The IMD card first appears at about 2.9 s (f07_03.32 has it). That is about 0.5 s of nearly empty frame at the moment viewers decide to stay.
- To reach 8: make something move on the hook line (buckets fill, fog sweeps in over the field), and have the IMD card already on screen at the cut.

### Story: 8
- Chain: IMD stake (Agra and Kanpur 0 m, <50 m = very dense), question, how fog forms, the calculation with stated assumptions, the one-drop comparison, why it still blocks light, send prompt, CTA, loop echo. Every number is on screen at its word. The assumptions are labelled "माना" (f26_24.23 area, f37_37.15 note).
- The honesty note appears as a small box at 51.6 s for about 2 s (f49_51.64). It is the right content in a modest place. The emotional stake (Agra 0 m) is only softly reconciled with the 50 L answer. This is acceptable but not elegant.
- Scenes E and F explain the formation with a flat diagram and a thermometer. They are clear but plain.

### Motion: 7
- 6 fps frame-difference pass (rows y 150 to 1200, 1.5 s windows): everything changes at least a little, but three stretches have only ambient fog drift (mean abs diff about 1.3):
  - 3.2 to 4.7 s: IMD card holds "1,000 मीटर" (f07_03.32, f08 in contact-1).
  - 16.7 to 18.2 s: scene E.
  - 25.2 to 26.7 s: field diamond/cube build (f28_26.66).
- There are still no camera moves or parallax on the photos, and transitions are fades. Some scene-start frames are sparse (f22_19.56, f46_47.36 show a lone dot or ghost text), which is normal for a fade-in but adds up.
- Best motion: the 1.84 lakh to 10 lakh counter (f30 to f32), the drop falling into the cube (f41_42.89), the droplet burst (f45_46.73), the headlight beam.
- To reach 8: slow push or parallax on each photo, an anchored arrival of the hero within 0.3 s of each cut, and a moving element on the 1,000 m card (count down earlier, or run a scan line).

### Voice: 7 (measured only, nobody listened)
- `coverage.json`: all 14 groups pass, cov 0.967 to 1.04. Re-takes g1, g4, g12 pass.
- Rate: g4 is 4.2 words/s (8 words in 1.9 s) and g6 is 4.2 words/s; g1 is 3.4. The repo note puts natural Hindi at about 2.7 words/s. Brisk, more so on the question that should invite thought. Combined with 21 stop-downs per minute (earshot-final), this may feel start-stop.
- Whisper's transcripts show consonant-level disagreements in key terms: "ओस बिंदु" heard "उस बिंदू"; "धूल और धुएँ" heard "दूल और दूए"; g10 "बीसवाँ" heard "बीसमा", "बूँद" heard "बूंध"; "कोहरे" heard "कोह्रा/कोरे". Whisper's Hindi is weak, so this is not proof, but "ओस बिंदु" being heard as "उस बिंदु" matters because it is the central physics term in scene F.
- Realness p_real 0.58 (uncertain, 5 to 6 of 15 windows lean synthesized). g4 pitch ~170 Hz vs the 134 Hz reference is unverified.
- To reach 8: a native listen to g1 first word, g4, g6 ("ओस बिंदु", "धूल और धुएँ"), g8 and g10; re-take any that fail; consider slowing g4 and g6.

### Mix: 7 (measured only, nobody listened)
- Good: -14.0 LUFS, -1.6 dBTP, voice over music + SFX median 27.6 dB, p10 22.4, min 14.2 dB. This is above the repo targets (median >= 19, min >= 13). Earshot: loudness, spectrum and stereo all in range; sync with picture 57% (>= 45) OK.
- Bad: earshot-final verdict is "needs work", one critical flag. Music is detected in only 50% of 5 s windows; none at 0 to 10 s (the hook), 15 to 25, 40 to 45, 50 to 55 s. Round 1 had 0 critical issues, so this is a regression, bought by turning the bed down. The repo rule says music should sit under the voice, ducked, not vanish.
- 4 of 14 visual events have no sound at all (6.90, 29.23, 43.73, 55.27 s); round 1 had 2 of 11.
- Realness p_real 0.58, "leaning synthesized" in 4 windows. Not auditioned.
- To reach 8: keep the bed audible (even -25 dB) through the hook and under the voice, give the four silent cuts a hit or whoosh, then a human listen.

### Polish: 7
- Eyebrow dot sits on the first glyph in almost every scene (f00, f05, f12, f31; still open from round 1).
- Scene M stack is tight (f49_51.64): ruler label (y about 1120), then a note box (y about 1160 to 1260), then the credit line (y about 1294), with roughly 15 px and 20 px gaps. The ruler has tick marks but no numbers, and the beam ends at about x 420 of 540 while the ruler runs 105 to 450.
- Dead regions remain: scene B card sits at y 380 to 900, nothing until y 1290 (f07); scene C ladder fills only the left third (f12); scene F thermometer fills only the left, right 60% sparse (f24_21.75); scene H upper ~40% is an empty blurred photo (f28_26.66); scene E lower half is a flat green gradient with one label (f21_18.93).
- Credit lines are about 22 px at 1080 wide (tiny at phone size), though present and now say "संपादित".
- `qa/onscreen-text.txt` is stale (15:32, before the 16:07 build): it still lists the retracted "पूरा खेत गायब" strings and does not contain the new Kunkel note. So the "proof-read from onscreen-text" claim does not cover the new text. I proofread the new strings from frames (f49, f07, f06, f21, f24): "सबसे घने कोहरे (<50 मीटर) में इससे कई गुना ज़्यादा पानी / हमारा अनुमान · Kunkel (1984) संबंध से, माप नहीं", "आगरा · फ़ोटो प्रतीकात्मक", "रीडिंग 0 मीटर · गिनती प्रतीकात्मक", "प्रतीकात्मक चित्र · अनुपात सही नहीं": no typos found.
- reel.mp4 is 30 fps (ffprobe `30/1`, 1800 frames); the repo contract says 60 fps. Unchanged since round 1.

### Realism: 7 (8 after caption.md is fixed)
- On screen: arithmetic, labels ("माना", "हमारा अनुमान", "गिनती प्रतीकात्मक", "अनुपात सही नहीं"), the 1 करोड़+ count, the bucket fills (50 L = 2 full + 78%, f37_37.15) are right. The invented 9°C chip is gone. The photos are credited, marked edited, and the 1,000 m start is labelled symbolic.
- Photos are still very dark/blurred in the calculation scenes (f31, f39, f43), so "real fog photo behind every calculation" reads weakly.
- Drawn cloud "descends" (f21) while the voice itself says "उतरा बादल"; this matches the voice but sits oddly beside the formation-in-place mechanism. Minor.
- Docked for the caption.md contradiction (see B1 below).

## Defects (new, from the fresh pass)

### BLOCKER
- **B1. `caption.md` repeats the retracted claim.** Hindi: "इसलिए रोशनी बिखरती है और 50 मीटर आगे भी कुछ नहीं दिखता"; English: "so light scatters and you can't see 50 m ahead". At 0.05 g/m3 visibility is about 290 to 380 m (50 m needs 370 to 500 L). This also contradicts the same file's Kunkel paragraph. Fix text only (no re-render): drop "50 मीटर आगे भी" and say "इसलिए दूर की चीज़ें धुँधली दिखती हैं" / "so distant things look hazy". Also fix the YouTube description if it echoes it (it does not; it is fine).

### FIX
- **F-A. Music presence is a critical earshot flag (50%).** No music detected in the first 10 s (the hook) and three other 5 s spans. Restore a continuous, ducked bed, or have the creator explicitly accept this. Frame evidence is N/A (audio), see `qa/earshot-final.txt`.
- **F-B. 4 of 14 visual events have no sound** (6.90, 29.23, 43.73, 55.27 s). Cuts at those times are unsupported.
- **F-C. Scene M layout is cramped and the ruler is unlabelled** (f49_51.64). Unnumbered ticks plus a beam that does not reach the ruler's end. Add distance labels (or remove the ruler) and give the note box more air above the credit.
- **F-D. Empty cut frame 2.4 to 2.9 s** (f06_02.50): scene B shows only fog and a caption.
- **F-E. `qa/onscreen-text.txt` is stale** and cannot be used as proof-reading evidence. Regenerate it.
- **F-F. Voice risk spots need a human**: g1 first word (w0 = -0.166), g4 (4.2 w/s, pitch 170 Hz), g6 "ओस बिंदु" / "धूल और धुएँ", g8/g10 "बीसवाँ". See Voice.

### NIT
- N-A. g4 and g6 run at 4.2 words/s; consider slowing.
- N-B. The note in scene M says "कई गुना"; the number is 7 to 10x. "लगभग 7 से 10 गुना" would be more exact. Optional.
- N-C. The reel never states the visibility of the 50 L fog (about 300 m). Optional but would close the loop.

## Round 1 list: status of each item

| Round 1 item | Status | Evidence |
|---|---|---|
| B1 water amount vs visibility | **Resolved in the video, still open in caption.md** | Video: hook, g4, g12 and the note in f49_51.64 are consistent with my Kunkel numbers. caption.md still has the "50 मीटर आगे भी कुछ नहीं दिखता" line (see B1 above) |
| F1 invented 9°C chip | Resolved | f21_18.93 and f24_21.75 have no temperature chip; only "हवा का तापमान" and "ओस बिंदु" |
| F2 IMD card shows 1,000 m | Partly resolved | f07_03.32 now has the chip "IMD 18.12.2025: रीडिंग 0 मीटर · गिनती प्रतीकात्मक", but the card is still headed with the IMD name and a 1,000 m start; the chip is about 18 px |
| F3 hero in the bottom third (scene H) | Partly resolved | f28_26.66: diamond now at y about 830 to 1090 (was 1000 to 1260), but the top ~40% of the frame is still empty blurred photo |
| F4 diamond touches credit | Resolved | f26_24.23: diamond bottom at about y 1130, credit at 1294 |
| F5 dead blocks in B, C, F | Still open | f07 (empty y 900 to 1290), f12 (left-third ladder), f24 (right 60% sparse) |
| F6 photos too dark in calc scenes | Partly resolved | f37_37.15 palm and f39_39.01 temple read as dim photos, but f31_30.11 Humayun's Tomb is still a dark smear |
| F7 scene E flat cloud and ground | Still open | f21_18.93: plain green lower half, one label |
| F8 arrows through chips | Resolved | f21_18.93: chips at y about 665 and arrows stop below them |
| F9 scene M payoff tiny | Partly resolved | Headline larger and a labelled note added (f49_51.64); ruler still has no numbers and the beam does not match it |
| F10 end-card tagline contrast | Resolved | f57_58.80: off-white with shadow, readable |
| F11 empty cut frame (2.3 s) | Partly resolved | f06_02.50 still near-empty; card arrives about 2.9 s |
| F12 counter vs voice (1 करोड़) | Resolved | f43_44.61 already shows "1 करोड़+" at the word |
| F13 credit changes not stated | Resolved | On-screen "· संपादित" (f00); caption.md points to the first comment for the seven names and licences |
| F14 "आगरा, पिछली सर्दी" implies the photo is that day | Resolved | f06/f07 eyebrow now "आगरा · फ़ोटो प्रतीकात्मक" |
| N1 eyebrow dot touching first glyph | Still open | f00, f05, f12, f31 |
| N2 30 fps vs the 60 fps contract | Still open | ffprobe: 30/1 |
| N3 duplicated hook line | Still open | f05_01.91: "और पूरे खेत पर कोहरा!" twice |
| N4 ladder not to scale, unlabelled | Still open | f12_08.84: no "not to scale" note |
| N5 ghost headline behind branches | Still open (cosmetic, ~0.3 s fade) | f14_10.95 |
| N6 send card plain | Still open (unchanged) | f53/f52_53.76 |
| N7 loop mismatch (white last frame) | Resolved | f59_59.90 is the same palm in a similar tone to f00; the echo line is readable |
| N8 safe zone / typos | Still passes | Captions at y about 1400; content x within 150 to 918; no typos in new strings |
| N9 SFX vs cuts | Worse | 4 of 14 events silent (was 2 of 11); the sync score is 57% (OK) |
| N10 CTA hold | Still passes | LIKE/SHARE/SUBSCRIBE + nerdlogic.co from about 55.4 to 60 s (about 4.6 s) |

## Brief checklist

| Item | Result |
|---|---|
| Hook in first 2 s, no greeting | yes (first-word onset unverified) |
| 60.00 s, 1080x1920 | yes (duration 60.000; 30 fps) |
| Captions small, clear of Instagram UI | yes |
| No overlapping components | mostly; scene M stack is cramped but not overlapping |
| No Devanagari typos | none found in the video; onscreen-text.txt is stale |
| Photos credited on screen | yes (author, licence, source, संपादित) |
| Numbers traceable, assumptions labelled | yes in video; caption.md contradicts itself (B1) |
| No cartoon people / nothing frightening | yes |
| Visible change every ~2 s | mostly; three ambient-only stretches (3.2 to 4.7, 16.7 to 18.2, 25.2 to 26.7 s) |
| CTA LIKE/SHARE/SUBSCRIBE + nerdlogic.co >= 2.5 s | yes |
| Loop echo | yes |
| Named send prompt | yes ("उस दोस्त को भेजो, जो कोहरे में बाइक चलाता है") |
| Own visual identity, bespoke object per scene | yes |
| No large dead regions | no (scenes B, C, E, F, H) |
| Fog layer as through-line | yes, but weak on the dark calculation scenes |

## SHIPPABLE or NOT SHIPPABLE

**NOT SHIPPABLE.** The video's science is now honest and my independent Kunkel check agrees with the on-screen note, so the round-1 blocker is resolved there. It is not resolved in `caption.md`, which still tells viewers you cannot see 50 m ahead in 0.05 g/m3 fog. That is a text-only fix. After that, Motion, Voice, Mix and Polish are still 7 (Hook 7), so the ship threshold of every axis >= 8 is not met. The shortest path: fix caption.md; restore a continuous music bed and add sound to the four silent cuts; have a person listen to the six flagged takes; add a camera/parallax pass and fill the dead regions in scenes B, C, E, F and H; regenerate onscreen-text.txt. Nobody has listened to this audio, and Voice and Mix scores are measurement-only.
