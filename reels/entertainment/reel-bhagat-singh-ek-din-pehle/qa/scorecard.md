# Scorecard — "एक दिन पहले" (Bhagat Singh, Shaheed Diwas). 25 Dec 2026. SELF-REVIEW by the build session (not independent; no subagents; no human has listened). NOT SHIPPABLE: four axes are 7.

| Axis | Score | Why |
|---|---|---|
| Hook | 7 | Frame 0 is already composed (date strip, headline, struck-24 sheet, "?" slot), the voice starts at 0.00 s and "एक दिन पहले" lands at ~4 s with the 23 sheet slamming in. But the footage under it (a blank gridded sheet with a slow push) barely moves. |
| Script | 8 | One cause chain about a date: fixed 24th, hanged on the 23rd; age in days, 1929, the leaflet line, staying to be arrested, 116 days, the 7:15-7:30 range, "96 years on", a comment ask. Honest ranges where sources differ. Open: the leaflet line is the commonly quoted Hindi translation, not verified here (marxists.org does not resolve from the build machine). |
| Motion | 7 | Every shot has its own animated object (struck calendar sheets, name cards, day odometer, word-lit quote, 116-cell tracker, clock arc, year counter, typed tribute). The footage in shots 1, 7, 8 and 11 is near-static. |
| Voice | 7 | Cloned voice, every take <= 3.6 script words/s, no speed-up. Four takes (v2, v8, v9, v14) needed the model speed parameter at 0.74 (a deviation from speed 1.0). Earshot on the narration alone: uncertain, p_real 0.56, windows at 8-12 s, 40-44 s and 52-57 s lean synthesized. Earshot on the mix is "close", not launch-grade, so the earshot-trusted voice gate is not met. |
| Mix | 7 | Earshot on the final mix: "close", 0 critical, 2 major (visual events have no new sound attack within +-100 ms; music heard in 58 % of 5 s windows, none in the voice-dense stretches). Measured: -14.1 LUFS, sample peak -1.7 dBFS, voice over music+SFX median 21 dB, p10 19, min 14 dB (the min >= 13 target holds). |
| Polish | 8 | `overlay-lint` 0 findings (0.5 s step, 120 samples). Captions plain 40 px, <= 2 lines, below the content; safe zones respected; Devanagari proofread on frames of the final MP4 (two fixes made after the first render: the "संसद भवन" eyebrow became "असेंबली", the on-screen "marxists.org" source label was dropped because it could not be verified). End card verified by eye: nerdlogic roundel, `nerdlogic.co`, LIKE · SHARE · SUBSCRIBE, "तय 24 मार्च · हुआ 23 मार्च 1931". Cover 3 words, checked on the grid mock. |
| Realism | 8 | All 12 footage windows PASS the semantic gate (7-item checklist, objective checks, sha256-bound); shot04 (elderly speaker close-up) was RE-ROLLED out. 480p, soft. A woman on a platform stands for the "age" beat (labelled symbolic). Every shot carries "AI दृश्य · सांकेतिक". |

## Gates
- Semantic clip QC: 12/12 windows PASS (`qa/semantic-qc/out/semantic_qc.json`, `qa/semantic-qc.md`); raw shot04 RE-ROLL, not used.
- Container: 60.00 s, 1080x1920, 30 fps, H.264 + AAC stereo, 44 MB, clean decode.
- Earshot: `qa/earshot/critique-final.txt` (mix, "close"), `qa/earshot/realness_narration.txt` (narration, uncertain 0.56).
- Cadence: advisory only (2-second rule removed as a gate).

## Single blocker, and what clears it
The picture does not move enough in the hook and four other shots, and the voice/mix are not launch-grade by earshot. Concretely: (1) re-roll shot01 as a calendar that visibly flips (prompt in `qa/reroll-prompts.md`) to lift Hook/Motion; (2) one human listen to the hook (v1/v2) and the 52-57 s CTA, or re-record those takes after rewording to heavier words so they pass at speed 1.0; (3) the leaflet line against the marxists.org Hindi archive. Also publish-day re-checks listed in `research/sources.md`.

## Follow-up pass (25 Dec, after the first push): mix experiments, no change to the shipped render
Goal was Mix/Voice 8 through earshot "launch-grade". Tried, each measured with `earshot critique` on the muxed file:
- Proportional sidechain (bed held RATIO dB under the voice) instead of a fixed hard duck: keeps soft word tails clear (voice over music median 21 dB, min 14 dB) and is what the shipped mix uses.
- A transient (click) on every picture cut and on the flash that follows it: fixes the "no sound onset at the visual events" major issue (11 of 15 misses to 1), but pushed AAC true peak up unless kept quiet (click gain 0.22).
- A 72 bpm low frame-drum/pluck groove kept out of the voice band: music presence in 5 s windows moved between 25 % and 62 % with tiny level changes (a pass is >= 62 %). Best stable result was 50-58 %: either 1 critical (50 %) or 2 majors (58 % plus no onsets).
None reached "launch-grade", so the shipped mix (commit 760476e3: "close", 0 critical, 2 major) stays and Mix/Voice stay 7. The experiment scripts were not kept (tools/mix.py is the shipped version). Not tried: re-recording the four slowed takes (v2, v8, v9, v14) with heavier-syllable wording at speed 1.0, and designed push-ins on the footage for Hook/Motion; both need a re-render and re-mix, and Voice/Mix would still be capped by the music-presence result.
Blockers that are not mine to clear: shot01 re-roll (calendar flip) for Hook/Motion, a human listen to the hook and CTA, the leaflet wording against the Hindi archive (marxists.org is not reachable from the build machine).
