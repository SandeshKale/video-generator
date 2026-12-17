# Dunesday — Avengers: Doomsday vs Dune: Part Three (60 s, Hindi VO, nerdlogic.co) — film Reel, no maths

**Film in two sentences:** The actor who died as Iron Man comes back as Doctor Doom (Avengers: Doomsday, India Thu 17 Dec), and one day later Dune: Part Three arrives (Fri 18 Dec). Both are already selling hard in India, so the viewer is asked the only question that matters: which one first?
Publish target 16 Dec 2026 (eve of Doomsday). Branch `claude/reel-dunesday`.

## Fact ledger (verified 10 Dec 2026; tiers A = live primary tracker / official, B = reported)
| Claim | Tier | Source / note |
|---|---|---|
| Avengers: Doomsday India release **Thu 17 Dec 2026** (US 18 Dec) | A | Sacnilk "Day 1 (Thu 17 Dec)" advance report, read live 10 Dec 11:20 IST |
| Dune: Part Three India release **Fri 18 Dec 2026**, English + Hindi, cinemas + IMAX | A/B | Hollywood Reporter India, cinemaview, Bollywood Hungama (search results 10 Dec) |
| India advance booking **₹155.02 Cr gross (₹137.00 Cr excl. blocked seats), 31.33 lakh tickets**, 41,418 shows, as of 10:50 AM IST 10 Dec | A | Sacnilk overall advance report (live). The brief's ₹152.40 / 134.60 (4 am) was a few hours older. Voiced as "एक सौ पचास करोड़ के पार" (true now and on 16 Dec); chip shows "₹155 Cr+ gross". |
| Day 1 (17 Dec) advance **₹65.13 Cr gross (₹59.27 Cr excl.)** | A | Sacnilk first-day advance report. Voiced as "पैंसठ करोड़ से ऊपर". Brief's "₹66.29 Cr projected / towards ₹70 Cr" is a projection and is **not** voiced; Pinkvilla's ₹95–105 Cr net projection is not used. |
| RDJ returns as Doctor Doom, 7 years after Iron Man died in Endgame (2019); Russo Brothers direct | A | Rolling Stone, Variety, GamesRadar, Russo interviews (search results) |
| Doomsday has no IMAX release in India; Infinity Vision is a certification for existing auditoriums; Dune holds the IMAX window | B | Hollywood Reporter India, Esquire India, Siasat, TheWeek (search results). The chip says "भारत में IMAX नहीं", "प्रीमियम स्क्रीन" and avoids saying who owns Infinity Vision. |
| Midnight bookings opened a month early, "selling fast" | B | Sacnilk headline ("Midnight shows selling fast a month before release"). The brief's "all midnight shows sold out" is a weeks-old claim and was **not** used; the voice says "बिक रहे हैं". |
| Avengers + Fantastic Four + X-Men together for the first time on screen | B | brief (Marvel/press); voiced as "पहली बार एक साथ" |
| Dune: Part Three adapts Dune Messiah; Paul is Emperor ruling through a holy war that killed billions | B | brief; voiced as "अपने ही धर्मयुद्ध की कीमत" |
Not used: any "surpassed Ramayana" comparison (excluded by the creator), box-office predictions, Day-1 projections, cast faces, trailers.
**REFRESHED 17 Dec 2026 (supersedes the 10 Dec rows above):** Sacnilk final pre-release advance, read via search snippets (page not opened, tier B): Day 1 ₹120.05 Cr gross incl. blocked seats (₹108.72 Cr excl.), 25,718 shows, 6:00 AM 17 Dec; total advance ₹250.49 Cr gross (16 Dec) / ₹251.07 Cr excl. blocks (17 Dec). Voice now says "दो सौ पचास करोड़ के पार" and "एक सौ बीस करोड़ से ऊपर"; chips read "₹250 Cr+" and "₹120 Cr+" (bar 48 %), as-of "17 DEC, 6 AM". **Swap flags:** slots 07 (queue) and 17 (throne) are owed re-rolls, see `site/clips.js` `OWED` and `qa/reroll-prompts.md`; install with `tools/swap_clip.sh`.

