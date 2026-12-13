# sources-comment.md — Golmaal 5 ("20 साल बाद वही गैंग")

Credits and sources sheet, written 13 Dec 2026 in Claude Duet. Publish target **Thu 7 Jan 2027** (release Fri 8 Jan 2027). Build only: nothing here has been posted, scheduled or uploaded.
Inputs: `src/brief-draft.md`, `src/clip-verification.md`, `script.md`, `caption.md`, `HANDOFF.md`, `site/`, `audio/` and `tools/finish.py` on this branch.

**Status words:** *Recorded in the repo* means a file on this branch says it. *Brief only* means only Sandesh's brief says it. *Unknown* means nothing I could read says it.

## 1. Video clips (12) and the stills they were made from

All 12 stills are photorealistic **AI stills** ("Muse media pipeline", 12 Dec 2026, per the brief): generic fictional people, no actor likenesses, no film frames, no TMDB images. Each clip is an AI image-to-video clip made with Grok Imagine from that still (`src/clip-verification.md`: 480×854, 24 fps, 6.04 s; originals in Drive folder "grok clips / Golmaal 5" and in `clips/`). There are **no third-party photos to credit** in this reel.

| clip | still | made with | licence / terms | status |
|---|---|---|---|---|
| shot01, shot22 | five friends on one bike (shot22 reuses the shot01 still) | AI still → Grok Imagine | AI-generated; tool terms not recorded | Brief only |
| shot02 | old cinema hall, projector beam | AI still → Grok Imagine | same | Brief only |
| shot03 | bungalow slapstick | AI still → Grok Imagine | same | Brief only |
| shot05 | comic car chase | AI still → Grok Imagine | same | Brief only |
| shot07 | suitcase homecoming hug | AI still → Grok Imagine | same | Brief only |
| shot09 | generic bald man in a black suit (villain placeholder) | AI still → Grok Imagine | same | Brief only. **May be swapped** after the 18 Dec trailer (`HANDOFF.md`) |
| shot12 | three lookalikes pointing | AI still → Grok Imagine | same | Brief only |
| shot14 | bungalow exterior, vintage car | AI still → Grok Imagine | same | Brief only |
| shot15 | open-jeep hill road | AI still → Grok Imagine | same | Brief only |
| shot17 | dinner cake-in-face chaos | AI still → Grok Imagine | same | Brief only |
| shot20 | laughing cinema audience | AI still → Grok Imagine | same | Brief only |

