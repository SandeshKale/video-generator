# sources-comment.md — Samvidhan ("Samvidhan chhapa nahi tha, haath se likha tha!", working title as the brief gives it)

Credits and sources sheet, written 13 Dec 2026 in Claude Duet from Sandesh's brief, his clip check and the staged branch (`claude/reel-samvidhan` at dbc5cfbd). The brief on the branch (`docs/brief-draft.md`) matches the uploaded one. Publish target **Mon 25 Jan 2027** (78th Republic Day, Tue 26 Jan 2027). Build only: nothing here has been posted, scheduled or uploaded.

**Status words:** *Brief only* means the credit comes from Sandesh's brief (eye-checked 12 Dec). Wikimedia Commons pages would not load in this session, so none of these was re-opened, except shot01 (read from Wikipedia's copy of the file page). *On branch* means I read it in the staged files. *Unknown* means nothing I could read says it.

## 1. Video clips (12) and the stills they were made from

Every clip is an AI-generated image-to-video clip made with Grok Imagine from the still in the same row (clip check: 480×854, 24 fps, 6.04 s; Drive folder "Samvidhan haath se likha"). Who ran the generation and the Grok Imagine terms for the output are not recorded: **unknown**.

| clip | still | author | licence | source page | status |
|---|---|---|---|---|---|
| shot01, shot22 | Constitution of India, Preamble page | illumination Beohar Rammanohar Sinha, calligraphy Prem Behari Narain Raizada | Public domain in India (term expired); the file page says it **may not be public domain outside India** | https://commons.wikimedia.org/wiki/File:Constitution_of_India.jpg | Read 13 Dec via Wikipedia's copy of the file page |
| shot02 | Sansad Bhavan, Delhi | Nikhilb239 | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Sansad_Bhavan,_Delhi,_BNK.jpg | Brief only |
| shot03 | Hånd som skriver (hand writing, B&W) | **unknown author** (archive item Fo30141603290075) | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:H%C3%A5nd_som_skriver._-_Fo30141603290075.jpg | Brief only. Generic hand, never label it as Raizada |
| shot05 | Dip pens and penholders | Enrique Íñiguez Rodríguez (Qoan) | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Dip_pens_and_penholders.jpg | Brief only |
| shot07 | Italian quill and ink | Clementina | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Italian_quill_and_ink.JPG | Brief only |
| shot09 | Constitution page 1 artwork (zebu motif) | Abrsinha | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Constitution_Page1_Rammanohar.jpg | Brief only. **Clip failed the check and must be re-rolled.** If no re-roll arrives, the build uses another shot in its slot (`USE_ALT_14` in `site/index.html`) and this credit is dropped. If the re-roll comes from a new still, re-do this row |
| shot12 | FileStack (paper stack) | Niklas Bildhauer (gerolsteiner91) | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:FileStack.jpg | Brief only |
| shot14 | bound manuscript in a glass case | AI still ("Muse media pipeline", 12 Dec 2026) | AI-generated; tool terms not recorded | none | Brief only. Never caption it as the real Parliament Library case |
| shot15 | India Gate illuminated in tricolour, twilight | Appurajosh | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:India_Gate_illuminated_in_tricolour_%E2%80%93_New_Delhi_%E2%80%93_twilight_hour.jpg | Brief only |
| shot17 | Indian flag flowing in the air | Sneha G Gupta | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Indian_flag_flowing_in_the_air_2.jpg | Brief only |
| shot20 | Kolkata wayside tea stall | Sumasa | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Kolkata_Wayside_Tea_Stall.jpg | Brief only |

Nine of the eleven photos are CC BY-SA (share-alike); see handoff item 3.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Parchment notes, seals, name card, fee card, word counter, month tiles, Ctrl+C/Ctrl+V card, credits and caveat cards | Made in this repo (`site/index.html`, illuminated-manuscript design) | Own work | On branch, never rendered |
| Fonts | `site/fonts/`: Tiro Devanagari Hindi 400, Kalam 400/700, Instrument Serif 400 (normal and italic), Noto Sans Devanagari 700, Noto Sans Latin 700 | Branch HANDOFF says all OFL. The repo records OFL licence files for Kalam (Union Budget branch) and Noto Sans Devanagari (main); **no licence file is recorded for Tiro Devanagari Hindi or Instrument Serif**, and none is on this branch | On branch; two licences not recorded |
| End-card logo | `site/nerdlogic-logo.jpg`, the same file as the Quadrantids `site/profile.jpg` (nerdlogic atom, never the personal photo) | nerdlogic's own mark; artwork maker not recorded | On branch |
| Voice | OmniVoice clone of Sandesh's own voice from `audio/takes/ref.wav` | AI voice clone; needs disclosure | **Not voiced yet** |
| Music | Synth score made in code by `tools/finish.py` (soft drone pad, sparse marimba) | Made in the repo, no outside source | On branch, never heard |
| SFX | 12 files in `audio/sfx/`, the same earshot-bank set as the other reels; none of them is in main's CC0 `assets/sfx` folders | **Unknown**: no source or licence recorded anywhere in the repo | On branch |

