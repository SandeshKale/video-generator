# Reel — "Makar Sankranti 15 Jan, not 14 Jan" (nerdlogic.co, Shastra ya Science)

## Benchmark to beat
Previous reel on this branch family: `reel-rapp-8-reactor` — Story/Realism 8, Hook/Motion 7, Polish 6→fixed, voice and mix measured, not heard.
This reel does three things RAPP-8 did not:
1. **Real live footage** (12 AI-video clips of kites, ladoos, lanterns) under a hand-built almanac layer, instead of CG/diagram-only scenes.
2. **A date ribbon through-line** (22 Dec → 16 Jan) with a moving sun marker that is wired to the voice: it sits on 14 (struck out), jumps to the shortest day, then walks 24 days with the numbers.
3. **Every claim is a computed, labelled number** (PyEphem check in `research/verify.py`), with the spread of sources shown on screen as a caveat.

## Why this reel
Evergreen-with-a-deadline topic: the 14-vs-15 confusion peaks 10–14 Jan. Hook is a correction ("14 नहीं, 15") plus a reason ("calendar गलत नहीं, समय बदल गया").
No IG data was fetched for this reel (the report needs the creator's session); topic chosen from the creator's brief.

## Design system — "Panchang Patra"
Almanac print: cream paper `#F2E4C4`, maroon ink `#3B1511`, vermilion `#D8351B`, indigo `#1E2A63`, turmeric `#F0A500`, leaf `#2F6B3A`. Rozha One + Noto Sans Devanagari + Inter + Space Mono. Hard offset-shadow cards, rough.js hand strikes, vermilion wipe cuts.
Colour code: vermilion = the thing to remember (15 / the day that grows), indigo = the other date (14), turmeric = the sun/progress.

## Script (spoken Hindi, 11 groups) — see `script.json` for the exact text
g1 hook · g2 sun enters after sunset (≈21:10) → festival 15 by panchang (no holiday clause) · g3 Lohri/Sankranti/Pongal · g4 22 Dec shortest day 10h19 · g5 15 Jan 10h31, +12 min · g6 half a minute a day, "दिन बढ़ने लगे हैं" (the word उत्तरायण is no longer spoken) · g7 why January: 24° drift · **g7b the moment drifts ~6 h later each year, back in leap years; this year it fell at night so 15** · g8 kites + til-gud · g9 question + send · g10 like/share/subscribe.
The earlier "सरकारी छुट्टी 14" clause was removed from the audio, graphics and caption on creator decision (unverified, see `research/sources.md` row 4).

## Scenes and asset families
| Scene | Group | Primary visual | Families |
|---|---|---|---|
| 1 hook | g1 | full-bleed kite clip + 14 struck / 15 circled | footage, rough.js, kinetic type |
| 2 | g2 | sunset clip + 17:00–22:00 evening bar with sun marker | footage, data object |
| 3 | g2/g3 | calendar clip + stamps (no holiday stamp) | footage, stamps |
| 4 | g3 | three festival plates + clip | footage, icons |
| 5 | g4 | 24-h day bar counting to 10 h 19 m | footage, data object |
| 6 | g5 | two bars on a broken axis, +12 min | data object |
| 7 | g6 | sun arcs low → high + 24 half-minute cells | SVG, data object |
| 8 | g7 | zodiac wheel rotating 24° | SVG |
| 9 | g7 | 24-day grid, 24° ≈ 24 days | data object |
| **9b (new)** | **g7b** | **"moment drift" strip: a clock-time axis (00:00–24:00) with a 17:45 sunset marker; one dot per year (2024 ≈03:00 on 15 Jan, 2025 ≈09:10, 2026 ≈15:10, 2027 ≈21:10 highlighted) climbing +6 h per ordinary year, with a jump back (about 18 h) between 2024 and 2025 (the leap year); the 2027 dot lands to the right of the sunset marker and the label flips to "15 जनवरी". Labelled "≈, गणना से · schematic"** | **data object, SVG, kinetic type** |
| 10 | g8 | kites / sesame / ladoo / lanterns clips + caveat plate | footage, icons |
| 11 | g9 | friends send-prompt clip + 14?/15? chips | footage, icons |
| 12 | g10 | loop-echo clip, profile roundel, LIKE/SHARE/SUBSCRIBE | footage, brand, kinetic type |
Families: footage, rough.js strokes, SVG/DOM data objects, icons, kinetic type + captions, brand roundel, synth score + SFX, cloned-voice TTS (8).
No humans are drawn or illustrated; the two people in shot 20 are in the supplied footage only.

## Honesty labels
AI-generated footage is labelled "AI-generated clips" in the caption (and as a small tag on the end card). Day lengths: "दिल्ली के आँकड़े". Time: "≈21:10 (स्रोत 21:06–21:14)". Drift strip: "≈, गणना से (साल की लंबाई 365 d 6 h 9 min)" and schematic; only the 2027 time comes from sources, the other years are computed. No government-holiday claim is made anywhere.
