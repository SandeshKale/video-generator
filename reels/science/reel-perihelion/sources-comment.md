> **SUPERSEDED 1 Jan 2027. Do not paste from this file.** Use the first comment and alt text in `caption.md` (the Blue Marble and 1985 tea-stall shots are no longer in the reel).

# sources-comment.md — Perihelion ("सूरज सबसे पास, फिर भी सर्दी क्यों?")

Credits and sources sheet, written 13 Dec 2026 in Claude Duet. Publish target **Sat 2 Jan 2027**. Build only: nothing here has been posted, scheduled or uploaded.
Inputs: `docs/brief-draft.md`, `docs/clip-verification.md`, `qa/clip-gate.md`, `sources.md`, `caption.md`, `HANDOFF.md` on this branch, and the source pages listed below.

**How to read the status column**
- **Checked 13 Dec**: I opened the photo's own source page on 13 Dec 2026 and read the title, owner and licence there.
- **Brief only**: the credit comes from Sandesh's brief (eye-checked 12 Dec). I could not open the source page from this session, so it is not re-checked.
- **Unknown**: nothing in the repo or on a page I could read says it.

## 1. Video clips (12) and the stills they were made from

Every clip is an AI-generated image-to-video clip made with Grok Imagine from the still in the same row (`docs/clip-verification.md`: 480×854, 24 fps, 6.04 s each; originals in Drive folder "grok clips / Perihelion - Suraj sabse paas" and in `source/clips/`). Who ran the generation and the Grok Imagine terms for the output are not recorded in the repo: **unknown**. Each clip shows "AI क्लिप · सांकेतिक" on screen (`sources.md`).

| clip | still (title) | author / owner as the source page shows it | licence | source page | status |
|---|---|---|---|---|---|
| s01, s22 | Winter Bangladesh | Topu Saha | CC BY-SA 2.0 | https://commons.wikimedia.org/w/index.php?curid=93034157 | Brief only (Commons page did not load here) |
| s02 | Most Amazing High Definition Image of Earth - Blue Marble 2012 | NASA Goddard Space Flight Center (account "NASA Goddard Photo and Video") | CC BY 2.0 | https://www.flickr.com/photos/24662369@N07/6760135001 | Checked 13 Dec |
| s03 | Sun Emits a Mid-Level Flare | NASA Goddard Space Flight Center; the page asks for "Credit: NASA/Goddard/SDO" | CC BY 2.0 | https://www.flickr.com/photos/24662369@N07/8705751698 | Checked 13 Dec |
| s05 | The rays of winter | Diganta Talukdar | CC BY 2.0 | https://www.flickr.com/photos/21156120@N06/3183809671 | Checked 13 Dec |
| s07 | Tilted globe (blank, no labels) | AI still, "Muse media pipeline" per the brief, 12 Dec 2026 | AI-generated; terms of that tool unknown | none | Brief only |
| s09 | Bondi Beach | penreyes | CC BY 2.0 | https://www.flickr.com/photos/36377696@N00/2845161307 | Checked 13 Dec |
| s12 | Frost Trail | Johan Neven (account enneafive) | CC BY 2.0 | https://www.flickr.com/photos/75612671@N03/32224104455 | Checked 13 Dec |
| s14 | Morning Sun | Johan Neven (account enneafive) | CC BY 2.0 | https://www.flickr.com/photos/75612671@N03/49285424863 | Checked 13 Dec |
| s15 | Wolkenplanet / A planet of clouds (ISS) | Alexander Gerst (account Astro_Alex); the description asks for "Credit: ESA/A.Gerst" | **Unclear**: licence link says CC BY-SA 2.0, the description says CC BY-SA 3.0 IGO. Both are share-alike. | https://www.flickr.com/photos/72482589@N07/43367342334 | Checked 13 Dec |
| s17 | campfire night | Dave Elendt (account delendt) | CC BY 2.0 | https://www.flickr.com/photos/100608959@N07/9567090428 | Checked 13 Dec |
| s20 | Tea stall, India, January 1985 | Dialogcentret billedarkiv / Dialog Center Images; the page asks for "Photo by Dialog Center Images via Flickr (Creative Commons)" | CC BY 2.0 | https://www.flickr.com/photos/124776104@N08/14620421575 | Checked 13 Dec |

