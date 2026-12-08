# Independent review 6: RAPP-8 "पूरा साल, 7 सेकंड" (frozen copy `reel_v4.mp4`, byte-identical to `reel.mp4`, 60.0 s, 1080x1920, 30 fps)

Reviewer did not build this reel. **I cannot hear audio.** View formed from frames first (110 frames: frame 0, entrance +0.7 s / mid / end -0.4 s for all 16 scenes, and -0.1 / 0 / +0.1 / +0.25 s around every one of the 15 cuts; contact sheets at 360 px per frame; full-size crops of caption breaks and the end card), then proxies: ffmpeg ebur128, energy segmentation of `audio/voice.wav`, faster-whisper medium (hi) on the MP4's own audio, a reproduction of the builder's voice-over-rest measurement, frame-difference spikes on the MP4, `qa/earshot-final.txt`.
"PIXELS" = seen on frames. "PROXY" = measured on audio or builder JSON.

## Score table (>= 8 required to ship)

| Axis | v3 (rev 5) | v4 | >= 8? | Basis |
|---|---|---|---|---|
| Hook (first 3 s) | 7 | 7 | NO | PIXELS + PROXY. Voice starts 0.04 s; the "7 सेकंड" slam is fully formed by 2.8 s and voiced 2.64-3.0 s (met). But the first 1.44 s is a still, grainy, blown-out bulb photo, the cut lands 0.17 s before "बिजली?" ends, and "ये रिएक्टर" cues lead the voice by ~0.45 s |
| Story | 8 | 8 | yes | PIXELS. One cause chain, setup (72-day strip, kW chip, 1,200 plate) paid off in the recap and end card |
| Motion | 7 | 7 | NO | PIXELS + frame-diff. No frozen stretch, but 0.5 s windows with mean central diff < 1.0 occur at 6.5-7.3, 10.2-11.0 (lowest, 0.3), 21.3, 26.5, 30.0, 35.3 s, and 4 scene entrances are near-empty for 0.3-0.7 s |
| Voice | 7 | 7 | NO (cannot prove) | PROXY only. Recogniser hears every key number right (630, 8,760, 80, 440 करोड, 1200, 37 लाख, 100 यूनिट); "सात" still heard as "साथ" at 2.64 s; designed gaps 0.3-1.1 s, none clipped. A native listener must judge it |
| Mix | 7 | 7 | NO (cannot prove) | PROXY. -14.0 LUFS (ebur128 on the MP4, LRA 2.8 LU). Voice-over-rest reproduced: median 26.3 dB, p10 21.7, min 16.0 (R2 0.985), well past the 19 / 13 targets. But 26 dB may mean the score is barely audible (creator once called a 16 dB bed "too low"); earshot still flags near-mono, thin bottom, realness p_real 0.51. Not auditioned (`auditioned:false`) |
| Polish | 7 | 7 | NO | PIXELS. Two caption breaks still split a postposition (claimed fixed), g2 cues badly early, logo not profile photo, tiny type, sparse entrances |
| Realism / honesty | 8 | 8 | yes | PIXELS + arithmetic. Hypothetical framing, identity labels, illustration labels, "31x" factor on the house row, loss caveat |

**Verdict: NOT SHIPPABLE yet (five axes at 7; Voice and Mix need a human ear regardless).** Closer than v3: cuts SFX regenerated and aligned, odometer, end-card row label and most cues are fixed. Two items the builder listed as fixed are not: the caption breaks and the g2 word cues (worst: "30 नवंबर").

## Checks of the requested fixes (since review 5)

