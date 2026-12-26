# Traction audit and hook variants (24 Dec 2026, render 10)

Build-only; nothing posted. No subagents were used this round (user instruction), so the review below is a **self-review by the build session, not an independent one**. Retention and views cannot be measured here: every number below is a proxy computed from the rendered MP4 (mean absolute frame difference at 10 fps on a 270x480 luma copy, "change"), plus timing facts read from the page and the voice.

## 1. Audit of render 9 (the shipped-candidate before this round)

| Area | Finding |
|---|---|
| Hook 0–3 s | The headline "सितारा नहीं। मंगल।" (the answer) was on screen from frame 0, while the voice said "कल रात दिखाई देने वाला चमकीला लाल बिंदु ..." and only reached "सितारा नहीं" at 2.7 s and "मंगल" at 3.6 s. So the answer was shown 3.6 s **before** the voice said it (spoiler, no open loop). Dot ≈ 2 px at 360 px width; ring carried it. Mean change 0–3 s = 0.95. |
| Retention dips (change < 0.45 per second) | 24–25 s, 25–26 s, 29–30 s, 30–31 s, 37–38 s, 38–39 s, 39–40 s and the end card 54–60 s. These are reading-time holds (assumption list, "5:38" caption, the transfer-orbit diagram, recap card) with small independent motion (pulses, comets, row highlight). Left as they are: shortening them would cut reading time, which the 2-second rule removal forbids. |
| Loop quality | The end card shows the same shot01 sky with the same constant red marker as frame 0, so a loop lands on a similar composition. Audio ends on the CTA, not on a hit; a hard loop is acceptable, not designed. |
| Caption / overlay timing | Plain 40 px captions are on screen at t = 0; overlay-lint: 0 findings. |
| Realism-borderline windows | selfie slit (scene 10, smooth skin), end-card and scene-9 skies (soft 480p). Only new clips lift these; prompts are in `qa/reroll-prompts.md` items 5 and 6. Not changed this round (no new clips). |
| Earshot-uncertain stretch | Whole narration p_real 0.64; the 4–8 s window (the tail of g1 and the start of g2, 5.18–10.4 s) leans synthesized. Existing audio only this round, so not changed. Remedy if a person hears it as stilted: re-roll g2 (`RETRY=g2 SEEDOFF=...`), then re-time, re-mix and re-render. |

## 2. Hook variants built (all use only existing PASS clips and existing audio)

Rendered 0–6 s of each variant on the same page code (`window.HOOKV`):

| Variant | What changes | Answer shown before the voice says it | Visible events in 0–4.5 s (change > 1.0, 30 fps) | Mean change 0–3 s | Mean change 0–4.5 s | Weakest 0.5 s window in 0–4 s |
|---|---|---|---|---|---|---|
| V0 (render 9) | headline "सितारा नहीं। / मंगल।" from frame 0 | 3.6 s too early | 13 | 0.543 | 0.514 | 0.221 |
| V1 | open-loop headline: "वो लाल बिंदु / सितारा?", rust strike bar on "नहीं" (2.66 s), "मंगल।" swaps in on the voice word (3.6 s) | 0 s | 15 | 0.581 | 0.554 | 0.230 |
| V2 (adopted) | V1 plus three radar-ping rings around the dot from frame 0 (graphic overlay, the dot itself stays constant) | 0 s | 15 | 0.621 | 0.594 | 0.272 |

(The first column of numbers uses the 6-second hook-only renders at 30 fps; the per-second table below uses the full films at 10 fps, hence the different scale.)

Decision: **V2** — it removes the spoiler (an open question on screen, answered exactly on the voice), adds a beat at "नहीं" and at "मंगल", enlarges the dot's visible footprint at phone width with the pings, and raises hook motion by about 14 % on the 30 fps measure, with no change to any footage window, the audio or the other 55 s. Hook change is still modest in absolute terms: the hook is a quiet night sky by design.

## 3. Before / after: per-second change, first 8 s (full films, 10 fps)

| Second | Render 9 | Render 10 |
|---|---|---|
| 0–1 | 0.63 | 0.68 |
| 1–2 | 1.61 | 1.65 |
| 2–3 | 0.61 | 0.73 |
| 3–4 | 1.03 | 1.28 |
| 4–5 | 0.51 | 0.54 |
| 5–6 | 5.46 | 5.44 |
| 6–7 | 1.02 | 1.02 |
| 7–8 | 1.09 | 1.09 |

Mean change over 0–3 s: 0.95 → 1.02 (+7 %); 0–6 s: 1.64 → 1.72 (+5 %); whole film 1.745 → 1.752; seconds 6–60 are identical (1.756).

## 4. Gates on render 10
- Semantic clip gate: the one changed composite (hook slit, `qa/semantic-qc-final4/`): **PASS** (self-reviewed, see above). All other windows are unchanged since `qa/semantic-qc-final3/` (4 PASS) and `qa/semantic-qc-gate/`.
- Earshot on the new mix: the audio file is **byte-identical** to render 9 (`cmp audio/final.wav`), so the earlier earshot results apply unchanged (final mix launch-grade, 0 critical / 0 major; per-take realness 0.77–0.88; full narration "uncertain", p_real 0.64).
- Loudness on the new MP4: −14.0 LUFS, −1.2 dBTP, voice over rest median 20.1 dB, min 17.3 dB (strict min 14.2 dB incl. soft tails, from the audio report).
- Overlay-lint on the new page: 0 findings over 60 samples (step 1 s; the hook region was also checked visually at 0, 1.47, 1.92, 2.34, 2.6 s).
- Container: 60.000 s, 1080×1920, 30 fps, h264 + aac stereo, 28.1 MB.
