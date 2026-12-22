# Scorecard — reel-dandi-namak ("एक चुटकी नमक", 60.00 s) — NOT SHIPPABLE by the all-axes-≥8 bar

Three independent fresh reviewers scored the cut (rounds 1–3 below). The last review scored the delivered file on real frames; Voice and Mix are capped because **no human has listened**.

| Axis | Round 1 | Round 2 | Round 3 (final) | Notes |
|---|---|---|---|---|
| Hook | 7 | 8 | **8** | frame 0 composed, voice at 0.00 s, face clear, chips on words |
| Story / script | 8 | 8 | **8** | one cause chain, honest ending (1931 pact, law not repealed), facts in `script.md` |
| Motion | 7 | 6 | **6** | footage moves in every scene, but: salt-worker double-exposure for ~4 frames near 29.7–30.1 s, the woman glides without a gait (20–26 s), the end ground (salt macro) is nearly static for ~11 s |
| Voice | 7 | 7 | **7 (cap 8)** | all gates pass (coverage 0.943–1.057, ≤3.5 words/s after inserted pauses); not heard by a human |
| Mix | 8 | 7 | **7 (cap 8)** | −13.9 LUFS, −2.2 dBFS, voice over rest median 22.6 dB / min 13.0 dB; earshot launch-grade, 0 critical / 0 major; not heard by a human |
| Polish | 7 | 6 | **7** | layout clean, 0 text-audit breaches; the 60,000 card covers the market man's mouth, the "24 DAYS · ABOUT 385 KM" label sits on the strip ticks, tiny sub-labels on the 1931 card |
| Realism | 6 | 6 | **6** | stand-in footage is honestly tagged, but the "Dandi" coast clip shows a modern tower, Sabarmati men wear modern trousers, and the opening is an AI animation of an archival-style photo of a real person (provenance unknown) |

## Single blocker
**Footage quality (Motion 6, Realism 6), not the page.** The remaining weak points are in the Grok clips themselves (modern structures, a ghosted segment, a gliding walk, a near-static macro), plus the two owed re-rolls below. Exact re-roll prompts: Drive folder `1JJLjbJiJZq9EoAUTXE5nTAQyus2AE6lw`, `REROLL-20dec.md` (shots 05, 10) and `DANDI-REROLL-PROMPTS-ROUND2.md` (shots 11, 02, 07, 06, 03, 08, 01). Even with new clips Voice and Mix stay at the listening cap until a person plays the file.

## Owed and not done
- **Re-rolls 05 and 10 (owed, not done, not claimed).** Not used in this cut. Slots are wired: save the new clips as `src/s05.mp4`, `src/s10.mp4`, run `tools/prep_clips.sh` after adding `05 10` to its list, set `OWED = { s05: true, s10: true }` in `site/index.html`, re-render the slices that contain them (g3 ≈ 12.9 s, g8 ≈ 36.7 s), re-splice, re-mix.
- Small page fixes not yet applied (need one re-render): move the 60,000 card to the lower half; offset or trim s06 around 29.7–30.1 s; tag wording at 0–4 s should say the opening is AI-animated from a photograph of a real person; move "24 DAYS · ABOUT 385 KM" off the tick line; "60" chip touches the headline for ~0.3 s.
- Human listen to "दांडी", "अठहत्तर", "शेयर", "नर्डलॉजिक" and the whole mix.
- Tier-A reads of PIB / Gandhi Heritage Portal / Britannica (78 vs 79 companions, distance wording, "over 60,000 jailed"); all facts here are Wikipedia, tier B.
- Credit and source for the opening still (see `caption.md` open items).

## Gates on the delivered file (`reel.mp4`)
60.000 s, 1080×1920, 30 fps, H.264 + AAC 48 kHz stereo, 60.4 MB, −13.9 LUFS, −2.2 dBFS; `tools/motion_gate.py` 0 windows below 1.5 (min 1.94 at the end card); `tools/text-audit.mjs` 0 breaches (safe zone, caption band); earshot critique: launch-grade (21 of 23 metrics, 0 critical, 0 major). End card verified by eye on frames at 53–59.9 s: nerdlogic logo ring, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, rotating facts strip, held about 7 s. `scripts/overlay-lint.mjs` was not run (it requires a `#stage` page structure this reel does not use; `text-audit.mjs` is the equivalent here).
