# Independent review 7: RAPP-8 "पूरा साल, 7 सेकंड" (frozen copy `reel_v5.mp4`, byte-identical to `reel.mp4`, 60.0 s, 1080x1920, 30 fps, h264 + aac)

Reviewer did not build this reel. **I cannot hear audio.** Order of work: frames first (frame 0, entrance +0.7 s / mid / end -0.4 s for all 16 scenes = 48 frames in 8 contact sheets, 4 frames around each of the 15 cuts, 360 px and 540 px overview sheets, full-size crops of tag/credit/caption areas, 0.2 s strips of the 29-35 s and 45-48 s windows), then proxies: faster-whisper medium (hi, word timestamps) on the MP4's own audio, 10 ms energy profile of `audio/voice.wav`, frame-difference cut detection on the MP4, ebur128, `audio/mix-report.json`, `qa/earshot-final.txt`. Review 6 was read only after this view was formed.
"PIXELS" = seen on frames. "PROXY" = measured on audio or builder JSON.

## Score table (>= 8 required to ship)

| Axis | rev 6 | rev 7 | >= 8? | Basis |
|---|---|---|---|---|
| Hook (first 3 s) | 7 | 7 | NO | PIXELS + PROXY. Voice from 0.04 s; "7 सेकंड" fully formed by 2.8 s and voiced 2.64 s (met). Still a soft, blown-out bulb photo for 1.39 s, cut lands 0.22 s before "बिजली?" ends, "ये रिएक्टर" caption/headline leads the voice by 0.55 s |
| Story | 8 | 8 | yes | PIXELS. One cause chain; the 1,200-unit plate, 72-day strip and 630 kW chip are paid off in the recap; honest "catch" scene. But the punchline "फिर भी लाखों घर" is now spoken over the wrong scene (defect 1) |
| Motion | 7 | 7 | NO | PIXELS + frame diff. No frozen stretch; cut diffs clean; entrances at 33.4 ("0" alone), 20.2 and 28.8 s are still sparse for ~0.3-0.5 s |
| Voice | 7 | 7 | NO (cannot prove) | PROXY only. Whisper hears all key numbers (630, 8,760, 80, 440 करोड़, 1200, 37, 100 यूनिट); "सात" still heard as "साथ" at 2.64 s; designed gaps 0.3-0.9 s, nothing clipped. A native listener must judge it |
| Mix | 7 | 7 | NO (cannot prove) | PROXY. -14.0 LUFS, true peak -1.2 dBTP, LRA 2.7 LU (ebur128 on the MP4). Builder voice-over-rest median 26.4 dB, p10 21.9, min 16.1 (targets 19 / 13). 26 dB may mean the bed is barely audible. Earshot minors unchanged (near-mono, thin sub, p_real 0.50). `auditioned:false` |
| Polish | 7 | **6** | NO | PIXELS + PROXY. The timing rebuild fixed g2/g5/g7 and the caption breaks, but **introduced two 0.75-1.2 s regressions** (g6 tail and g9/scene 14), and the cuts at 33.38 / 46.4 s were moved onto them. Type at 360 px, handle |
| Realism / honesty | 8 | 8 | yes | PIXELS + arithmetic below. Hypothetical framing chip on every frame, photo credits, "चित्रण / प्रतीकात्मक" labels, 80 % assumption and loss caveat on screen |

**Verdict: NOT SHIPPABLE as is.** Five axes below 8, two of them (Voice, Mix) cannot be proven without a human ear, and the latest rebuild made the on-screen sync worse in exactly the two places that mattered most for the payoff. The cues the brief asked about are mostly fixed ("30 नवंबर", "80 प्रतिशत" in g5, caption breaks); the **g6 "80 प्रतिशत / जवाब" cue and the g9 punchline are not**.

## Check of the requested items

### 1. Page cues vs final audio (Whisper on the MP4 audio + energy onsets of `voice.wav`; page = `site/timing.js`; + = page leads the voice, - = page lags)

