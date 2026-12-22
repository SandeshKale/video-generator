# Caption, hashtags, Facebook caption, first comment, alt text: Union Budget (publish 31 Jan or 1 Feb 2027)

Build only. Nothing here has been posted.

## Publish-day re-checks (before anything goes out)
1. **Budget date and time.** Confirm from the Ministry of Finance or PIB that Budget 2027-28 is presented on 1 Feb 2027 at 11 AM IST. When this was staged it was only *expected* (Economic Times), and the official schedule was not out.
2. **Pick the mode** (`BUDGET.mode` in `site/index.html`) and the matching `g2_variants` line in `script.json`:
   - `eve`: posting on 31 Jan. The voice says "कल नया बजट आएगा".
   - `day`: posting on 1 Feb before the speech. The voice says "आज नया बजट आएगा".
   - `post`: posting after the speech. Fill `fy28_total_lakh_cr`, `fy28_per_day` and `fy28_interest_pct` from Budget at a Glance 2027-28, on the same total-expenditure basis (never the "rupee goes to" pie). No `[PLACEHOLDER]` box may be visible in the delivered file.
3. **Keep "पिछले साल" figures as Budget Estimates 2026-27** (₹53,47,315 crore). On Budget day the Revised Estimate for 2026-27 will also be published. Don't swap it in silently: the on-screen label says "बजट अनुमान".
4. Swap the caption lines below to the chosen mode (the `eve` text is the default here; `day`/`post` lines follow it).

## Instagram caption (हिंदी + English)
कल नया बजट आएगा। उससे पहले, पिछले साल का हिसाब: केंद्र सरकार का कुल ख़र्च ₹53 लाख करोड़ (बजट अनुमान 2026-27)। इसे भारत की लगभग 148 करोड़ आबादी से बाँटो, तो हर इंसान के हिस्से लगभग ₹99 रोज़।
ध्यान दो: ये पैसे किसी को नकद नहीं मिलते, ये बस समझाने का सांकेतिक हिसाब है। और असली ट्विस्ट: हर ₹100 के ख़र्च में ₹26 सिर्फ़ पुराने कर्ज़े का ब्याज। राज्यों का बजट अलग है।
👉 कमेंट में बताओ: आपको लगता है रोज़ के ₹99 जितना मिलता है? ये उसे भेजो जो बजट की ख़बर देखता है। ये निवेश सलाह नहीं है।

Before the new Budget, last year's maths: the Centre planned to spend ₹53 lakh crore in 2026-27. Divided across roughly 148 crore people, that is about ₹99 per person per day. That's an illustration, not cash anyone receives. And ₹26 of every ₹100 spent goes only to interest on old debt. Centre only; states have their own budgets. Not investment advice.
🎞️ Scenes are AI video made from openly licensed photos and AI stills (credits in the first comment). 🤖 Voice is an AI clone of the creator's voice; script and edit are mine; I use Claude to help build these.
लाइक, शेयर और सब्सक्राइब करें: nerdlogic.co

`day` mode: first sentence becomes "आज नया बजट आएगा।". `post` mode: first sentence becomes "नया बजट ₹[FY28_TOTAL] लाख करोड़ का है।" and add one English line with the new total, both filled from Budget at a Glance.

## Hashtags (exactly 5)
| tag | role |
|---|---|
| #UnionBudget | the event people search on the day |
| #Budget2027 | dated search, the year it is presented |
| #IndianEconomy | topic and intent |
| #ShastraYaScience | the series |
| #nerdlogic | brand |

Paste line: `#UnionBudget #Budget2027 #IndianEconomy #ShastraYaScience #nerdlogic`

## Facebook caption (< 250 characters including hashtags)
बजट से पहले हिसाब: पिछले साल के बजट में केंद्र का अनुमानित ख़र्च ₹53 लाख करोड़, यानी हर इंसान के हिस्से लगभग ₹99 रोज़ (सांकेतिक, नकद नहीं)। हर ₹100 में ₹26 कर्ज़ के ब्याज में! आपको उतना मिलता है? #UnionBudget nerdlogic.co
*(221 characters, counted with Python `len()`)*

