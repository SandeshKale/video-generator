# Independent review 5: RAPP-8 "पूरा साल, 7 सेकंड" (frozen copy `reel_v3.mp4`, byte-identical to `reel.mp4`)

Reviewer did not build this reel. Audio was NOT heard. I formed my view from frames first and read review-3/4 afterwards.
"PIXELS" = seen on extracted frames (69 frames at the requested times, 45 frames at the *measured* cut times, contact sheets at full size and at ~360 px per frame, frame-diff and crop checks on the MP4). "PROXY" = measured on the audio (ffmpeg silencedetect/ebur128, faster-whisper medium on the final MP4 audio, regression against `audio/voice.wav`) or read from the builder's JSON.

## Score table (>= 8 required)

| Axis | v1 | v2 | v3 | >= 8? | Basis |
|---|---|---|---|---|---|
| Hook | 6 | 7 | 7 | NO (borderline) | PIXELS + PROXY. "7 सेकंड" is on screen at 2.6 s and voiced at ~2.74 s (met). Frame 0 now has the 1,200-unit plate. Still: grainy posterised bulb, and the gap after the first question is 0.40 s (not the ~0.10 s the builder reports) |
| Story | 8 | 8 | 8 | yes | PIXELS. One cause chain, the 72-day strip and kW chip set up the maths, the 7 s hook is paid off in the end card |
| Motion | 6 | 7 | 7 | NO | PIXELS + frame-diff. No near-static stretch in the central region (0 windows < 1.2 mean diff over 0.5 s), but 5 scene starts are still sparse for 0.5-1 s, and the end-card house row is non-physical (see Realism) |
| Voice | 6 | 7 | 7 | NO (cannot be proven without a listen) | PROXY only. Recogniser hears every key number right; "सात" still heard as "साथ" twice; visual cues lead the voice by 0.2-1.0 s in several sentences (new finding, below) |
| Mix | 7 | 7 | 7 | NO (cannot be proven without a listen) | PROXY. -14.0 LUFS / -1.2 dBTP verified; voice-over-rest reproduced (median 25.1 dB); but the per-cut tap/whoosh SFX are placed from a stale `cuts.json` (new defect) |
| Polish | 7 | 7 | 7 | NO | PIXELS. The v2 credit overprint, legend wording and dimmed placeholders are fixed; two caption breaks still split postpositions; the end-card row still contradicts its label; tiny type at 360 px; end card shows a logo, not the profile photo the script promises |
| Realism / honesty | 8 | 8 | 8 | yes | PIXELS + arithmetic. Hypothetical framing and identity labels are good; tier-B sources and the end-card row cap it at 8 |

**Verdict: NOT SHIPPABLE as is.** Five axes are 7. Voice and Mix cannot be raised above 7 on proxies and need a human ear. Two defects found here are mechanical and cheap to fix (stale `cuts.json`; `timing.js` not aligned to the final take), and fixing them is the biggest available improvement.

## Arithmetic (checked by hand)
- 630,000 kW x 8,760 h = 5,518,800,000 kWh; x 0.8 = 4,415,040,000 kWh = 441.5 crore (voiced "करीब 440 करोड़", 0.3 % rounding, the exact figure is shown in the box "4,41,50,40,000 kWh", Indian grouping correct).
- 8,760 x 0.8 = 7,008 h (shown "= 7,008 घंटे" at ~31.5 s, correct).
- 4,415,040,000 / 1,200 = 3,679,200 = 36.8 lakh, shown and voiced as 37 lakh; 440 crore / 1,200 = 36.7 lakh also rounds to 37. 
- 1,200 kWh / 630,000 kW = 0.0019048 h = 6.857 s, shown as 6.9 and "7 सेकंड". Top meter: 51 s / 6.857 = 7.4 homes, shows "7 घर" at 51 s (consistent).
- 72 days from 19 Sep to 30 Nov: 11 + 31 + 30 = 72 (correct). 365 x 0.8 = 292 / 73 (a simplification; the strip is labelled illustrative).
- Fleet factor: 56,681 million units / (8,080 MW x 8,760 h = 70,780.8 million) = 80.08 % (shown 80.1 %, correct). 700 vs 630 bars: 0.90 on a zero baseline.
- 12 houses x 6.857 s = 82.3 s (label "≈ 82 सेकंड" is arithmetically right at full power).
- Unstated nuance: "7 सेकंड" is at 100 % power; 37 lakh homes uses the 80 % year (8.6 s per home). The chip says "अगर पूरे 630 MW पर चले", so it is not wrong.
- 440 / 37 lakh / 6.9 s are consistent across hook, scenes, recap, end card and caption.md.

