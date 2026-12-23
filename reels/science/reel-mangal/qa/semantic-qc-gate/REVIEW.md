# Semantic clip QC review (independent vision pass, 11 derived clips)

PASS: 02, 03, 04, 05, 06, 07, 08, 09, 10. RE-ROLL: 01, 11.

- 01_S1_shot01: RE-ROLL (physics). Red dot grows from ~3 px to ~20x24 px glowing orb (area ~40x) over 5.2 s while stars stay constant. Page-side fix: use only the first ~1.2 s (dot <= ~8 px), or crop the dot out of the window.
- 11_S11_shot01: RE-ROLL (physics). Red dot grows from ~2 px to ~20x22 px orb with halo (area ~80x). Page-side fix: use only the first ~1.0 s (dot <= ~6 px) or a different, later-starting window that skips growth.
- 08: near-static (mean diff 0.14); keep short, no Ken Burns. 10: skin borderline-polished but accepted; hands/phone hidden by crop.
- Mild notes (not fails): dense Milky Way vs 97% Moon (page haze covers it); faint lattice pattern in dark sky of 01/11 at 1:1.
