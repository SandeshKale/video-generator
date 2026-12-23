# sources-comment.md — Union Budget ("53 lakh crore matlab kya? Aapke hisse roz kitna?", working title as the brief gives it)

Credits and sources sheet, written 13 Dec 2026 in Claude Duet from Sandesh's brief, his clip check and the staged branch (`claude/reel-union-budget` at 445c86f5). The brief on the branch (`docs/brief-draft.md`) matches the uploaded one. Publish window **Sun 31 Jan 2027 evening or Mon 1 Feb 2027 before 11 AM**. The Budget date is **expected**, not officially announced (Economic Times, Dec 2026). Build only: nothing here has been posted, scheduled or uploaded.

**Status words:** *Read 13 Dec* means I opened the photo's own Flickr page in this session and the credit below is what it shows. *Brief only* means the credit comes from Sandesh's brief (eye-checked 12 Dec); Wikimedia Commons pages would not load in this session. *On branch* means I read it in the staged files. *Unknown* means nothing I could read says it.

## 1. Video clips (12) and the stills they were made from

Every clip is an AI-generated image-to-video clip made with Grok Imagine from the still in the same row (clip check: 480×854, 24 fps, 6.04 s; 23 Dec: only the 7 clips that PASS the semantic gate are used; see qa/semantic-qc.json). Who ran the generation and the Grok Imagine terms for the output are not recorded: **unknown**.

| clip | still | author | licence | source page | status |
|---|---|---|---|---|---|
| shot01, shot22 | "New Parliament House, New Delhi" | Ashwin Kumar | CC BY-SA 2.0 | (not used: clips removed 23 Dec, State Emblem Act) | no credit needed |
| shot02 | red bahi-khata ledger | AI still ("Muse media pipeline", 12 Dec 2026) | AI-generated; tool terms not recorded | none | Brief only |
| shot03 | shopkeeper's hands on a calculator | AI still (Muse) | AI-generated; tool terms not recorded | none | Brief only |
| shot05 | hands counting coins and folded notes | AI still (Muse) | AI-generated; tool terms not recorded | none | Brief only |
| shot07 | "Busy New Delhi railway station" | David Lisbona (dlisbona) | CC BY 2.0 | https://www.flickr.com/photos/72356975@N00/50692479 | Read 13 Dec (the brief had the handle only) |
| shot09 (not used) | "Stall in Pink" | Meena Kadri ("Meanest Indian") | CC BY 2.0 | https://www.flickr.com/photos/56252733@N00/2176627371 | Read 13 Dec |
| shot12 (not used) | "Tower and building of Reserve Bank of India, Mumbai 03" | Pinakpani | CC BY-SA 4.0 | https://commons.wikimedia.org/w/index.php?curid=111133337 | Brief only |
| shot14 | "National highway india" | Imjha1 | CC0 1.0 (no attribution required) | https://commons.wikimedia.org/w/index.php?curid=157257601 | Brief only |
| shot15 | "Indian Railways" | Bhavishya Goel | CC BY 2.0 | https://www.flickr.com/photos/103799582@N02/16272240279 | Read 13 Dec |
| shot17 (not used) | "Inde India ecole ecoliers enfants" | etrenard | CC BY-SA 2.0 | https://www.flickr.com/photos/9059498@N06/568029104 | Read 13 Dec |
| shot20 | "Roadside, tea stall.. [India]" | Sourabh Massey (sourabhmassey) | CC BY-SA 2.0 | https://www.flickr.com/photos/29367605@N02/4033842585 | Read 13 Dec (the brief had the handle only) |

Four of the eight photos are CC BY-SA (share-alike); see handoff item 3.

## 2. Everything else on screen or on the soundtrack

| element | where it comes from | licence / terms | status |
|---|---|---|---|
| Counters, division graphic, ₹100 strip (byaaj / capex / baaki sab), ledger slips, stamps, caveat, question and comment cards | Made in this repo (`site/index.html`, red account-book design) | Own work | On branch, never rendered |
| Fonts | `site/fonts/`: Martel 800/900, Kalam 700, Noto Sans Devanagari 700 | SIL OFL 1.1; licence files are on the branch (`LICENSE-Martel-OFL.txt`, `LICENSE-Kalam-OFL.txt`, `LICENSE-NotoSansDevanagari-OFL.txt`) | On branch |
| End-card logo | `site/nerdlogic-logo.jpg`, the same file as the Quadrantids `site/profile.jpg` (nerdlogic atom, never the personal photo) | nerdlogic's own mark; artwork maker not recorded | On branch |
| Voice | OmniVoice clone of Sandesh's own voice from `audio/takes/ref.wav` | AI voice clone; needs disclosure | Voiced: 9 breath-group takes, speed 1.0, Whisper coverage 0.951-1.0 (qa/coverage.json) |
| Music | Synth marimba score made in code by `tools/finish.py` | Made in the repo, no outside source | On branch, never heard |
| SFX | 12 files in `audio/sfx/` ("earshot-bank foley" per `tools/finish.py`); none of them is in main's CC0 `assets/sfx` folders | Earshot bank (`earshot make`, MIT, code-synthesised, no third-party samples): licence-clean. Recorded 23 Dec | On branch |

