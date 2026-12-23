# Mangal Reel (18 Feb 2027) — fact ledger

Reel idea: "कल रात जो लाल बिंदु दिखेगा, वो तारा नहीं, मंगल है". Format: Shastra ya Science (one scale question, one verified calculation, stated assumptions, one concrete visual comparison, honest caveats).
Compiled 22 Dec 2026 (read-only research, nothing outside this folder touched).

## How the numbers were computed (independent of the draft)

- **Primary ephemeris**: JPL DE421 (PyPI package `de421` 2008.1 + `jplephem` 2.0), JPL's own planetary kernel, run locally. Earth = Earth-Moon barycentre minus Moon/(1+EMRAT). AU = 149,597,870.7 km. c = 299,792.458 km/s.
- **Cross-check engines**: PyEphem 4.2.1 (VSOP87-class) and Astropy 8.0 'builtin' ephemeris. They agree with DE421 to about 1 minute in time and 0.2 deg in alt/az.
- **Opposition** = geocentric ecliptic longitude of Mars minus Sun = 180 deg.
- **Closest approach** = minimum geometric Earth-Mars distance (golden-section on DE421).
- Scripts: `calc.py`, `de421calc.py`, `hist2.py`, `sky.py` in this folder (the `v1/` venv holds jplephem 2.0).
- JPL Horizons and NAIF are blocked by the sandbox proxy, so DE421 came via PyPI (same JPL integration family as Horizons). Its accuracy for Mars is about km-level over 1900-2050.

## 1. Ledger