| Fix claimed | Result |
|---|---|
| Word cues snapped to voiced onsets | **PARTLY.** g3, g4, g7, g8 (after "440"), g9, g10 within about +-0.15 s. **g2 still wrong** (table below). g1 "ये रिएक्टर", g5 "भारत के परमाणु बेड़े" and g6 "80% / जवाब" lead by 0.3-0.55 s |
| "30 नवंबर" in scene 2 | **NOT fixed.** Card cut at 6.176 s (cuts.json and picture spike 6.20 s) and "30" highlighted at 6.18 s; the voice has silence 6.83-7.36 s and says "30" at ~7.36 s (Whisper 7.22 s, "नवंबर" 7.54 s, "को" 7.94 s). Card and highlight are **~1.2 s early**; at 6.88 s the caption highlights "को" in dead silence. Cause visible in `site/timing.js`: g2 word times are spread over 4.40-7.44 s with "को" 0.7 s long (absorbing the pause), and "RAPP-8," gets 0.43 s while the voice spells it out (~0.9 s) |
| Cut SFX from regenerated `audio/cuts.json` | **FIXED.** `cuts.json` (02:35) is newer than `timeline.json` (02:33) and matches the picture-cut spikes within 1-2 frames (1.47, 4.37, 6.20, 11.87, 14.5, 17.13, 20.23, 24.9, 28.8, 32.1, 35.97, 39.9, 44.1, 47.43, 50.5 s). 3-9 kHz transients sit within +-0.1 s of 8 of 15 cuts, others +0.15-0.25 s (cannot separate from speech sibilance). Earshot: onset-on-visual-event 88 %, no "visual event with no sound" line any more |
| Caption breaks not splitting "साल/के", "महीने/में" | **NOT fixed.** Full-size crops: 29.5-31 s "630 मेगावॉट × साल / **के** 8,760 घंटे × 80%" and 36.2-38 s "औसत भारतीय घर महीने / **में** करीब 100 यूनिट" |
| End-card house row labelled with speed factor | **FIXED.** "हर घर = 6.9 सेकंड की बिजली · यहाँ 31× तेज़ गति में"; 82.3 s / 31 = 2.65 s per 12-house cycle, matches the frames (12 lit at 52.0 s, 1 at 52.5, 3 at 53.0, 6 at 53.5) |
| Ring/label clearance at 52-53 s | **OK but tight.** Ring top dot is clear of the label (~60 px). Ring bottom to the caption top ("लाइक, शेयर, सब्सक्राइब") is only ~8-10 px at 52.0-52.5 s |
| Odometer reaches 440 as voice says it | **OK.** 309 at 33.2 s, 431 at 33.5, 440 at 33.7 s; voice "440" 33.86 s (Whisper); caption highlights "440" at 33.7 s. Leads by ~0.15 s (reads as anticipation) |
| Hook gap after "बिजली?" | Voice-only gap is now **0.32 s** (1.61 -> 1.93 s; v3 0.40 s). The cut (1.444 s) lands before the word ends (1.61 s) and the next caption already highlights "ये" at 1.5 s while "बिजली" is still sounding. Acceptable, not tight |

### Page timing vs voice (page = `timing.js`, voice = energy segments + Whisper on the final audio)
g2 (worst): रावतभाटा page 5.07 vs voice 5.66 (-0.6); राजस्थान 5.62 vs 6.30 (-0.7); **30 6.18 vs 7.36 (-1.2)**; नवंबर 6.36 vs 7.54; को 6.73 vs 7.94; इसमें 7.44 vs 8.06 (-0.6); पहली 7.81 vs 8.36; चेन 8.36 vs 8.80; रिएक्शन 8.60 vs 9.06; अभी 9.64 vs 10.06 (-0.4).
g1: ये 1.44 vs 1.93 (-0.5); रिएक्टर 1.59 vs 2.12 (-0.5); 7 2.64 vs 2.64 (0).
g5: भारत 25.87 vs 26.30 (-0.4); बेड़े 26.79 vs 27.18 (-0.4). g6: जवाब 32.07 vs 32.64 (-0.57; the cut to the odometer lands inside the spoken "80 प्रतिशत"); मेगावॉट -0.3; घंटे -0.4. g3 words are 0.25-0.4 s late instead (700, 630). g4, g7, g9, g10 fine.

## Remaining defects, ranked (timestamp -> fix)

