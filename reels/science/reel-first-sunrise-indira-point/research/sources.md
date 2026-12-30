# Fact ledger — "Nayi saal ka pehla suraj" (Indira Point, 1 Jan 2027)

Read on **29 Dec 2026**. Tiers: **A** = reproducible computation or primary page read first-hand; **B** = secondary page read in full by us; **C** = search-result snippet only (page not opened) — never voiced as fact, only used as a pointer or a cross-check. Hosts that this session's network refused (so the pages were **not** read): timeanddate.com, businesstoday.in, odishabytes.com, dgll.nic.in, andamansheekha.com, vajiramandravi.com, tourism.andamannicobar.gov.in, gibs.earthdata.nasa.gov, api.openverse.org. Nothing from those is quoted as read.

## 1. Sunrise times, 1 Jan 2027 (IST) — the core claim

| Claim | Value | Tier | Evidence |
|---|---|---|---|
| Sunrise at Indira Point on 1 Jan 2027 | **05:25:37 IST** (≈ 5:26) | **A** | our own computation, `research/sun_calc.py` (PyEphem 4.2.1; Sun's upper limb at a flat sea-level horizon, standard refraction); output in `research/sun_results.txt`. Both coordinate versions of the Wikipedia pages (6.7528 N and 6.7806 N) give 05:25:37–05:25:40. |
| Sunrise at Dong (Anjaw, Arunachal) the same day | **05:53:14 IST** (≈ 5:53) | **A** + C | same script. Cross-check: a WebSearch result that quotes Business Today ("Dong … about 5:53 am", Guhar Moti, Kutch, 7:38 am) — page itself not opened (host refused) — and our figure for Guhar Moti is 07:37. |
| Gap | **27.6 minutes** (Indira Point earlier) | **A** | difference of the two lines above; decomposes as a 12.7 min solar-noon advantage for Dong (97.0 E vs 93.8 E) against a 40.3 min later-sunrise penalty from a shorter day (Dong 10 h 24 m 14 s, Indira Point 11 h 44 m 46 s). |
| Independent method agrees | Campbell Bay 5:26, Dong 5:54 on 1 Jan 2027; Campbell Bay ahead of Dong "from 14 October to the end of February" | **B** | GitHub `HalcyonVector/One-Clock-Two-Sunrises` README (MIT licence; read in full 29 Dec): NOAA solar equations (Meeus), 0.833° centre-below-horizon definition, flat sea-level horizon, 147 places compared. Our own scan reproduces its flip dates exactly: Indira Point earlier **14 Oct 2026 → 28 Feb 2027**, Dong earlier from **1 Mar 2027**, flips back **14 Oct 2027**. On 21 Jun 2027 Dong leads by 55 min. |
| Dong's own "first sunrise" claim | "In 1999, it was discovered that Dong experiences the first rays of sunrise in India" (source cited there: Rediff, "Dong in Arunachal will herald millennium dawn", 20 Dec 1999). The same page notes an annual "Dong Sunrise festival" 29 Dec – 2 Jan. | **B** | Wikipedia "Dong, Arunachal Pradesh" (oldid 1377599372), read 29 Dec. The page has **no** winter/summer caveat and no sunrise times. A search snippet adds that, before 1999, the Royal Greenwich Observatory had expected the first millennium sunrise at **Katchal** (Nicobar) — tier C. |
| Which place is earliest of everything we computed | Galathea Bay / Indira Point / Campbell Bay (Great Nicobar), then Little Nicobar 05:26:33, Katchal 05:28:48, Car Nicobar 05:33:52, Barren Island 05:35:07, Narcondam 05:35:32, Port Blair 05:38:28, Kibithu/Dong 05:53, Kanyakumari 06:33, Guhar Moti 07:37 | **A** | `sun_results.txt`. Approximate coordinates are marked "approx" there; we did not scan the whole country. |

### What we can and cannot say (wording rules for the reel)
- OK: "**By calculation, the sun clears the sea horizon at Indira Point about 27 minutes before Dong on 1 Jan 2027.**" / "among the places we compared, Great Nicobar is first on 1 Jan."
- OK: "From 14 Oct to the end of Feb the first sunrise by the clock is in the south; from 1 Mar to mid-Oct, Dong leads" (our scan + README).
- **Not OK** without a primary source: "India's official first sunrise", "the first sunrise in the world", any claim that Dong's tourism lore is wrong in summer. The 1999 claim stands for the part of the year when Dong does lead.
- **Not OK:** "easternmost". **Indira Point is the southernmost point of India, not the easternmost** (Dong/Kibithu, Arunachal, are far further east at about 97 E; Indira Point is at about 93.8 E). The reel's whole point is that latitude beats longitude in winter.

## 2. Indira Point — place, coordinates, lighthouse

| Fact | Value | Tier | Source |
|---|---|---|---|
| Southernmost point of India, Great Nicobar | yes | B | Wikipedia "Indira Point" (last edited 26 Nov 2026, oldid 1388032537), read in full. |
| Coordinates | **two different pairs on two pages**: Indira Point page 6°46′50″N 93°49′33″E (6.7806, 93.8259); Great Nicobar page 6°45′10″N 93°49′36″E (6.7528, 93.8267). They differ by about 3 km north–south; the sunrise differs by 3 seconds, so the reel shows "≈ 6.8° N, 93.8° E". | B | same pages. |
| Former names | Pygmalion Point, Parsons Point (and briefly "India Point"); renamed for Indira Gandhi in the mid-1980s (10 or 18 October 1985, the two pages disagree) | B | same. |
| Lighthouse | 35 m, cast iron, red and white bands, range 16 nautical miles; commissioned 30 April 1972; base was 5 m above sea level when built | B | Great Nicobar page (first 40,000 characters read verbatim) and Indira Point page. The DGLL (lighthouse directorate) page was **not** readable. |
| 26 Dec 2004 earthquake and tsunami | southernmost tip **subsided 4.25 m**; lighthouse "partly damaged", base then "less than 1 m above sea level"; later "repaired / made functional" | B | same pages. Wikipedia marks the "subsidence has decreased somewhat as the ocean floor rebounds" sentence "citation needed": **do not voice it**. The village lost 16–20 families and four scientists (Wikipedia): **not used in the reel** (respect; no casualty imagery). |
| Distance to Sumatra | about 163 km by sea (Great Nicobar page) | B | not voiced; optional on-screen chip with source. |
| Protection | "protected by the Indian Coast Guard"; most of the island is the Great Nicobar Biosphere Reserve (Galathea National Park, Campbell Bay National Park); Shompen live on the island | B | same pages. |

## 3. Access context (what to say, and what not to)
- Wikipedia: Campbell Bay is reached by helicopter or a weekly ship from Port Blair; a 21 km road from Shashtri Nagar to Indira Point "via a bridge on the Galathea river" was under construction (c. 2017, "needs update"). No permit text on the page.
- **Tier C only (snippets, not opened):** local news (Andaman Sheekha, spring 2026) reports that after an FIR in **March 2026** "strict movement restrictions" were imposed on the Indira Point–Galathea region and that pre-booked tourists cancelled; a later piece (21 April) quotes a politician calling the FIRs "confusing and concerning". We found **no official order and no update after April**. A guide says Indian citizens need no permit for Great Nicobar generally; sources conflict on foreigners. An A&N tourism "Restricted Area Permit" PDF exists (March 2026) but could not be opened.
- **Therefore:** the reel never invites anyone to go; it says "ask the administration about the rules first" (voice line g8). On-screen text says "access rules have changed in 2026 — check with the A&N Administration", not a specific rule. **Open item for the creator: re-check the A&N Administration's current notice on 31 Dec.**
- The Great Nicobar mega-project (Galathea Bay port) is politically contested and tied to the same area. The reel does **not** mention it.

## 4. Other numbers used on screen
- Sunrise azimuth at Indira Point on 1 Jan: **113°** (east-south-east), our computation. Civil dawn begins **05:03**, nautical **04:37** (same script).
- Single time zone: IST = UTC+5:30 for the whole country (Wikipedia pages list UTC+05:30). The README models solar noon as shifted from 82.5° E (the IST meridian) by 4 minutes per degree and the equation of time: same arithmetic we use for the "noon" step.
- Dong: Anjaw district, 1,240 m (4,070 ft), 28°10′12″N 97°2′30″E (Wikipedia). Even if its height gave a perfect clear horizon (dip 1.03°), our calculation puts Dong's sunrise at 05:46, still 21 minutes after Indira Point; **mountains normally delay it** (the README's own caveat).