## Hook (7): PIXELS + PROXY
- Voice-only energy (`audio/voice.wav`, thresholds -34/-40/-45 dB all agree): first question 0.03-1.61 s, then silence until **2.02 s**, a **0.40 s** gap (v2: 0.57 s). The builder's "0.10 s" target is the inserted pause, not the total gap; the take itself carries ~0.3 s.
- Whisper on the final MP4 audio: "सिफ" 2.52-2.74, "साथ" (= सात) 2.74-2.94, "सेकंट" 2.94-3.16. On screen the "7 सेकंड" slam is fully formed by 2.7 s (frames at 2.5/2.6/2.7/2.8/2.9 s: starts fading in ~2.55 s). So the word is voiced from ~2.74 s and shown ~0.15 s ahead of it: payoff at or before 3.0 s is MET (v2: voiced 2.90 s).
- The first scene cut is at 1.57 s (frame-diff spike), inside the gap, with the headline and ring ready. Good.
- Frame 0: bulb photo (still grainy/posterised with a blown-out pale window shape in the upper half), headline, tickers and the "1,200 यूनिट (kWh)" plate are all present at t=0 (v2 had the plate only at ~0.5 s). Caption visible at t=0. The hook is hypothetical in every line ("अगर पूरे 630 MW पर चले / अभी ग्रिड से नहीं जुड़ा", "सकेगा").
- Why not 8: the first 1.6 s are a static photo with a plate (only the tiny top meter moves), the number slam is at 2.6 s, and the bulb frame is still the weakest image in the reel.

## Motion (7): PIXELS
- Frame-diff on the central region (y 160-1260, x 150-930): no 0.5 s window with mean diff < 1.2; the scan band / ring / meter keep every frame alive. Hard cuts are clean at +-0.1 s: no double-exposed text in any of the 15 cut triples (checked at the measured cut times, not just cuts.json times).
- Measured cut times (frame-diff spikes): 1.57, 4.47, 6.47, 12.03, 14.60, 17.33, 20.40, 24.50, 28.93, 32.07, 36.10, 40.07, 44.17, 47.10, 50.57 s. Average scene length 3.4 s.
- Sparse moments (content-light for >= 0.5 s):
  1. 47.10-47.7 s recap card: outline + vertical bar only, rows arrive at ~47.8 s.
  2. 20.4-21.1 s 365-day strip starts as 3 rows, dimmed chips below (lower half empty for ~0.7 s).
  3. 32.07-33.0 s odometer "0" with one dashed placeholder; y 1160-1330 empty.
  4. 28.93-29.7 s multiplication: first row only, three dashed ghost rows.
  5. 7.2-8.2 s chain tree: top-heavy, lower 35 % empty until the cascade fills (~9 s).
  Lower-band content std at scene starts is lowest at 28.9, 20.4 and 32.1 s.
- End card (50.6-60 s) is well filled and changes every ~1-3 s (ring, houses, text), but see Realism for the house row.

## Voice (7, PROXY only)
- Whisper (medium, Hindi) on the final MP4 audio hears the key numbers correctly: "630 MW", "8,760", "80 %", "440 करोड यूनिट", "100 यूनिट", "1200", "440 करोड भाग 1200", "37 लाग घर" (लाख), "700 मेगा वौट", "630". Recogniser misspellings that I treat as ASR noise on a cloned voice: "रियक्टर", "नवमबर", "रेक्षन", "परीक्षन", "लाग", "नर्डलोजिक डौट सियो".
- The word that matters most, "सात", is heard as "साथ" at 2.74 s (hook) and 53.96 s (CTA), same as v2. Cannot be resolved without a native listener.
- Flow (energy segments): designed gaps 0.40 s (after the hook question), 0.62 s (6.92-7.54 s after "राजस्थान"), 0.65 s, 0.70 s, 0.9 s before the maths; no internal silence over ~0.35 s inside a phrase. Voice stops at 54.5 s; the last 5.5 s of the CTA hold carry music only.
- **New finding: on-screen cues lead the voice.** `site/timing.js` (drives captions, scene cuts, cues and the SFX list) is not aligned to `audio/voice.wav`/`audio/timeline.json` (which agree with Whisper). On the 6 groups with identical word counts, page-minus-audio word starts range from -0.67 s to +0.41 s (mean |offset| 0.12-0.40 s); the worst group is g2 ("नाम: RAPP-8 ... 30 नवंबर को ... चेन रिएक्शन ..."): the page highlights "30" at 6.44 s, the voice has a silence at 6.92-7.54 s and says "30" at ~7.54 s. The visual cut to the "30 नवंबर 2026" card is at 6.47 s, about 1.0 s before the number is spoken; caption highlights run ahead of the voice by 0.5-1.0 s across that sentence (frame check: caption highlights "बार" at 8.2 s while the voice says "इसमें" at 8.24-8.54 s). Elsewhere the lead is 0.1-0.5 s (g1, g5, g6, g9), which reads as anticipation; 0.8-1.0 s does not.
- Not auditioned by me or, per mix-report.json (`auditioned: false`), by the builder.

