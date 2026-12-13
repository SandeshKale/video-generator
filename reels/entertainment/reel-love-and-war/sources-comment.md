# sources-comment.md — Love & War ("दो पायलट, एक लड़की, और 1971 की जंग")

Credits and sources sheet, written 13 Dec 2026 in Claude Duet from Sandesh's brief, his clip check and the staged branch (`claude/reel-love-and-war` at 341ad459). The brief on the branch (`src/brief-draft.md`) matches the uploaded one. Publish target **Wed 20 Jan 2027** (release Thu 21 Jan 2027). Build only: nothing here has been posted, scheduled or uploaded.

**Status words:** *Brief only* means only Sandesh's brief or clip check says it. *On branch* means I read it in the staged files. *Unknown* means nothing I could read says it.

## 1. Video clips (12) and the stills they were made from

All 12 reference stills are photorealistic **AI stills** ("Muse media pipeline", 12 Dec 2026, 1152×2048, per the brief): generic fictional 1970s imagery, no film frames, no actor likenesses, no TMDB images. Each clip is an AI image-to-video clip made with Grok Imagine from that still (clip check: 480×854, 24 fps, 6.04 s; Drive folder "Love and War"). There are **no third-party photos to credit** in this reel.

| clip | still | licence / terms | status |
|---|---|---|---|
| shot01, shot22 | two pilots from behind at a cabaret table, performer in spotlight (shot22 reuses the shot01 still) | AI-generated; tool terms not recorded | Brief only |
| shot02 | performer on stage, golden spotlight | same | Brief only |
| shot03 | two pilot friends by a vintage jet (v2 still) | same | Brief only |
| shot05 | 1970s tram street at dusk | same | Brief only |
| shot07 | vintage jet take-off at sunset | same | Brief only. From about 3.2 s the jet turns into one with US-style roundels; the build uses only 0–2.8 s (branch HANDOFF) |
| shot09 | pilot helmet close-up, sky in the visor | same | Brief only |
| shot12 | cabaret dance between two pilots | same | Brief only |
| shot14 | aerial combat above clouds | same | Brief only. **Re-roll recommended** (propeller planes with US-style star roundels); the staged build uses only 0–1.7 s in slot 9. A re-roll stays an AI clip; update this row if the still changes |
| shot15 | vintage convertible on a coastal road | same | Brief only |
| shot17 | injured pilot, hospital window light | same | Brief only |
| shot20 | cinema crowd outside a theatre, blank marquee | same | Brief only |

**Unknown:** who ran each generation, and the terms of the Muse media pipeline and of Grok Imagine for this output. Never present any clip as trailer or film footage.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Title, cast-name, reunion, budget, date and quote cards | Made in this repo (`site/index.html` overlays, text only, no faces) | Own work | On branch, never rendered |
| Trailer dialogue on the quote card (slot 18) | Reported trailer dialogue (brief), shown on screen only, labelled "रिपोर्ट्स के मुताबिक", not voiced | Short quoted text, not footage | Re-check exact wording on publish day |
| Fonts | `site/fonts/`: Bodoni Moda 700, Martel 600/800, Noto Sans Devanagari 700, Rozha One 400, Special Elite 400 | Branch HANDOFF says OFL. Main's `assets/ATTRIBUTION.md` records OFL 1.1 only for Noto Sans Devanagari among these; the other four are **not recorded in the repo**. Special Elite may be under a different licence (Apache 2.0), so check | On branch; licences partly unknown |
| End-card logo | `site/nerdlogic-logo.jpg`, the same file as the Golmaal 5 and Quadrantids logo (nerdlogic atom, never the personal photo) | nerdlogic's own mark; artwork maker not recorded | On branch |
| Voice | OmniVoice clone of Sandesh's own voice from `audio/takes/ref.wav` | AI voice clone; needs disclosure | **Not voiced yet** |
| Music | Synth score made in code by `tools/finish.py` (string pad, santoor-like pluck, war drums, heartbeat) | Made in the repo, no outside source | On branch, never heard |
| SFX | 12 files in `audio/sfx/` ("earshot-bank foley" per `tools/finish.py`); none of them is in main's CC0 `assets/sfx` folders | **Unknown**: no source or licence recorded anywhere in the repo | On branch |

## 3. Fact sources (as the brief gives them, checked there 12 Dec 2026)
- The Hindu, trailer report: https://www.thehindu.com/entertainment/movies/love-amp-war-trailer-ranbir-kapoor-alia-bhatt-and-vicky-kaushal-show-promise-in-bhansalis-epic-saga/article71799063.ece
- Hollywood Reporter India, trailer, 1971 setting, reunions: https://www.hollywoodreporterindia.com/amp/story/features/insight/love-war-trailer-ranbir-kapoor-alia-bhatt-and-vicky-kaushal-promise-a-wartime-love-triangle-in-sanjay-leela-bhansalis-1970s-drama
- Economic Times, trailer, runtime, delays: https://economictimes.indiatimes.com/entertainment/bollywood/love-war-trailer-out-ranbir-kapoor-vicky-kaushal-turn-romantic-rivals-for-alia-bhatt-in-sanjay-leela-bhansalis-epic-divides-the-internet/articleshow/136614765.cms
- News18, plot, cast, budget range: https://www.news18.com/movies/bollywood/love-war-plot-cast-release-date-budget-all-you-need-to-know-about-sanjay-leela-bhansalis-film-10462229.html
- Times Now, budget reports conflict, profit-share, no official figure: https://www.timesnownews.com/entertainment-news/bollywood/love-and-war-budget-sanjay-leela-bhansali-ranbir-kapoor-alia-bhatt-vicky-kaushal-fees-article-156649174
- Budget: **reports ke mutabik ₹350–425 crore** (Variety India; Bollywood Hungama about ₹380 crore with marketing). The makers have not given an official figure. Always the range, never one number.
I did not re-open these pages for this sheet.