## Style record (Lemo index)
- **Style:** `news-package` (Broadcast News Package), vertical adaptation; **runner-up** `caption-news`; also considered `silkscreen-poster` (rejected: flat inks cannot carry photoreal clips) and `double-exposure` (animal silhouettes).
- **Why it fits:** a film-news clash is a "bulletin": one fact per screen, a lower-third strap that holds the headline and flips on each beat, a brand plate, mono datelines, stamps, proportion bars, split boards. That is the fastest legible grammar for a sound-off feed.
- **3 invariants kept:** (1) one package system (brand plate, accent tab, ink cards with an accent top edge, mono dateline, stamps) on every graphic; (2) the strap carries the headline and flips on each voice group; (3) one fact per full graphic with its source/dateline.
- **Adapted:** 9:16; Devanagari headlines; the strap sits above the caption band (captions plain 44 px, no box, per our standing rule, instead of the style's no-subtitle panel); the AI-clip honesty chip replaces the channel bug.
- **Identity (new, not reused):** ink black + Avengers green `#2FD27A` + Dune amber `#F0A23B` + ivory; green = the Avengers/Doomsday side, amber = the Dune side, ivory = neutral facts; Yatra One (Devanagari + Latin display), Barlow Condensed 800, JetBrains Mono, Mukta captions.

## Benchmark to beat (previous reel in this repo: `reel-gta6-vs-avengers`)
Its ceiling: 6 AI clips + to-scale bars + odometers on spoken words, scored 6–8 by an independent reviewer. New here: (1) **12 AI clips on one story** with a **sting wipe** (an accent parallelogram that crosses the frame at every clip cut, colour = the film coming next); (2) a **split rule** under the brand plate that shifts from all-green to half-green/half-amber as the story moves from Avengers to Dune; (3) **two live data objects** (an odometer to ₹155 Cr and a proportion bar for Day 1 = 42 % of all days) plus a split-flap-style **date board**; (4) every claim carries its **as-of date and source** on the card.
**New technique:** the sting wipe + split rule pair (film-coloured transition and persistent film-balance indicator) driven purely by `t`.

## Asset families (8, ≥5): AI video (12 clips), bespoke DOM/news-package graphics, data objects (odometer, proportion bar, date board, timeline), kinetic type (Yatra headlines, key-word blocks), sting wipes/transition grammar, synth score + earshot-bank SFX, cloned voice, branded end card.
Per-scene primary family changes with every clip; no scene is photo+panel+text only (each has a data or stamp object).

## Shot/scene table (times follow the real voice; clip → voice group)
| Group | Clip | Graphic |
|---|---|---|
| g1 hook | shot01 Doom push-in | "आयरन मैन अब विलेन है?" plate from frame 0; "Robert Downey Jr. → Doctor Doom" chip on the word डॉक्टर |
| g2 | shot02 Doom + tapestry | timeline 2019 Endgame → 2026 Doomsday, "7 साल" |
| g3 | shot03 team | three tiles AVENGERS / FANTASTIC FOUR / X-MEN, "पहली बार · एक साथ" stamp |
| g4a | shot05 cinema | ₹250 Cr odometer (as-of 17 Dec, gross) + Day-1 bar (₹120 Cr+ = 48 %) |
| g4b | shot07 queue | 12:01 AM midnight-show clock |
| g5 | shot09 sandworm | date board THU 17 DEC DOOMSDAY → FRI 18 DEC DUNE |
| g6 | shot12 Paul | "डूम का साम्राज्य VS रेत का समुद्र", सैंडवर्म tag |
| g7 | shot14 / shot15 | IMAX card (Dune) / INFINITY VISION card (Avengers), 17 DEC | 18 DEC |
| g8 | shot17 throne | A या D choice buttons |
| g9 | shot20 chai / shot22 Doom loop | comment card, SEND chip, DUNESDAY stamp, end card |

## Honesty / IP flags
- All 12 clips are AI video, labelled on every frame ("AI VIDEO · फ़िल्म से नहीं"); none is film footage. The Doctor Doom clips (01, 02, 22) depict a Marvel character as AI art: a takedown/IP risk the creator has accepted for a news-commentary reel; the face is covered by a mask and no actor's likeness is claimed. Shot 12's figure is generic, labelled as illustration.
- Numbers are Sacnilk (gross, incl. blocked seats, 10 Dec), labelled as such; no Ramayana comparison.
- Voice not auditioned by ear; mix measured, not heard.
