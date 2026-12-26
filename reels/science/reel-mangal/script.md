# Reel — "Kal raat jo laal bindu dikhega, wo taara nahi, Mangal hai" (nerdlogic.co, Shastra ya Science)

Publish target: Thu 18 Feb 2027 (evening). Hindi voice-over, English-free on screen except numerals/units. BUILD ONLY: nothing is posted.

**Two-sentence film:** Mars looks like a star but sits 10.14 crore km away; a bike at 60 km/h would need ~193 years, light needs 5 min 38 s, so what you see is Mars five minutes ago. Honest ending: this is *not* a close year, and real spacecraft fly curves.

## Why this reel (Shastra ya Science mode)
- **One scale question:** "वो कितनी दूर है?" (how far is the red dot).
- **One verified calculation, assumptions shown:** 101,415,244 km ÷ 60 km/h ÷ 8,766 h/yr = 192.8 yr (constant 60 km/h, straight line, Mars frozen at its closest distance). Light: 101,415,244 km ÷ 299,792.458 km/s = 338.3 s = 5 min 38 s.
- **One concrete visual comparison:** the bike on a village road vs a light dot on the same true-scale lane (when light arrives the bike has gone 5.6 km).
- **Honest caveats preserved:** not a record year (2003: 5.58 crore km, ~1.8x closer), opposition and closest approach are two events (19 Feb 21:13 IST vs 20 Feb 05:43 IST), Jupiter is brighter than Mars that night, the Moon is ~97 % lit, rover clip is illustrative and Mangalyaan was an orbiter.
- Every figure and its tier is in `research/sources.md` (DE421 computation, cross-checked with EarthSky and the ALPO snippet; ISRO / NASA pages unreachable from this sandbox, so they are tier-B and flagged). Publish-week re-check list is at the bottom of that file.

## Benchmark to beat
Previous reel on this machine: `reel-makar-sankranti` (scorecard H8 S8 M8 V7 Mix8 P8 R8; voice not heard by a human). Concrete ceiling: 12 AI clips full-bleed under an almanac layer, date ribbon through-line, every number computed with a labelled source spread, recap card + roundel end card, change-cadence 0 stretches, mix −14 LUFS with voice over music median 23 dB.
This reel does three things Makar did not:
1. **A true-scale race lane** (Earth to Mars drawn to one scale, light dot at a printed ×200 time compression (338 s ÷ 200 = 1.69 s on screen), the bike frozen at a printed 5.6 km): the single scale idea is a picture, not a sentence.
2. **A real-data sky chart** (JPL DE421 positions of Mars, Jupiter, Regulus and the Moon at 21:00 IST from Delhi), so "which dot is Mars" is answered with computed azimuth/altitude and the Jupiter + Moon caveats are drawn, not just stated.
3. **A new footage device — the Dome Slit:** every clip plays inside an observatory-dome arch window with a declination ruler and a registration reticle (instead of full-bleed), which also hides the 480p softness and lets graphics overlap the window edge.

## Style record (Lemo-Opuscar)
- **Chosen: `flat-space-explainer` ("Scale Zoom Explainer")**, read in full. Runner-up: `bauhaus-shapes`.
- **Why it fits:** "a set of numbers shown as shapes to scale" — the whole reel is one scale idea told with flat solid shapes, a corner scale readout, and a "next-stop ring" that locks onto the thing we mean.
- **3 invariants kept:** (1) flat opaque shapes with one shade step, no gradients/blur/outline on graphics; (2) true scale inside each frame, with a readout of the factor whenever time or space is compressed; (3) a sun-colour "look here" ring that locks with a spring and means *the thing to follow* (here: rust = Mars, ring = lock-on).
- **What we adapt:** no lens-eyed mascot (footage and data objects carry the story); footage in a Dome Slit window; Devanagari headlines (Khand 700) and Instrument Serif italic numerals; own palette (below), not the demo's blue/mint/coral.
- Style `STYLE.md` is grammar only; no layout, character or text copied.

## Design system — "Observing Log" (new, not Panchang Patra / not previous reels)
- Ground: dome-night ink `#070B1A` (steps `#0E1530`, `#172046`); static star dots + very slow star-trail arcs (concentric arcs around the pole, rotation a pure function of t).
- Meaning-coded colour: **Mars rust `#E4572E`** (shade `#A83A1E`) = Mars / the thing followed; **light cyan `#8FE3FF`** (shade `#4FB6DA`) = light; **bike amber `#FFC247`** = human speed; **Earth blue `#4D8DFF`** = Earth; chalk `#F2EDE3` = text; mist `#8C95B5` = secondary.
- Component language: the **Dome Slit** (arch window, chalk hairline, declination ruler ticks on the left edge, reticle ticks); **log plates** (rectangles with a 45° notch top-left, mono tag `LOG 03 · दूरी`); no rounded pills, no cards with shadows.
- Typography: Khand 700 (Devanagari + Latin display), Instrument Serif italic (big numerals, odometers), Fragment Mono (tags, readouts), Noto Sans Devanagari 700 + Inter 700 (captions, plain 40 px, word-highlighted, no background/border).
- New technique: the race lane + compression readout; the computed sky chart.

