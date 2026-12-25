# RAPP-8 reel — QA scorecard

## Round 8 (25 Dec 2026): footage build from the creator's ten Grok clips
**Reviewer: the build session's own self-review. NOT independent.** The assignment forbade new sessions and subagents, so the independent-reviewer requirement is **not met**; nobody but the builder has scored this render. Nobody has listened to the audio; earshot is the voice/mix gate (creator ruling 23 Dec).

| Axis | Round 7 (independent, still-photo build) | Round 8 (self) | Basis |
|---|---|---|---|
| Hook (0–3 s) | 7 | **8** | The bulb photo (blown out, soft for 1.4 s) is gone. Frame 0 is moving footage of lit homes at dusk with the question headline, plate and meter; voice from 0.04 s; at 1.93 s the cut lands on a man walking to the reactor building under the stopwatch ring, "7 सेकंड" voiced at 2.64 s. |
| Story | 8 | **8** | Script, order and numbers unchanged (one cause chain, honest "not on the grid yet" framing, assumptions and grid-loss caveat on screen). |
| Motion | 7 | **8** | Footage under 11 of the 16 shots (hook, name+place, chain reaction, IPHWR, gross/net, question, 365 days, 80%, average home, grid losses) on top of the live meter and data animation; no photo with Ken Burns remains except the NASA map in scene 8. Entrances that were sparse for 0.3–0.5 s now sit over moving footage. `change-cadence` was not run (advisory since 1 Nov). |
| Voice | 7 (proxy) | **8 by the 23 Dec ruling** | Voice, takes and timing are unchanged. Earshot on the final mix: **launch-grade, 0 critical / 0 major**; on the narration alone: *uncertain*, p_real 0.58 (5 of 15 windows lean synthesized: 0:16–0:20, 0:32–0:36, 0:40–0:44, 0:52–0:57), which is the cloned voice. Whisper hears every key number; "सात" is still heard as "साथ" at 2.64 s (recogniser spelling, not audibly checked). **No human has listened.** |
| Mix | 7 (proxy) | **8** | `tools/finish.py` default duck moved from .62 to **.8**: −14.0 LUFS, −1.1 dBTP, voice over music+SFX median 23.7 dB, p10 19.3, min 13.4 dB (targets 19 / 13). Earshot: launch-grade, music presence 92 %, salient hits 1.85/s (limit 1.86), 71 % of visual events have a hit; minors: realness p_real 0.56 (code-made score + clone), near-mono. |
| Polish | 6 | **8** | `overlay-lint` 0 findings (0.5 s step, 120 samples) after the tag move (a tag touched the "हमेशा पूरी ताकत नहीं" headline once). AI tags are 26 px; the two smallest strings (17 px map label, 19 px footnote) raised to 22 px. Devanagari strings added this round are NFC and proofread; captions unchanged. Cuts checked on frames at +0.03 s and +0.2 s for ten cuts: footage is present at scene entry. End card verified by eye: nerdlogic roundel (asset hash equals `assets/brand/nerdlogic-profile.jpg`), @nerdlogic.co, LIKE · SHARE · SUBSCRIBE. Remaining nit: credit/legend lines are still ~8 px at 360 px width. |
| Realism / honesty | 8 | **8** | Every footage window is tagged "AI वीडियो · चित्रण" and, where it could pass for the plant, "RAPP-8 नहीं" / "असली RAPP-8 नहीं"; the skyline is labelled a symbolic city; the NASA map is credited. Footage is generic (no RAPP-8 imagery exists in this set), soft at 480p, and the turbine does not visibly spin. |

**All axes ≥ 8 on the self-review. Not confirmed by an independent review**, so do not read this as the repo's "shippable" verdict: the standing rule asks for independent scores, and the earlier independent reviewers (rounds 1–7) never saw this render. Everything below is what would change that call.

## Gates run on `reel.mp4` (60.000 s, 1080×1920, 30 fps, H.264 + AAC stereo, 34.5 MB, clean decode)
- Semantic clip QC (`semantic_clip_qc.py`): **11 used windows, 11 PASS** (self-review notes per window in `qa/semantic-qc/review.json`); two raw clips (shot08, shot11) pass only as windows. See `qa/semantic-qc.md`.
- `overlay-lint`: 0 findings. Loudness −14.0 LUFS, true peak −1.1 dBTP. Earshot: `qa/earshot/critique-mix.txt`, `realness-narration.txt`.
- Render: two 30 s slices through `scripts/render.mjs` (video windows seeked per frame, `__seek` returns a promise), slices concatenated losslessly and muxed with the unchanged audio (PCM md5 identical to the file earshot analysed).

## Known gaps / what a reviewer should look at
1. Independent review of this render (voice, mix, polish) — not done.
2. A person should listen to the voice once (the narration-only earshot score is uncertain) and check "सात" at 2.64 s and the pauses before "30" and "37 लाख".
3. Scene 8 is still a NASA still with a zoom; four optional re-roll prompts (orbital pass over India, a visibly spinning turbine, a lake-side reactor, an Indian night street) are in `qa/reroll-prompts.md`.
4. Sources are tier B (NPCIL / WNN / PIB / Wikipedia via secondary reports); primaries were never opened (`research/sources.md`). Re-check status on the posting day.
5. Footage is 480p AI video upscaled 2×; soft at full size, convincing at phone size. The clip set shows cooling towers, a Gulf-style skyline and a turbine that does not turn, so the labels carry the honesty.

---
## History (rounds 1–7, still-photo build, independent reviews in `qa/review-agent*.md`)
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
