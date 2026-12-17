# sources-comment.md — Cold Supermoon ("साल का सबसे बड़ा चाँद, कितना बड़ा?")

Credits and sources sheet, written 17 Dec 2026 (IST) in Claude Duet. Publish target **Tue 22 Dec 2026** (re-check numbers that morning with `research/moon_check.py`). Build only: nothing here has been posted, scheduled or uploaded, and this sheet does not make the reel shippable (`qa/scorecard.md` says NOT SHIPPABLE yet).
Inputs: `research/brief-draft.md`, `research/GROK-PROMPTS.md`, `research/sources.md`, `caption.md`, `script.md`, `qa/scorecard.md`, `site/`, `tools/audio_mix.py`, `tools/moon_closeup.py`, `voice/build_voice.py` on this branch, and the Drive folder "Cold Supermoon" (stills, prompts and clips only).

**Status words:** *Recorded in the repo* means a file on this branch says it. *Brief only* means only the brief says it. *Unknown* means nothing I could read says it.

## 0. What already exists on this branch (not duplicated here)
- `caption.md` already has the **first comment** (section 3), **alt text** (section 4, updated for the new cut on 17 Dec) and a **credits note** (section 7). I did not rewrite them in `caption.md`.
- No sources/credits sheet (`sources-comment.md`) existed before this one.
- **This sheet follows the cut in `tools/build_base.py` as of the 17 Dec final render.** The 16 Dec fix pass ("swap failed clips") dropped six clips that failed `qa/clip-audit.md` (02, 03, 14, 15, 17, 20) and reuses the six passing ones at other in-points and crops. If re-rolls from the audit's prompts come back into the cut, update section 1 and 5.
- **Gap found:** `caption.md` credits the clips only as AI-generated, and the YouTube sheet says "no third-party footage". Most clips in the current cut were animated from openly licensed **Flickr photos**, which need a credit (section 1).

## 1. Video clips in the current cut and the stills they were made from

Clips are Grok Imagine image-to-video (480p, 9:16, 6 s) from the stills in the Drive folder. Which clip sits on which shot comes from the `CL` table in `tools/build_base.py`; licences come from the brief (`research/brief-draft.md`).

| clip | used on shots | still | kind | licence | author / page | status |
|---|---|---|---|---|---|---|
| shot01 | 1, 19 | `shot01_moonrise.jpg` Moon over apartment building | real photo, Flickr | CC BY | **unknown** | Brief only |
| shot22 | 15, 20 | same photo as shot01 | real photo, Flickr | CC BY | **unknown** (same as above) | Brief only |
| shot07 | 2, 7 | `shot07_ridge.jpg` Moon over mountain ridge | real photo, Flickr | CC BY | **unknown** | Brief only |
| shot12 | 3, 11 | `shot12_winter.jpg` Moon over pine trees | real photo, Flickr | CC BY | **unknown** | Brief only |
| shot09 | 13 | `shot09_closeup.jpg` detailed full Moon (a 2015 "Super Full Moon" photo) | real photo, Flickr | CC BY | **unknown** | Brief only |
| shot05 | 5, 17 | `shot05_coin.jpg` coin against the Moon | AI still (Muse media pipeline, 10 Dec) | AI-generated; tool terms not recorded | — | Brief only |
| NASA render | 9 | NASA SVS 4720 "CGI Moon Kit" LROC colour map (`tools/moon_closeup.py`) | NASA imagery | public domain; credit "NASA/GSFC/Scientific Visualization Studio"; no NASA logo, no endorsement implied | NASA SVS 4720 | Recorded in the repo |