**Unknown:** who ran each generation, and the terms of the Muse media pipeline and of Grok Imagine for this output. The brief names "Muse media pipeline" but nothing in the repo says what it is.
If shot09 is re-rolled from a **trailer frame**, that frame is the studio's copyrighted material: record its source in this table before posting, and keep the tag "प्रतीकात्मक AI दृश्य · असली लुक नहीं" true.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Ticket, chip, name-card and timeline graphics | `site/index.html` + `site/timing.js`, made in this repo (Masala Marquee look) | Own work | Recorded in the repo; never rendered yet |
| Fonts (`site/fonts/`) | Noto Sans Devanagari 700, Bungee 400, Khand 600/700, Yatra One 400 | Noto Sans Devanagari and Bungee: SIL OFL 1.1 per `assets/ATTRIBUTION.md` and `assets/fonts/LICENSE-OFL.txt` on main. Khand and Yatra One: **not recorded in the repo** | Partly unknown |
| End-card logo | `site/nerdlogic-logo.jpg` (same file as `claude/reel-quadrantids` `site/profile.jpg`), the nerdlogic atom logo | nerdlogic's own mark; who made the artwork is **not recorded** | Brand asset |
| Voice | Planned: OmniVoice clone from `audio/takes/ref.wav` (Sandesh's own liked take, from the Gukesh branch) | AI voice clone; needs disclosure | **Not recorded yet** |
| Music | Synth marimba score, pads and a dholak-like thump generated in code by `tools/finish.py` | Own work (code-generated) | Recorded in the repo |
| SFX (`audio/sfx/`, 12 WAV cues: cut_hit_rumble, fit_bell_small_bell, hover_tick_mid, logo_sting_soft_bloom, mallet_marimba, pro_pop_in_round, pro_shimmer_m2, pro_sub_drop_soft, pro_tap_soft, pro_whoosh_big_windy, reverse_swell_short, whoosh_fast_crisp) | `tools/finish.py` calls them "earshot-bank foley" | **Unknown**: no source page or licence for the earshot bank is in the repo (main's `assets/ATTRIBUTION.md` covers `assets/sfx/uisfx/` CC0 and `assets/sfx/kenney/` CC0, not these files) | Unknown |

## 3. Fact sources (as the brief gives them, checked there 12 Dec 2026)
- Bollywood Hungama, shoot wrap and trailer date: https://www.bollywoodhungama.com/news/bollywood/its-a-wrap-rohit-shetty-concludes-golmaal-5-shoot-announces-december-18-trailer-release-ahead-of-january-2027-debut/
- Times of India: https://timesofindia.indiatimes.com/entertainment/hindi/bollywood/news/rohit-shetty-wraps-up-golmaal-5-shoot-trailer-to-drop-on-december-18/articleshow/136582217.cms
- NDTV: https://www.ndtv.com/entertainment/golmaal-5-trailer-to-arrive-on-december-18-ahead-of-january-2027-release-12406857
- Moneycontrol: https://www.moneycontrol.com/entertainment/golmaal-5-trailer-to-arrive-with-shah-rukh-khan-s-king-rohit-shetty-confirms-shoot-wrap-teases-akshay-kumar-s-look-article-14099143.html/amp
- Filmfare, release date and poster: https://www.filmfare.com/news/bollywood/ajay-devgn-rohit-shettys-golmaal-5-gets-release-date-film-to-arrive-in-january-2027_-86078.html
- Wikipedia articles *Golmaal: Fun Unlimited*, *Golmaal* (film series) and *Golmaal 5* for dates and cast (the brief gives no addresses for these).
- Akshay Kumar's role: **reports ke mutabik** a comic villain (Variety India via NDTV, TOI, Moneycontrol, Outlook India). Not confirmed by the makers.
I did not re-open these pages for this sheet.

## 4. AI disclosure wording

**On screen:** a small label "AI दृश्य · असली कलाकार नहीं" top-left for the whole reel; shot09 slots also carry "प्रतीकात्मक AI दृश्य · असली लुक नहीं" (`script.md`).

**Caption line (Hindi):**
🎞️ इस रील के सभी दृश्य AI से बने हैं, सांकेतिक हैं। ये फ़िल्म के दृश्य नहीं हैं और असली कलाकार नहीं हैं। आवाज़ मेरी अपनी आवाज़ का AI-क्लोन है।

**English (already in `caption.md`):** All scenes are AI-generated and illustrative, not film footage and not the real cast. Voice is an AI clone of the creator's voice; script and edit are mine; I use Claude to help build these.

Keep the voice sentence only if the delivered voice is the OmniVoice clone.

## 5. Paste-ready first comment (no hashtags)

```
Sources (checked 12–13 Dec 2026)
Release 8 Jan 2027, shoot wrap and trailer date: announced by Rohit Shetty and Ajay Devgn, as reported by Bollywood Hungama https://www.bollywoodhungama.com/news/bollywood/its-a-wrap-rohit-shetty-concludes-golmaal-5-shoot-announces-december-18-trailer-release-ahead-of-january-2027-debut/ , Times of India https://timesofindia.indiatimes.com/entertainment/hindi/bollywood/news/rohit-shetty-wraps-up-golmaal-5-shoot-trailer-to-drop-on-december-18/articleshow/136582217.cms , NDTV https://www.ndtv.com/entertainment/golmaal-5-trailer-to-arrive-on-december-18-ahead-of-january-2027-release-12406857 and Filmfare https://www.filmfare.com/news/bollywood/ajay-devgn-rohit-shettys-golmaal-5-gets-release-date-film-to-arrive-in-january-2027_-86078.html
Akshay Kumar's role: reports ke mutabik a comic villain (Variety India via NDTV, TOI, Moneycontrol, Outlook India). The makers have not confirmed it.
Franchise years (2006, 2008, 2010, 2017) and Sharman Joshi as the first Laxman: the films' credits.

🎞️ Every scene in this reel is AI-generated (AI images turned into video with Grok Imagine). No film footage, no real actors. The bald man is a symbolic scene, not Akshay Kumar's look. Voice: AI clone of my own voice.
```

The block is 1,247 characters (counted by script), under Instagram's 2,200-character comment limit.

## 6. Alt text (1,000 characters or fewer)

A 60-second vertical Hindi film reel in a cinema-ticket style: cream ticket stubs, yellow and pink starburst chips over AI-generated scenes. Five friends ride one red bike under a "20 साल बाद, वही गैंग!" ticket. An old cinema hall shows a "गोलमाल 5" ticket and the 8 January date; a laughing audience carries Rohit Shetty's name. A cast list lights up name by name over a car chase, a homecoming hug carries "शरमन जोशी वापस!", and a timeline marks 2006 and 2027 with three films crossed out. A bald man in a black suit walks down mansion steps under "अक्षय कुमार" with a tag saying it is a symbolic AI scene, not his real look, then "रिपोर्ट्स के मुताबिक: कॉमिक विलेन?". Three lookalikes point at each other for the three Laxmans, a dinner turns to cake-in-the-face chaos, and the reel asks whether Akshay can beat the gang. It ends on a release-date stamp and the nerdlogic.co logo with Like, Share and Subscribe buttons. An on-screen label says all scenes are AI.

(Same text as `caption.md`, 965 characters. It describes the planned page; nothing has been rendered.)

## 7. Verified vs unknown (summary)
- **Recorded in the repo:** all 12 clips are AI (Grok Imagine from AI stills); graphics and score are made in this repo; logo file and fonts are on the branch.
- **From the brief only:** that the stills came from the "Muse media pipeline", and the fact sources (not re-opened for this sheet).
- **Unknown:** the 12 SFX files' source and licence (earshot bank); Khand and Yatra One licences in the repo; the AI tools' output terms and who ran each generation; logo artwork maker.

## 8. For the finishing Claude Code session (handoff items)
1. Find the source and licence of the 12 `audio/sfx/` WAV cues (earshot bank). If it can't be found, swap them for cues from `assets/sfx/uisfx/` (CC0) or `assets/sfx/kenney/` (CC0) on main before posting.
2. After the 18 Dec trailer: if shot09 is replaced, record the new still's source here; if the trailer confirms a different role, rewrite the role line in section 5 and the alt text.
3. Re-check on 6–7 Jan that the release is still 8 Jan, and that the role is still only "reports ke mutabik".
4. Keep the voice sentence in sections 4 and 5 only if the voice is the OmniVoice clone.
5. Check the alt text against frames from the delivered `reel.mp4`.
6. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
7. Proofread every Devanagari line in sections 4 and 6 on the rendered frames and in the caption box exactly as it will appear.
