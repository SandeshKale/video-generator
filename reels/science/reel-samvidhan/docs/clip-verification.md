# Samvidhan haath se likha — Grok clip verification

**Verified:** 13 Dec 2026. **Publish target:** 25 Jan 2027. Verification only — no building/posting/scheduling.
**Source:** Drive folder "Samvidhan haath se likha" (1lQ7MahsNGBbqG7u14Yg4YS5T1q9Oe9YB), downloaded to `clips/`; byte sizes match Drive exactly.
**Method:** ffprobe on every clip; pixel-diff (mean absolute grayscale difference, 0–255) between frames 0.4 s apart at 1.0–1.4 s and 5.0–5.4 s; eye-check of frames at 1.0 s, 3.0 s (mid) and 5.4 s against brief-draft.md shot intent.

## Technical summary — all 12 identical spec

Every clip: **H.264, 480×854 (9:16), 24 fps, 6.042 s**, with an AAC audio track (drop at assembly, as usual). No deviations from expected spec. Motion diff > 0 in both windows for every clip — no static/frozen clips; hard gate passed everywhere.

| Clip | Motion diff 1.0–1.4 s | Motion diff 5.0–5.4 s | Verdict |
|---|---|---|---|
| samvidhan-shot01.mp4 | 33.34 | 9.20 | PASS (flag) |
| samvidhan-shot02.mp4 | 20.72 | 22.54 | PASS (minor flag) |
| samvidhan-shot03.mp4 | 10.68 | 11.77 | PASS |
| samvidhan-shot05.mp4 | 19.57 | 33.11 | PASS |
| samvidhan-shot07.mp4 | 19.77 | 11.12 | PASS (minor flag) |
| samvidhan-shot09.mp4 | 60.99 | 51.33 | **FAIL — re-roll** |
| samvidhan-shot12.mp4 | 38.92 | 34.16 | PASS |
| samvidhan-shot14.mp4 | 26.99 | 31.61 | PASS (caption rule) |
| samvidhan-shot15.mp4 | 13.80 | 16.44 | PASS |
| samvidhan-shot17.mp4 | 20.35 | 14.95 | PASS |
| samvidhan-shot20.mp4 | 25.89 | 43.96 | PASS (minor flag) |
| samvidhan-shot22.mp4 | 44.03 | 41.33 | PASS (flag) |

## Per-clip eye-check (1.0 s / 3.0 s / 5.4 s frames)

- **shot01 — Preamble page hook. PASS with flag.** Slow push-in, page softens out of focus by ~5.4 s. The Preamble text stays **legible** through the first seconds (brief wanted it soft/unreadable). It is the genuine page and the wording is correct — no gibberish, respectful — so this is an assembly choice, not a re-roll: soften/blur in edit if it fights the headline, or keep as authentic document texture.
- **shot02 — Sansad Bhavan. PASS, minor flag.** Clean push-in, building/gardens stable, no morphing. Tiny yellow barricade sign bottom-right, illegible at this size; crop or ignore. Matches intent.
- **shot03 — B&W hand writing. PASS.** Hand, grip and pen-to-paper contact look right; scribble on page is illegible handwriting texture, no readable words. Generic hand — **never label as Raizada** (chip names him over generic visual, per brief).
- **shot05 — Dip pens and nibs. PASS.** Slow drift across pens/nibs on white; shapes and count stable, no text/logos. Matches intent.
- **shot07 — Quill and ink. PASS, minor flag.** Quill lifts from an ink pool with a droplet; the pool sits on floral cloth rather than in an inkwell, which is physically odd on close look but reads as a stylised ink visual at Reel size. No text. Usable; re-roll only if the build session judges it distracting.
- **shot09 — Constitution page-1 zebu artwork. FAIL — re-roll.** Severely pixelated/blocky throughout (low-resolution source still pushed in too far), colours noisy, zebu anatomy morphs (legs/body), and the top-right border motif renders as garbled pseudo-glyph shapes that read as fake text. Not respectful/usable quality next to the other clips. Re-roll from a higher-resolution crop of the artwork with a gentler push-in, or swap the visual (e.g. another Constitution artwork page at higher resolution).
- **shot12 — Paper stack. PASS.** Slow push-in on sheet edges, stable, no text/numbers. Generic modern paper, as briefed ("kareeb dhai sau panne" visual only).
- **shot14 — Manuscript in sealed glass case. PASS, caption rule.** Slow orbit, ornate bound volume in glass case in a library; reflections and contact shadows plausible, no text. Generic AI visual — **never caption as the actual Parliament Library case/volume**; chip wording "Parliament library mein surakshit" over generic visual per brief.
- **shot15 — India Gate tricolour. PASS.** Push-in at twilight, tricolour lighting stable. Engraved "INDIA" on the arch is the real monument inscription — acceptable, not a logo.
- **shot17 — Indian flag. PASS.** Flag waves correctly (saffron top, chakra visible, correct proportions), pole/finial stable, no text. Respectful.
- **shot20 — Chai pouring. PASS, minor flag.** Pour stream, hands and cup contact all plausible; steam present; pour finishes by ~5.4 s. Tiny matchbox with partial label bottom-left — crop the bottom edge or soften in assembly. No readable brand text.
- **shot22 — Preamble loop echo. PASS with flag.** Zooms in to the page text mid-clip and back out; same legible-but-accurate Preamble text as shot01. Same assembly choice: soften if it fights the re-stamp headline.

## Re-roll list

1. **samvidhan-shot09.mp4 — mandatory re-roll** (pixelation, morphing artwork, garbled pseudo-glyphs). Needs a higher-resolution source crop / gentler motion, not just a re-roll of the same still at the same push-in.

No other re-rolls required. Assembly flags: shot01/22 legible authentic Preamble text (soften optionally), shot02 tiny yellow sign, shot03 never label hand as Raizada, shot14 never caption case as the real one, shot20 crop matchbox bottom-left. Drop AAC tracks at assembly.
