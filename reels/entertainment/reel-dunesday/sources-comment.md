# sources-comment.md — Dunesday (Avengers: Doomsday vs Dune: Part Three)

Credits and sources sheet, written 17 Dec 2026 (IST) in Claude Duet. The branch's publish target was **Wed 16 Dec 2026**, which has passed; Avengers: Doomsday opens in India Thu 17 Dec and Dune: Part Three Fri 18 Dec (`caption.md`). Build only: nothing here has been posted, scheduled or uploaded, and this sheet does not make the reel shippable (`qa/scorecard.md`: DO NOT SHIP, realism 6).
Inputs: `brief-draft.md`, `GROK-PROMPTS.md`, `clips/NOTES.md`, `qa/clip-gates.md`, `qa/scorecard.md`, `qa/reroll-prompts.md`, `caption.md`, `script.md`, `site/`, `tools/finish.py` on this branch, and the Drive folder "Dunesday" (stills, prompts, clips, and a re-roll note `REROLL-shots07-17.md` added 17 Dec).

**Status words:** *Recorded in the repo* means a file on this branch says it. *Brief only* means only the brief says it. *Unknown* means nothing I could read says it.

## 0. What already exists on this branch (not duplicated here)
- `caption.md` already has the **first comment** ("First comment (sources)") and **alt text** (about 420 characters). I did not rewrite or copy them.
- `caption.md` has **no credits section**; this sheet supplies it.
- No sources/credits sheet (`sources-comment.md`) existed before this one.

## 1. Video clips (12) and the stills they were made from

All 12 clips are Grok Imagine image-to-video (480×854, 24 fps, 6.04 s, audio dropped; `qa/clip-gates.md`). **Six of them were made from the studios' own artwork**, per the brief.

**Decision, 19 Dec 2026 (Sandesh, in Claude Duet): re-make these six clips (shot01, shot22, shot02, shot09, shot12, shot17) from AI-made images.** Until that is done, the current cut still contains studio artwork and should not be posted with the version B credit line in section 5.


| clip | still | where the still came from | rights holder (likely) | status |
|---|---|---|---|---|
| shot01, shot22 | `shot01_doom.jpg` Doctor Doom front-facing (shot22 reuses it) | a trailer still, via ComingSoon | Marvel Studios / Disney | Brief only |
| shot02 | `shot02_doom_tapestry.jpg` Doom before the tapestry | Avengers: Doomsday poster, title band cropped off, via TMDB's image server | Marvel Studios / Disney | Brief only |
| shot09 | `shot09_sandworm.jpg` sandworm and two runners | film still or concept art, via ScreenRant | Legendary / Warner Bros. | Brief only |
| shot12 | `shot12_paul_worm.jpg` Paul before the worm | Dune: Part Three poster, title cropped off, via TMDB | Legendary / Warner Bros. | Brief only |
| shot17 | `shot17_throne.jpg` throne room | Dune: Part Three poster, title and logos cropped off, via TMDB (500 px) | Legendary / Warner Bros. | Brief only |
| shot03 | `shot03_heroes.jpg` team of heroes from behind | AI still (Muse media pipeline, 10 Dec) | AI-generated; tool terms not recorded | Brief only |
| shot07 | `shot07_queue.jpg` night queue | AI still | same | Brief only |
| shot15 | `shot15_clash.jpg` two glowing poster frames | AI still | same | Brief only |
| shot20 | `shot20_chai.jpg` chai stall | AI still | same | Brief only |
| shot05, shot14 | `shot05_cinema.jpg`, `shot14_screen.jpg` cinema with blank screen | **not stated** in the brief's source list | — | Unknown |

The rights-holder column is my reading of whose films these are, not something a file says. None of these stills carries an open licence, so they can't be credited the way CC photos are; the honest options are in section 4.
- `qa/clip-gates.md` and the scorecard record the Doom clips as an IP risk that the creator accepted, labelled "AI VIDEO · फ़िल्म से नहीं" on every frame.
- **Clips may change:** the scorecard needs new clips for the sandworm, queue, Paul and runners shots, and the 17 Dec Drive note asks for re-rolls of shots 07 and 17 from the same stills. A re-roll from the same still keeps the same source, so this table holds unless a new still is used.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| News-package graphics (strap, odometer, date board, timeline, A/D buttons) | `site/index.html`, `site/clips.js`, `site/timing.js`, made in this repo | Own work | Recorded in the repo |
| Fonts (`site/fonts/`) | Barlow Condensed 800, JetBrains Mono 700, Mukta 700/800, Yatra One 400 | JetBrains Mono: SIL OFL 1.1 per `assets/ATTRIBUTION.md`. Barlow Condensed, Mukta, Yatra One: **not recorded in the repo** | Partly unknown |
| End-card logo | `site/profile.jpg`. Checked by eye 17 Dec: the nerdlogic atom logo, byte-identical to the Golmaal 5 logo, not a photo of Sandesh | nerdlogic's own mark; artwork maker **not recorded** | Brand asset |
| Cover | `cover.png` / `cover.jpg` from `cover-src/doom.png` and `cover-src/worm.png` | source of those two images **not recorded**; if they are cut from the posters above, the same rights question applies | Unknown |
| Voice | OmniVoice, cloned from `audio/takes/ref.wav` | AI voice; needs disclosure. See section 4 on whose voice it is | Recorded in the repo |
| Music | Synth marimba score made in code (`tools/finish.py`) | Own work (code-generated) | Recorded in the repo |
| SFX (`audio/sfx/`, 9 WAV cues: coins, gong_hit, kick_deep, slice, tap, tick_glass, tick_metal, timpani_hit, whoosh_airy) | `tools/finish.py` calls them "earshot-bank foley" | **Unknown**: no source page or licence on the branch | Unknown |