## 5. Caveats to state on screen (and in the caption)
1. Calculated, not observed: flat sea-level horizon, standard refraction; real air can move sunrise by a minute or more (README).
2. Weather: January on the Nicobars can be cloudy; "first sunrise" in the sky may be hidden.
3. "First" means "among the places compared"; we did not scan every village.
4. Dong's "first rays" lore (1999) is true in the part of the year when Dong leads (1 Mar – mid-Oct).
5. Terrain: Dong sits in a valley; mountains can hide the sun well after the calculated time.
6. Access to Indira Point is restricted in 2026 (tier C reports); not an invitation to visit.

## 6. Not verified here (do before posting)
- timeanddate.com or Gaisma sunrise page for Campbell Bay/Port Blair on 1 Jan 2027 (hosts blocked here; the search snippets were undated).
- Business Today (28 Nov 2026) and Odisha Bytes articles: only snippets were seen ("Dong 5:53, Kutch 7:38").
- Official A&N notice on Indira Point/Galathea access; the DGLL lighthouse page (status today).
- Weather outlook for 1 Jan (IMD Nicobar forecast) the evening of 31 Dec: if heavy cloud is forecast, add the on-screen line "may be hidden" to the cover/caption.

## 7. Re-verification pass, 30 Dec 2026 (what could and could not be opened)
**Opened and used (tier A/B):**
- Our PyEphem result re-confirmed by a **second, independent method that does not use the ephem library**: NOAA/Meeus solar equations coded directly (`research/noaa_check.py`, output `noaa_results.txt`): Indira Point 05:25:48, Dong 05:53:26 (gap 27.6 min), Guhar Moti 07:37:15. The 11–12 s offset from PyEphem is the Sun's declination being taken at the sunrise instant by iteration in both, with a slightly different refraction/semi-diameter convention (NOAA fixed 0.833° vs ephem's refraction model); the **minute-level claim (5:26 vs 5:53, 27–28 min) is the same in both** and in the independent GitHub project.
- Coordinate spread: three published latitudes for the point (6°45′10″, 6°45′38″, 6°46′50″ N; longitude 93°49′33″–36″ E) move sunrise by 3 s: not a concern.

