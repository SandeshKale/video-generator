# Fact ledger — Cold Supermoon (24 Dec 2026)

Tiers: A = primary/instrument or our own reproducible calculation; B = reputable secondary (astronomy press); C = not used.

| # | Claim in the reel | Value | Source | Tier |
|---|---|---|---|---|
| 1 | Full-Moon instant | 24 Dec 2026, 01:28 UTC = 06:58 IST | PyEphem `next_full_moon` → 01:28:09 UTC (our calc, `research/moon_check.py`); Space.com / Farmers' Almanac / Sky at Night all give 8:28 pm EST 23 Dec = 01:28 UTC 24 Dec | A + B |
| 2 | Distance at that instant | 356,740 km (press, Espenak table) / 356,738 km (our calc) | Space.com citing Fred Espenak; EarthSky uses Espenak's supermoon dates; PyEphem 356,738 km | A + B |
| 3 | Perigee | about 7 h later, 08:30 UTC, 356,650 km | Sky at Night (Espenak); PyEphem 08:29 UTC, 356,650 km | A + B |
| 4 | Average Earth–Moon distance | 384,400 km | standard value (mean semi-major axis) | A |
| 5 | Closer than average | 384,400 − 356,740 = 27,660 km | our arithmetic | A |
| 6 | Wider than an average full Moon | 384,400 ÷ 356,740 = 1.0775 → 7.8 % | our arithmetic (apparent diameter ∝ 1/distance) | A |
| 7 | Brighter than average | 1.0775² = 1.161 → about 16 % | our arithmetic (apparent area ∝ size²; brightness of the disc scales with area) | A |
| 8 | Other baseline | smallest full Moon of the year, apogee ≈ 406,000 km: 406,000 ÷ 356,740 = 1.138 (14 %), 1.138² = 1.295 (30 %) | our arithmetic; the 14 % / 30 % figures online use this baseline | A |
| 9 | Closest full Moon since January 2018 | 2 Jan 2018 was 356,602 km; no full Moon in 2019–2025 was closer than 356,738 km (2019: 356,843; 2025: 356,978) | PyEphem scan 2018–2028 (`research/closest_full_moon_per_year.json`); Farmers' Almanac: "closest since January 2, 2018" | A + B |
| 10 | Next closer full Moon | 10 Feb 2028, 356,721 km | PyEphem scan; Sky at Night | A + B |
| 11 | Names | "Cold Moon" = traditional name of December's full Moon; "supermoon" = full Moon near perigee (definitions vary) | Space.com, EarthSky ("What is a supermoon?") | B |
| 12 | Viewing | the full instant is the MORNING of 24 Dec (Moon about to set in India); the Moon looks full on the evenings of 23 and 24 Dec | derived from #1 and the usual rise-near-sunset behaviour of a full Moon; Starwalk / Universal Time Date | B |

## Not used (and why)
- "Third supermoon of 2026": the count depends on the supermoon definition. Our distances: 3 Jan 362,312 km, 24 Nov 360,765 km, 24 Dec 356,738 km. The reel does not state a count.
- "27,660 km" is from rounded press distance; with our 356,738 km it is 27,662 km. The reel uses the press figure (356,740).
- Apogee 406,000 km is the round figure used for the smallest full Moon of a year; the exact value varies by year. It is labelled "~".
- The per-year bar chart (scene 16) is our PyEphem calculation, not a press table, and is labelled so on screen.

## Primary pages
rbi-style first-hand reads were not possible for NASA/Espenak tables from this sandbox; web search results (Space.com, EarthSky, Sky at Night, Farmers' Almanac) were read on 10 Dec 2026. **Re-check on publish morning (22 Dec)** the instant, the distance and the "closest since 2018" line, and the weather/visibility note.
