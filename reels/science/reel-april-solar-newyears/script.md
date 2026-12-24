# 14 अप्रैल: एक तारीख़, पाँच नए साल — April slot claim + script
**Slot claimed (24 Dec 2026):** Wed 14 Apr 2027, solar new years (Mesha Sankranti: Baisakhi, Puthandu, Vishu, Pohela Boishakh, Bohag Bihu). Publish window Tue 13 Apr evening → 14 Apr morning. Checked the repo (insights/, docs/, reels/, remote branches: only eid-holi, cold-supermoon, geminids, samvidhan, semantic-clip-qc exist); no April festival claim anywhere; Hanuman Jayanti is already covered (`reel-hanuman-chalisa-sun-distance`), Ram Navami / space-science April belongs to the other session, so this slot (solar new years + precession) avoids both. Complements `reel-eid-holi` (lunar vs solar) without repeating it.
Two-sentence line: five Indian new years share one date because their calendars are solar (Sun enters sidereal Aries); the date is 14 April, not the 20 March equinox, because the Indian calendar counts against the stars and Earth's axis wobble (precession) opened a ~24° gap.

## Facts and tiers (checked 24 Dec 2026, search only → all B until the primary panchang is opened on publish day)
| claim | value | tier / note |
|---|---|---|
| Ugadi + Gudi Padwa | Wed 7 Apr 2027 (Chaitra Shukla Pratipada, lunar) | B: ≥5 calendars agree; tithi-based, a city's panchang can shift a day (**moon-sighting/tithi uncertainty is spoken in g10**) |
| Baisakhi / solar new year / Mesha Sankranti | 14 Apr 2027 | B agree; Vishu is 14 **or** 15 Apr (sources split), Pohela Boishakh 14 (Bangladesh) / 14–15 (West Bengal), Bohag Bihu 14–15 → voice says only the date "14 अप्रैल" for the Sun entry, not for every regional festival (caption says "14–15 अप्रैल") |
| Puthandu | 14 Apr 2027 | B |
| Equinox | ~20 Mar (tropical) | A (astronomy), exact hour not voiced |
| Ayanamsa gap | ~24° (Lahiri ≈ 24°) → Sun covers ~0.99°/day → ~24 days | derived; labelled "करीब" |
| Precession | ~50″/year → 1° per ~72 y → date moves +1 day per ~70 y | derived (A arithmetic), stated "हर 70 साल में एक दिन" and "(गणना)" on screen |
Not claimed: Hanuman/Ram Navami dates, regional counts beyond five, "oldest", any history of Baisakhi 1699, Eid/Holi.

## Voice script (12 breath groups, `script.json`) — hook ≤3 s, retention beats, loop
g1 hook (0–3 s): "चौदह अप्रैल: एक तारीख़, पाँच नए साल!" · g2 five regions appear one by one (chips) · g3 payoff of the question "वजह: सूरज" · g4 the rule (Sun enters Mesha) · g5 open loop: "तो 14 अप्रैल क्यों?" (equinox is 20 Mar) · g6–g7 answer (stars + wobble = 24°≈24 days) · g8 it keeps drifting +1 day/70 y · g9–g10 the exception (lunar Ugadi, 7 Apr, ±1 day by city) · g11 callback/loop "नया साल कई, सूरज एक" → returns to the sunrise frame of g1 · g12 CTA like/share/subscribe + nerdlogic.co.
Pacing: a visual change every 2.5 s (24 slots) plus per-group overlays; strip widget builds on words.
Style/identity: ink-teal #0B1F26, sun-orange #FF7A1A = Sun entry, gold = labels, moon-silver #A9BEFF = lunar exception; Noto Sans Devanagari 700 + Tiro; captions plain 40 px.
Families (≥5): real-footage clips (owed), SVG year-strip data object, kinetic Devanagari type, region chips, nerdlogic end card, synthetic score + SFX, OmniVoice clone.
Audio brief: warm tanpura-like drone + soft tabla pulse from g4, bell on each region chip, tick on the strip, a rising shimmer as the Sun crosses 24 days, hush at g10, sun-chime at g11, sting at end card.