**Seen only as search-result text (tier C — never voiced as fact):**
- Business Today (28 Nov 2026), headline "One country, one clock, two skies: why Arunachal sees the New Year's sun 1 hour 45 minutes before Gujarat"; Odisha Bytes; Sentinel Assam; Outlook Traveller "8 places to welcome the first sunrise": all give **Dong ≈ 5:53 and Guhar Moti (Kutch) ≈ 7:38 on 1 Jan 2027** (a 1 h 45 min gap), one outlet notes its figures are approximate, and **none compares Great Nicobar**. Our Dong and Kutch figures agree with theirs to the minute (5:53, 7:37-38). Dong "Sunrise Festival 2.0" runs 30 Dec 2026 – 1 Jan 2027 (Sentinel Assam snippet). This means the reel's claim contradicts the popular line only by adding the Nicobar comparison, not by disputing their numbers.
- DGLL (lighthouse directorate) page, via a search summary: lighthouse "on the southernmost tip of the Indian Territory", on the Colombo–Singapore shipping lane, reachable only by sea (departmental or chartered vessel, dinghy, walk). One non-official source says the lighthouse is "submerged" after 2004; Wikipedia says repaired and functional. **Unresolved**, so the reel says only "the lighthouse is still there" (no repair date, no "back in service") and the page must be opened before posting.
- Access: Andaman Sheekha reports (March–April 2026, summarised by search): until early March 2026 visitors reached Indira Point without special permits; after FIRs for alleged trespass, strict movement restrictions; pre-booked tourists cancelled; 21 April report questions the legal basis of the FIRs. **No order text, date or scope seen** (the search summary says so explicitly). Dawn says parts of Great Nicobar need special permits for contact with indigenous groups.

**Network, 30 Dec:** the `web-fetch` agent again failed at DNS for `www.dgll.nic.in`, `www.businesstoday.in`, `tourism.andamannicobar.gov.in` and `andamansheekha.com` (not in this session's allowed hosts). `gibs.earthdata.nasa.gov`, `api.openverse.org` and `timeanddate.com` are also unreachable. **Nothing from those hosts was read first-hand.**

**Still unverified (all due 31 Dec, creator or build session with open hosts):** (1) DGLL Indira Point page (status/commissioning); (2) Business Today article text and method; (3) A&N Administration current notice and the March 2026 "Restricted Area Permit" PDF; (4) IMD forecast for the Nicobars on 1 Jan; (5) timeanddate/Gaisma sunrise for Campbell Bay or Port Blair on 1 Jan 2027 as a third cross-check.