| Figure | Value | Method / formula | Source URL | Tier | Status |
|---|---|---|---|---|---|
| Mars opposition (ecl. longitude diff = 180 deg) | **Fri 19 Feb 2027, 15:44 UTC = 21:13 IST** (geometric; with light-time 15:40 UTC = 21:10 IST) | DE421 bisection; PyEphem gives 15:39 UTC | computed; EarthSky and a web-search snippet of ALPO give "Feb 19" (ALPO: 15:45 UT) | A-derived (JPL DE421) + B | VERIFIED |
| Opposition by right ascension | Sat 20 Feb 20:49 UTC (a convention that differs by about a day) | DE421, RA(Mars)-RA(Sun)=180 deg | computed | A-derived | NOTE: same event, different definition. Say "19 फ़रवरी" |
| Closest approach (minimum distance) | **Sat 20 Feb 2027, 00:14 UTC = 05:43 IST** | DE421 minimum, geometric. Light-time-corrected minimum: 00:10 UTC | computed; EarthSky "February 20"; ALPO snippet "00:14 UT" | A-derived + B | VERIFIED |
| Distance at closest approach | **101,415,244 km = 10.14 crore km = 0.6779 AU** | DE421 minimum | computed; ALPO snippet says 101,415,244 km, 0.6779 AU (identical to the km); EarthSky says "101.41 million km" and "63 million miles" | A-derived + B | VERIFIED |
| Distance at opposition (19 Feb 15:44 UTC) | 101,417,363 km (0.67793 AU) | DE421 | computed | A-derived | VERIFIED. Differs from the minimum by 2,000 km |
| Distance 18 / 19 / 20 / 21 Feb at 00:00 UTC | 10.148 / 10.143 / 10.142 / 10.143 crore km | DE421 | computed | A-derived | VERIFIED. Flat for days, so "this week" is honest |
| Light travel time at closest approach | **338.3 s = 5 min 38 s** (5.64 min) | 101,415,244 km / 299,792.458 km/s | computed | derived | **ADJUST**: draft's "5 min 40 s" is a 0.6% round-up. Say "करीब 5 मिनट 38 सेकंड", or "पौने छह मिनट से थोड़ा कम" |
| Light time Earth-Moon | 1.28 s | 384,400 km / c | Moon mean distance is a standard constant (NASA Moon fact sheet; not re-fetched because nssdc.gsfc.nasa.gov is blocked) | A (constant) | VERIFIED, re-check source in publish week |
| Mars angular diameter | **13.8 arcsec** (13.81 at opposition) | DE421, 2 atan(3396.19 km / d) | computed; EarthSky "13.8 arcseconds wide on February 19, 2027"; ALPO snippet 13.8" | A-derived + B | VERIFIED |
| Mars apparent magnitude | **about -1.2** (Mallama & Hilton 2018 formula: -1.28; PyEphem: -1.12) | V = -1.601 + 5 log10(r*d) + 0.02267*a - 0.0001302*a^2, r = 1.665 AU, d = 0.678 AU, a (phase angle) = 2.7 deg | computed | derived | ADJUST: quote "लगभग -1.2" or "बहुत चमकीला". Don't give two decimals. EarthSky has no 2027 magnitude (only -1.4 for Jan 2025) |
| Constellation | **Leo (सिंह राशि / Simha)**, RA 10h18m, Dec +15.4 deg | PyEphem + DE421 | EarthSky: "Mars in front of Leo the Lion" | B + derived | VERIFIED |
| Mars distance from Sun at the time | 1.665 AU (near aphelion; EarthSky says aphelion 2 Mar 2027) | DE421 | EarthSky why-is-mars-sometimes-bright | B | VERIFIED. It is an "aphelic opposition" |
| "193 saal" (60 km/h, non-stop) | 101,415,244 / 60 = 1,690,254 h = 70,427 days = **192.8 yr** (8,766 h/yr); 192.9 yr with 8,760 h | arithmetic | computed | derived | VERIFIED as arithmetic. Wording needs the assumptions below |
| Arrival year if you leave on 20 Feb 2027 | about the end of 2219 / start of 2220 | 2027.14 + 192.8 | computed | derived | OK: "साल 2220 के आसपास" |
| Moon-distances | 101,415,244 / 384,400 = **263.8 = about 264** | arithmetic | computed | derived | VERIFIED |
| Earths across | / 12,742 km (mean diameter) = **7,959 = about 8,000** | arithmetic | computed | derived | VERIFIED |
| Laps around Earth's equator | / 40,075 km = **2,531 laps** | arithmetic | computed | derived | VERIFIED |
| Moon at 60 km/h | 384,400 / 60 = 6,407 h = **267 days = 8.8 months** | arithmetic | computed | derived | VERIFIED. Strong pair with 193 years |
| Same trip at other speeds | 100 km/h: 115.7 yr. 20 km/h (bike): 578 yr. 900 km/h (jet): 12.9 yr | arithmetic | computed | derived | VERIFIED |
| Fastest spacecraft (Parker Solar Probe) | 690,000 km/h (191 km/s) on 24 Dec 2024, 11:53 UTC, relative to the Sun. The page names 6.16 million km above the Sun's surface. At that speed: 146.6 h = **6.1 days** | arithmetic | https://en.wikipedia.org/wiki/Parker_Solar_Probe (fetched OK) | B (cites NASA/APL) | VERIFIED, with caveat. It has that speed only close to the Sun, not on a Mars trip |
| Fastest launch from Earth (New Horizons) | 16.26 km/s = 58,536 km/h relative to the Sun. At that speed: 1,733 h = **72 days**. 9 hours to cross the Moon's orbit | arithmetic | https://en.wikipedia.org/wiki/New_Horizons (fetched OK) | B | VERIFIED. Say "लगभग 58,000 किमी/घंटा" |
| Oppositions, distance of closest approach (computed from DE421) | 2003-08-27: **55.76 M km** (0.3727 AU). 2018-07-31: 57.59. 2020-10-06: 62.07. 2022-12-01: 81.45. 2025-01-12: 96.08 (0.6423 AU). **2027-02-20: 101.42**. 2029-03-29: 96.82. 2035-09-11: 56.91 | DE421 scan of all oppositions 2002-2037 | EarthSky https://earthsky.org/tonight/mars-closest-to-earth/ lists 2003 55.76, 2018 57.59, 2022 81.45, 2025 96.08 (0.642 AU), 2027 101.41 | A-derived + B | VERIFIED. All five values match EarthSky to 0.01 M km |
| Ratios | 2027 vs 2003 record: 1.82x farther (82% farther). vs 2018: 1.76x. vs 2025: 1.06x (5.5% farther, 5.3 M km). 2027 is the farthest opposition between 2003 and 2037 | arithmetic | computed | derived | VERIFIED |
| 2003 "record" | 55.76 M km, "closer than it had been in some 60,000 years" | EarthSky | https://earthsky.org/tonight/mars-closest-to-earth/ | B | VERIFIED |
| Farthest Earth-Mars distance | **about 400 M km (40 crore km)**. DE421 1900-2048 max: 400.36 M km. Wikipedia: "as far as 401 million km" | scan of daily distances | https://en.wikipedia.org/wiki/Mars (fetched OK) | B + derived | VERIFIED. Light takes 22.3 min |
| Closest possible | Wikipedia: close approaches "between about 54 and 103 million km". The 5.46 crore figure is the theoretical minimum; the 1900-2048 minimum is **55.76 M km (2003)** | DE421 scan | https://en.wikipedia.org/wiki/Mars | B + derived | ADJUST: quote "5.58 crore km (2003 का रिकॉर्ड)" or "लगभग 5.5 crore km". Light takes about 3.1 min at 54.6 M km |
| "Average" distance | Time-averaged Earth-Mars distance 1900-2048 = 254.6 M km (25.5 crore). I found no clean published "average" | DE421 daily average | computed | derived | UNVERIFIED as published. Avoid the word "average"; say "दूर से दूर 40 crore, पास से पास 5.5 crore" |
| Weekdays | 18 Feb 2027 = Thu, 19 = Fri, 20 = Sat | calendar | Python | n/a | VERIFIED |