Corrections against the brief and `sources.md`: the owner names on three pages differ from the account names used there (enneafive is Johan Neven, delendt is Dave Elendt, Astro_Alex is Alexander Gerst / ESA). The first comment below uses the names the pages show.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Animated number cards (orbit ellipse, subtraction counter, 125-lap counter, light-time bars, tilt diagram) | To be made in this repo by the finishing session (`site/`), from the brief's own arithmetic | Own work | **Not made yet** (no render on this branch) |
| Fonts | To be copied from `claude/reel-quadrantids` `site/fonts/`: (superseded: the page uses Eczar 800, Hind 700/600 and Space Mono 700, all SIL OFL, vendored in `site/fonts/` and `assets/fonts/`) | Noto Sans Devanagari, Inter, IBM Plex Mono: SIL OFL 1.1 per `assets/ATTRIBUTION.md` and `assets/fonts/LICENSE-OFL.txt` on main. Rozha One: **not recorded in the repo** | Partly unknown |
| End-card logo | `claude/reel-quadrantids` `site/profile.jpg`, the nerdlogic atom logo (never `profile_creator.jpg`) | nerdlogic's own mark; who made the artwork is **not recorded** | Brand asset |
| Voice | Planned: OmniVoice clone of Sandesh's own voice from `reels/science/reel-quadrantids/audio/takes/ref.wav` | AI voice clone; needs disclosure | **Not recorded yet** |
| Music and SFX | Not chosen yet on this branch. Quadrantids used a synth score made in code plus SFX from the earshot bank | Synth score: own work. Earshot bank licence: **not recorded in the repo** | **Unknown until the build** |

## 3. Fact sources (as the brief gives them)
- Britannica, perihelion and aphelion tables (3 Jan 2027 02:33 UTC; 5 Jul 2027 05:06 UTC): https://www.britannica.com/science/perihelion · https://www.britannica.com/science/aphelion
- EarthSky (147,104,598 km): https://earthsky.org/tonight/earth-comes-closest-to-sun-every-year-in-early-january/
- NASA/JPL Horizons via SciQuest (147,104,592 km / 152,100,481 km, light times): https://sciquest.org/how-far-is-the-sun-from-earth/
- NOAA / National Weather Service seasons explainer: https://www.weather.gov/fsd/season
- Lunar and Planetary Institute, seasons: https://www.lpi.usra.edu/education/skytellers/seasons/
- Own arithmetic: 50 लाख km (4,995,889 km), 3.3%, 125 laps, 8 min 11 s vs 8 min 27 s, about 17 s.
These pages were read for the brief on 12 Dec; I did not re-open them for this sheet.

## 4. AI disclosure wording

**On screen (every clip):** AI क्लिप · सांकेतिक. s03 also carries "पराबैंगनी (UV) तस्वीर · रंग सांकेतिक"; s20 carries "1985 की B&W तस्वीर से बना AI क्लिप".

**Caption line (Hindi), replacing the 🤖 line in `caption.md` once the voice is the clone:**
🤖 वीडियो के सभी क्लिप AI से बने हैं (असली तस्वीरों से, सांकेतिक)। सूरज की तस्वीर पराबैंगनी (UV) है, असली रंग नहीं। चाय की दुकान वाला क्लिप 1985 की B&W तस्वीर से बना है। आवाज़ मेरी अपनी आवाज़ का AI-क्लोन है।

**English:** All clips are AI-generated from real photos (illustrative). The Sun image is ultraviolet false colour. The tea-stall clip comes from a 1985 black-and-white photo. The voice is an AI clone of my own voice.

Keep the voice sentence only if the delivered voice is the OmniVoice clone.

## 5. Paste-ready first comment (no hashtags; 2,000 characters or fewer)

