# Ramayana vs Dangal — 60 s Hindi news Reel (visuals)
Narration master (approved): `voice/narration_master.wav`. Visuals: 12 video-only segments (`segments/`), `manifest.json` for the local assemble.py.
## Style record
- Lemo `caption-news` (runner-up `data-physical` for the bar/ring objects): a bulletin of one number per card, a source-style tag under non-original imagery, plain small text with a thin dark outline (creator rule: no backgrounds), Noto Sans Devanagari Bold for every Devanagari glyph (Inter only for digits/Latin because the vendored Devanagari subset has no ASCII digits).
- Palette (own): warm black `#0D0B0F`, saffron `#FF9A2E` = Ramayana, teal `#34D1BF` = Dangal, signal red `#F0503F` = China, cream `#F2ECE0` = the gap; brand lime only on the end card.
- Mechanics: one HTML timeline, `window.__seek(t)` pure function of t (GSAP timelines scrubbed with `tl.time()`, Ken Burns computed from t), rendered per segment with `REEL_START/REEL_END`. Rolling figures land on the spoken number word (cue times from the narration).
## Shots (frames at 30 fps)
1 vs-card 0–3.00 · 2 ramayana-number 3.00–7.93 · 3 dangal-number 7.93–12.03 · 4 gap-bars 12.03–15.53 · 5 twist 15.53–18.83 · 6 china-earnings 18.83–23.10 · 7 ex-china 23.10–28.37 · 8 ahead 28.37–32.23 · 9 verdict 32.23–36.63 · 10 china-pending 36.63–48.27 · 11 tiwari 48.27–56.77 · 12 close 56.77–60.00.
Bars share one scale (0.338 px per crore) across shots 4, 7, 8 so the gap and the overtake are comparable.
