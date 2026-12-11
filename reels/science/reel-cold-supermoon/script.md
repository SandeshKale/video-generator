# Cold Supermoon — script, style record, shot list

**Two-sentence story:** December's full Moon is the closest of the year, so it looks 7.8 % wider and about 16 % brighter than an average full Moon — but the famous "14 % bigger, 30 % brighter" is the same Moon measured against the smallest full Moon of the year. One baseline, said out loud.

**Mode:** Shastra ya Science — one scale question ("kitna bada, kitna ujala?"), one verified calculation (distance → size → brightness), stated assumptions (average-Moon baseline), one concrete comparison (two Moon discs / squares to true scale), honest caveats (instant is the MORNING of 24 Dec; viewing evenings of 23 & 24).

## Why this reel / Benchmark to beat
Previous reel in this thread: `reel-rbi-repo-hike` (green ledger, Grok clips + canvas cards, scored Voice 7 / Polish 7, not shippable). New here that it did not have: (1) a through-line **distance ribbon** that gains markers on their words (356,740 / 384,400 / ~406,000 km) in every scene; (2) **true-scale objects** (two moon discs 1.0775:1, two squares 1:1.16, per-year closest-Moon bars from our own ephemeris calculation); (3) a different, flat star-poster identity; (4) the voice is cloned from the channel's existing take so the channel keeps one voice. Lessons from RBI applied from the start: placeholders for late cards, end card complete ≥ 2.5 s before the end, labels ≥ 26–32 px, no overlays on faces, bottom scrim fades out (no hard edge).

## Style record (Lemo-Opuscar)
- **Chosen: `flat-space-explainer`** (runner-up `bauhaus-shapes`). Why: a set of numbers shown as shapes to scale; a Moon story is discs, rings and orbits.
- **Three invariants kept:** (1) solid flat shapes with one shade step and no outlines/blur; (2) glow = two hard concentric rings; (3) true scale inside each frame with a ruler/readout (our distance ribbon).
- **Adapted:** no guide character (house rule: no cartoon humans); the corner scale ribbon becomes a top ribbon; subtitles plain 46 px bottom-centre (house caption rule); palette/fonts our own (night indigo, ice = this Moon, lavender = average Moon, ember = smallest Moon / the other baseline, sun yellow = "look here"; lime only on the end card; Baloo 2 + Mukta + Azeret Mono).
- **Blender-first rule (19 Nov 2026):** not applied — the delegated brief fixes this reel to Grok clips + HTML/canvas motion graphics (same route as the RBI reel). Noted so it is a conscious exception.

## Script (final, 164 spoken words)
See `script.json` (A = on-screen Devanagari, B = spoken). Breath groups g1–g9; voice = OmniVoice clone of the channel's accepted take.

## Shots (voice-aligned; starts come from `site/timing.js`)
| # | type | beat | picture |
|---|---|---|---|
| 1 | CLIP 01 | hook, 0 s | moonrise behind apartments; headline "साल का सबसे बड़ा चाँद?", two "?%" chips |
| 2 | CLIP 02 | "कितना बड़ा? कितना उजाला?" | city Moon; chips 24 Dec 2026 / Cold Supermoon |
| 3 | CLIP 03 | full-Moon instant | rooftop family; big 06:58 IST |
| 4 | MG | instant + distance | analog dial 06:58, odometer to 356,740 km, "देखिए: 23 और 24 की शाम" |
| 5 | CLIP 05 | average distance | coin and Moon; 384,400 km |
| 6 | MG | subtraction | two to-scale bars, gap 27,660 km |
| 7 | CLIP 07 | division | 384,400 ÷ 356,740 |
| 8 | MG | result | odometer 1.078; two discs 1.0775 : 1; 7.8 % wider |
| 9 | NASA LROC Moon map render (replaces clip 09) | size | close-up Moon; "7.8 % बड़ा" |
| 10 | MG | brightness | two squares 1 vs 1.0775²; 16 % |
| 11 | CLIP 12 | name | winter Moon; "कोल्ड मून" |
| 12 | MG | perigee | orbit ellipse, Moon moving to perigee; ribbon gains ~406,000 km |
| 13 | CLIP 14 | other baseline | sea Moon; "14 % / 30 %" in ember |
| 14 | MG | baseline | ember card (smallest Moon) vs lavender card (average); "आधार एक ही रखो" |
| 15 | CLIP 17 | since 2018 | clouds Moon; "जनवरी 2018 के बाद" |
| 16 | MG | proof | bars: closest full Moon per year 2018–2028 (our PyEphem) |
| 17 | CLIP 15 | viewing | thali (steel ring) and Moon; "23 और 24 की शाम" |
| 18 | MG | comment | "किस दिन देखेंगे?" two day buttons + bubbles |
| 19 | CLIP 20 | send | friends on rooftop; send arrow |
| 20 | CLIP 22 | loop echo | moonrise again; "7.8 % बड़ा · 16 % उजाला" stamps |
| 21 | END | CTA | nerdlogic profile, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, recap card |

