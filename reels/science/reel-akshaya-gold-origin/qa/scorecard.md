# Scorecard — reel-akshaya-gold-origin ("आपका सोना: तारों की राख?"), revision 3
Build only; nothing posted, scheduled or published (May 2027 slot parked behind the traction gate). **Not shippable.** The earlier self-scored all-8 is withdrawn.

## Independent scores (fresh reviewer agent on revision 3; details in qa/independent-reviews.md)
| Axis | Score | Note |
|---|---|---|
| Hook | 6 | frame 0 composed, collision plate added, but the flash is weak and the plate small |
| Story | 6 | chain is clear and hedged; missing collision→neutron-rain link; "पर बहस जारी है" has no antecedent |
| Motion | 7 | everything moves; magnetar and 52–54 s ring are weak |
| Voice | 6 — unheard, NOT cleared | gates pass (coverage 0.94–1.02, 2.59–3.57 w/s, timbre 0.94–0.98), but "टक्कर", "सोना", "टूटता", the CTA need a native listen |
| Mix | 7 — unheard | earshot launch-grade 91 %, 0 critical, **1 major: salient hits 1.92/s vs ≤1.86** (narration alone is 1.78/s, so the floor is the voice); voice-over-music median 25.5 dB, min 14.1 dB; −14.2 LUFS, −1.8 dBTP |
| Polish | 6 | small text, ghosting, glow streaks (partly addressed after the review) |
| Realism | 6 | NASA footage credible; CG coins/magnetar weaker |
The last mini-batch of fixes (coins without blending, separate yield markers, larger sub-lines, "उदाहरण: 2017 की टक्कर" tag, caption disclosure) was checked on frames and lint only, not re-scored by a reviewer: expect Polish/Realism to move by at most a point.

## Gates on the delivered `reel.mp4`
ffprobe: H.264 1080×1920 30 fps yuv420p, AAC stereo 48 kHz, **60.000 s**, 37.1 MB, decodes clean · loudness −14.2 LUFS, −1.8 dBFS peak · `overlay-lint` 0 findings (240 samples) · motion gate 0 static windows (min diff 1.83) · 0 missed word cues · semantic clip QC 7/7 PASS by builder, 5 of 7 visuals questioned by reviewer 2 (see clip-status) · end card verified by eye on a frame from the delivered file: nerdlogic atom-bracket logo, `nerdlogic.co`, LIKE/SHARE/SUBSCRIBE, visible ≈ 6 s.

## What the audit changed (first-hand sources, see research/sources.md)
31,000 t (WGC) replaces 25,000 t; yield estimates attributed separately (HEASARC ≈1 Earth mass of gold at most; Goddard hundreds of gold+platinum); hook hedged ("शायद", LIGO "about half"); old-collision wording no longer implies the 2017 event made our Sun and Earth; credit "NASA's Goddard Space Flight Center/CI Lab"; Akshaya Tritiya 9 May 2027 confirmed on Drik Panchang.

## What still blocks 8 on every axis
1. **Native listen** to g1, g3, g4, g6, g7, g8 and the CTA (voice cannot be cleared by any tool here).
2. **Voice/script re-take (g2, g7, g8):** add a line tying the collision to the neutron rain, give "पर बहस जारी है" an antecedent ("सोने के स्रोत पर बहस जारी है"), say "कोर की फ्यूज़न"; g2 sits at 3.57 w/s.
3. **New footage:** a purpose-built gas-cloud → Sun/Earth render for scene 5 (so the 2017 kilonova clip is not reused), a stronger hook collision (render or NASA merger frame in the first 3 s), a hero element for 52–54 s, a 3D magnetar.
4. **Mix:** salient-hit density 1.92/s is voice-driven; only a different narration cadence moves it.
5. Draft tagline "विज्ञान और टेक, आसान भाषा में" needs the creator's OK.
6. Publish-week re-checks: Drik Panchang again, NASA media-usage wording for SVS 12740, Patel et al. full text, any newer WGC figure.


