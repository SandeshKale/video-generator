# Dune stillsuit — Grok clip verification (13 Dec 2026)

Verified 13 Dec 2026 (IST) for the Fri 18 Dec 2026 build. All 12 clips downloaded from Drive folder "Dune stillsuit - paani ka hisaab" (1LzO6Qfu3mlf6_mwhhV6FC6s6AX4a9qsv) to `clips/`; byte sizes match Drive exactly. Verification only — nothing built, posted or scheduled.

**Verdict: 12/12 PASS. No re-rolls needed.** Two usage notes for the build session (shot01 tail, shot14 caption) below.

## Specs (ffprobe) — uniform, no deviations

Every clip: **H.264, 480×854 (9:16), 24 fps, 145 frames, 6.042 s**, plus an AAC audio track (drop at assembly, standard Grok output). Exactly as briefed (480p, 9:16, 6 s).

## Motion gate — all pass

Pixel-diff (mean absolute luma difference, frames at 2.8 s vs 3.2 s, 0.4 s apart) must be > 0. All clips move clearly; none frozen or static.

| Clip | Motion YAVG | Mid-frame eye-check | Verdict |
|---|---|---|---|
| stillsuit-shot01.mp4 | 19.15 | Vast rippled dunes, sun top-left, no text/logos. Matches hook intent. Small dark mark bottom-left by 3.0 s; by 5.8 s footprints morph into bowl-like rings + green lens dot — AI drift in the tail. | PASS — build must use the first ~2.5 s only (its Reel slot is 0.0–2.5 s); do not use the tail |
| stillsuit-shot02.mp4 | 24.58 | Generic sealed suit figure walking dunes, face covered by mask/visor, backpack, sand kicked up, footprints + contact shadow correct. No logos, no film costume, no actor likeness. | PASS |
| stillsuit-shot03.mp4 | 31.08 | Man wiping sweat with cloth, sweat sheen on chest, earbud + watch (no readable numbers), city background with no legible signage. Matches g3. | PASS |
| stillsuit-shot05.mp4 | 42.89 | Cracked dry earth close-up, one dry leaf, no text. Strong texture/motion. Matches g4 chip. | PASS |
| stillsuit-shot07.mp4 | 28.79 | B&W hands threading needle, metal thimble clear on finger. Prep flag (small signature bottom-left) not visible in frame — cropped/dark. No text. | PASS |
| stillsuit-shot09.mp4 | 22.75 | ISS over Earth, solar arrays/modules clean, no legible text or logos. Matches g6. | PASS |
| stillsuit-shot12.mp4 | 20.96 | Astronaut with floating water bubble, inverted refraction in droplet physically correct, hair floating. No text. | PASS |
| stillsuit-shot14.mp4 | 3.98 | Huge red sun over flat desert horizon — sunset, as flagged in prep. Lowest motion of the set (slow drift/shimmer) but clearly > 0, not frozen. No text. | PASS — never caption as midday; heat visual only ("Garmi kahan jayegi?") |
| stillsuit-shot15.mp4 | 42.51 | Man sweating on bench in shade, blue cap, sweat sheen. Prep flag cleared: shop signage excluded by centre crop; only a blurred illegible poster top-left. Torso slightly glossy/AI-smoothed but plausible. | PASS |
| stillsuit-shot17.mp4 | 25.36 | Astronaut servicing ISS urine processor, gloves/goggles, floating posture correct. Prep flag cleared: equipment labels tiny and illegible, watch face unreadable. | PASS |
| stillsuit-shot20.mp4 | 16.69 | Hand gripping cutting chai glass, steam, background poster blurred — Devanagari-like shapes but unreadable, no legible text/logo. Grip/contact correct. | PASS |
| stillsuit-shot22.mp4 | 26.90 | Loop-echo dunes with footprints, sun top-left. Framing differs slightly from shot01 (acceptable echo, not identical). Small dark footprint marks only, no text. | PASS |

## Re-roll list

None. No clip fails specs, motion, text/logo, physics/contact, or shot-intent checks.

## Notes for the 18 Dec build session

1. **Shot01 trim window:** use 0.0–2.5 s. AI drift after ~3 s (footprints become bowl-like rings, green lens dot at 5.8 s). Same caution if shot22 is trimmed late — its mid-frame is clean.
2. **Shot14 is a sunset** — heat visual only, never "dopahar/midday" wording on chip or caption.
3. Drop the AAC track from every clip at assembly; upscale 480×854 → 1080×1920, convert 24 → 30 fps, exactly 60.00 s total.
4. AI disclosure: shot02 derives from an AI still; all clips AI-animated. CC credits for the source stills go in the first comment (list in brief-draft.md).
5. Numbers/caveats unchanged from brief: 6.6 L/day stated model, thimble 5 mL assumed, 99.92%, ISS 98% = 132 mL ≈ 26 thimblefuls; publish-morning re-checks in brief-draft.md still apply.