## Mix (7, PROXY)
- VERIFIED (ffmpeg ebur128 on the MP4): integrated -14.0 LUFS, LRA 2.6 LU, true peak -1.2 dBFS.
- Voice-over-rest, my own method: I replicated the voice chain from `tools/finish.py` (compress + normalise of `voice.wav`), regressed it against the *actual MP4 audio* (R^2 = 0.988, gain 1.216), and measured voice / residual in 250 ms windows (125 ms hop) where voice RMS >= 0.6 x global RMS (n = 350). Result: **median 25.1 dB, p10 21.7 dB, min 12.9 dB** (builder: 26.4 / 22.5 / 13.1). With a looser gate (>= 0.25 x RMS, n = 367): median 24.9, min 10.0, 0.8 % of windows below 13 dB. Lowest windows: 43.00 s (12.9 dB, the decaying tail of "घर", where a success/boom SFX lands), 0.0 s (16.1), 45.6, 46.25, 19.25, 33.6 s (17-18 dB). Targets (median >= 19, min >= 13) are met except the single 43.0 s window at 12.9 dB. Caveat: the residual includes AAC noise, which makes this a slightly conservative figure; the reconstruction assumes the builder's chain code.
- **New defect (regression vs v2): the per-cut tap + whoosh SFX are stale.** `audio/cuts.json` is dated 2026-12-06 09:19 (the v2-era cut list: 1.888, 5.269, 7.221, 12.75 ... 50.941); `voice.wav`, `timeline.json`, `timing.js` and the render are from 2026-12-07 ~19:10. The v3 picture cuts moved 0.32-0.80 s earlier (list above), so every cut tap lands 0.3-0.8 s after its cut, usually inside a spoken word where the 0.97 SFX duck mostly hides it. The audio residual shows the taps at the stale times (peaks at 12.74, 15.22, 21.02, 29.52, 36.76, 40.80, 47.50, 50.97 s). `earshot-final.txt` already flags two visual events with no sound (0:24.50, 0:47.27), which are real v3 cut times. Net effect: the cuts are mostly silent and a few taps land at random places.
- earshot-final: 20 of 23 metrics in range, **one critical: realness p_real 0.48 (code-synthesized feel)**, nearly mono, thin sub. The "launch-grade" wording of the v2 review is not what that file says now. Not auditioned.

## Polish (7): PIXELS
Fixed since v2 (verified): the hook credit/identity overprint is gone (one box, credit line clear below it); legend reads "1 आइकन = 1 लाख घर"; placeholders are dimmed (80.1 % source plate, legend chips, ghost 630 bar); recap rows now start faster; the end-card label reads "पूरी ताकत पर 12 घर का साल ≈ 82 सेकंड"; labels are bigger.
Remaining:
1. **Caption breaks still split postpositions** (the builder says they are fixed): 29.9-32.0 s "630 मेगावॉट × साल / **के** 8,760 घंटे × 80%"; 36.9-38.1 s "औसत भारतीय घर महीने / **में** करीब 100 यूनिट".
2. **End-card house row vs label** (50.6-60 s): the label says 12 homes = 82 s at full power, but the row fills 12 houses in ~3 s (counted lit houses every 0.25 s: 1 to 12 over 52.5-55.0 s, restart, 1 to 12 over 55.5-58.0 s) while the ring beside it counts 0 to 6.9 s in real time. The row is a 27x time-lapse with no factor printed, next to a real-time ring. Ring's top dot also touches the label line at 52-53 s.
3. **End card is a logo mark, not the profile photo**: script.md says "profile photo" and the standing rule asks for the creator's photo (>= 200 px) with the handle; the frame shows a "<⚛>" atom-code roundel and the handle **@nerdlogic.co** (the repo standing handle is @sandesh_explains / @sandeshexplains for Hindi). The brief may have asked for the nerdlogic brand: if so, say so in the notes; if not, fix it.
4. **Small type at 360 px** (viewed at 360 px wide): top chip legible but small (~8 px), but the chain caption "चित्रण: चेन समझाने को...", source lines, photo credits, month labels, legend and the end-card row label are ~5-6 px and unreadable in a feed. Credits are a CC BY-SA obligation as well as caption.md, so at least keep them readable on a larger device.
5. Odometer shows "437 करोड़ यूनिट" at 34.0 s while the voice is already saying "440" (34.0-34.5 s): the count-up lags the word by ~0.1-0.3 s (minor).
6. Safe zone: all text and objects are inside x 150-918 and y 150-1536; photo bands and backgrounds bleed full-width (acceptable). Captions sit at y ~1420-1500. 9.4 s CTA hold satisfies >= 2.5 s.
7. No typo found in the Hindi/English strings readable at full size. caption.md alt text is ~850 characters (<= 1000); hashtags: 5.

