# Scorecard — reel-mangal ("Kal raat jo laal bindu dikhega, wo taara nahi, Mangal hai")

Branch `claude/reel-mangal`. Build only: nothing was posted, scheduled, published or uploaded. Delivered file `reel.mp4` (ninth render, HEAD): 60.000 s, 1080×1920, 30 fps, h264 + aac stereo, 28.1 MB, −14.0 LUFS, −1.2 dBTP (reviewer's ebur128: −14.0 LUFS, −1.6 dBFS true peak). overlay-lint 0 findings (240 samples at 0.25 s).

## Independent scores (last review, render 9, an agent that did not build it; earlier renders reviewed 8 times)
| Axis | Score | Basis |
|---|---|---|
| Hook | 8 | full headline + large lock ring from frame 0, voice starts at 0.0 s, marker snap at 1.75 s and lock at 3.6 s; the dot is only ~2 px at 360 px width, the ring carries it |
| Script | 8 | one scale question, verified chain (10.14 crore km → 193 yr at 60 km/h → 5 min 38 s), assumptions on screen, honest caveats (2003, Jupiter, Moon, curved path, orbiter-only) |
| Motion | 8 | every footage window moves (frame diff 1.3–17.6); each scene has its own moving data layer; end card and scene 8 are the quietest (0.3–0.4) |
| Voice | 8 | earshot launch-grade on the final mix (21/23 metrics, 0 critical, 0 major); takes read as real (p_real 0.77–0.88, g11 at the 0.77 threshold); every take ≤ 3.58 words/s, Whisper coverage 0.94–1.07, speaker similarity 0.94–0.98; cloned at speed 1.0 from the opening take, never sped up. Scored from earshot under the 23 Dec ruling; no human has listened |
| Mix | 8 | voice over music+SFX median 20.1 dB, strict min 14.2 dB; −14.0 LUFS; earshot minors: thin sub bass, code-made score (realness 0.57), 3 of 22 visual events silent |
| Physics | 8 | scene-8 transfer geometry recomputed (Earth 43°, Mars 130.6° → 287°, 323 days); lane ×200 exact; bars proportional; Moon 97.5 % with limb toward the Sun; markers constant-size |
| Realism | **8** (borderline, "7.5") | still 480p-soft AI clips and a slightly airbrushed right face, but selfie grain/desaturation/unsharp worked, skies are dimmed with seamless patches, markers read as stars, everything is labelled "AI वीडियो" |

**Shippable? Yes, by the all-≥ 8 bar — with the caveats below.** Render 8 scored Realism 7; the page-only polish of fix pass 9 (selfie grain/skin tone/unsharp/vignette, darker skies, larger marker and labels) lifted it to a borderline 8 in the render-9 review. A re-rolled selfie clip and a bright-Moon sky clip would make Realism a clear 8+ (prompts in `qa/reroll-prompts.md`, items 5 and 6; optional, not authorised/needed).
**Caveats / known nits (none blocks):** (1) no human has listened — Voice and Mix are scored from earshot (launch-grade, 0 critical/0 major) and measurements under the 23 Dec ruling; g11 realness is at the 0.77 threshold. (2) At 360 px the hook dot is ~2 px; the ring carries it. (3) Small mono tags (scene-8 path line, scene-7/9 tags) are tiny at 360 px (reviewer suggests ≥ 28 px). (4) In the scene-9 chart the "बृहस्पति" label touches the Moon disk by a few px. (5) Cover says "तारा", the reel says "सितारा". (6) Spoken "10 महीने से ज़्यादा" (323 days from launch) sits beside ISRO's "~300 दिन" on screen; both are disclosed.

## Semantic clip gate (scripts/semantic_clip_qc.py, commit 3649ace6) — per used window
Run on the exact crops/windows that enter the film (derived clips). Records: `qa/semantic-qc-gate/` (9 windows + 2 shot01 windows), `qa/semantic-qc-final/` (final hook and end-card slits), `qa/semantic-qc-final2/` (scene-9 and selfie slits, render 8) and `qa/semantic-qc-final3/` (all four final composite slits of render 9: 4 PASS), plus the earlier clip-by-clip study `qa/semantic-qc.md`.
| Window | Verdict | Note |
|---|---|---|
| shot02 (scene 2) | PASS | rigid, grounded, brand lettering cropped out |
| shot05 (scene 2) | PASS | graded darker/cooler |
| shot03 (scenes 3) | PASS | labelled "प्रतीकात्मक": it reads like rover imagery |
| shot07 (scene 4) | PASS | bike/rider coherent; crop bottom ≤ y590 |
| shot09 (scene 6) | PASS | window ends 3.8 s (a red star enters after) |
| shot12 (scene 6) | PASS | Mars disk, "बड़ी दूरबीन जैसा दृश्य (प्रतीकात्मक)" |
| shot14 | dropped | near-static, twilight clouds under the "नारंगी बिंदु" line |
| shot15 (scene 9) | PASS as composite | its own point bloomed to ~20 px: replaced by a constant star-sized marker; sky dimmed |
| shot01 hook (scene 1) | RE-ROLL as raw clip → PASS as composite | clip's own dot grew from 3 px to a 20×24 px orb; the page suppresses it and draws a constant marker (disclosed in page-notes) |
| shot01 end-card echo | RE-ROLL raw → PASS composite | same fix; the second red orb of shot22 is gone |
| shot20 (scene 10) | RE-ROLL raw → PASS as composite (faces-only crop, 0.3–3.3 s ping-pong, grain/desaturation/unsharp) | the hand/phone smear at 3.4–4.7 s and logo-like shirt prints are cropped out; skin slightly airbrushed (the weakest window) |
| shot17, shot22 | not used | rover morphs / second orb grows |
Honest labels: every footage slit carries "AI वीडियो"; the red dot in the hook, scene 9 and end card is a **graphic marker drawn over AI footage**, said so in `qa/page-notes.md`.

## Source verification (tier A, 23 Dec 2026; `research/tierA-check.md`)
JPL Horizons (DE441), NASA and ISRO pages: opposition 19 Feb 2027 21:13 IST, closest approach 20 Feb 05:43 IST at 101,415,244 km, light time 338.3 s, magnitudes, separations, 2003/2018 distances, Mangalyaan dates, cost and orbiter-only status all MATCH. **Changed:** the path length is ISRO's ~666 million km (≈ 67 crore km), not Wikipedia's 780 million (on-screen figure and sources fixed). The spoken "दस महीने से ज़्यादा" is true for launch to insertion (323 days); ISRO's own wording is ~300 days; the screen shows both. The false "straight line passes through the Sun" panel of the first renders was replaced by the true geometry.

## Earshot voice gate (`qa/earshot/SUMMARY.md`)
Final mix: launch-grade, 0 critical, 0 major. Per-take realness g1 0.85, g3 0.88, g5 0.80, g9 0.88, g10 0.84, g11 0.772. Earshot does not read words: the number/brand evidence is the Whisper coverage gate and a prompted-ASR pass (`qa/voice-gates.md`).

## Packaging
Cover 5 words (`cover.png`, grid mock checked); caption.md: exactly 5 hashtags, Facebook 224 characters incl. hashtags, alt text 793, YouTube Shorts sheet with like/share/subscribe, AI-video and cloned-voice disclosure, tier-A sources; `qa/package-check.txt` 0 FAIL. End card verified by eye on frames: nerdlogic atom-bracket roundel (never a personal photo), @nerdlogic.co, LIKE/SHARE/SUBSCRIBE, recap rows held ≥ 2.5 s.

## Publish-week re-checks (by 13–17 Feb 2027)
Opposition 19 Feb 21:13 IST and closest approach 20 Feb 05:43 IST (Horizons), Moon phase, Jupiter 10° from Mars, PIB pages (unreachable here) for any official Mangalyaan wording.


## Round 10 (24 Dec 2026): hook variant V2, before / after
Render 10 changes only the first ~4.5 s (headline reveal synced to the voice, radar pings); audio and all footage windows are identical to render 9. Full audit, variants and measurements: `qa/traction-audit.md`.

| Axis | Render 9 (independent review) | Render 10 (self-review; no independent reviewer was allowed this round) | Why |
|---|---|---|---|
| Hook | 8 | 8, stronger (not re-scored upward without an independent read) | the answer no longer appears 3.6 s before the voice says it; a question on screen, a strike on "नहीं", the reveal on "मंगल"; pings make the dot readable at phone width; hook motion +7 % (0–3 s, 10 fps) / +14 % (30 fps hook-only) |
| Script | 8 | 8 | unchanged |
| Motion | 8 | 8 | seconds 6–60 identical |
| Voice | 8 | 8 | audio byte-identical; earshot results unchanged (full narration "uncertain" 0.64) |
| Mix | 8 | 8 | identical |
| Physics | 8 | 8 | unchanged |
| Realism | 8 (borderline) | 8 (borderline) | footage unchanged; pings are labelled graphic overlays |

No axis dropped below 8. Shippable status is unchanged: yes by the all-≥ 8 bar, with Realism borderline and the g2 stretch as a caution.
