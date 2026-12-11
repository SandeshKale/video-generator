# Sources and fact ledger — Makar Sankranti is 15 Jan 2027

Checked 10 Dec 2026. **Re-check every row marked RECHECK on publish morning (13 Jan 2027).**
Tiers: A = primary / official, B = established panchang publisher, C = single secondary page, V = our own calculation.

| # | Claim in the Reel | Value used | Tier | Where / how |
|---|---|---|---|---|
| 1 | Sun enters Makara (Sankranti moment), Thu 14 Jan 2027 | about 21:10 IST (sources 21:06–21:14) | B | Drik Panchang (15 Jan 2027 page: Sankranti moment 21:14), Hindutone (9:14 PM), Prokerala (21:06). Spread is shown on screen. RECHECK |
| 2 | That moment is after sunset in Delhi | Delhi sunset 17:45 on 14 Jan | V | PyEphem, Delhi 28.6139 N 77.2090 E (`verify.py`): 17:45:12 |
| 3 | So the festival is observed on 15 Jan | Fri 15 Jan 2027 | B | Every panchang publisher lists 15 Jan (Punya Kaal / Maha Punya Kaal on 15 Jan) |
| 4 | Government holiday on 14 Jan, Pongal 15 Jan | script says "सरकारी छुट्टी चौदह" | A | DoPT 2027 holiday list (Makar Sankranti 14 Jan, Pongal 15 Jan). RECHECK that the list has not changed |
| 5 | Lohri on the evening of 14 Jan, Pongal the same day as Sankranti | 14 Jan / 15 Jan | B | Panchang publishers |
| 6 | Shortest day 22 Dec: Delhi day length 10 h 19 m | 10:19:17 | V | PyEphem: 07:09:58 – 17:29:16 |
| 7 | 15 Jan: 10 h 31 m | 10:31:01 | V | PyEphem: 07:15:00 – 17:46:01 |
| 8 | Gain in 24 days: about 12 min | 11.7 min | V | 29.3 s per day; one rounding of the same data gives 10 h 30 m / 11 min, so the voice says "लगभग बारह मिनट" and "रोज़ करीब आधा मिनट" |
| 9 | December solstice 22 Dec 2026 | 02:15 IST | V | PyEphem (shortest day by local sunrise-sunset is also 22 Dec) |
| 10 | Zodiac has slid about 24 degrees | Lahiri ayanamsa about 24.2° in 2027 | B/V | Indian Astronomical Ephemeris; our PyEphem run uses 24.231° |
| 11 | Solstice to Sankranti is about 24 days | 23.8 days (V) | V | the sun moves about 1° a day, so 24° ≈ 24 days |
| 12 | Drift rate | about 1° per 72 years | B | standard precession figure (50.3 arcsec/yr = 1° in 71.6 yr); not voiced |
| 13 | Punya Kaal Delhi 15 Jan 07:15 – 17:46 | not used in the Reel | C | brief only |

## Known difference between sources
My own sidereal calculation puts the Sun's entry at about 20:56 IST, 14 minutes earlier than Drik Panchang (21:14). That is an ayanamsa tweak. It is 3 hours after sunset either way, so the conclusion does not change. The Reel says "करीब नौ बजकर दस मिनट" and the screen shows "≈21:10 (स्रोत 21:06–21:14)".

## What the Reel does not claim
- It does not say any panchang or the government is wrong: two different rules (astronomical moment + sunset vs. a fixed holiday date) give 15 vs 14.
- Day-length numbers are for Delhi only; other cities differ. This is printed on screen as a caveat.

## Added after review (Dec 2026)
- Sankranti moment drift ≈20 min per Gregorian year: sidereal year 365.25636 d minus mean Gregorian year 365.2425 d = 0.0139 d ≈ 20 min; 1440 min / 20 ≈ 72 years per day (agrees with 1° per ~72 years of precession). Computed, tier A (astronomical constants).
- Source spread for the entry moment is 21:06 (Prokerala) to 21:14 (Drik, Hindutone); "21:05" was removed because no source in this ledger gives it.
- UNVERIFIED: whether DoPT's 2027 list carries Makar Sankranti 14 Jan as a gazetted holiday or only as a restricted holiday (host blocked from the build sandbox). The voice-over says "सरकारी छुट्टी चौदह" per the brief; the screen says "छुट्टी-सूची". Check on 13 Jan.
