# RAPP-8 reel — QA scorecard (final state)

Independent reviewers: fresh agents (reviews 1–7, files `qa/review-agent*.md`) that did not build the reel. **Nobody can hear audio in this environment**, so Voice and Mix are judged on proxies only (Whisper re-transcription, silence/energy measures, ffmpeg loudness, earshot). A proxy cannot prove a voice sounds natural or a mix sounds balanced; those two axes need a native Hindi listener.

## Scores (>= 8 required to ship)

| Axis | Review 7 (v5) | Basis | Ship bar met? |
|---|---|---|---|
| Hook | 7 | "7 सेकंड" voiced at 2.64 s; frame 0 fully composed. Bulb still was soft and blown out; flicker + de-blow added after review 7 (not re-reviewed) | not proven |
| Story | 8 | one cause chain, setup paid off on the end card | yes |
| Motion | 7 | no near-static stretch (`change-cadence`: 0 stretches, longest 0.50 s); a few scene entrances are still sparse for 0.3–0.5 s | no |
| Voice | 7 (proxy only) | Whisper hears every key number correctly except "सात" → "साथ" at 2.64 s and 53.9 s; not auditioned | cannot be proven |
| Mix | 7 (proxy only) | −14.0 LUFS, −1.2 dBTP; voice over music+SFX median 26.4 dB, min 16.1 dB (targets 19 / 13). 26 dB may mean the music is barely audible on a phone; not auditioned | cannot be proven |
| Polish | 6 → fixes after review | caption breaks, cut times and the g2/g6/g9 cues were corrected after review 7; small type (credits, HUD chip, month labels) is still ~7 px at 360 px | not proven |
| Realism / honesty | 8 | arithmetic re-checked (4,415,040,000 kWh; 36.8 lakh homes; 6.857 s); hypothetical framing, assumptions and the grid-loss caveat on screen; identity labels on photos | yes |

**Honest verdict: not proven shippable.** Story and Realism meet 8. Hook, Motion and Polish are 7 in the last independent review and the final fixes (below) were not re-scored by a fourth reviewer. Voice and Mix cannot reach a proven 8 without a human listener.

## What was fixed across reviews 3–7
- Hook: voice starts at 0.00 s, payoff "7 सेकंड" lands by ~2.7 s; the pause after "बिजली?" was cut from 0.9 s to ~0.32 s (that is the voice's own phrasing gap; a new take would be needed to go lower).
- On-screen cues now follow the voice per sentence (`tools/make_timing.py`: voiced-time axis, per-sentence alignment, spoken-word weights, hand anchors read from Whisper on the final audio for g1, g2, g6, g9).
- Per-cut tap/whoosh SFX use the page's real shot start times (`audio/cuts.json`, regenerated from the page).
- Captions keep postpositions with their word (`साल के`, `महीने में`); one credit line shortened so it no longer wraps.
- End card: @nerdlogic.co, profile photo, LIKE · SHARE · SUBSCRIBE, house row labelled "यहाँ 31× तेज़ गति में", ring clear of the label.
- Odometer reaches 440 as "440" is spoken; edge/safe-zone overshoots removed (`overlay-lint`: 0 findings).

## Measurements (final MP4)
- 1080×1920, 30 fps, H.264 + AAC, exactly 60.000 s.
- Loudness −14.0 LUFS, true peak −1.2 dBTP.
- Voice over rest (voiced frames): median 26.4 dB, p10 ~22 dB, min 16.1 dB.
- `change-cadence`: 0 stretches over 2 s. `overlay-lint`: 0 findings at 0.25 s steps.
- Earshot (`qa/earshot-final.txt`): "launch-grade", 0 critical / 0 major; minor: realness p_real ≈ 0.50 (synthetic voice), near-mono, thin bottom. Earshot is a model estimate, not a listener.

## Known, unfixed
- Voice and mix not auditioned; "सात" heard as "साथ" by the recogniser; the pause before "30" and before "37 लाख" need a native ear.
- Sources are tier B (secondary reporting); NPCIL/PIB/WNN primaries were never opened (`research/sources.md`).
- Small type (credits, source lines, legends) is hard to read at phone-feed size.
- Several scene entrances are sparse for 0.3–0.5 s; the first 1.4 s of the hook is a still photo with a light flicker.
- Realness: the voice is a cloned/synthetic voice; a listener may notice.
- Openverse file hosts were blocked by the sandbox proxy, so no extra open-licence audio/photos were added.
