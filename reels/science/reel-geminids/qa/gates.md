# Geminids reel — production gates (7 Dec 2026)

## Physics / realism review
| Claim on screen or in voice | Check | Verdict |
|---|---|---|
| 150 per hour | IMO 2026 calendar ZHR 150 (RMG gives 120). Shown as "एकदम अँधेरे आसमान की गिनती (IMO, ZHR)": an ideal-sky rate, not a promise | OK, labelled |
| Meteors come from 3200 Phaethon dust | IMO/NASA: the Geminids' parent body is the asteroid 3200 Phaethon | OK |
| Earth passes through the stream every December | The orbit diagram uses JPL elements (a 1.271 au, e 0.890), drawn to scale from above, with the tilt dropped (labelled) | OK, labelled |
| Grains the size of sand, 35 km/s | IMO entry speed ~35 km/s; grains mm to sub-mm size. The grain is shown magnified and labelled "कण, बड़ा करके" | OK |
| 3600 / 150 = 24 s; 2–3 per minute | Arithmetic. The dial is labelled "तेज़ किया" and "औसत, असली में अनियमित" | OK |
| ~15 under city light | Our estimate: r = 2.6, limiting magnitude 6.5 vs 4 → 150 / 2.6^2.5 ≈ 14. Labelled "हमारा अनुमान" | OK, labelled |
| Hanle: India's first dark-sky reserve | DST/IIA, 2022 | OK |
| 13 and 14 Dec, after midnight; Moon has set | PyEphem (`research/sky_check.py`): Delhi moonset 21:07 (13 Dec) and 22:03 (14 Dec); the radiant is highest ~02:17 | OK (the brief asked for 14–15; see sources.md) |
| Radiant in Gemini (Castor/Pollux) | The diagram shows all streaks tracing back to one point | OK, labelled आरेख |
| Photos | Every meteor photo is a real NASA Perseid shot, labelled "पर्सीड" with year and credit. No Geminid photo is passed off as one | OK |

## Devanagari audit
Every on-screen string and caption page was listed and read. Spelling matches across voice, captions and labels. Nuktas are consistent: गुज़रती, हफ़्ते, फ़ेथॉन, रिज़र्व, ज़्यादा, तेज़. Fonts: Mukta (vendored) covers every glyph, and no tofu was seen on the contact sheets.

## Safe zone / overlay lint
`bun scripts/overlay-lint.mjs reels/science/reel-geminids/site 0.25` → 0 findings over 240 samples. Content sits in x 150–918 and y > 140. Captions sit at y 1318–1450, plain 54/48 px.

## v2 re-run (11 Dec 2026)
- Source/page lint: `overlay-lint` 0 findings (248 samples, 62.0 s, step 0.25); page console clean (`errors: []`, no `WT miss` after removing the Jaisalmer cue).
- MP4 check: 62.000 s, 1080x1920, 30 fps, 1860 frames, H.264 + stereo AAC, clean decode, -14.0 LUFS, delivered true peak -1.5 dBTP (earshot).
- Voice: silence 31 %, a stop >= 0.4 s every 3.3 s (voice_pause_report); heard text in audio/qc3.json. Not heard by a person.
- Mix: voice over music+SFX median 21.8 dB, p10 18.1, min 15.3 dB (250 ms windows inside words). earshot final: launch-grade, 21/23 in range.
- Eyes-on: 62 frames of the final MP4 (1 per second) plus spot frames at full size, incl. calendar, bar/dial split, end card and the loop frame.
- The named `reel-render-guardrails` pipeline is not in this repo, so the equivalent checks above were run instead.
