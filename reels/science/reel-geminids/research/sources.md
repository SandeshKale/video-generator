# Geminids reel — fact ledger (read 7 Dec 2026)

Tier A = primary body / our own computation; B = reputable secondary repeating a primary; C = not used.

| # | Claim on screen / in voice | Value | Source | Tier |
|---|---|---|---|---|
| 1 | Peak (global maximum) | 14 Dec 2026, 14:00 UT = 19:30 IST, solar longitude 262.2° | IMO 2026 Meteor Shower Calendar, as quoted by Star Walk / Little Astronomy / Sunday Guardian; IMO PDF itself not reachable from this sandbox | B |
| 2 | IMO high-activity window | 13 Dec 21:00 UT to 14 Dec 18:00 UT (= 14 Dec 02:30 IST to 23:30 IST) | same | B |
| 3 | Activity period | 4–20 Dec (some sources 4–17) | IMO via the same secondaries | B |
| 4 | Rate | ZHR 150 (IMO); RMG Greenwich gives up to 120/h | IMO via secondaries; Royal Museums Greenwich page | B |
| 5 | Parent body | asteroid 3200 Phaethon (not a comet) | Space.com, EarthSky, NASA image PIA22185 caption | B |
| 6 | Speed | ~35 km/s | IMO shower table (V∞ = 35 km/s), EarthSky | B |
| 7 | Moon | 17 % lit on 13 Dec, 25 % on 14 Dec (19:30 IST); sets 21:07 IST (13 Dec) and 22:03 IST (14 Dec) at Delhi; 20:52 / 21:50 at Hanle; new moon 9 Dec 00:52 UT | **our computation**, `research/sky_check.py` (PyEphem) | A |
| 8 | Radiant (RA 7h28m, Dec +32°) highest | 02:21 IST (night 13–14) and 02:17 IST (night 14–15) at Delhi, altitude 87°; Hanle 02:14 / 02:10, 89° | **our computation**, `research/sky_check.py` | A |
| 9 | 1 meteor every 24 s | 3,600 s ÷ 150 = 24 s (÷120 = 30 s); 2–2.5 per minute | arithmetic on #4 | A |
| 10 | City ~15 per hour | ZHR scales by r^(LM−6.5) with population index r = 2.6 (IMO value for Geminids): limiting magnitude 4.0 (bright city) → 150 ÷ 2.6^2.5 ≈ 14; 5.0 (suburb) ≈ 36; 6.0 ≈ 93. Radiant assumed near the zenith. Labelled "हमारा अनुमान" on screen | IMO observing method + our arithmetic | A (estimate, labelled) |
| 11 | Hanle = India's first Dark Sky Reserve | notified 2022 (UT Ladakh / DST, IIA Hanle) | widely reported (PIB 2022, Business Today, guides) | B |
| 12 | Spiti, Kutch, Jaisalmer as dark-sky spots | travel/astronomy guides | Sunday Guardian, Astroport Sariska, NewsBricks 2026 guides | B (advice, not a measurement) |
| 13 | Sand-grain size | "most meteoroids are the size of a grain of sand" | NASA meteors page (general statement, no Geminid-specific size given) | B |
| 14 | 20 minutes for eyes to adapt | standard observing advice (NASA, RMG) | B |

## What the brief asked and what changed
- The brief named "The Science 360" and "Moneycontrol" as sources. **Neither article could be found** from this sandbox; the ledger cites the sources that could be read instead.
- The brief said "peak night 14–15 Dec after midnight". The IMO high-activity window is 14 Dec 02:30–23:30 IST, so the **night of 13–14 Dec after midnight is inside it**, while 14–15 after midnight is a few hours past it (still good: the Geminid maximum is broad). The voice and screen therefore say **"13 और 14 दिसंबर की रातें, आधी रात के बाद"** — both nights — which is accurate. Flag to the creator.
- "150 per hour" is the ZHR: an ideal count (radiant overhead, limiting magnitude 6.5, clear sky). The reel says so ("ये गिनती पूरे अँधेरे आसमान की है") and gives the city estimate.
- The reel publishes 12–13 Dec; the hook says "इसी हफ़्ते", not "आज रात", because 12 Dec is not the peak night.

## Not said (tier C)
- Meteor burn-up height, meteoroid mass, Phaethon size/rotation, DESTINY+ — not needed.
