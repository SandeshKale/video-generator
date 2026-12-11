# Scorecard — Cold Supermoon (`reel.mp4`, 60.000 s, 1080×1920, 30 fps, H.264 CRF 18, faststart)

**Verdict: NOT SHIPPABLE yet — by the repo bar (every axis ≥ 8, no blockers).** The last independent review scored Story 7, Voice 7 and Polish 7. Its one blocker is fixed in the delivered cut but was not re-scored. Voice cannot reach 8 without a human listen.

## Scores
Three independent reviews (separate agents, frames extracted from the MP4; none could hear audio):

| Review | Hook | Story | Motion | Voice | Mix | Polish | Realism |
|---|---|---|---|---|---|---|---|
| 1: first full cut | 7 | 6 | 7 | 7 | 7 | 6 | 7 |
| 2: after the first fix pass (Dec 10) | 7 | 8 | 6 | 7 | 8 | 7 | 6 |
| 3: after the second fix pass (Dec 11) | 8 | 8 | 8 | 8 (unheard) | 8 | 7 | 8 |
| 4: final-cut review (latest) | **8** | **7** (blocker) | **8** | **7** (unheard) | **8** | **7** | **8** |

Review 4 is the latest score. After it I fixed its blocker and the small-text items (below) and re-rendered; **that last render has not been re-scored**. I expect Story and Polish to rise but do not claim it.

## Axes still below 8 (latest score) and why
- **Story 7:** review 4 found a false on-screen line: "असली फ़र्क़ 0.1% से कम" on the closest-full-Moon-per-year chart. The real spread over 2018–2028 is 356,602 → 357,644 km = 0.29%. **Fixed:** it now reads "0.3% से कम". Not re-scored.
- **Voice 7:** nobody has heard it. Per-take Whisper coverage is 0.96–1.07 and the pause report is in band (31% silence, a stop ≥ 0.4 s every 3.5 s, voice starts at 0.00 s), but numerals, "कोल्ड" and the brand are unconfirmed. One known wording issue: "हमने औसत से की" (g7b) is clumsy ("तुलना हमने औसत से की" is better); it needs a re-take, which I did not do.
- **Polish 7:** items from review 4 and what I did:
  - done: source lines enlarged to 35 px and shown earlier; end-card SUBSCRIBE inside the safe zone; NOT TO SCALE pills enlarged; "पेरिजी" stray comma gone from the caption; ribbon labels spaced.
  - not done: the "384,400 ÷ 356,740" scene at ~22 s is thin (a faint Moon behind two lines); the semi-transparent title box over the Moon at ~44 s is busy; small chips are still small at feed size.

## Hook, Story, Honesty
- The hook shows the answer from frame 0 ("7.8% बड़ा · 16% उजाला · औसत चाँद की तुलना में") with a "NOT TO SCALE" tag on the drawn Moon.
- Average-Moon baseline (7.8% / 16%) everywhere; the 14% / 30% numbers appear only in the labelled smallest-Moon beat ("आधार: साल का सबसे छोटा चाँद", then "आधार एक ही रखो: हमने औसत चाँद लिया").
- The perigee card reads ~356,650 km (perigee, 08:30 UTC); 356,740 km is the distance at the full-Moon instant (06:58 IST).
- Viewing: "यह तस्वीर रात की है, पर पल सुबह का है" on the family clip; "23 या 24 की शाम" in the voice and on screen.

## Fixes in this pass (user list)
1. Hook carries 7.8% in the first 3 s; NOT TO SCALE tag on the hook and shot-2 Moons. Done.
2. Empty dashed placeholder boxes removed: cards enter earlier and carry a slow shine. Done.
3. Orbit dots/perigee label: label moved outside the ellipse with a leader line; panel edge at ~43 s moved inside x 150; small text enlarged. Done.
4. Motion: two ambient light bands, pulses on the clock, Earth/perigee, the 2026 bar and the average-Moon ring. `tools/motion_audit.py`: **PASS** (no shot stalls ≥ 1.0/255 over 0.4 s).
5. Music bed raised: voice over bed median 29.5 → 17.9 dB, p10 15.5, min 13.1 dB (a limiter keeps ≥ 15.5 dB in 250 ms windows). −14.1 LUFS, −1.2 dBTP on the MP4. This is the "audible bed" preference; the older 19 dB median target is not met.
6. Shot 9: the unverified 2015 "Super Full Moon" file image is **replaced** by a render of NASA SVS 4720's LROC Moon colour map (public domain; credit NASA/GSFC/Scientific Visualization Studio; no NASA logo). Label: "NASA LRO MOON MAP · ILLUSTRATIVE · NOT TO SCALE". The photo's source and rights were not confirmable here, so it was replaced.

## Gates
- `tools/lint.mjs 0.25` (overlap, safe zone, caption band): 0 findings.
- Delivered file: 1800 frames, exactly 60.000 s, decode-clean, AAC 48 kHz stereo.
- Devanagari: on-screen strings re-read after each change, no typos found (not read by a native speaker).
- Earshot: only `earshot measure` works here (listening commands need torch, blocked by the proxy) — **no earshot listening verdict; audio has not been heard by a person.**

## Before posting
1. Listen once: g2b/g3 numbers, "कोल्ड सुपरमून" (g6), g7b, and the CTA brand "नर्ड लॉजिक डॉट सी ओ" (Whisper hears Latin "nerdlogic .co").
2. Re-record g7b with the better wording if it sounds clumsy (then pause_inject → premix → timing → mix → render).
3. Optional re-score of the latest render.
4. Re-check every number on 22 Dec (`research/moon_check.py`, Space.com, timeanddate, NASA).
