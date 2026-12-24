# Page notes — April 01 (blueprint, line drawings as proxies)

- **Style:** Lemo `blueprint` adapted: white line work on Prussian-blue cyanotype with grid, every line drawn/placed as a pure function of `t`, FIG-numbered frames with a 12-tick progress strip, one non-blue colour used once (the vermilion `जवाब` stamp at the word "अच्छा"), hard cuts with a 0.14 s slap bump. Captions are plain 40 px (our rule overrides the style's note boxes).
- **New technique (vs Mangal):** per-frame orthographic **globe rasterised in the page from real NASA textures** (Blue Marble day side with shading, Black Marble night side), with India's outline drawn on by `t`; counters that are pure of `t` (190 h clock, 1984→2025 calendar flip, 6.7 lakh km odometer in Indian digit grouping).
- **Honesty labels on every figure:** "ड्रॉइंग · सांकेतिक · PROXY: असली क्लिप बाक़ी"; figures 1 and 12 say the Earth image is real NASA and the window drawing is schematic; the end card credits NASA Blue/Black Marble (no NASA logo).
- **Fixes during build:** big answer text revealed word by word (a width wipe showed a half-glyph "3"); docking label and SUBSCRIBE button were pushed past the x 918 safe edge by animation (found by overlay-lint, fixed); g5/g10/g11 split into two takes each so every take is ≤ 3.6 words/s.
- **Gates:** `overlay-lint` 0 findings (60 samples, 1 s step); container 60.000 s, 1080×1920, 30 fps, 13.8 MB; −14.1 LUFS / −1.0 dBFS.
- **Not met on purpose:** ultrarealistic-video-only (all ten explanatory figures are drawings) — see `semantic-qc.md` and `proxy-map.md`.