| Scene (group) | Max lead / lag | Worst words | Verdict |
|---|---|---|---|
| g1 hook 0-3.8 s | **+0.57 s** | "ये" page 1.39 vs voice 1.92; "रिएक्टर" 1.53 vs 2.10; "सिर्फ़" +0.19; "7" 2.56 vs 2.64 (+0.08, good) | BAD (internal 0.3 s pause after "बिजली?" is not modelled) |
| g2 4.4-11.3 s | +0.36 / -0.1 | "अभी" 9.79 vs ~10.15 (+0.36), "हैं" +0.18; everything else within 0.15. **"30" 7.37 vs voice 7.20-7.36 (0.0), "नवंबर" 7.56 vs 7.54, scene cut 7.37 vs voice 7.36** | FIXED for the 30 नवंबर beat |
| g3 11.8-16.6 s | +0.35 | "का" 14.68 vs 15.00 (+0.32), "ग्रिड" 14.85 vs 15.20 (+0.35); "700" 14.02 vs 14.08, "630" 15.73 vs 15.84 fine | acceptable |
| g4 17.1-19.3 s | <= 0.10 | all words | GOOD |
| g5 20.2-28.2 s | +0.21 | "बेड़े" 26.97 vs 27.18; **"80%" 25.48 vs 25.6 (+0.12)**, "इसलिए" 24.88 = voice 24.88 | GOOD (80 % in g5 fixed) |
| **g6 28.8-35.0 s** | **-0.78 s** | "8,760" row appears ~30.6 vs voice 30.24 (-0.35); "घंटे" page 31.92 vs voice 31.36-31.72 (-0.55); **"× 80%" row appears ~32.4-32.6 vs "अस्सी प्रतिशत" 31.88-32.6 (-0.5 to -0.7)**; **"जवाब" page 33.38 and odometer-scene cut 33.38 vs voice ~32.6-32.95 (-0.75)**; "साल में करीब" page 33.56-33.93 vs 33.02-33.4 (-0.5); "440" page 34.08 / odometer reaches 440 at ~34.2 vs voice 33.86 (-0.25) | **BAD, regressed** |
| g7 35.9-39.4 s | +0.25 | "घर" 36.53 vs 36.78; rest <= 0.15 | acceptable |
| g8 39.9-43.1 s | <= 0.13 | all words; "37" 42.31 vs 42.28, "लाख" 42.62 vs 42.64 | GOOD |
| **g9 44.1-49.9 s** | **+1.2 s** | "ये गिनती ... है," correct (44.11-45.98). Then voice pauses 45.91-46.4. **"फिर भी लाखों घर" is voiced 46.4-47.06 but page highlights it at 45.35-45.76 and the scene cuts away at 46.4**; "ये हिसाब" page 46.40/46.56 vs voice 47.34-47.52 (+1.0); "उस" 46.89 vs 47.84 (+0.95); "ज्ञान" 48.90 vs 49.24; "है" 49.50 vs 49.80 | **BAD, regressed** |
| g10 50.5-54.6 s | +0.15 / -0.2 | "सब्सक्राइब" 51.02 vs 51.18; "nerdlogic" 51.90 vs 51.7; "पूरा" 53.35 vs 53.32; "7" 53.77 vs 53.88 | GOOD |

Cause (read in `tools/make_timing.py`): g6 and g9 hold two sentences each with **no clean silence between them** in the voice (g6: "80 प्रतिशत" flows into "जवाब"; g9: the real silence 45.91-46.4 is the comma inside s12, not the s12/s13 boundary). The fallback "energy minimum near the character estimate" picked the wrong dip, so the sentence boundary, the caption words and `audio/cuts.json` all moved onto it (cuts 32.1 -> 33.38 and 47.43 -> 46.4 since review 6; the review-6 values 32.1 and 47.43 were closer to the voice, 47.43 was exact).

### 2. Cut SFX vs picture cuts
`audio/cuts.json` = `[1.392, 4.364, 7.37, 11.836, 14.017, 17.115, 20.205, 24.88, 28.773, 33.38, 35.942, 39.898, 44.074, 46.4, 50.474]`. Frame-diff spikes on the MP4 (30 fps): 1.40, 4.37, 7.40, 11.87, 14.03, 17.13, 20.23, 24.90, 28.80, 33.40, 35.97, 39.90, 44.10, 46.40, 50.50. **SFX list and picture cuts agree to within 1-2 frames at every cut (PROXY from the JSON, not audio-verified).** 13 of 15 cuts sit within 0.05 s of a voice onset (4.37, 7.37, 11.87, 14.03, 17.13, 20.23, 24.88, 28.82, 35.98, 39.94, 44.11, 50.51 and the first at 1.39 which is inside "बिजली"). The two wrong ones are the same two as above: **33.38 (0.75 s after "जवाब" starts) and 46.4 (voice is mid "फिर भी लाखों घर"; "ये हिसाब" starts 47.4)**. The 1.392 cut also lands 0.22 s before "बिजली?" ends (1.61).

### 3. Caption breaks
**FIXED.** Full-size/540 px frames: "630 मेगावॉट × साल के / 8,760 घंटे × 80%" (30-32 s), "औसत भारतीय घर / महीने में करीब 100 यूनिट" (36-38 s), "तो असली सवाल: इससे / कितने घर रोशन होंगे?", "ये हिसाब उस दोस्त को / भेजिए जो बिजली का ज्ञान". No line starts with a postposition. Only nit: a one-line orphan chunk "देता है।" at 49.6-50.4 s (acceptable).

### 4. Safe zones, overlaps, typos
PIXELS. Content inside x 150-918; HUD chip top >= ~160 px; captions end ~y 1480 (< 1536); nothing in y > 1536 except the end-card house row/label which stays above. No collisions found: the "रावतभाटा · ज़िला चित्तौड़गढ़" tag sits ~25 px under the photo credit line (tight, not touching); ring vs caption on the end card clear. No typos in legible Hindi/English strings. Type at 360 px: top HUD chip text, all photo credit and source lines (~20 px at 1080 = ~7 px in a feed), month labels and the "हर घर = 6.9 सेकंड की बिजली ..." row are unreadable at feed size (credits are a CC BY-SA obligation, keep them but enlarge where room allows).

