# sources-comment.md — Vaikuntha Ekadashi ("तैंतीस लाख नाम, डेढ़ लाख टोकन")

Credits and sources sheet, written 17 Dec 2026 (IST) in Claude Duet. Publish target **Sat 19 Dec 2026** (re-check numbers that morning, `verify-on-19-dec.md`). Build only: nothing here has been posted, scheduled or uploaded, and this sheet does not make the reel shippable.
Inputs: `research/brief-draft.md`, `research/GROK-PROMPTS.md`, `caption.md`, `script.md`, `qa/scorecard.md`, `qa/review-round2.md`, `site/`, `audio/`, `voice/build_voice.py` on this branch, and the Drive folder "Vaikuntha" (stills, prompts and clips only).

**Status words:** *Recorded in the repo* means a file on this branch says it. *Brief only* means only the brief says it. *Unknown* means nothing I could read says it.

## 0. What already exists on this branch (not duplicated here)
- `caption.md` already has the **first-comment sources list** ("Sources — paste as the FIRST COMMENT"), a **credits note** ("Image and footage credits") and **alt text** (842 characters). I did not rewrite or copy them. This sheet adds what they lack: per-clip credits, the asset table, a credit block to append to the first comment, and checks.
- No sources/credits sheet (`sources-comment.md`) existed before this one.

## 1. Video clips (12) and the stills they were made from

All 12 clips are AI image-to-video clips made with Grok Imagine (480p, 9:16, 6 s) from the stills in the Drive folder (`research/GROK-PROMPTS.md`). The brief splits the stills like this:

| clip | still | kind | licence | author / file | status |
|---|---|---|---|---|---|
| shot01, shot22 | `shot01_temple.jpg` Tirumala view (shot22 reuses it) | real photo, Wikimedia Commons | CC BY-SA or PD (exact licence not given) | **unknown** | Brief only |
| shot02 | `shot02_entrance.jpg` temple entrance | real photo, Wikimedia Commons | CC BY-SA or PD | **unknown** | Brief only |
| shot03 | `shot03_gopuram.jpg` gopurams | real photo, Wikimedia Commons | public domain (brief) | **unknown** | Brief only |
| shot07 | `shot07_steps.jpg` steps to Tirumala | real photo, Wikimedia Commons | CC BY-SA or PD | **unknown** | Brief only |
| shot12 | `shot12_night.jpg` temple at night | real photo, Wikimedia Commons | CC BY-SA or PD | **unknown** | Brief only |
| shot14 | `shot14_crowd.jpg` night crowd, Dec 2023 | real photo, Wikimedia Commons | CC BY-SA or PD | **unknown** | Brief only |
| shot17 | `shot17_pushkarini.jpg` Swami Pushkarini at night (800×600) | real photo, Wikimedia Commons | CC BY-SA or PD | **unknown** | Brief only |
| shot05 | `shot05_phone.jpg` phone in hands | AI still (Muse media pipeline, 10 Dec) | AI-generated; tool terms not recorded | — | Brief only |
| shot09 | `shot09_diyas.jpg` row of diyas | AI still | same | — | Brief only |
| shot15 | `shot15_token.jpg` blank token card | AI still | same | — | Brief only |
| shot20 | `shot20_family.jpg` family with phone | AI still | same | — | Brief only |

The brief's heading also mentions "Flickr CC-BY", but every real still it lists is Wikimedia. `caption.md` says "CC BY-SA 4.0 / public domain"; no file on the branch or in Drive names the Commons files, so neither the 4.0 version nor the authors can be confirmed. The scorecard already lists this as creator action 1 (review defect D13).
None of the gopuram clips shows the Vaikunta Dwara, and the reel does not label one as the Dwara (`qa/scorecard.md`).

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Graphics (dot field, slips, calendars, diya row, division card) | `site/index.html`, `site/timing.js`, `site/icons.js`, made in this repo | Own work | Recorded in the repo |
| On-screen credit line | "मूल फ़ोटो: Wikimedia Commons (CC BY-SA / PD)" on every footage scene (`caption.md`) | — | Recorded in the repo |
| Fonts (`site/fonts/`) | Yatra One 400, Hind 500/600/700, Azeret Mono 500/700 | `caption.md` says SIL OFL 1.1; **no licence file or `assets/ATTRIBUTION.md` entry** for these three families on this branch | Partly recorded |
| End-card logo | `site/img/nerd.jpg`, the nerdlogic atom logo (checked by eye 17 Dec; it is a smaller copy of the logo used on the Golmaal 5 branch, not a photo of Sandesh) | nerdlogic's own mark; artwork maker **not recorded** | Brand asset |
| Voice | OmniVoice, 12 breath groups cloned from `audio/takes/ref.wav` | AI voice; needs disclosure. See section 4 on whose voice it is | Recorded in the repo |
| Music | Synthesised score made in code (`tools/mix.py`) | Own work (code-generated) | Recorded in the repo |
| SFX (`audio/sfx/`, 12 WAV cues: cut_hit_rumble, fit_bell_small_bell, hover_tick_mid, logo_sting_soft_bloom, mallet_marimba, pro_pop_in_round, pro_shimmer_m2, pro_sub_drop_soft, pro_tap_soft, pro_whoosh_big_windy, reverse_swell_short, whoosh_fast_crisp) | "earshot-bank effects" (`caption.md`); same 12 names as the Golmaal 5 set | **Unknown**: no source page or licence on the branch | Unknown |