## Realism / honesty (8): PIXELS + arithmetic
- Hypothetical framing in every hook line and chip; "अभी परीक्षण जारी" voiced and shown; identity labels on all photos ("पास का राणा प्रताप सागर बांध, रिएक्टर नहीं", "700 MWe PHWR का मॉडल (असली प्लांट नहीं)", "ककरापार (गुजरात): इसी डिज़ाइन की यूनिट, RAPP-8 की नहीं", "प्रतीकात्मक शहर"); chain tree, 365-day strip and power-line drawings are labelled as illustrations; loss caveat voiced, boxed and repeated in the recap; credits on screen and in caption.md.
- Weak: every fact is tier B (`research/sources.md`: primaries not opened); the "73 दिन बंद" chip turns a capacity factor into days off; the tree dominantly shows doubling next to a small "औसतन 1 से 1" note; the end-card row (Polish 2).

## Remaining defects, ranked (timestamp -> concrete fix)
1. **Stale `audio/cuts.json`** (all 15 cuts, 0.32-0.80 s off): regenerate it from the real picture cuts (1.57, 4.47, 6.47, 12.03, 14.60, 17.33, 20.40, 24.50, 28.93, 32.07, 36.10, 40.07, 44.17, 47.10, 50.57) and re-run `tools/finish.py`; add a build check that `cuts.json` is newer than `timing.js`. Fixes the two silent events earshot flagged.
2. **`site/timing.js` not aligned to the final take** (g2 worst: "30" cue 6.44 s vs voiced ~7.54 s; card and captions ~1 s early; g6 up to 0.67 s, g8/g10 0.3-0.7 s): rebuild `timing.js` from `audio/timeline.json` (or Whisper on `voice.wav`) via `tools/make_timing.py`, then re-render. Re-check that scene cuts still land on sentence starts, and that the date card appears with "30 नवंबर". The SFX events that read `timing.js` (chain blips, drops, bell, timpani) are early by the same amounts.
3. **End-card house row** (50.6-60 s): light one house per 6.86 s ring cycle (12 houses = 82 s, real time) or print a speed factor ("27x तेज़") and keep it off the real-time ring. Move the ring's top dot clear of the label.
4. **Caption breaks** at 29.9 s and 36.9 s: force breaks "630 मेगावॉट × / साल के 8,760 घंटे × 80%" and "औसत भारतीय घर / महीने में करीब 100 यूनिट".
5. **Sparse scene entrances** (47.1, 20.4, 32.07, 28.93, 7.2 s): bring in the first two rows / the strip's legend / the "1 करोड़" chip within 0.3 s, or start the recap with the 630 MW and 8,760 rows already drawn.
6. **Hook**: trim the 0.40 s gap by ~0.15 s (cut the take, not speed it), put a motion burst in the first 1.5 s (number tick or stamp on the 1,200 plate) and replace/de-grain the bulb frame.
7. **End-card identity**: confirm @nerdlogic.co and the roundel are the creator's brief; otherwise use the profile photo and @sandeshexplains.
8. **Small type**: raise source/credit/legend lines to >= 26 px at 1080 wide or drop the non-credit ones; keep credits.
9. **Listen test** (cannot be done here): "सात" at 2.7 s and 54 s, "लाख" at 42.8 s, the 43.0 s window (12.9 dB), the cut taps after fix 1, music under "राजस्थान ... 30" at 6.5-7.6 s, and the realness critical in earshot (synthetic score).

## What I could not prove
- Voice naturalness and pronunciation (no audio playback); the mix balance by ear; the effect of the cut SFX on the first syllables.
- Whether the end-card brand/handle matches the brief (script.md says "profile photo" and the frame shows a logo).