## Remaining defects, ranked (timestamp -> concrete fix)

1. **g9 / scene 14, 44.1-50.5 s (worst).** The punchline "फिर भी लाखों घर" is voiced at 46.4-47.06 s but the loss scene is cut away at 46.4 s, so the spoken line plays over the recap scene and the recap rows/captions run ~1.0 s ahead of "ये हिसाब ... ज्ञान देता है". Fix: set the g9 s12/s13 boundary at the **47.1-47.4 s silence** (s12 words span 44.11-47.06 including the 45.91-46.4 comma pause, s13 starts 47.34), move the cut in `cuts.json`/timeline from 46.4 to **47.40 s**, hold the "फिर भी लाखों घर" line on screen until ~47.2 s, re-time recap row reveals to 47.5-49.8 s (the review-6 cut at 47.43 was right).
2. **g6, 30.2-34.0 s.** Row/caption cues lag the voice by 0.35-0.78 s and the odometer scene starts 0.75 s after "जवाब". Fix: give g6 the sentence boundary at the voice's "जवाब" onset (~32.62 s; there is no real silence, so force it from Whisper's word time rather than an energy minimum), move the cut from 33.38 to **~32.62 s**, show the "× 80%" row at ~31.9 s, the 8,760 row at ~30.25 s, "घंटे" highlight at ~31.4 s, and let the odometer ramp so it **reaches 440 at 33.9-34.0 s** (it reaches 440 at ~34.2 s now).
3. **g1 hook, 1.39-2.45 s.** "ये रिएक्टर" caption/headline lead the voice by 0.5-0.57 s and the cut is 0.22 s early. Fix: model the 1.61-1.92 s pause (word times for "ये रिएक्टर सिर्फ़" = 1.92 / 2.10 / 2.44), and move the cut to ~1.85 s with the "ये रिएक्टर:" headline entering on 1.92 s.
4. **g2 "अभी परीक्षण जारी हैं", 9.8-11.2 s** lead 0.2-0.36 s; **g3 "का ग्रिड को", 14.7-15.2 s** lead 0.3; **g7 "घर महीने" 36.5-36.9 s** lead 0.25. Same re-alignment pass; Whisper word times are good enough for these.
5. **Build guard:** after `make_timing.py`, assert for every display word that |page start - Whisper/forced-aligned start| <= 0.25 s and that every entry in `cuts.json` is within 0.1 s of a word onset or a silence edge in `voice.wav`; the two regressions here would have failed immediately.
6. **Hook visual, 0-1.39 s:** still bulb photo, soft/blown-out top half; add one visible event in the first 1.4 s (plate counter tick, a bar fill) and darken the highlight area to raise Hook above 7.
7. **Sparse entrances:** 33.4-33.7 s (only "=" and "0"), 20.2-20.5 s, 28.8-29.1 s: bring the first element pair in within 0.2 s of the cut.
8. **Mix, listen test:** voice-over-rest 26 dB median is far above the 19 dB target; if the score is inaudible on a phone, raise the bed 3-5 dB in the gaps (keep min >= 13 dB). Earshot minors remain. Check by ear: "सात" at 2.64 s and 53.9 s, the SFX tap under "बिजली" at 1.39 s, the 0.53 s pause before "30", the 0.62 s pause before "37 लाख", whether the SFX at 33.38/46.4 (after fix 1-2: 32.62/47.40) land on word starts.
9. **Small type at 360 px** (credits, chip, month labels, house-row label) as in section 4.
10. **End-card identity (50.5-60 s):** shows a code-atom roundel and **@nerdlogic.co**, not the creator's profile photo or @sandesh_explains/@sandeshexplains. Confirm that is the brief (not changed since review 6).

## Honesty / arithmetic (re-checked)
630,000 kW x 8,760 h x 0.8 = 4,415,040,000 kWh = 441.5 crore (screen: "4,41,50,40,000 kWh", "441.5 करोड़ को गोल: करीब 440"). / 1,200 = 3,679,200 (36.8 lakh); the 440 crore / 1,200 route gives 36.7, odometer count-up passes 36.2 and settles at "37 लाख घर" (rounded, acceptable). One home-year: 1,200 kWh / 630,000 kW = 6.857 s, shown 6.9 s and voiced "सात"; the end-card house row runs ~31x and says so. Fleet check on screen: 56,681 M units / (8,080 MW x 8,760 h) = 80.1 %, correct. "7 सेकंड" uses 100 % power while the 37 lakh uses an 80 % year; both are disclosed on the chips. The meter shows 98 units/month (HCES 2023-24) next to the spoken "करीब 100 / साल में 1,200" (1,176 -> 1,200, rounded). Facts remain tier B in `research/sources.md`; primary pages should be opened once before posting.

## What a human must still check
Voice naturalness and pronunciation (especially "सात सेकंड", "आर-ए-पी-पी आठ"), music-versus-voice balance by ear, whether cut SFX are audible and land on words, and whether the @nerdlogic.co end card is the intended brand. None of these can be established from frames or numbers.
