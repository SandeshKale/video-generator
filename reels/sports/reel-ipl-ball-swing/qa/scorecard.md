# Scorecard — IPL ball swing (May 2027 sports slot) — 24 Dec 2026
Final `reel.mp4`: 1080×1920, 30 fps, **60.000 s**, stereo, 12.9 MB, decodes clean, **−14.1 LUFS / −1.6 dBTP**. Nothing posted.
**Self-scored by the builder — NOT an independent reviewer** (the user said no new subagent this session). Voice and mix are measured by earshot, not heard by a person.

## Evidence
- **earshot (final mix): launch-grade 0.914**, 19/22 in range, 0 critical, 0 major (`qa/earshot-final.json`). Music presence 67 % of 5 s windows (≥ 62 % target), crest 2.4 LU, final_lu +4.6 LU (in refs), end_lu +1.9 LU (minor, aim was ~1 LU), fade 0 s. Voice over music+SFX: median 24.5 / p10 18.7 / **min 14.0 dB (≥ 13)**.
- Candidates: A (loud sting+tail) close 0.857, 1 major final_lu +7.2; B (quieter sting) identical, because the loud part was the music tail swell; **C/D (tail ×0.45) launch-grade 0.914**. Lesson: the ring-out tail, not the sting, set final_lu. (Same fix is applicable to Azad.)
- Voice: OmniVoice clone at speed 1.0 from the liked opening take (`audio/takes/ref.wav`); no speed-up. Words/s per take 3.0–3.54 (limit 3.6, `qa/readback-large-v3.json`). Whisper-medium coverage in the pipeline: g1/g2/g3/g4/g8 ≥ 0.95; others 0.92–0.97 with the usual numeral/English spellings (137 → "137", IPL → "आईपीएल"). **Pronunciation gate (large-v3 read-back):** every script word heard correctly after two re-takes: "ओस" had been heard as "उस" (g6 re-rolled with "ओस पड़ती है"); "देखिएगा" → "देखना" (g7b). Remaining: "गेंद" heard "गेन" in g6b/g7b (Whisper spelling, not flagged by ear). Voice stem alone: earshot "needs work" only for the missing music and p_real 0.65 (< 0.77, minor, cloned voice).
- Layout: all text inside x 150–918, y 140–1536; captions plain 40 px; `ILLUSTRATIVE SIMULATION · NOT MATCH FOOTAGE` tag in every frame; end card = nerdlogic logo (checked by eye on frames 50/52/56 s: logo, `nerdlogic.co`, LIKE/SHARE/SUBSCRIBE, no personal photo).
- Devanagari: on-screen strings proofread against `script.json` `cap` (captions are rendered from it word by word); cards: "स्विंग?", "हवा देर से छूटती है", "स्विंग = असंतुलन", "उल्टी = रिवर्स स्विंग", "कम रफ़्तार काफ़ी", "गीली गेंद = फिसलन", "दूसरी पारी · 10 ओवर बाद", "फ़ाइनल 30 मई", "आईपीएल फ़ाइनल (रिपोर्ट के मुताबिक)". **Found and fixed:** card c6 reads "पहले, खुरदरी" (leftover wording) → acceptable but the gauge label "स्रोत अलग-अलग" is kept to flag differing sources.

## Axes (self-score; all ≥ 8 required to ship)
| Axis | Score | Why |
|---|---|---|
| Hook | 7 | Question + red ball curving from frame 0, flash/jolt, voice at 0.0 s; but it is a drawn sim, not a gripping real shot |
| Story | 8 | But/Therefore chain (two sides → separation → push → speed flips it → dew → ball change → final 30 May), loop closes on "which side is polished?" |
| Motion | 7 | Particles/streamlines, gauge, dew, counters move continuously; compositions are held ~5 s per scene, no camera |
| Voice | 7 | earshot trusted per ruling; stem not launch-grade (p_real 0.65); two mispronunciation re-takes done |
| Mix | 8 | earshot launch-grade 0.914, margin 14.0 dB, ending in refs |
| Polish | 7 | Clean layout, no overlaps seen on frames; lower third of the picture is caption-only; flow lines show a small ragged artifact near the right edge in g5b |
| Realism | **4** | **No video at all; a Canvas2D illustration. This is the single blocker** (rule: ultrarealistic video only) |

**Shippable: NO.** Single blocker: Realism. Exact re-roll prompts for six clips are in `qa/reroll-prompts.md`; each must pass `scripts/semantic_clip_qc.py` before replacing its scene. With real clips (Realism ≥ 8) and a motion pass on the held scenes, Hook/Motion/Polish are expected to reach 8.