## First comment (sources and credits, paste after posting; no hashtags)
```
Sources (checked Dec 2026)
FY2026-27 Budget Estimates, total spending ₹53,47,315 crore and interest ₹14,03,972 crore (26.3%): PRS Legislative Research https://prsindia.org/files/budget/budget_parliament/2026/Union_Budget_Analysis-2026-27.pdf ; capex ₹12,21,821 crore: Budget at a Glance 2026-27, Business Today.
Population ~147.7 crore: UN World Population Prospects 2024 (estimate).
Budget 2027-28 expected 1 Feb 2027, 11 AM, reported, not yet official (Economic Times https://economictimes.indiatimes.com/news/budget-faqs/union-budget-2027-28-date-and-time-when-will-the-finance-minister-present-the-budget-key-details-to-know/articleshow/136633052.cms ).
₹99 / ₹26 / ₹23 a day is our own division, for illustration only. Nobody gets this as cash, and state budgets are separate.
ये हिसाब समझने के लिए है, निवेश सलाह नहीं।

🤖 All 11 video clips are AI-generated (Grok Imagine image-to-video), cropped and animated. Three come from AI images (ledger, calculator, coins). Illustrative, not real footage. The ₹23 a day is all central capital spending (roads, rail, defence and more), not roads alone. Voice: AI clone of my own voice.

Clips adapted from:
1. "New Parliament House, New Delhi" by Ashwin Kumar, CC BY-SA 2.0 (Flickr) https://www.flickr.com/photos/34501870@N00/53400940009
2. "Busy New Delhi railway station" by David Lisbona, CC BY 2.0 (Flickr) https://www.flickr.com/photos/72356975@N00/50692479
3. "Stall in Pink" by Meena Kadri, CC BY 2.0 (Flickr) https://www.flickr.com/photos/56252733@N00/2176627371
4. "Tower and building of Reserve Bank of India, Mumbai 03" by Pinakpani, CC BY-SA 4.0 (Wikimedia Commons) https://commons.wikimedia.org/w/index.php?curid=111133337
5. "National highway india" by Imjha1, CC0 (Wikimedia Commons) https://commons.wikimedia.org/w/index.php?curid=157257601
6. "Indian Railways" by Bhavishya Goel, CC BY 2.0 (Flickr) https://www.flickr.com/photos/103799582@N02/16272240279
7. "Roadside, tea stall.. [India]" by Sourabh Massey, CC BY-SA 2.0 (Flickr) https://www.flickr.com/photos/29367605@N02/4033842585
Adapted clips from CC BY-SA images are shared under the same licence.
```

## Alt text (≤ 1000 characters)
A 60-second vertical Hindi explainer in a red account-book style: ruled cream ledger slips, rubber stamps and stitched tags over AI video of India. Over the Parliament emblem at night a counter rolls up to ₹53 लाख करोड़, last year's Budget spending, and asks how much is yours each day. A red ledger opens on "पिछले साल का हिसाब"; over a calculator and coins the total is divided by about 148 crore people: about ₹36,200 a year, and a stamp "लगभग ₹99 रोज़" over a chai stall. At a kirana shop the ₹99 is struck out with a "नकद नहीं" stamp. Near the RBI tower a ₹100 strip splits and ₹26 slides out as interest, ₹14 lakh crore a year. Over a highway and a train, capital spending gets about ₹23 a day, and slips say "सिर्फ़ केंद्र का ख़र्च". It ends on the nerdlogic.co logo with Like, Share, Subscribe. A label says the scenes are AI and illustrative.
*(851 characters)*

## YouTube Shorts
- **Title:** आपके हिस्से रोज़ ₹99? बजट का हिसाब | Union Budget 2027
- **Description:** the Instagram caption above, then the first comment's sources and credits.
- **Tags:** Union Budget, Budget 2027, Indian economy, budget explained Hindi, interest payments, nerdlogic
- Altered or synthetic content: **yes** (AI video and AI voice clone).

## Cover
`cover.png` (1080×1920, grid-safe 1080×1440): "आपके हिस्से रोज़ ₹99?" (4 words) on the red account-book design. Built: `bun cover-build.mjs` writes `cover.png`.