## 4. AI disclosure wording

**On screen (whole reel):** the build carries a label that the scenes are AI and not the real cast (per `caption.md` alt text); check its exact Devanagari on the rendered frames.

**Already in `caption.md` (Instagram):** 🎞️ All scenes are AI-generated and illustrative, not film footage and not the real cast. 🤖 Voice is an AI clone of the creator's voice; script and edit are mine; I use Claude to help build these.

**Already in `caption.md` (Facebook):** 🎞️ AI दृश्य, असली कलाकार नहीं।

**Optional Hindi line if Sandesh wants one in Hindi too:**
🎞️ इस रील के सभी दृश्य AI से बने हैं, सांकेतिक हैं। ये ट्रेलर या फ़िल्म के दृश्य नहीं हैं और असली कलाकार नहीं हैं। आवाज़ मेरी अपनी आवाज़ का AI-क्लोन है।

**English:** All scenes are AI-generated and illustrative, not trailer or film footage and not the real cast. The voice is an AI clone of my own voice.

Keep the voice sentence only if the delivered voice is the OmniVoice clone.

## 5. Paste-ready first comment (no hashtags)

```
Sources (checked 12 Dec 2026)
Release 21 Jan 2027, trailer 10 Dec 2026, cast, 1971 setting and the Bhansali reunions: The Hindu https://www.thehindu.com/entertainment/movies/love-amp-war-trailer-ranbir-kapoor-alia-bhatt-and-vicky-kaushal-show-promise-in-bhansalis-epic-saga/article71799063.ece , Hollywood Reporter India https://www.hollywoodreporterindia.com/amp/story/features/insight/love-war-trailer-ranbir-kapoor-alia-bhatt-and-vicky-kaushal-promise-a-wartime-love-triangle-in-sanjay-leela-bhansalis-1970s-drama , Economic Times https://economictimes.indiatimes.com/entertainment/bollywood/love-war-trailer-out-ranbir-kapoor-vicky-kaushal-turn-romantic-rivals-for-alia-bhatt-in-sanjay-leela-bhansalis-epic-divides-the-internet/articleshow/136614765.cms
Budget: reports ke mutabik ₹350–425 crore (News18 https://www.news18.com/movies/bollywood/love-war-plot-cast-release-date-budget-all-you-need-to-know-about-sanjay-leela-bhansalis-film-10462229.html , Times Now https://www.timesnownews.com/entertainment-news/bollywood/love-and-war-budget-sanjay-leela-bhansali-ranbir-kapoor-alia-bhatt-vicky-kaushal-fees-article-156649174 , Variety India, Bollywood Hungama). The makers have not given an official figure.

🎞️ Every scene in this reel is AI-generated (AI images turned into video with Grok Imagine). No trailer or film footage, no real actors. Voice: AI clone of my own voice. Music made for this reel.
```

The block is 1,409 characters (counted by script), under Instagram's 2,200-character comment limit. It uses the same five sources as the first-comment list in `caption.md`.

## 6. Alt text (from `caption.md` on the branch, 895 characters, limit 1,000)

Vertical AI-generated video reel in a dark red and gold art-deco style about the Bollywood film Love & War. AI scenes show two generic Air Force pilots in a 1970s cabaret with a singer on stage, a vintage jet taking off at sunset, the two pilots laughing by a jet, a tram street in old Bombay, a pilot in a helmet, planes above the clouds, a convertible on a coastal road, an injured pilot in hospital and a crowd outside a cinema. On-screen Hindi text: two pilots, one girl, the 1971 war; Samar and Karam, best friends; one girl, Rozy; first time together on a Bhansali reunion card; trailer out 10 December; budget 350 to 425 crore rupees according to reports, makers have not given an official figure; postponed twice, Christmas, March, now 21 January; whose side are you on, Samar or Karam. Ends with the nerdlogic logo and nerdlogic.co. A label says the scenes are AI and not the real cast.

(Copied from the staged `caption.md`; nothing has been rendered. Fix it to match the delivered reel.)

## 7. Verified vs unknown (summary)
- **On the branch (read 13 Dec):** fonts, logo (same file as the other reels), synth score in code, 12 SFX files, voice reference, captions with the same five sources and alt text.
- **From the brief and clip check only:** all 12 clips are AI (Grok Imagine from AI stills); no third-party photos; fact sources and the reported budget range (not re-opened for this sheet).
- **Unknown:** the SFX source and licence; licences for Bodoni Moda, Martel, Rozha One and Special Elite (not recorded in the repo); the AI tools' output terms and who ran each generation; logo artwork maker.
- **Open:** shot14 re-roll; shot07 used only up to 2.8 s.

## 8. For the finishing Claude Code session (handoff items)
1. If shot14 is re-rolled, keep its row AI-only; if any new still is a real photo, add its title, author, licence and page here before posting.
2. Find the source and licence of the 12 files in `audio/sfx/`, or swap the cues for the CC0 sounds in main's `assets/sfx/uisfx` or `assets/sfx/kenney`. Never ship a cue whose source is unknown.
3. Confirm the licence of Bodoni Moda, Martel, Rozha One and Special Elite and add them to `assets/ATTRIBUTION.md`.
4. Publish-day re-checks: release still 21 Jan; Rozy/Rosy spelling on the poster; budget still unofficial (keep the range and "reports ke mutabik"); exact trailer quote wording.
5. Keep the voice sentence in sections 4 and 5 only if the voice is the OmniVoice clone.
6. Rewrite the alt text from frames of the delivered `reel.mp4`.
7. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
8. Proofread every Devanagari line in section 4 on the rendered frames and in the caption box exactly as it will appear.