## 3. Fact sources
Already listed in `caption.md` ("Sources — paste as the FIRST COMMENT"): TTD e-DIP notices; Hans India, Hindutone and other reports for 33 lakh+ registrations and about 1.59 lakh tokens; our own maths (20.75, about 1 in 21, 4.8%); the per-day split left out on purpose because reports disagree; the 8.34 lakh plan (Deccan Chronicle, 18 Nov) shown as "TTD की योजना". This matches `caption.md` after the 17 Dec fix pass. `caption.md` itself says these were read as search snippets (tier B/C). I did not re-open any source for this sheet.

## 4. AI disclosure check

**Already in `caption.md`:** "🎞️ फ़ुटेज AI-एनिमेटेड/जनरेटेड है, असली नहीं।" in the Hindi caption, the English equivalent, and "Altered or synthetic content: Yes" on the YouTube sheet. The on-screen label is on every footage scene.

**One wording to check:** `caption.md` ("Image and footage credits") and the YouTube sheet say the voice is "an AI clone of the creator's own recording / the creator's voice". The reference take `audio/takes/ref.wav` is the same file as the one on the Gukesh and Golmaal 5 branches, and the Gukesh `voice/build_voice.py` notes describe it as an OmniVoice **voice-design** take that the creator liked, not a recording of him. If that is right, the line should say "AI voice (OmniVoice)" rather than a clone of the creator's voice. Sandesh is the only one who knows.

## 5. Credit block to append to the existing first comment (draft)

Paste under the "Sources" list already in `caption.md`. Placeholders in square brackets must be filled from the Commons pages before posting.

```
Credits
🤖 All 12 clips are AI-animated (Grok Imagine image-to-video), illustrative, not real footage. 4 come from AI-made images (phone, diyas, token card, family). 8 are adapted from Wikimedia Commons photos:
1. Tirumala temple view: [title] by [author], [licence] (used twice)
2. Temple entrance: [title] by [author], [licence]
3. Gopurams: [title], public domain
4. Steps to Tirumala: [title] by [author], [licence]
5. Temple at night: [title] by [author], [licence]
6. Night crowd, Dec 2023: [title] by [author], [licence]
7. Swami Pushkarini at night: [title] by [author], [licence]
Adapted clips from CC BY-SA photos are shared under the same licence.
Voice: AI voice (OmniVoice).
```

With the placeholders as written the block is 686 characters (counted by script). Real titles and names will make it longer; the existing sources list plus this block should still stay under Instagram's 2,200-character comment limit, but count again once the names are in.
- The share-alike sentence follows the convention of the five earlier sheets. **It depends on Sandesh's open answer** on the Perihelion/Golmaal/Love & War/Samvidhan/Union Budget task: if he drops that line or swaps the BY-SA clips there, do the same here.
- Change the voice line to "AI clone of my own voice" only if section 4 turns out the other way.

## 6. Alt text
Already in `caption.md` (842 characters, under 1,000). Not redrafted. Two checks against the build:
- It describes the end card as "the nerdlogic.co logo": correct (section 2).
- It describes graphics only from the script; check it once against frames of the delivered `reel.mp4` (handoff item 5).

## 7. Verified vs unknown (summary)
- **Recorded in the repo:** all 12 clips are Grok Imagine image-to-video; graphics and score are made in this repo; the logo file and fonts are on the branch; the voice is OmniVoice from `ref.wav`.
- **From the brief only:** which 8 clips come from Commons photos and which 4 from AI stills; the PD status of the gopuram photo.
- **Unknown:** every Commons file name, author and exact licence; the 12 SFX files' source and licence; licence files for Yatra One, Hind and Azeret Mono; the AI tools' output terms; the logo artwork's maker; whether `ref.wav` is Sandesh's own voice.

## 8. For the finishing Claude Code session (handoff items)
1. Get the eight Commons file names from Sandesh (or from wherever the stills were downloaded), open each Commons page, and fill the placeholders in section 5 with title, author and licence. If a still can't be traced, replace its clip before posting.
2. Find the source and licence of the 12 `audio/sfx/` cues (earshot bank). If none, swap them for cues from `assets/sfx/uisfx/` (CC0) or `assets/sfx/kenney/` (CC0) on main and re-run `tools/mix.py`.
3. Add OFL notes for Yatra One, Hind and Azeret Mono to `assets/ATTRIBUTION.md` (with `LICENSE-OFL.txt`), as was done for the other vendored fonts.
4. Fix the voice wording in `caption.md` and the YouTube sheet if Sandesh confirms `ref.wav` is not his own voice.
5. Check the alt text against frames from the delivered `reel.mp4`.
6. On 19 Dec morning, run `verify-on-19-dec.md`; if any number changes, update the first comment and alt text too.
7. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
8. Proofread every Devanagari line in the caption, the credit line and the alt text on the rendered frames and in the caption box exactly as it will appear.