So the current cut uses **four Flickr photos (all CC BY)**, one AI still and the NASA render. The CC BY-SA photo (shot17, Moon in orange clouds) and the CC BY photos for shot02 and shot14 are **no longer in the cut**; nor are the AI stills for shots 03, 15 and 20.
No file on the branch or in Drive gives the Flickr page, title or photographer for any of the photos. The `script.md` shot table still lists the old clip order (01, 02, 03, 05, 07, NASA, 12, 14, 17, 15, 20, 22); `build_base.py` is the newer record.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Graphics (distance ribbon, odometers, discs, squares, orbit, bar chart) | `site/scenes.js`, `site/core.js`, `site/main.js`, made in this repo | Own work | Recorded in the repo |
| Per-year closest full Moon chart | our own PyEphem calculation (`research/moon_check.py`, `research/closest_full_moon_per_year.json`) | Own work | Recorded in the repo |
| Fonts | Baloo 2 700/800, Mukta 700/800 (both vendored on this branch only, not on main), Azeret Mono 500/700, from `assets/fonts/` | `assets/fonts/LICENSE-OFL.txt` is on the branch, but `assets/ATTRIBUTION.md` has **no entry** for these three families | Partly recorded |
| End-card logo | `site/profile.js` (embedded image). Checked by eye 17 Dec: it is the nerdlogic atom logo, byte-identical to the logo on the Golmaal 5 branch, not a photo of Sandesh | nerdlogic's own mark; artwork maker **not recorded** | Brand asset |
| Voice | OmniVoice, cloned from `voice/ref_rbi_g1.wav` (the opening take of the RBI repo-hike reel), per `voice/build_voice.py` and `script.md` | AI voice; `caption.md` already says "AI voice". OmniVoice weights are CC-BY-NC (`caption.md` section 7: creator's standing decision to keep using it) | Recorded in the repo |
| Music and SFX | all made in code by `tools/audio_mix.py` (tones, noise, chimes; no sample files) | Own work (code-generated) | Recorded in the repo |

## 3. Fact sources
Already in `caption.md` section 3 and `research/sources.md`: Space.com (Espenak data), Sky at Night, Farmers' Almanac, Starwalk, timeanddate, and our PyEphem check (7.8%, 16%, 27,660 km, closest since Jan 2018, next closer 10 Feb 2028). I did not re-open any source for this sheet.

## 4. AI disclosure check
**Already in `caption.md`:** "🎞 Illustrative visuals: AI-generated clips + one NASA Moon-map close-up · 🔊 AI voice" in the caption; "Altered or synthetic content: Yes" on the YouTube sheet; "(AI visuals)" in the Facebook caption.
**Needs changing:**
- The first comment's last sentence says "The close-up shots are AI-generated illustrations", but the main Moon close-up is the NASA render and the other close-up (shot 13) is animated from a real photo. Suggested: "The Moon close-up is rendered from NASA's LROC map; the other clips are AI-animated from photos and one AI image."
- The YouTube "Remixing / licence" line says "Content ID risk: none expected (no third-party footage…)". Most clips are adapted from other people's photos, so that line is not accurate. Suggested: "Content ID risk: low (no film or TV footage; most clips are AI-animated from CC BY Flickr photos, credited in the first comment)."
I have not edited `caption.md`.

## 5. Credit block to append to the existing first comment (draft)

Paste after the "How to read it" paragraph in `caption.md` section 3. Placeholders in square brackets must be filled from the Flickr pages before posting.

```
Credits
🤖 Clips are AI-animated (Grok Imagine image-to-video), illustrative, not real footage. The coin scene comes from an AI-made image. The Moon close-up is rendered from NASA's LROC Moon map: NASA/GSFC/Scientific Visualization Studio. The other clips are adapted from Flickr photos:
1. Moonrise over apartments: [title] by [photographer], CC BY [version]
2. Moon over mountain ridge: [title] by [photographer], CC BY [version]
3. Moon over pine trees: [title] by [photographer], CC BY [version]
4. Full Moon close-up: [title] by [photographer], CC BY [version]
Voice: AI voice (OmniVoice).
```

With the placeholders as written the block is 593 characters (counted by script). The existing first comment in `caption.md` section 3 is about 1,000 characters, so the two together stay well under Instagram's 2,200-character limit; count again once real names go in.
- **No share-alike line is needed for the current cut**, because no CC BY-SA photo is in it. So this reel does **not** depend on Sandesh's open share-alike answer, unless the shot17 re-roll (Moon in orange clouds, CC BY-SA) comes back in. If it does, add a fifth line "Moon in orange clouds: [title] by [photographer], CC BY-SA [version]" and the sentence "The adapted clip from the CC BY-SA photo (5) is shared under the same licence.", following whatever Sandesh decides on the earlier sheets.

## 6. Alt text
Already in `caption.md` section 4. The 17 Dec fix pass rewrote it for the new cut (the dropped scenes are gone, and it now ends with "the nerdlogic.co logo"), so I did not redraft it. Check it against frames of the delivered `reel.mp4` before posting, and again if re-rolled clips come back into the cut.

## 7. Verified vs unknown (summary)
- **Recorded in the repo:** which clip sits on which shot (`tools/build_base.py`); the shot-9 close-up is a NASA SVS render (public domain); graphics, chart, music and SFX are made in this repo; the logo is the nerdlogic mark; the voice is OmniVoice cloned from the RBI reel's opening take.
- **From the brief only:** that clips 01/22, 07, 09 and 12 come from Flickr CC BY photos and clip 05 from an AI still.
- **Unknown:** every Flickr page, title, photographer and licence version; licence entries for Baloo 2, Mukta and Azeret Mono in `assets/ATTRIBUTION.md`; the AI tools' output terms; the logo artwork's maker.

## 8. For the finishing Claude Code session (handoff items)
1. Get the four Flickr page links from Sandesh (or from wherever the stills were downloaded), open each page, and fill the placeholders in section 5. If a photo can't be traced, replace its clip before posting.
2. If any re-rolled clip goes into the cut, add its still to section 1 and its credit line to section 5 (and the share-alike sentence if it is shot17).
3. Check the alt text in `caption.md` section 4 against frames of the final `reel.mp4`.
4. Correct the first comment's "close-up shots are AI-generated" sentence and the "no third-party footage" line in the YouTube sheet (section 4 has suggested lines).
5. Bring the shot table in `script.md` in line with `tools/build_base.py`.
6. Add OFL entries for Baloo 2, Mukta and Azeret Mono to `assets/ATTRIBUTION.md`.
7. On 22 Dec morning, re-run `research/moon_check.py`; if any number changes, update the first comment and alt text too.
8. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
9. Proofread every Devanagari line in the caption and the alt text on the rendered frames and in the caption box exactly as it will appear.
