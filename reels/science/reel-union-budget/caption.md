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
ध्यान दो: ये पैसे किसी को नकद नहीं मिलते, ये बस समझाने का सांकेतिक हिसाब है। और असली ट्विस्ट: हर ₹100 के ख़र्च में ₹26 सिर्फ़ पुराने कर्ज़ का ब्याज। राज्यों का बजट अलग है।
👉 कमेंट में बताओ: आपको लगता है रोज़ के ₹99 जितना मिलता है? ये उसे भेजो जो बजट की ख़बर देखता है।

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
बजट से पहले हिसाब: पिछले साल केंद्र सरकार का ख़र्च ₹53 लाख करोड़, यानी हर इंसान के हिस्से लगभग ₹99 रोज़ (सांकेतिक, नकद नहीं)। और हर ₹100 में ₹26 पुराने कर्ज़ का ब्याज! आपको उतना मिलता है? #UnionBudget nerdlogic.co
*(213 characters, counted with Python `len()`)*

## First comment (sources and credits)
Sources (checked 13 Dec 2026): total expenditure ₹53,47,315 crore, interest ₹14,03,972 crore (26.3% of expenditure) and capital expenditure ₹12,21,821 crore are Budget Estimates 2026-27 from PRS Legislative Research's Union Budget 2026-27 Analysis, based on the Union Budget documents. Population about 147.7 crore: UN World Population Prospects 2024. Per-person figures are our own division (total ÷ population ÷ 365) and are illustrative only: nobody receives this money in cash. Centre only; state budgets are separate. ये हिसाब समझने के लिए है, निवेश सलाह नहीं।
Footage: AI video clips (Grok image-to-video) made from these photos, so every scene is an AI adaptation, not the original photo:
- New Parliament House, New Delhi: Ashwin Kumar, CC BY-SA 2.0
- Busy New Delhi railway station: dlisbona, CC BY 2.0
- Stall in Pink: Meanest Indian, CC BY 2.0
- Tower and building of Reserve Bank of India, Mumbai 03: Pinakpani, CC BY-SA 4.0
- National highway india: Imjha1, CC0 1.0
- Indian Railways: Bhavishya Goel, CC BY 2.0
- Inde India ecole ecoliers enfants: etrenard, CC BY-SA 2.0
- Roadside, tea stall: sourabhmassey, CC BY-SA 2.0
- Ledger, calculator and coins scenes: AI-generated stills
Links to every source and photo are in `sources.md`.

## Alt text (≤ 1000 characters)
A 60-second vertical Hindi explainer in a red account-book style: ruled cream ledger slips with a red margin, rubber stamps and stitched cloth tags over AI video of India. Over the Parliament emblem at night, a counter rolls up to ₹53 लाख करोड़, last year's Budget spending, and asks how much is yours each day. A red ledger opens on "पिछले साल का हिसाब"; over a calculator and coins the total is divided by 148 crore people, giving ₹36,200 a year and a stamp "लगभग ₹99 रोज़" over a chai stall. At a kirana shop the ₹99 is struck out with a "नकद नहीं" stamp. Near the RBI tower a ₹100 strip splits and ₹26 slides out as interest on old debt, ₹14 lakh crore a year. Over a highway and a train, construction gets about ₹23 a day, and schoolchildren carry "सिर्फ़ केंद्र का ख़र्च". The reel asks viewers to comment and share and ends on the nerdlogic.co logo with Like, Share and Subscribe buttons. A label says the scenes are AI and illustrative.
*(944 characters)*

## YouTube Shorts
- **Title:** आपके हिस्से रोज़ ₹99? बजट का हिसाब | Union Budget 2027
- **Description:** the Instagram caption above, then the first comment's sources and credits.
- **Tags:** Union Budget, Budget 2027, Indian economy, budget explained Hindi, interest payments, nerdlogic
- Altered or synthetic content: **yes** (AI video and AI voice clone).

## Cover
`cover.png` (1080×1920, grid-safe 1080×1440): "आपके हिस्से रोज़ ₹99?" (4 words) on the red account-book design. Not built yet: `bun cover-build.mjs`.