Camera/motion: clips are the camera; MG moves are eased entrances, odometers, the moving Moon on the orbit, a slow ground ring, sparkles. 12 Grok clips (AI), labelled "AI VIDEO · ILLUSTRATIVE" on every clip shot; the clip audio is dropped.

## Asset families (≥5): Grok video clips (AI), flat canvas motion graphics, data objects to true scale (discs, squares, bars, orbit), kinetic type + odometers, own ephemeris calculation, branded profile end card, synth score + SFX, cloned voice.

## Clip gate (all 12 viewed as contact sheets): see `qa/scorecard.md`.

## Audio brief
Cold glassy pad + sparse bell pulses, slow tempo, a held pad swell on the perigee scene, soft tick on each odometer landing, a low "whoomp" under the stamps; voice ≥ 19 dB over the bed target (audible bed preferred by creator); no music over the first word.

## Final cut notes (10 Dec 2026)
- **Spoken script trimmed from 166 to 153 words** to fit 60.0 s with the cloned voice and natural pauses, **never by speeding the voice up**. The first full take ran to 65.0 s. Cuts: "कितना उजाला?" (hook), "नज़दीक मतलब बड़ा।", "यह कोल्ड मून है।" merged into "यह कोल्ड सुपरमून है, क्योंकि चाँद अपनी कक्षा के सबसे नज़दीकी बिंदु, पेरिजी, के पास है।", and the spoken "किस दिन देखेंगे? कमेंट में बताइए।". The comment question lives in caption.md and the pinned comment instead. Final voice ends at 58.62 s (silence 31 %, a stop >= 0.4 s every 3.5 s); the end card is up from 54.6 s and fully built by ~57 s.
- **Shots 18 (comment card) and 20 (loop echo) have zero length** (their spoken lines were cut); the code skips them, the base build skips them, 19 shots are on screen. Shot 8 (1.078 + discs) starts at "भाग दो" and runs 2.1 s; shot 11 (Cold Supermoon) is 1.9 s.
- **Voice:** OmniVoice, every take cloned from the channel's accepted RBI-reel opening take (one voice across the channel). Groups g1-g11 (g9/g10/g11 = "23 या 24 की शाम", "भेजिए उसे", CTA, each its own breath group so sentence pauses are real). Whisper coverage 0.96-1.07; g3's number phrase was heard in Whisper's own spelling ("सथाइस हसार चेहसो साथ"), all words present; the g6 take heard "खोल्ड सुपरमून" (Whisper spelling of "कोल्ड"), g9-g11 hear the brand as Latin "nerdlogic .co". Not auditioned by ear.
- **Style record** (see top of file): `flat-space-explainer`, runner-up `bauhaus-shapes`. Blender-first rule not applied (the brief fixes the clip route: 12 Grok clips + canvas graphics); disclosed in the scorecard.