## Script (spoken Hindi, 11 breath groups) — exact text in `script.json`
g1 hook · g2 line-up and rise · g3 the question + 10.14 crore km · g4 the bike · g5 193 years / 2220 · g6 light 5:38, a 5-minute-old Mars · g7 not a record year (2003) · g8 spacecraft curve, Mangalyaan · g9 where to look (9 pm east, Jupiter, Mars) · g10 comment ask · g11 like/share/subscribe.
CTA: Hindi reel → YouTube too, so the voice says like, share and subscribe; end card shows LIKE · SHARE · SUBSCRIBE with the nerdlogic roundel and `nerdlogic.co`.

## Scene table (voice drives timing; page uses `gs('gN')` / `wk('gN','word')`)
| # | Group | Primary visual | Clip (Dome Slit) | Asset families |
|---|---|---|---|---|
| 1 | g1 | slit with the rooftop dot; lock ring snaps onto the red dot on "मंगल"; headline "तारा नहीं. मंगल." | shot01 | footage, kinetic type, rough ring |
| 2 | g2 | Sun–Earth–Mars line-up built piece by piece (not to scale, labelled), then rise marker at the ENE horizon with 18:05 IST | shot02 → shot05 | footage, flat SVG diagram |
| 3 | g3 | "कितनी दूर?" true-length lane Earth→Mars, counter rolls to 10,14,15,244 km; 264 Moon-distances tick row | shot03 (Mars end inset) | footage, SVG lane, Instrument Serif counter |
| 4 | g4 | bike on the road, speed tag 60 km/h, km odometer running | shot07 | footage, icons, odometer |
| 5 | g5 | year odometer 2027→2220 beside the lane; bike dot crawling; "193" | (graphic) | data object, kinetic numerals |
| 6 | g6 | race lane at "×200 time": light dot arrives in 1.7 s, bike dot at 5.6 km (invisible); clock 5:38; then Mars 5 min old with `−5:38` tag | shot09 → shot12 | footage, race lane (new), clock |
| 7 | g7 | four true-scale bars (2003, 2018, 2025, 2027) with the ratio 1.8× | (graphic) | data bars |
| 8 | g8 | straight line vs curved transfer path, dates 5 Nov 2013 → 24 Sep 2014, ~67 crore km path (ISRO, tier A); surface clip labelled illustrative | orbit diagram (shot17 dropped: rover morphs, not in the film) | footage-free diagram, SVG path |
| 9 | g9 | computed sky chart at 21:00 IST Delhi (Jupiter, Mars, Regulus, Moon 97 %) | shot14 → shot15 | footage, real-data chart |
| 10 | g10 | comment ask on the chai clip + prompt chip | shot20 | footage, kinetic type |
| 11 | g11 | end card: roundel, @nerdlogic.co, LIKE · SHARE · SUBSCRIBE, recap rows (5 key numbers), loop-echo behind | shot01 (loop echo of the hook; shot22 dropped: second red orb grows) | brand, footage |
Families used: AI footage, flat SVG data objects, real-data (DE421) chart, kinetic Devanagari type + odometers, brand roundel/end card, icons, rough ring strokes, synth score + SFX, cloned voice = 9 (≥ 6). No scene is footage-only or text-only; every scene has an independent moving data layer.

## Gates (this reel)
- Clips: all 12 are AI video (Grok Imagine) and are labelled "AI वीडियो" on screen where a clip fills the slit, and in the caption. None may show readable text/logos: shot02 tube lettering is cropped/blurred per `qa/clips.md`; shot17 drifts away from the first-frame rover (Curiosity-like) into a different rover, so only 0–2.6 s is used. The Uluru-like rock in shot15 is not Indian and is cropped to the sky/point in the slit.
- The red dot in sky clips stays star-small (no giant planet); shot12 is the only disk.
- Voice: OmniVoice speed 1.0 cloned from the liked opening take (`voice/ref/h1_ref.wav`), Whisper match ≥ 80 and coverage 0.93–1.08, pronunciation terms checked, ≤ 3.6 words/s per take, no tempo change.
- Voice and mix are measured, not auditioned: no human has listened.