## 2. Delhi sky table (New Delhi 28.61 N, 77.21 E, 216 m; PyEphem, with standard refraction, cross-checked with Astropy)

Sun sets 18:11-18:14 IST. Civil twilight ends about 18:40.

| Item | Thu 18 Feb | **Fri 19 Feb** | Sat 20 Feb |
|---|---|---|---|
| Mars rises (ENE, az about 71 deg) | 18:11 IST | **18:05 IST** | 17:59 IST |
| Mars alt/az at 18:30 IST | 3.7 deg / 74.5 deg | **4.9 deg / 75.1 deg** | 6.1 deg / 75.6 deg |
| Mars alt/az at 19:00 IST | 10.0 / 78.0 | **11.2 / 78.5** | 12.4 / 78.9 |
| Mars alt/az at 20:00 IST | 23.0 / 84.6 | **24.2 / 85.1** | 25.5 / 85.6 |
| Mars alt/az at 21:00 IST | 36.2 / 91.6 (E) | **37.4 / 92.1 (E)** | 38.7 / 92.7 |
| Mars alt/az at 22:00 IST | 49.3 / 100.1 | **50.6 / 100.8** | 51.8 / 101.6 |
| Mars transit (due south, highest) | 00:46 IST (alt about 76 deg) | **00:41 IST (Sat 20 Feb)** | 00:35 IST |
| Mars sets (WNW) | 07:22 IST | 07:16 IST | 07:11 IST |
| Moon | 92% lit, rises 15:19 | **97% lit, rises 16:32** | 100% lit, rises 17:42 |
| Moon-Mars separation at 21:00 | 33 deg | **18 deg** | 6 deg |
| Moon position at 21:00 IST | alt 69, az 102 | **alt 55, az 100** | alt 41, az 100 |

**Moon verdict.** Full Moon is **Sun 21 Feb 2027, 04:53 IST**. On the night of 19 Feb the Moon is about 97% lit, up in the east and 18 deg from Mars. It is bright and in the sky, but not in the way. Mars (about -1.2) still shows clearly as an orange point. On Sat 20 Feb the Moon sits only 6 deg from Mars, so Mars looks worse then. **Best night for the reel: Fri 19 Feb, or Thu 18 Feb.** Say "चाँद लगभग पूरा है, फिर भी मंगल दिखेगा".

**Other bright objects in the east at 21:00 IST on 19 Feb (they matter for the "red dot" line):**
- **Jupiter, mag about -2.4, is brighter than Mars.** It is white or cream, alt 47, az 98, about 10 deg from Mars. Jupiter's own opposition is Thu 11 Feb 2027, 05:48 IST (DE421). **A viewer who looks for "the brightest thing" will find Jupiter, not Mars.**
- Regulus (mag 1.36, white-blue) is **4 deg to the right of Mars** at the same height (alt 37.6, az 97). The Leo star Algieba is 4.4 deg away.
- Pointing recipe at 21:00: face east. Mars is the orange point at about 37 deg up, left of Regulus, below the bright white Jupiter, which sits below the Moon. Mars is the only orange one of the three.
- Sirius is high in the south (alt 45, az 177), mag -1.44, just brighter than Mars.
- Mars is about the fourth-brightest object in the night sky that night (Moon, Jupiter, Sirius, Mars).