## 3. Fact sources (as the brief gives them, checked there 12 Dec 2026)
- Wikipedia, Prem Behari Narain Raizada: https://en.wikipedia.org/wiki/Prem_Behari_Narain_Raizada
- Rediff, "History In Minutes: Man Who Handwrote Our Constitution": https://www.rediff.com/news/special/history-in-minutes-man-who-handwrote-our-constitution/20250306.htm?print=true
- The Hindu, "Interesting facts about our Constitution": https://www.thehindu.com/todays-paper/tp-in-school/interesting-facts-about-our-constitution/article22493721.ece
- Moneycontrol, Republic Day facts: http://www.moneycontrol.com/news/india/republic-day-2021-some-interesting-facts-about-indias-handwritten-original-constitution-and-the-man-who-wrote-it-6390371.html
- "The Manuscript of Our Constitution" (NPL/Getty case history): https://ia800509.us.archive.org/2/items/the-constitution-of-india-illustrated-original-version-digital-transcription/The%20Manuscript%20of%20Our%20Constitution.pdf
- Contested figures, ranges only: pages given only as a **range, roughly 220–250** (voice line "do sau bees se dhai sau panne"; on screen "के बीच / 220–250 पन्ने"; sources give 221 to 252 sheets/pages, never a single number); weight not stated (sources give 3.25 kg to about 14 kg); case gas not named. About 800 words a day is our own arithmetic (1,45,000 ÷ about 182 days), an average.
I did not re-open these pages for this sheet.

## 4. AI disclosure wording

**On screen (every clip):** AI क्लिप · सांकेतिक. shot03 must not be labelled as Raizada's hand; shot14 must not be labelled as the real case.

**Caption line (Hindi):**
🤖 वीडियो के क्लिप AI से बने हैं (असली तस्वीरों से, सांकेतिक)। लिखते हुए हाथ रायज़ादा जी का नहीं है, और शीशे का केस असली केस नहीं है। आवाज़ मेरी अपनी आवाज़ का AI-क्लोन है।

**English:** The clips are AI-generated from real photos (illustrative). The writing hand is not Raizada's, and the glass case is not the real one. The voice is an AI clone of my own voice.

Keep the voice sentence only if the delivered voice is the OmniVoice clone.

## 5. Paste-ready first comment (no hashtags)

`caption.md` on the branch has its own first comment with the same photos and sources, without links. This version adds the brief's links and the source of the Preamble page. Use one of them, not both.

```
Sources (checked 12 Dec 2026)
Raizada, no fee, ~1,45,000 words in ~6 months: Wikipedia https://en.wikipedia.org/wiki/Prem_Behari_Narain_Raizada , Rediff https://www.rediff.com/news/special/history-in-minutes-man-who-handwrote-our-constitution/20250306.htm?print=true
Signing 24 Jan 1950 and other facts: The Hindu https://www.thehindu.com/todays-paper/tp-in-school/interesting-facts-about-our-constitution/article22493721.ece , Moneycontrol http://www.moneycontrol.com/news/india/republic-day-2021-some-interesting-facts-about-indias-handwritten-original-constitution-and-the-man-who-wrote-it-6390371.html
Glass cases in the Parliament Library: "The Manuscript of Our Constitution" https://ia800509.us.archive.org/2/items/the-constitution-of-india-illustrated-original-version-digital-transcription/The%20Manuscript%20of%20Our%20Constitution.pdf
Page counts differ between sources (221–252), so we give only a range, "do sau bees se dhai sau panne" (roughly 220–250). About 800 words a day is our own average (1,45,000 ÷ ~182 days).

🤖 All 12 video clips are AI-generated (Grok Imagine image-to-video) from the images below, cropped and animated. Illustrative, not real footage. The writing hand is not Raizada's. The glass-case image is itself AI-made, not the real case. Voice: AI clone of my own voice.

Clips adapted from (Wikimedia Commons):
1. Constitution of India, Preamble page: illumination Beohar Rammanohar Sinha, calligraphy Prem Behari Narain Raizada, public domain in India
2. "Sansad Bhavan, Delhi" by Nikhilb239, CC BY-SA 4.0
3. "Hånd som skriver" (author unknown), CC BY-SA 4.0
4. "Dip pens and penholders" by Enrique Íñiguez Rodríguez, CC BY-SA 4.0
5. "Italian quill and ink" by Clementina, CC BY-SA 3.0
6. Constitution page 1 artwork photo by Abrsinha, CC BY-SA 4.0 (drop this line if shot09 is replaced by the other shot)
7. "FileStack" by Niklas Bildhauer, CC BY-SA 2.0
8. "India Gate illuminated in tricolour" by Appurajosh, CC BY 4.0
9. "Indian flag flowing in the air" by Sneha G Gupta, CC BY-SA 4.0
10. "Kolkata Wayside Tea Stall" by Sumasa, CC BY-SA 4.0
Adapted clips from CC BY-SA images are shared under the same licence.
```