## Rev 5 (25 Dec 2026) independent scores: NOT SHIPPABLE
| Axis | Score | Note |
|---|---|---|
| Hook | 7 | frame 0 composed, voice at 0.0 s; the 3 s payoff is a small glow |
| Story | 7 | g8 now has an antecedent; g6 and the closing line are unhedged |
| Motion | 7 | merge retimed; flash late/clipped; motion gate 1 window at 1.27 (17.7 s, scene fade) |
| Voice | 6 (7 if earshot accepted) | never heard; Whisper-noisy words listed above |
| Mix | 6 (8 if earshot accepted) | launch-grade 91 %, one major (hits 2.00/s), voice-over-music min 8.8 dB |
| Polish | 6 | tiny text, sparse recap, caption on bright coins |
| Realism | 7 | all non-real pictures labelled; own CG Sun/Earth is schematic |
Commit of the cut: 8b637cc0. Delivered file: 1080x1920 30 fps, 60.000 s, 40.2 MB, -14.1 LUFS, -1.9 dBFS, decodes clean; overlay-lint 0; clip gate 7/7 PASS.

## Rev 6 (25 Dec 2026) independent scores: NOT SHIPPABLE
| Axis | Score | Note |
|---|---|---|
| Hook | 7 | payoff bigger (shock ring, wash) but still in a small panel under four text layers |
| Story | 7 | g6 and g9 hedged; bridge to heavy elements is only an on-screen chip; g6 step unsourced |
| Motion | 7 | merge lands on the word; recap cards still; 3 near-threshold motion windows |
| Voice | 7 | numbers only; never heard |
| Mix | 7 strict / 8 if earshot accepted | launch-grade 91 %, voice over music median 24.7 / min 13.5 dB, one major (hits 1.98/s) |
| Polish | 6 | magnetar plate text clipped; many labels < 24 px; empty lower thirds; flash band-clipped |
| Realism | 7 | all non-real pictures labelled; nebula/Sun artwork weak |
Cut commit 774c728b. File: 1080x1920 30 fps, 60.000 s, 39.2 MB, -14.1 LUFS, -1.9 dBFS, decodes clean; overlay-lint 0; clip gate 7/7 PASS; Facebook caption 207 chars.

## Rev 7 (25 Dec 2026) independent scores: NOT SHIPPABLE
| Axis | Score | Note |
|---|---|---|
| Hook | 7 | text card plus two blobs in a panel; low spectacle |
| Story | 7 | clear and hedged; Akshaya tie never spoken; g7 crams three facts |
| Motion | 7 | real NASA/Blender motion; static stretches 16-18 s, 24-28 s |
| Voice | 7 (8 if earshot accepted) | never heard |
| Mix | 7 (8 if earshot accepted) | launch-grade 91 %, voice over music median 24.7 / min 13.5 dB, one major (hits 1.98/s) |
| Polish | 6 | flash slab, magnetar plate occludes glow, nebula seam, dim labels |
| Realism | 7 | nebula dot cloud reads as noise |
Cut commit 318f4c62.

## Rev 8 (25 Dec 2026) independent scores: NOT SHIPPABLE
| Axis | Score | Note |
|---|---|---|
| Hook | 7 | text-heavy opening; first NASA picture at 9.5 s |
| Story | 7 | clear and hedged; g7 packs three facts; Akshaya tie unvoiced; nucleus counter needs "schematic" |
| Motion | 7 | quietest 24-29 s, 33-35 s, 46-51 s |
| Voice | 7 (8 if earshot accepted) | never heard |
| Mix | 7 (8 if earshot accepted) | launch-grade 91 %, voice over music median 24.7 / min 13.5 dB, one major (hits 1.98/s) |
| Polish | 6 | gas-cloud scene still weak, magnetar plate, empty lower halves of recap and end card |
| Realism | 7 | gas cloud/Sun/Earth artwork looks amateur |
Cut commit 55c87bf6.

## Rev 9 (25 Dec 2026) independent scores: NOT SHIPPABLE
Hook 7, Story 7, Motion 7, Voice 7 (8 if earshot accepted), Mix 7 (8 if earshot accepted), Polish 7, Realism 6. Cut commit 96ad7f82. Blockers: human listen; script/voice items (item 6); Realism needs volumetric gas/new footage; small code items listed in independent-reviews.md.

## Rev 10 (26 Dec 2026) independent scores: NOT SHIPPABLE
Hook 7, Story 7, Motion 7, Voice 7 (8 if earshot accepted), Mix 7 (8 if earshot accepted), Polish 7, Realism 6. Cut commit 0b9dea03.