## 3. Fact sources (as the brief gives them, checked there 12 Dec 2026)
- PRS Legislative Research, Union Budget 2026-27 Analysis (total expenditure ₹53,47,315 crore, interest ₹14,03,972 crore = 26.3%): https://prsindia.org/files/budget/budget_parliament/2026/Union_Budget_Analysis-2026-27.pdf
- Economic Times, Budget 2027-28 expected date: https://economictimes.indiatimes.com/news/budget-faqs/union-budget-2027-28-date-and-time-when-will-the-finance-minister-present-the-budget-key-details-to-know/articleshow/136633052.cms
- Budget at a Glance 2026-27 (capex ₹12,21,821 crore) and Business Today (corroboration): **no address in the brief**, so named only.
- UN World Population Prospects 2024 (mid-2026 estimate about 147.7 crore) and UNFPA State of World Population 2026: **no address in the brief**, so named only. The branch's `sources.md` gives https://population.un.org/wpp/ for UN WPP and https://www.indiabudget.gov.in/ for Budget at a Glance; I did not open either.
- ₹99, ₹26 and ₹23 a day are our own arithmetic on Budget Estimates, an illustration; nobody receives this as cash, and state budgets are not included.
I did not re-open these pages for this sheet. The staging session marks the Economic Times date as reported only (its page was blocked there too).

## 4. AI disclosure wording

**On screen (every clip):** AI क्लिप · सांकेतिक.

**Caption line (Hindi):**
🤖 वीडियो के क्लिप AI से बने हैं (असली तस्वीरों और AI तस्वीरों से, सांकेतिक)। आवाज़ मेरी अपनी आवाज़ का AI-क्लोन है। ये हिसाब समझने के लिए है, निवेश सलाह नहीं।

**English:** The clips are AI-generated from real photos and AI images (illustrative). The voice is an AI clone of my own voice. This sum is for understanding only, not investment advice.

Keep the voice sentence only if the delivered voice is the OmniVoice clone.

## 5. Paste-ready first comment (no hashtags)

Use this version if posting **before** the speech. If posting after it, add the FY28 source line (handoff item 2).

`caption.md` now carries this same block (one first comment only, 17 Dec).

```
Sources (checked Dec 2026)
FY2026-27 Budget Estimates, total spending ₹53,47,315 crore and interest ₹14,03,972 crore (26.3%): PRS Legislative Research https://prsindia.org/files/budget/budget_parliament/2026/Union_Budget_Analysis-2026-27.pdf ; capex ₹12,21,821 crore (all central capital spending, defence included): same PRS analysis.
Population ~147.7 crore: UN World Population Prospects 2024 (estimate) https://population.un.org/wpp/
Budget 2027-28 expected 1 Feb 2027, 11 AM, reported, not yet official (Economic Times https://economictimes.indiatimes.com/news/budget-faqs/union-budget-2027-28-date-and-time-when-will-the-finance-minister-present-the-budget-key-details-to-know/articleshow/136633052.cms ).
₹99 / ₹26 / ₹23 a day is our own division, for illustration only. Nobody gets this as cash, and state budgets are separate.
ये हिसाब समझने के लिए है, निवेश सलाह नहीं।

🤖 All video clips are AI-generated (Grok Imagine image-to-video), cropped and animated. Seven clips are used; three come from AI images (ledger, calculator, coins) and four from CC-licensed photos (credited below). Illustrative, not real footage. The ₹23 a day is all central capital spending (roads, rail, defence and more), not roads alone. Voice: AI clone of my own voice.

Clips adapted from:
1. "Busy New Delhi railway station" by David Lisbona, CC BY 2.0 (Flickr) https://www.flickr.com/photos/72356975@N00/50692479
2. "National highway india" by Imjha1, CC0 (Wikimedia Commons) https://commons.wikimedia.org/w/index.php?curid=157257601
3. "Indian Railways" by Bhavishya Goel, CC BY 2.0 (Flickr) https://www.flickr.com/photos/103799582@N02/16272240279
4. "Roadside, tea stall.. [India]" by Sourabh Massey, CC BY-SA 2.0 (Flickr) https://www.flickr.com/photos/29367605@N02/4033842585
Adapted clips from CC BY-SA images are shared under the same licence.
```