```
Sources & credits
Numbers: Britannica (perihelion 3 Jan 2027, 02:33 UTC; aphelion 5 Jul 2027) https://www.britannica.com/science/perihelion · https://www.britannica.com/science/aphelion | EarthSky https://earthsky.org/tonight/earth-comes-closest-to-sun-every-year-in-early-january/ | NASA/JPL Horizons via SciQuest https://sciquest.org/how-far-is-the-sun-from-earth/ | NOAA NWS https://www.weather.gov/fsd/season | LPI https://www.lpi.usra.edu/education/skytellers/seasons/ . 50 लाख km, 3.3%, 125 laps and 17 s are our own arithmetic.

🤖 All 12 video clips are AI-generated (Grok Imagine image-to-video) from the images below, cropped and animated. Illustrative, not real footage. The tilted-globe image is itself AI-made. Voice: AI clone of my own voice.

Clips adapted from:
1. "Winter Bangladesh" by Topu Saha, CC BY-SA 2.0
2. "Blue Marble 2012", NASA Goddard Space Flight Center, CC BY 2.0
3. "Sun Emits a Mid-Level Flare", NASA/Goddard/SDO, CC BY 2.0 (ultraviolet, false colour)
4. "The rays of winter" by Diganta Talukdar, CC BY 2.0
5. "Bondi Beach" by penreyes, CC BY 2.0
6. "Frost Trail" and "Morning Sun" by Johan Neven, CC BY 2.0
7. "Wolkenplanet" by ESA/A.Gerst, CC BY-SA 3.0 IGO
8. "campfire night" by Dave Elendt, CC BY 2.0
9. "Tea stall, India, January 1985", Photo by Dialog Center Images via Flickr (Creative Commons), CC BY 2.0
Adapted clips from CC BY-SA images (1, 7) are shared under the same licence.
```

The block is 1,422 characters (counted by script), under Instagram's 2,200-character comment limit.

## 6. Alt text (cover + video, 900 characters or fewer)

A villager walks along a misty tree-lined dirt path in winter, carrying metal bowls on his head with a cow beside him, under the Hindi headline "Sun closest, still winter?". The video moves through AI-generated clips made from photos (Earth from space, an ultraviolet image of the Sun, a pale sun through fog, a tilted desk globe, a crowded Australian beach, frost, a low winter sun, Earth's horizon from the space station, a lakeside campfire and an old black-and-white tea stall) with simple animated charts: an orbit ellipse marking January 147.1 million km and July 152.1 million km, a subtraction counter to 5 million km, a counter of 125 laps around the equator, two light-time bars (8 min 11 s and 8 min 27 s) and a diagram of Earth's 23.5° tilt. It ends on the nerdlogic logo with Like, Share and Subscribe.

(Same text as `sources.md`. It describes the planned reel; nothing has been rendered.)

## 7. Verified vs unknown (summary)
- **Verified on the source page 13 Dec:** 9 of 10 photo credits (s02, s03, s05, s09, s12, s14, s15, s17, s20).
- **From the brief only:** s01/s22 Winter Bangladesh (Topu Saha, CC BY-SA 2.0); s07 AI still.
- **Unclear:** s15 licence version (CC BY-SA 2.0 link vs CC BY-SA 3.0 IGO in the description).
- **Unknown:** Grok Imagine output terms and who ran each generation; the AI still tool's terms; Rozha One licence in the repo; music and SFX (not chosen); logo artwork maker.

## 8. For the finishing Claude Code session (handoff items)
1. Use section 5 as the first comment; it replaces the short "First comment text" line in `sources.md`, which used account names and left out the BY-SA note.
2. Re-open the Winter Bangladesh Commons page and confirm Topu Saha / CC BY-SA 2.0 before posting.
3. Decide the s15 licence line with Sandesh (the comment uses the author's own credit line, CC BY-SA 3.0 IGO).
3a. Share-alike: CC BY-SA asks that adaptations be shared under the same licence. The last line of the comment says so for clips 1 and 7. Sandesh decides whether to keep that line or swap s01/s22/s15 for clips made from CC BY or public-domain images. This is a reading of the licence terms, not legal advice.
4. If music or SFX are added, add each source and licence to section 2 and to the comment; never ship a cue whose source is unknown.
5. Keep the voice sentence in sections 4 and 5 only if the voice is the OmniVoice clone.
6. Check the alt text against frames from the delivered `reel.mp4` and fix anything that differs.
7. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
8. Proofread every Devanagari line in sections 4 and 6 on the rendered frames and in the caption box exactly as it will appear.
