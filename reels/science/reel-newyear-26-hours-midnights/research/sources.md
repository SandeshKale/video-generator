# Fact ledger — "26 hours of midnights" (31 Dec 2026 slot)
Checked 26 Dec 2026. Tier A = computed from the IANA time-zone database (python `zoneinfo`, tzdata shipped with this container) or a primary rule; tier B = press/aggregator search results only.

| claim (as voiced / on screen) | value | tier | evidence |
|---|---|---|---|
| First midnight of 2027 on Earth: Kiritimati (Line Islands, Kiribati), UTC+14 | 31 Dec 10:00 UTC | A | `zoneinfo` Pacific/Kiritimati 1 Jan 2027 00:00 = 10:00 UTC. Search results agree (Kiritimati first, UTC+14; National Geographic, Gulf News, latestly, mappr) |
| Chatham Islands (NZ) 15 min later, UTC+13:45 (summer) | +0:15 | A | `zoneinfo` Pacific/Chatham. One search result printed +12:45: treated as wrong; tzdata says +13:45 in NZ summer |
| Auckland, Apia (Samoa), Nuku'alofa (Tonga) +1 h, all UTC+13 | +1:00 | A | `zoneinfo` (NZ summer time; Samoa and Tonga have no DST) |
| Sydney +3 h (UTC+11, DST), Tokyo +5 h (UTC+9) | +3:00 / +5:00 | A | `zoneinfo` |
| **India (IST, UTC+5:30): +8 h 30 min** — when India says 12, Kiritimati is already at 08:30 on 1 Jan | 31 Dec 18:30 UTC | A | `zoneinfo` Asia/Kolkata; 18:30 UTC + 14 h = 08:30 |
| London (UTC+0) +14 h, New York (UTC−5) +19 h | +14:00 / +19:00 | A | `zoneinfo` |
| Honolulu (UTC−10) +24 h | +24:00 | A | `zoneinfo` (not voiced) |
| American Samoa (Pago Pago), Niue, Midway Atoll: UTC−11 = **+25 h** | 1 Jan 11:00 UTC | A | `zoneinfo`. Search: "American Samoa and Niue are the last inhabited places" |
| **Baker Island / Howland Island: UTC−12 = +26 h**, uninhabited US islands | 1 Jan 12:00 UTC | A for the offset (`Etc/GMT+12`, the zone those islands use); B for "uninhabited, no celebrations" (search results, matches common knowledge) | |
| So the 26 h endpoints are Kiritimati (+14) and Baker/Howland (−12); the last **inhabited** midnight is 25 h (UTC−11) | 26 h / 25 h | A | derived |
| 1 Jan exists somewhere on Earth for **50 h** | 10:00 UTC 31 Dec → 12:00 UTC 2 Jan | A (derived) | the date starts at Kiritimati (10:00 UTC 31 Dec) and ends when Baker/Howland reach 2 Jan 00:00 (12:00 UTC 2 Jan) = 26 + 24 h |
| "Time zones span 26 h: +14 to −12" | | A | same endpoints |
| Kiribati moved the Line Islands to UTC+14 in 1995 | | B (search; not voiced) | not used |

Not used: Kiritimati population (sources disagree 700 vs 7,000), Tokelau timing (no 2027 source), Niuafo'ou.
Caveat printed on screen: "समय-क्षेत्र नियम: दिसंबर 2026 के हिसाब से" (governments can change zone rules; checked against tzdata of 26 Dec 2026).
Not checked against a primary public source (timeanddate.com was not reachable from the build container): recheck timeanddate.com/counters/firstnewyear.html before posting.

## Imagery and licences
- NASA Black Marble 2012 (Visible Earth 79765) and Blue Marble (73909): globe texture, acknowledge NASA, no NASA logo, no endorsement implied.
- (REMOVED 26 Dec: all six Mixkit clips are Restricted = personal use only.) Former footage: Mixkit clips (ids 48636 toast, 14116 crowd, 12026 / 11816 / 12028 / 12022 night city timelapses). Generic celebration/night-city footage, not the named places; the page says "STOCK FOOTAGE · ILLUSTRATIVE". **Open each clip's Mixkit licence page before posting (Free vs Restricted)** — not read from here (mixkit.co pages return 429).

- Footage now used: NASA Goddard 'Lights of Human Activity Shine in NASA's Image of Earth at Night' (Black Marble, VIIRS), nasa_id GSFC_20170412_Lights_m12573_EarthAtNight, images.nasa.gov, public domain; we cut four subtitle-free intervals, cropped out the NASA logo, never imply endorsement. Credit: NASA.
