# Dunesday — QA scorecard

**Verdict: DO NOT SHIP as is.** Realism is 6 and cannot reach 8 without new AI clips (see "Blocking"). Publish target 16 Dec 2026.

Two independent strict reviews (fresh agent each time, frames and script text only, audio not assessable).

| Axis | Review 1 (first render) | Review 2 (after page fixes) |
|---|---|---|
| Hook | 8 | 8 |
| Story / clarity | 8 | 8 |
| Motion / camera | 7 | 7 |
| Voice (script text) | 8 | 8 |
| Mix | not assessable | not assessable |
| Polish | 6 | 7 |
| Realism | 6 | 6 |

Review 2 verified on frames: danda after nerdlogic.co gone, strap and A/D buttons clear of heads, AI tag and sublines legible at 360 px, strap font unified, end card says "करें" with a ~260 px ring held ~3.5 s, no safe-zone breach.

## Fixed after review 2 (page only, NOT re-scored)
- Caption "से ऊपर।" orphan: the page now breaks at the clause, so it reads "पहले दिन की बुकिंग पैंसठ करोड़ से ऊपर।" on one page.
- Counter now reaches "₹155 Cr+" on the spoken word "पचास" (was ~1 s late).
- Date cards (17/18 Dec) are held until the wipe instead of leaving 0.4 s early.
- DUNESDAY stamp no longer ghosts under the end card.
- Gates after these fixes: `overlay-lint` 0 findings (0.25 s), `pixel-safe` 0 flagged (x 146-917, y 150-1455).

## Blocking (needs new Grok clips; the page cannot fix these)
1. **Sandworm (≈26-40 s)**: lizard face with pointed teeth and a tongue, not Dune's eyeless radial mouth. HIGH.
2. **Midnight queue (≈22-26 s)**: all-Western crowd for an India-booking claim; a phone sits in a popcorn tub. MED-HIGH.
3. **Paul (≈34-40 s)**: a generic bald man with red stains on the robe, not identifiable as Paul. MED.
4. **Runners (≈28-33 s)**: screaming, smudgy faces. The clip is cut and held before the worst artefacts (waist gap, chest blotch, orange belly shape), but the faces remain. MED.
Re-roll prompts: `qa/reroll-prompts.md`. Honest labelling (every frame "AI VIDEO · फ़िल्म से नहीं") is in place, but a label does not make these plausible.

## Audio
- Earshot: **launch-grade**, 20/23 metrics in range (92%), 0 critical, 0 major. Minor: very low sub-bass share, narrow stereo, realness p_real 0.70 (uncertain; windows 28-32 s and 56-60 s lean synthesized).
- Measured on the file: -14.0 LUFS, -1.2 dBTP, decodes clean, 1080x1920, 30 fps, 60.000 s, H.264 CRF 18, +faststart, AAC stereo.
- Voice over music + SFX (voiced windows): median 17.5 dB, p10 12.9 dB, **min 5.0 dB** (below the 13 dB target).
- Voice: OmniVoice clone, never sped up, 9 breath groups, silence 24%, a stop >= 0.4 s every ~4.6 s (below the 28-34% band).
- **Nothing has been heard by a person.** Please listen to g9 ("कमेंट में ए लिखो..." — a dropped "ए" is possible), "डूम्सडे", "एट्रीडीज़" and the closing "नर्डलॉजिक डॉट सी ओ".

## Facts and honesty
- Advance booking (Sacnilk, 10 Dec 2026 11:20 IST): ₹155.02 Cr gross incl. blocked seats; Day 1 ₹65.13 Cr gross (42% bar). On the chip as "₹155 Cr+ · GROSS · SACNILK · 10 DEC". **Re-check on publish morning (16 Dec)**; it rises about ₹10 Cr a day.
- Dates: Doomsday Thu 17 Dec, Dune: Part Three Fri 18 Dec (India). RDJ as Doctor Doom, 7 years after Endgame (2019). No box-office comparison with any other film.
- "पहली बार एक साथ" (three teams together) is a tier-B claim, no on-screen source. "सारे आधी रात के शो" was NOT verified, so the voice says "बिक रहे हैं".
- IP risk: the Doom clips depict a Marvel character as AI art (creator-accepted), labelled on every frame; the medallion is costume, not a logo.

## Gates run
Overlay lint, pixel safe-zone, Devanagari proof-read, clip physics/realism notes (`qa/clip-gates.md`), motion measured by frame differences, frames either side of all 11 wipes, 360 px legibility, earshot critique, decode check.

## Update — 17 Dec 2026 (refresh pass, independent re-review of the final reel.mp4)
**Verdict: DO NOT SHIP.** Single blocker: Realism 5. The sandworm (~26–40 s, lizard-like mouth), the stained-robe Paul figure (~36–40 s), the runners (~28–33 s) and the owed placeholder shots 07 (queue) and 17 (throne) need new Grok clips. Prompts: `qa/reroll-prompts.md`; install each with `tools/swap_clip.sh <NN> <new.mp4>` (slots 07 and 17 are swappable and flagged in `site/clips.js`), then re-render, re-mix and re-run the gates.

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 already carries the Doom mask and the headline. |
| Story | 8 | Reads with sound off. |
| Motion | 7 | Some near-static pushes (the 7-year card, closing mask). |
| Voice | 7 cap | Not auditioned. Every group is 2.96–3.53 words/s; g4/g7 re-rolled and read back by large-v3 (250 Cr, 120 Cr, IMAX, Infinity Vision). g7 medium-Whisper coverage 0.92 (below 0.93 on the medium model only). |
| Mix | 7 cap | Not auditioned. −14.0 LUFS, −1.2 dBTP; voice over music median 27.5 dB, p10 22.3, min 13.8 dB (was 5.0). |
| Polish | 7 | End card verified by eye (atom logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE); shot 17 is soft. |
| Realism | 5 | See blocker. |

Refreshed figures (tier B, Sacnilk via search snippets, 17 Dec 6 AM): advance ₹250 Cr+ gross, Day 1 ₹120 Cr+ (48 %). File: 1080×1920, 30 fps, 60.000 s, stereo, 46.5 MB, decodes clean. Not checked: every cut at full size; pronunciation of "डूम्सडे" and the CTA brand needs one human listen.