## 3. Cross-check sources and what each says

Reachable from this sandbox: **en.wikipedia.org, earthsky.org, images-api.nasa.gov, pypi.org**, plus WebSearch result snippets.
Refused or not resolvable (outside the session's allowed hosts): alpo-astronomy.org, in-the-sky.org, nakedeyeplanets.com, skyatnightmagazine.com, science.nasa.gov, www.isro.gov.in, www.timeanddate.com, nssdc.gsfc.nasa.gov, pib.gov.in. naif.jpl.nasa.gov and ssd.jpl.nasa.gov (Horizons) return 403 from the proxy.

| # | URL | What it says | Tier |
|---|---|---|---|
| 1 | https://earthsky.org/tonight/mars-closest-to-earth/ | Closest approach table: 2003 Aug 27, 55.76 M km; 2018 Jul 31, 57.59; 2022 Dec 1, 81.45; 2025 Jan 12, 96.08 (0.642 AU); 2027 Feb 20, 101.41. 2027 opposition 19 Feb. 2003: "closer than it had been in some 60,000 years" | B |
| 2 | https://earthsky.org/space/why-is-mars-sometimes-bright-and-sometimes-faint | Opposition 19 Feb 2027, Mars in Leo. Closest approach 20 Feb, "63 million miles (101 million km)". "Aphelic opposition", aphelion 2 Mar 2027. 13.8 arcsec. Smaller and dimmer than 2025 | B |
| 3 | https://alpo-astronomy.org/jbeish/2027_MARS.htm (via search snippet only; the page fetch was refused) | Opposition 19 Feb 2027, 15:45 UT, diameter 13.8". Closest approach 20 Feb 00:14 UT, 0.6779 AU, 101,415,244 km. **Matches my DE421 value to the km.** | B (ALPO is amateur-society, but it publishes ephemeris-based numbers) |
| 4 | https://en.wikipedia.org/wiki/Mars | Close approaches vary between about 54 and 103 M km. Far side up to 401 M km. 2003 opposition near perihelion. Perihelion 1.3814 AU, aphelion 1.66621 AU | B |
| 5 | https://en.wikipedia.org/wiki/Opposition_(astronomy) | Mean interval between Mars oppositions 2.135 yr (779.94 d synodic) | B |
| 6 | https://en.wikipedia.org/wiki/Parker_Solar_Probe | 690,000 km/h (191 km/s) on 24 Dec 2024 | B |
| 7 | https://en.wikipedia.org/wiki/New_Horizons | 16.26 km/s (58,536 km/h) at launch; 9 h to cross the Moon's orbit | B |
| 8 | https://en.wikipedia.org/wiki/Mars_Orbiter_Mission | See section 4 | B (cites ISRO) |
| 9 | JPL DE421 via https://pypi.org/project/de421/ (kernel data, computed locally) | All the computed values above | A (primary data, my computation) |

No tier-A page was reachable as a published statement (NASA/JPL/ISRO hosts are blocked). The tier-A support is the JPL kernel itself, plus EarthSky and ALPO agreeing with it to 0.01 M km and to the km.

## 4. Mangalyaan (Mars Orbiter Mission, MOM)

Source: https://en.wikipedia.org/wiki/Mars_Orbiter_Mission (tier B, cites ISRO press releases). The ISRO site could not be fetched.

| Item | Value | Tier / status |
|---|---|---|
| Type | **Mars ORBITER only. No lander, no rover.** | VERIFIED |
| Launch | 5 Nov 2013, 09:08 UTC (14:38 IST), PSLV-XL, Sriharikota | B, VERIFIED |
| Mars orbit insertion | 24 Sep 2014, 02:10 UTC (07:40 IST), ISRO press release | B (cites ISRO), VERIFIED |
| Travel | Heliocentric path about 780 million km (78 crore km). Wikipedia lead says "298 days". Launch to insertion is actually **323 days (about 10.5 months)**, because 298 days counts from the trans-Mars injection (1 Dec 2013) | B; ADJUST: say "करीब 10 महीने" and "78 करोड़ km का घुमावदार रास्ता" |
| Earth-Mars distance on launch day / at insertion | 28.3 crore km (5 Nov 2013) / 22.4 crore km (24 Sep 2014). The closest approach of that apparition was 9.3 crore km (8 Apr 2014) | DE421, VERIFIED. Shows why the path is 78 crore km, not 9 crore km |
| Cost | About ₹450 crore (about US$73 M in Wikipedia's cost section). The lead says up to ₹454 crore and US$49 M. Business Standard gave $69 M (search snippet) | B. Say "लगभग 450 करोड़ रुपये". Avoid dollars (conversions differ) |
| Orbit | 421.7 km x 76,993.6 km after insertion (later about 72,000 km apoapsis) | B |
| Planned life | 6 months | B |
| End | Contact lost in a long eclipse in **April 2022**, propellant exhausted. ISRO's update (published 3 Oct 2022) says it operated about 8 years around Mars. Wikipedia infobox gives 7 y 6 m 8 d | B (cites ISRO). Say "साढ़े सात साल से ज़्यादा" |
| Firsts | First Asian nation to reach Mars orbit, and first nation to do so on its first attempt (Washington Post, CNN, Guardian via Wikipedia) | B, VERIFIED |

**One-line mention:** "भारत का मंगलयान 5 नवंबर 2013 को चला और 24 सितंबर 2014 को मंगल की कक्षा में पहुँचा, करीब 450 करोड़ रुपये में, पहली ही कोशिश में।"
**On-screen caveat:** the rover clip is a generic NASA-style rover illustration. **Mangalyaan was an orbiter and never landed.** Label it "Illustration" or do not tie it to Mangalyaan.

## 5. Scale comparisons and the recommended visual

1. **Best single comparison (recommended): the 60 km/h road trip.** Moon = 267 days at 60 km/h. Mars = 193 years. Then light: Moon 1.28 s versus Mars 5 min 38 s (264 times as long). Screen idea: a car on a road, odometer ticking, year counter running 2027 -> 2220, with a second lane showing the Moon reached at 8.8 months.
2. 264 Moon-distances laid end to end, or about 8,000 Earths in a row, or 2,531 laps around the Earth.
3. Speed contrast: Parker Solar Probe (690,000 km/h) would take 6.1 days. New Horizons launch speed (58,536 km/h) would take 72 days. A bicycle at 20 km/h: 578 years. A jet at 900 km/h: 12.9 years.
4. Real life: Mangalyaan took about 10.5 months because it flew a 78 crore km curved path while Mars moved.

**Honest sentence for the 193 figure (English):** "About 193 years, if you could drive in a straight line at a constant 60 km/h without ever stopping, and Mars stayed at its closest distance of 10.14 crore km. Real spacecraft fly curved paths of 50-80 crore km and take about 7-10 months, because they have to catch a planet that is moving."
**Hindi-safe version:** "अगर आप 60 किलोमीटर प्रति घंटे की रफ़्तार से, बिना रुके, सीधी लाइन में चलें, तो मंगल तक पहुँचने में लगभग 193 साल लगेंगे। यह सिर्फ़ एक कल्पना है, असली यान घुमावदार रास्ते से करीब 7 से 10 महीने में पहुँचते हैं।"

## 6. Recommended numbers to quote (rounded the way a presenter would say them)

- Opposition (सामने): **शुक्रवार 19 फ़रवरी 2027, रात करीब 9 बजकर 15 मिनट (IST)**. Closest: **शनिवार 20 फ़रवरी, सुबह करीब 5:45 बजे**.
- Distance: **10 करोड़ 14 लाख किलोमीटर** (10.14 crore km, 0.678 AU). Sayable as "करीब 10 करोड़ किलोमीटर".
- Light: **5 मिनट 38 सेकंड**; Moon: **सवा एक सेकंड (1.28 s)**.
- **193 साल** (60 km/h, non-stop, straight, with assumptions) with the 2220 arrival year.
- **264 गुना** Moon distance; **लगभग 8,000 पृथ्वियाँ**.
- Size: Mars looks 13.8 arcsec across (the full Moon is about 1,900 arcsec, so about 1/140 of its width). Brightness: "लगभग -1.2".
- Where: east, rising at about 6:05 pm, 37 deg up by 9 pm, due south at 12:41 am, in Simha (Leo), next to the star Regulus (मघा).
- Context: 2003 record 5.58 crore km; 2018: 5.76 crore; 2025: 9.61 crore; 2027: 10.14 crore. "इस बार मंगल 2018 से करीब पौने दो गुना दूर है, 2025 से सिर्फ़ 5 से 6 प्रतिशत दूर।"
- Farthest possible: about 40 crore km (light 22 min).
- Mangalyaan: 5 Nov 2013, 24 Sep 2014, about ₹450 crore, orbiter, about 78 crore km path.

## 7. Caveats a careful reviewer would raise

1. **Opposition and closest approach are different events (about 8.5 hours apart this year).** Opposition is the Sun-Earth-Mars alignment (Fri 19 Feb 21:13 IST). Closest approach is minimum distance (Sat 20 Feb 05:43 IST). Between them the distance changes by only 2,000 km out of 101 million (0.002%) — a non-event for viewers.
2. **Not a close opposition.** It is an "aphelic" opposition: 1.82 times farther than the 2003 record, 1.76 times farther than 2018, 1.06 times farther than 2025, and the farthest opposition between 2003 and 2037. Mars looks smaller and dimmer than in 2025 (EarthSky). **Do not say "Mars is very close", "closest in years", or "huge".** Safe wording: "सबसे पास आने की रात, पर इस बार का दौर दूर वाला है".
3. **Jupiter is brighter (-2.4) and 10 deg from Mars; the Moon is 97% lit and 18 deg from Mars.** The viewer may mistake Jupiter for Mars. Mars is the orange one, lower and left of Jupiter, left of Regulus.
4. **"Red dot, not a star"**: Mars is a planet. It looks orange-red, with iron-oxide dust on the surface. Its light is steady rather than twinkling, though near the horizon it can flicker. It is more orange than red.
5. **Naked-eye**: about -1.2 is very bright, and visible from a city. At 13.8 arcsec it is a point to the eye; a telescope shows a small disc. Altitude is low (under 10 deg) before about 19:00 IST in Delhi; clear east horizon needed. Delhi-specific; other cities shift by minutes and a few degrees.
6. **The numbers vary slightly by source and definition** (geometric vs light-time-corrected, RA vs ecliptic opposition, AU value, epoch). Spread seen: opposition 15:39 to 15:45 UT; closest 00:10 to 00:14 UT; distance 101.41 to 101.42 M km. Say "करीब".
7. **193 years** is a thought experiment: straight line, constant speed, no stops, Mars frozen. Both planets are moving at about 25-30 km/s relative to the Sun, so no real trip is a straight line. The 5 min 38 s light time is valid only at this distance.
8. Parker Solar Probe's speed is relative to the Sun at 6 million km from it. It is not a Mars-trip speed.
9. The on-screen rover is not Mangalyaan. Label it "Illustration". Cost conversions to dollars differ by source.
10. Mars magnitude depends on formula (-1.1 to -1.3). I saw no published magnitude for 2027 in the sources I could reach.

## 8. Anything wrong in the draft

- **"5 min 40 s" -> 5 min 38 s** (338.3 s). Minor, fix it.
- The draft does not mention the **bright, nearly full Moon** (Full Moon 21 Feb 04:53 IST, 97% lit on the 19th) or **Jupiter, which is brighter than Mars**. Both change the "red dot" instructions.
- If any line implies a "close" opposition or a record, it is wrong (see caveat 2).
- "5.46 crore km farthest/closest": the figure is the theoretical closest. The verified real record is 5.58 crore (2003).
- Everything else holds: 19 Feb opposition, 20 Feb closest, 10.14 crore km, 0.678 AU, 193 yr.

## 9. RE-CHECK IN PUBLISH WEEK (18 Feb 2027)

- [ ] Re-run the DE421 and PyEphem scripts. Check the opposition time (19 Feb about 21:13 IST) and the closest approach (20 Feb about 05:43 IST).
- [ ] Open a live planetarium or timeanddate/in-the-sky page for 19 Feb 2027 in Delhi and compare rise, azimuth and altitude (blocked in this sandbox).
- [ ] Check JPL Horizons for the distance (101,415,244 km expected) and apparent magnitude (V, about -1.2).
- [ ] Moon phase on the night of 19 Feb: about 97%, Full Moon on 21 Feb 04:53 IST.
- [ ] Weather outlook and the Delhi east horizon. Re-check Jupiter's position and brightness relative to Mars.
- [ ] Search for any news of a Mars-related event or a failed or successful flyby that week. Check that nobody has published a different "closest" claim.
- [ ] Re-read the ISRO mission page for the MOM facts (launch 5 Nov 2013, MOI 24 Sep 2014, ₹450 crore, end April 2022).
- [ ] Re-check the Parker Solar Probe record (any newer record) and New Horizons figures.
- [ ] Confirm the Moon distance (384,400 km) from a NASA fact sheet.
- [ ] Re-check the "farthest opposition 2003-2037" claim by re-running `hist2.py`.

## Correction after the second engine pass (22 Dec 2026, `research/sky_check.py`)
- Opposition is **15:43 UTC = 21:13 IST** and closest approach **00:13 UTC = 05:43 IST** (the first pass read DE421's TDB as UTC, one minute off). Distances unchanged (101,415,244 km).
- The 2018 closest approach was **31 July** (57.59 M km), opposition day 27 July (57.74 M km).
- At 21:00 IST, 19 Feb, Delhi: Mars alt 37.4 / az 92.1, mag about -1.3; Jupiter alt 47.0 / az 97.9, mag -2.55 (10.4 deg from Mars); Moon alt 54.8, 97.5 % lit, 18.2 deg from Mars; Regulus 4.0 deg from Mars (mag 1.36, fainter than Mars). Engines agree to 0.001 deg (positions) and 0.16 mag (magnitude formulas).

## Review addendum (22 Dec 2026, independent reviewer)
- The reviewer's PyEphem run puts closest approach at 23:54 UT (05:24 IST) against 00:13 UT (05:43 IST) from DE421 and 00:14 UT from the ALPO snippet. The distance minimum is very flat (about 2,000 km change over 8 hours), so the captions now say "around 05:30 IST (±20 min by engine)"; the video and voice never state this time. Opposition agrees across engines within 5 minutes (21:13 IST).
- The Mangalyaan path length "~78 crore km" is Wikipedia only (tier B; ISRO page unreachable); it is tagged on screen. Re-check on ISRO/NASA in publish week.
- Derived on-screen numbers that are not spoken: 264 / 257 Moon-distances, 07:16 Mars set, the odometer rate, 5.6 km (60 km/h x 338 s), 10.4 deg Mars-Jupiter. All are computed (DE421 or arithmetic) and labelled.

## TIER-A VERIFICATION (23 Dec 2026) — supersedes the review addendum above
Full table: `research/tierA-check.md` (JPL Horizons API with DE441, NASA science/Hubble pages, ISRO pages; PIB pages were unreachable). Network hosts for ISRO/NASA were added to the environment for this.
- **Closest approach is 20 Feb 2027 00:13 UT = 05:43 IST at 101,415,244 km** (Horizons with TIME_TYPE=UT; DE421/405/406 agree to the second). The earlier "00:14" was a TDB reading and PyEphem's 23:54 UT is the outlier. The earlier "around 05:30 ±20 min" hedge was wrong and has been removed from the captions.
- Opposition 19 Feb 2027 15:43 UTC = 21:13 IST (geometric; definition-dependent 15:39–15:51 UTC). Mars −1.28, 13.8 arcsec; Jupiter −2.55 (say "about −2.5"), 10.43° from Mars; Moon 97.6 % lit, 18.2° away; Regulus 4.04°; light time 338.285 s; 192.8 yr at 60 km/h; Delhi 21:00 IST Mars alt 37.4° az 92.1°; rise 18:05, culmination 00:41. All MATCH.
- NASA: 2003 closest approach 55,757,930 km on 27 Aug 2003; 2018 closest approach 31 Jul at 57.6 million km. 2003 distance is 55 % of the 2027 distance (2027 is 1.82x farther).
- **ISRO (tier A):** MOM launched 5 Nov 2013 on PSLV-C25; orbit insertion 24 Sep 2014; cost Rs 450 crore; an orbiter only; contact lost after a long eclipse in April 2022. ISRO's own transit wording is "300 days of interplanetary journey"; launch to insertion by the dates is 323 days (10.6 months), so the voice line "दस महीने से ज़्यादा" is true for launch-to-orbit and the screen shows both dates.
- **CHANGED:** the path length is **about 666 million km (≈ 67 crore km) per ISRO "Space India"**, not Wikipedia's 780 million; the page now shows "~67 करोड़ km · ISRO". Not spoken.