## 3. Fact sources
Already in `caption.md` ("First comment (sources)"): Sacnilk final pre-release advance report (17 Dec 2026, 6 AM IST; Day 1 ₹120.05 Cr, total advance ₹250.49 Cr gross; tier B, via search snippets), release dates (Sacnilk; Hollywood Reporter India / Bollywood Hungama), RDJ as Doctor Doom (Rolling Stone, Variety, GamesRadar), IMAX vs Infinity Vision (Hollywood Reporter India, Esquire India), midnight shows (Sacnilk). I did not re-open any source for this sheet. The figures were refreshed on 17 Dec (`caption.md` "Re-check before posting").
Two reel claims are tier B in `script.md` (no on-screen source): "पहली बार एक साथ" for the three teams, and Paul's holy war from Dune Messiah. If they stay, they fit the "reports ke mutabik" rule better than plain statements.

## 4. AI disclosure check

**Already in `caption.md`:** "all video clips are AI-generated art (labelled on screen), not footage from either film; the voice-over is my AI-cloned voice." On screen: "AI VIDEO · फ़िल्म से नहीं" on every frame.

**Two wordings to check:**
1. "Not footage from either film" is true, but six clips were animated from the films' own posters and trailer stills. A fuller line would be: "All clips are AI-animated (Grok Imagine). Some were made from the films' official posters and trailer stills; none is footage from either film." **Decided 19 Dec:** Sandesh chose to re-make those six clips from AI-made stills, so once that is done the existing line is accurate and no extra wording is needed.
2. "My AI-cloned voice": `audio/takes/ref.wav` is the same file as on the Gukesh and Golmaal 5 branches, and the Gukesh `voice/build_voice.py` notes describe it as an OmniVoice **voice-design** take the creator liked, not a recording of him. If that is right, say "AI voice" instead.

## 5. Credit lines to append to the existing first comment (draft)

Paste under the list in `caption.md` "First comment (sources)". **Use version B** (Sandesh's decision, 19 Dec), and only once all six artwork-based clips have been re-made from AI-made stills. Version A is kept below for the record only.

Version A:
```
🤖 Every clip is AI-animated (Grok Imagine image-to-video), not footage from either film. Some clips were made from the films' official posters and trailer stills (Avengers: Doomsday © Marvel Studios; Dune: Part Three © Legendary/Warner Bros.), used here for news commentary. The rest come from AI-made images. Voice: AI voice (OmniVoice).
```

Version B:
```
🤖 Every clip is AI-generated (AI images animated with Grok Imagine), not footage from either film and not the real cast. Voice: AI voice (OmniVoice).
```

Version A is 338 characters and version B 149 (counted by script); either fits with the existing list under Instagram's 2,200-character limit.
- Version A names rights holders from my reading, not from the posters themselves; check the credit line on each poster before using it.
- "Used here for news commentary" describes the purpose; it is not a legal opinion that the use is allowed. Sandesh accepted the IP risk for the Doom clips earlier (`qa/clip-gates.md`); this sheet doesn't change that.
- No CC BY-SA material is in this reel, so the open share-alike question **does not affect** these lines.
- Change the voice line to "my AI-cloned voice" only if section 4 item 2 turns out the other way.

## 6. Alt text
Already in `caption.md` (about 420 characters). Not redrafted. Checks:
- It describes "a giant sandworm and a lone robed figure", which matches the current cut; if the sandworm and Paul clips are re-rolled, check the description again.
- It does not mention the end card or the AI label. Optional addition at the end (about 90 characters): "It ends on the nerdlogic.co logo; an on-screen label says the clips are AI video." Not added; Sandesh decides.

## 7. Verified vs unknown (summary)
- **Recorded in the repo:** all 12 clips are Grok Imagine; graphics and score are made in this repo; the logo is the nerdlogic mark; the voice is OmniVoice from `ref.wav`; the Doom clips are a creator-accepted IP risk.
- **From the brief only:** that shots 01/22, 02, 09, 12 and 17 were made from posters, a trailer still and a film still, and where each came from; which four come from AI stills.
- **Unknown:** where the shot05 and shot14 stills came from; the cover's two source images; the 9 SFX files' source and licence; licence files for Barlow Condensed, Mukta and Yatra One; the AI tools' output terms; whether `ref.wav` is Sandesh's own voice.

## 8. For the finishing Claude Code session (handoff items)
1. Re-make the six artwork-based clips (shot01, shot22, shot02, shot09, shot12, shot17) from **new AI-made stills**, never from the posters, trailer stills or film stills, then use credit version B (section 5). `qa/reroll-prompts.md` covers the sandworm, Paul, runners and throne shots; check those prompts are run from fresh AI images, not from the old stills. The Doctor Doom shots (01, 22, 02) are not in that file yet and need their own prompts. The Doom character itself stays a creator-accepted IP risk, labelled on screen.
2. Record where `shot05_cinema.jpg`, `shot14_screen.jpg`, `cover-src/doom.png` and `cover-src/worm.png` came from.
3. Find the source and licence of the 9 `audio/sfx/` cues (earshot bank). If none, swap them for cues from `assets/sfx/uisfx/` (CC0) or `assets/sfx/kenney/` (CC0) on main and re-run `tools/finish.py`.
4. Add OFL notes for Barlow Condensed, Mukta and Yatra One to `assets/ATTRIBUTION.md`.
5. Refresh the Sacnilk figures, their as-of date and the publish date before any post; both films will be in cinemas by then, so the "which first?" hook may need rewording.
6. After any re-roll, re-check the alt text against frames of the new `reel.mp4`.
7. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
8. Proofread every Devanagari line in the caption and on screen on the rendered frames and in the caption box exactly as it will appear.