The block is 2,109 characters (counted by script), under Instagram's 2,200-character comment limit.

## 6. Alt text (from `caption.md` on the branch, 952 characters, limit 1,000)

A 60-second vertical Hindi reel styled like an illuminated manuscript on a calligrapher's desk: torn-edge parchment notes with a red margin line and round vermilion seals over softly lit footage. It opens on a softened, ornate Constitution page under "छपा नहीं था!", then a symbolic AI hand writing with a dip pen and a "हाथ से लिखा" seal. A gold "26 जनवरी" seal sits over Parliament House. Over pen nibs, a name card reads "प्रेम बिहारी नारायण रायज़ादा". A quill dips in ink under "फ़ीस कितनी?", answered by a "₹0 एक पैसा नहीं" seal. Three pages get his signature, and the last page adds his grandfather's name. A counter rolls to 1,45,000 words, six month tiles fill with ink, and a note works out about 800 words a day, marked as our own average. Ctrl+C and Ctrl+V keys get crossed out. Cards credit Vasant Krishan Vaidya, Nandalal Bose and the Santiniketan artists, and the Parliament Library. It asks "कर पाओगे?" and ends on the nerdlogic.co logo.

(Copied from the staged `caption.md`; nothing has been rendered. Fix it to match the delivered reel.)

## 7. Verified vs unknown (summary)
- **Read on 13 Dec:** shot01/22 Preamble page status (public domain in India, may not be outside India).
- **On the branch (read 13 Dec):** fonts, logo (same file as the other reels), synth score in code, 12 SFX files, voice reference, captions and alt text.
- **From the brief only:** the other nine photo credits and licences (Commons pages would not load here); shot14 is an AI still.
- **Unknown:** shot03's author; the SFX source and licence; licences for Tiro Devanagari Hindi and Instrument Serif (not recorded in the repo); the AI tools' output terms and who ran each generation; logo artwork maker.
- **Open:** shot09 re-roll or the other shot, which decides whether the Abrsinha credit stays.

## 8. For the finishing Claude Code session (handoff items)
1. Open each Commons page in section 1 and confirm author and licence before posting (this session could not reach Commons).
2. After the shot09 re-roll, record the new source still (title, author, licence, page) in section 1 and in the comment. If `USE_ALT_14` is used instead, drop comment line 6.
3. Share-alike: CC BY-SA asks that adaptations be shared under the same licence. The comment's last line says so. Sandesh decides whether to keep that line or swap clips for ones made from CC BY or public-domain images. This is a reading of the licence terms, not legal advice.
4. Public domain outside India is not certain for shot01/22 (file page note). Sandesh decides whether that matters for this channel.
5. Find the source and licence of the 12 files in `audio/sfx/`, or swap the cues for the CC0 sounds in main's `assets/sfx/uisfx` or `assets/sfx/kenney`. Confirm the Tiro Devanagari Hindi and Instrument Serif licences and add them to `assets/ATTRIBUTION.md`.
6. Keep the voice sentence in sections 4 and 5 only if the voice is the OmniVoice clone.
7. Rewrite the alt text from frames of the delivered `reel.mp4`.
8. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line. Name no chief guest unless officially announced.
9. Proofread every Devanagari line in sections 3, 4 and 6 on the rendered frames and in the caption box exactly as it will appear.
10. Pick one first comment: this sheet's section 5 or the one in `caption.md`.
