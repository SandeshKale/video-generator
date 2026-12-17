# Sources and fact ledger — Makar Sankranti is 15 Jan 2027

Checked 10 Dec 2026 (ledger revised 16 Dec 2026 after the creator removed the holiday claim). **Re-check on publish morning: see the RE-CHECK section at the bottom.**
Tiers: A = primary / official / astronomical constants, B = established panchang publisher, C = single secondary page, V = our own calculation.

| # | Claim in the Reel | Value used | Tier | Where / how |
|---|---|---|---|---|
| 1 | Sun enters Makara (Sankranti moment), Thu 14 Jan 2027 | about 21:10 IST (sources 21:06–21:14) | B | Drik Panchang (15 Jan 2027 page: Sankranti moment 21:14), Hindutone (9:14 PM), Prokerala (21:06). Spread is shown on screen. RECHECK |
| 2 | That moment is after sunset in Delhi | Delhi sunset 17:45 on 14 Jan; 21:10 is about 3 h 25 min later | V | PyEphem, Delhi 28.6139 N 77.2090 E (`verify.py`): 17:45:12 |
| 3 | So the festival is observed on 15 Jan | Fri 15 Jan 2027 | B | Panchang rule: if the entry falls after sunset, the punya kaal moves to the next day. Every panchang publisher lists 15 Jan (Punya Kaal / Maha Punya Kaal on 15 Jan) |
| 4 | ~~Government holiday on 14 Jan~~ | **REMOVED from the Reel (audio, graphics, caption) on creator decision, 16 Dec 2026** | n/a | Reason: the DoPT 2027 annexure could not be verified from the build sandbox. The 2027 O.M. F.No. 12/2/2023-JCA dated 16 Jul 2026 lists 17 gazetted + 32 restricted holidays, and Makar Sankranti is probably only a restricted/regional holiday. No holiday claim is made anywhere. |
| 5 | Lohri on the evening of 14 Jan, Pongal the same day as Sankranti | 14 Jan / 15 Jan | B | Panchang publishers |
| 6 | Shortest day 22 Dec: Delhi day length 10 h 19 m | 10:19:17 | V | PyEphem: 07:09:58 – 17:29:16 |
| 7 | 15 Jan: 10 h 31 m | 10:31:01 | V | PyEphem: 07:15:00 – 17:46:01 |
| 8 | Gain in 24 days: about 12 min | 11.7 min | V | 29.3 s per day; one rounding of the same data gives 10 h 30 m / 11 min, so the voice says "लगभग बारह मिनट" and "रोज़ औसतन करीब आधा मिनट" |
| 9 | December solstice 22 Dec 2026 | 02:15 IST | V | PyEphem (shortest day by local sunrise-sunset is also 22 Dec) |
| 10 | Zodiac has slid about 24 degrees | Lahiri ayanamsa about 24.2° in 2027 | B/V | Indian Astronomical Ephemeris; our PyEphem run uses 24.231° |
| 11 | Solstice to Sankranti is about 24 days | 23.8 days (V) | V | the sun moves about 1° a day, so 24° ≈ 24 days |
| 12 | Drift rate of the zodiac | about 1° per 72 years | B | standard precession figure (50.3 arcsec/yr = 1° in 71.6 yr); not voiced |
| 13 | Punya Kaal Delhi 15 Jan 07:15 – 17:46 | not used in the Reel | C | brief only |
| 14 | The moment of entry repeats every sidereal year | 365.25636 d = 365 d 6 h 9 min | A | astronomical constant (sidereal year). Computed, not read from a page |
| 15 | So the moment falls about 6 h later each ordinary year | 365.25636 − 365 = 0.25636 d = 6 h 9 min | V (from A) | voiced as "लगभग छह घंटे विलंब से"; the strip on screen says ≈ +6 h |
| 16 | And about 18 h earlier (jumps back) in a leap year | 366 − 365.25636 = 0.74364 d = 17 h 51 min | V (from A) | voiced as "लीप वर्ष में वापस लौटता है"; the strip shows the jump back between 2024 and 2025 |
| 17 | Net drift against the Gregorian calendar | 365.25636 − 365.2425 = 0.0139 d ≈ 20 min per year | V (from A) | mean Gregorian year 365.2425 d. Not voiced; kept for comments |
| 18 | About 72 years per day of drift | 1 day / 0.0139 d per yr = 72 yr | V (from A) | agrees with row 12 (about 1° per 72 years of precession). Not voiced |
| 19 | Approximate entry times by year, anchored on 2027 (≈21:10 IST, 14 Jan) | 2024 ≈ 03:00 on 15 Jan; 2025 ≈ 09:10 on 14 Jan; 2026 ≈ 15:10 on 14 Jan; 2027 ≈ 21:10 on 14 Jan; 2028 ≈ 03:20 on 15 Jan | V | Rows 14–16 chained from the 2027 anchor. Labelled "≈, computed from year length" and schematic on screen. They agree with published panchangs to within about 10 min. Only the 2027 value is read from sources (row 1) |

## Known difference between sources
My own sidereal calculation puts the Sun's entry at about 20:56 IST, 14 minutes earlier than Drik Panchang (21:14). That is an ayanamsa tweak. It is 3 hours after sunset either way, so the conclusion does not change. The Reel says "करीब नौ बजकर दस मिनट" and the screen shows "≈21:10 (स्रोत 21:06–21:14)".

## What the Reel does not claim
- It does not say any panchang or calendar is wrong. The date of the festival follows the Sun's entry moment plus the sunset rule; the moment itself drifts, so the same festival lands on 14 Jan in some years and 15 Jan in others.
- It makes **no claim about government or office holidays** (removed, row 4).
- Day-length numbers are for Delhi only; other cities differ. This is printed on screen as a caveat.
- The year-by-year entry times (row 19) are approximations computed from the year length and shown as schematic.

## Added after review (Dec 2026)
- Source spread for the entry moment is 21:06 (Prokerala) to 21:14 (Drik, Hindutone); "21:05" was removed because no source in this ledger gives it.
- The word "उत्तरायण" was removed from the voice-over (line s6). It stays only as a hashtag (#Uttarayan).
- New voiced line s7b: "यह क्षण हर वर्ष लगभग छह घंटे विलंब से आता है। लीप वर्ष में वापस लौटता है। इस वर्ष रात में पड़ा, इसलिए त्योहार पंद्रह जनवरी।" (final take; g9: "आपके घर त्योहार चौदह जनवरी को मनेगा या पंद्रह? कमेंट में बताओ, और पतंग उड़ाने वाले दोस्त को भेजो।") Backed by rows 14–16 and 19.

## RE-CHECK ON 13 JAN 2027 (publish morning)
- [ ] (a) Sun's Makara entry time for 14 Jan 2027 on Drik Panchang plus one more source (Prokerala / Hindutone); confirm it is still after Delhi sunset (about 17:45; check timeanddate or IMD). **If the moment moves before sunset, the whole Reel's claim changes: do not post.** (Tier B for the moment, V for sunset.)
- [ ] (b) Re-read the DoPT 2027 holiday list (Annexure-I gazetted / Annexure-II restricted) to see how Makar Sankranti and Pongal are listed. The Reel no longer makes a holiday claim, so this is only to answer comments. (Tier A.)
- [ ] (c) Lohri on the evening of 14 Jan and Pongal on 15 Jan, confirmed from a second panchang source. (Tier B.)
- [ ] (d) Delhi day lengths unchanged: 10 h 19 m on 22 Dec and 10 h 31 m on 15 Jan (re-run `verify.py` if any doubt). (Tier V.)