The block is 1,808 characters (counted by script), under Instagram's 2,200-character comment limit.

## 6. Alt text (from `caption.md` on the branch, 846 characters, limit 1,000)

A 60-second vertical Hindi explainer in a red account-book style: ruled cream ledger slips, rubber stamps and stitched tags over AI-generated video of India. It opens on hands sorting coins while a counter rolls up to ₹53 लाख करोड़, last year's Budget spending, and asks how much is yours each day. A slip says "पिछले साल का हिसाब" over a station crowd, a road and a chai pour; over a calculator the total is divided by about 148 crore people: about ₹36,200 a year, and a stamp reads "लगभग ₹99 रोज़". The ₹99 is struck out with a "नकद नहीं" stamp. A ₹100 strip splits and ₹26 slides out as interest, ₹14 lakh crore a year. Over a night train and a highway, capital spending gets about ₹23 a day, and slips say "सिर्फ़ केंद्र का ख़र्च". It ends on the nerdlogic.co logo with Like, Share, Subscribe. A label says the scenes are AI and illustrative.

(Copied from the staged `caption.md`; nothing has been rendered. Fix it to match the delivered reel, and add the FY28 figures if it is posted after the speech.)

## 7. Verified vs unknown (summary)
- **Read on 13 Dec:** six Flickr photo credits and licences (shot01/22, 07, 09, 15, 17, 20). Two author names are fuller than the brief's handles (David Lisbona, Sourabh Massey), and "Meanest Indian" is Meena Kadri.
- **On the branch (read 13 Dec):** fonts with their OFL licence files, logo (same file as the other reels), synth score in code, 12 SFX files, voice reference, captions and alt text.
- **From the brief only:** shot12 (Pinakpani, CC BY-SA 4.0) and shot14 (Imjha1, CC0), as Commons pages would not load here; shot02, 03 and 05 are AI stills.
- **Unknown:** the AI tools' output terms and who ran each generation; logo artwork maker.
- **Not yet known by design:** the Budget 2027-28 date (expected only) and any FY28 figure.

## 8. For the finishing Claude Code session (handoff items)
1. Open the two Commons pages (shot12, shot14) and confirm author and licence before posting.
2. If posting after the speech: add the FY28 figures and their source (Budget at a Glance 2027-28) to the comment, keep FY27 labelled as last year's, and re-check the date line. If posting before it, put no FY28 figure anywhere.
3. Share-alike: CC BY-SA asks that adaptations be shared under the same licence. The comment's last line says so. Sandesh decides whether to keep that line or swap those four clips for ones made from CC BY or CC0 images. This is a reading of the licence terms, not legal advice.
4. Add addresses for Budget at a Glance and UN WPP if Sandesh wants links for every source; copy them from the official pages, not from search snippets.
5. (Done 23 Dec) The 12 files in `audio/sfx/` come from the earshot bank (MIT, code-synthesised).
6. Keep the voice sentence in sections 4 and 5 only if the voice is the OmniVoice clone.
7. Rewrite the alt text from frames of the delivered `reel.mp4`.
8. Publish-day re-checks from the brief (31 Jan / 1 Feb): official Budget date, population estimate, no figure shown as actuals.
9. At posting (done elsewhere, not in Duet): turn on the platform's AI-generated label as well as the caption line.
10. Proofread every Devanagari line in section 4 and on the rendered frames exactly as it will appear.
11. Pick one first comment: this sheet's section 5 or the one in `caption.md`. If you keep the `caption.md` one, consider the fuller author names from section 1.


## Sound effects (licence record)
The 12 files in `audio/sfx/` come from the earshot bank (`earshot make`, Leonxlnx/earshot, MIT): code-synthesised sounds, no model and no recorded third-party samples, so no attribution or licence conflict (see `docs/AUDIO-EARSHOT-OPENVERSE.md`). The score is synthesised in `tools/finish.py`. Voice: AI clone of the creator's voice (OmniVoice).