1. **g2 cues, 5.0-10.4 s** (see table). Rebuild g2 word times from the voice (Whisper/forced alignment on `voice.wav`), give "RAPP-8" its spelled-out duration, and put the "30 नवंबर 2026" card cut at ~7.3 s (or keep the cut at 6.18 s and delay the "30" highlight and the card's number reveal to 7.36 s). Re-check the chain-tree cascade start (~8.8 s "चेन").
2. **Caption breaks, 29.5-31.9 s and 36.2-38.1 s.** Use a non-breaking space or explicit `<br>` so the postposition stays with its noun: "630 मेगावॉट × / साल के 8,760 घंटे × 80%" and "औसत भारतीय घर / महीने में करीब 100 यूनिट". Add a build assertion that no line starts with के / में / को / का / की / से / पर / ने.
3. **Early cues in g1, g5, g6 (0.3-0.57 s):** re-time "ये रिएक्टर" (1.93 / 2.12 s), "भारत के परमाणु बेड़े" (26.3-27.2 s), "80% / जवाब" (31.84 / 32.64 s); move the 32.074 s cut to ~32.5 s so the odometer scene starts on "जवाब".
4. **Sparse entrances, 0.3-0.7 s each:** 20.2 s (title + faint grid only, strip empty), 28.8 s (one row of four), 32.1 s ("=" and "0"), 47.4 s (title and a thin bar). Bring the first two rows / strip fill / recap rows in within 0.2 s of the cut. Plus the quiet windows 6.5-7.3 s (30 card + tree, voice silent) and 10.2-11.0 s (tree complete, caption only): add one slow ambient move on the hero (tree pulse, card stamp) rather than only the scan band.
5. **Hook visual:** 0-1.44 s is a static, grainy, over-exposed bulb frame (upper half blown out); swap for a cleaner bulb photo or de-grain and darken the top, and give the first 1.4 s one visible event (plate counter tick, stamp) to raise Hook above 7.
6. **Mix (listen test):** the music bed sits 26 dB under the voice (median); if it sounds absent on a phone, raise the bed ~4-6 dB in gaps and keep the 13 dB minimum. Earshot minors (near-mono, thin sub, p_real 0.51) remain. Check by ear: "सात" at 2.64 s and 53.9 s (Whisper "साथ"), the 0.62 s pause before "37 लाख" (41.4-42.0 s), the 0.53 s pause before "30" (6.83-7.36 s), cut taps inside speech, and whether the SFX duck makes some whooshes inaudible.
7. **End card identity (50.5-60 s):** it shows a code-atom roundel and **@nerdlogic.co**, not the creator's profile photo; `script.md` says "profile photo". Confirm the nerdlogic brand is the brief (the repo's own handles are @sandesh_explains / @sandeshexplains); if so, note it in `script.md`; if not, replace with the profile photo (>= 200 px) and the right handle. Move the ring up ~20 px so it clears the caption.
8. **Small type at 360 px:** top chip (~8 px), photo credits and source lines, month labels, house-row label, chain caption are unreadable in a feed. Keep credits (CC BY-SA obligation) but raise to >= 26 px at 1080 wide where space allows, and make the hook's caveat ("अगर पूरे 630 MW पर चले · अभी ग्रिड से नहीं जुड़ा") larger since the spoken hook ("बना सकेगा") has no caveat of its own.

## Honesty / arithmetic (re-checked)
630,000 x 8,760 x 0.8 = 4,415,040,000 kWh = 441.5 crore (voiced about 440, box shows 4,41,50,40,000). / 1,200 = 3,679,200 = 36.8 lakh; the 440 crore / 1,200 route gives 36.7, shown as "36.7" then "37 लाख घर". 1,200 kWh / 630,000 kW = 6.857 s (shown 6.9, voiced 7). Meter and ring run real time; house row is 31x and says so. "7 सेकंड" is at 100 % power while the 37 lakh figure uses the 80 % year (stated on the chips). Facts remain tier B (`research/sources.md`: secondary reports); primary pages should be opened once before posting. Typos: none found in the Hindi/English strings legible at full size.

## What I could not prove
Voice naturalness and pronunciation, music/voice balance by ear, whether cut taps are audible, and whether the nerdlogic brand is the brief.
