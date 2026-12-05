# Independent QA scorecard: `reel-gta6-vs-avengers` (5 Dec 2026)

**Reviewer:** an independent, cold review. I did not build this reel and changed nothing except this file.

**What I reviewed:**
- `reel.mp4` (1080×1920, 30 fps, 60.00 s): 24 supplied frames plus about 14 more I pulled with ffmpeg (0.5, 17.6, 22.5, 33.0, 36.0, 40.9, 41.9, 43.9, 47.6, 49.0, 51.8 and 53.4 s).
- `cover.png`.
- `script.md`, `voice/script.json`, `site/timing.js` and `site/app.js` (to check cue and hold times).
- `voice/README.md` and `voice/qc.json`.
- `audio/mix-report.json`.
- `qa/earshot-final.txt`, `qa/clip-gates.md` and `qa/devanagari-gate.md`.
- `caption.md`.

**What I did not do:** I could not listen to the audio. Every judgement about the voice and the mix comes from the reports, not from listening.

**Scale:** 8 means benchmark level for a professional Hindi explainer Reel.

| Axis | Score |
|---|---|
| 1. Hook | 7 |
| 2. Story | 7 |
| 3. Motion | 6 |
| 4. Voice | 6 |
| 5. Mix | 6 |
| 6. Polish | 5 |
| 7. Realism | 7 |

**SHIP: no** (four axes are below 7 and none reaches 8)

---

## 1. Hook: 7
**What works:**
- The voice starts at 0.04 s, a sub hit and shimmer land at frame 0, and the odometer runs under the opening words.
- The number lands on the spoken "उनासी" (2.37–2.69 s): $3.79 अरब is on screen and slammed by about 2.8 s, inside the 3 s target.
- The vault-door burst of coins and cash (1.5–2.8 s) is a strong visual payoff.

**Why it is not an 8:** frame 0 is a closed, dark vault with the headline **"$0.00 अरब"** (f_00.00). A zero is the least gripping number this reel could show, and frame 0 is also the still a viewer may see before the reel plays. At 4.05 s the $3.79 headline fades out under flying banknotes and becomes illegible while the caption has already moved on to "ये है GTA 6".

**Fixes:**
- Start the odometer at a non-zero value (e.g. $1.0 अरब already rolling) or show the comparison tease ("एक दिन > पूरी ज़िंदगी") at frame 0.
- Put a dark scrim or soft vignette behind the headline band in the coin-burst shot.
- Give the hook headline a hard exit, not a fade under noisy footage.

## 2. Story: 7
**What works:**
- The cause chain is clear and the numbers are internally consistent:
  - 3.79 − 2.94 = 0.85 → +$85 करोड़
  - 1.29×
  - 3 × 1.21 = 3.63 < 3.79 → 3.13×
- The bars are truly to scale. I measured them on the 540 px frames: Endgame ≈ 220 px, GTA ≈ 284 px and the three weekend blocks ≈ 270 px, so 441, 568 and 544 px at full size against 150 px per $1B. They match.
- Honesty is better than usual: "company estimate" is voiced twice (L6 and L14), and the L3 people → copies correction is right.

**Problems:**
- **L8 says Endgame is "दुनिया की सबसे ज़्यादा कमाने वाली फिल्म".** Avatar (2009) sits at about $2.92–2.93B, so this claim depends on the Oct 2026 Encore re-release figure from a single press source (Business Today, tier B). It needs a tier-A check, or a hedge on screen.
- **L11 is grammatically ambiguous.** "Endgame के पहले वीकेंड — एक अरब इक्कीस करोड़ — उससे भी तीन गुना ज़्यादा" has no subject, and it takes the bars to make it parse.
- **The honesty payload is under-shown.** The Sensor Tower ~$2.36B and "बिक्री है, मुनाफ़ा नहीं" line is on screen for only about 2.2 s (53.15–55.4 s): 36 px, muted grey on a bright pink sky, over two friends laughing hysterically. The caveat is easy to miss and tonally undercut.
- **"आज गेम, फिल्म से बड़ा है" is an overreach.** It generalises from one title's retail gross against one film's box office, which are different revenue kinds.
- **A tension is never addressed:** 32.5M pre-release copies × about $70 ≈ $2.3B (close to Sensor Tower's figure). That makes the $3.79B day-one figure look high, and a sharp viewer will notice.

**Fixes:**
- Hedge L8 ("सबसे ज़्यादा कमाने वाली फिल्मों में से एक"), or confirm on Box Office Mojo the day you post.
- Rewrite L11 with a subject: "GTA 6 ने Endgame के पहले वीकेंड से भी तीन गुना ज़्यादा कमाया".
- Hold the Sensor Tower and not-profit card for at least 3.5 s, with full-contrast text on a dark plate.
- Soften L13 or tie it to the data ("इस बार, एक गेम एक फिल्म से बड़ा निकला").

## 3. Motion: 6
**What works:**
- The overlay layer is clean and deterministic: the odometer, chip pops, bars that grow and shrink on their words, the gap bracket and the stacked weekend blocks.
- The bar sequence (28–42 s) is the best part of the reel.

**Problems:**
- **Pacing is static by explainer standards.** Earshot counts 0.10 visual events per second against 0.31–1.42 for the references. There are only six clips in 60 s, and the coin-stack background holds for about 19 s (24–43 s) behind one panel.
- **Most overlays are the same move:** pop or fade at the same top band. There is no camera move, parallax or kinetic type on the key words.
- **The cuts are generic.** All are 0.3 s dissolves. At 43.0–43.3 s the dissolve briefly double-exposes the off-scale coin stacks over the cinema-hill man, without the panel or the disclaimer.

**Fixes:**
- Add a slow push or parallax on each clip.
- Add one signature move per beat, e.g. the odometer digits rolling into the bar label, or the GTA bar extruding out of the hook's coin pile.
- Use match cuts at least at hook → queue and panel → hill.
- Cover the 43 s dissolve, or cut directly from the panel.

## 4. Voice: 6 (unauditioned)
**What works:**
- The method is sound. One reference clone (OmniVoice), with 11 breath groups.
- The flow gate passed for all 11 groups: coverage 0.97–1.06, similarity 0.94–0.98, f0 134–163 Hz.
- No time-stretching was done after synthesis, and pauses were injected only inside real silence.

**Problems:**
- **Synthesis speed 0.85 is a deviation from the brief.** It was used to fit 173 words into 60 s.
- **Per-group rate is high:** up to 3.87 words/s (g4) and 3.69 (g7, g9). That is fast for number-heavy Hindi.
- **Pause density is below the house band:** 25–29 % silence, and a stop every ~4.6 s against ~3 s.
- **Whisper heard several words wrongly:**
  - "अंडगेम" (Endgame)
  - "हौलिवूद" (Hollywood)
  - "कापना"
  - "नहीं किसी" for "ना किसी" (g4)
  - "करोट" for "करोड़" in several groups
- **g8 needed 5 tries.**
- **Nobody has listened to it.**

**Fixes:**
- Have one native listener check g4, g8 and g9.
- Cut about 15 words (e.g. merge L4 into L3, and drop "मतलब —" plus one clause of L7). That lets the read run at speed 0.9–1.0 with more stops.
- Re-roll any group where "करोड़" really sounds like "करोट".

## 5. Mix: 6
**Measured:** −14.0 LUFS, −2.1 dBTP. Voice over the bed: median 29.3 dB, p10 20.6 dB, min 10.8 dB.

**Problems:**
- **The bed is probably too quiet.** A median of 29 dB is well above the ≥19 dB target, and the creator has said the bed must be clearly audible (the Surya Tilak lesson).
- **The minimum of 10.8 dB is below the 13 dB floor.**
- **Earshot flags one major issue:** salient hits at 1.92/s against a reference maximum of 1.66. The narration alone scores 1.92, so the SFX add little on top. Even so, about 30 pops, punches and impacts in 60 s is busy.
- **Earshot flags two minor issues:**
  - The mix is nearly mono (side −36.9 dB, L/R correlation 1.00).
  - The low end is thin (sub −24 dB).
- **One visual event gets no sound:** 49.13 s, the cut to the rooftop.
- **It has not been listened to.**

**Fixes:**
- Raise the bed 4–6 dB (target a median of about 18–22 dB) while keeping the ducking.
- Find and fix the 10.8 dB window, which is probably an SFX on a word tail.
- Widen the music and pan the SFX.
- Add a sub under the two reveals ($3.79 and 3.13×).
- Drop or soften about a third of the pops.
- Put a whoosh on the 49.1 s cut.

## 6. Polish: 5
**What works:**
- The Devanagari gate passes. I found no misspellings on screen. Nukta and candrabindu are correct, and the vowel marks are visible.
- The captions are small and plain, and they stay in the 1340–1450 px band.
- The to-scale panel is crisp and stays inside x 150–918.

**Problems:**
- **End card (57–60 s):** the nerdlogic.co logo badge sits directly over the left man's face (f_59.90). It has no dark plate. "LIKE · SHARE · SUBSCRIBE" is small lime text on a bright sunset sky, and three text lines are stacked above it. This is the frame people screenshot, and it is the weakest one.
- **Low-contrast overlays:**
  - The gold-highlighted caption word sits over gold coins at 1.5 s.
  - The $3.79 slam fades in gold-on-gold at 17.0 s, before it settles.
  - At 47.6 s the muted line "$3.79 अरब > $2.94 अरब" sits on a pale sky.
  - The honesty sub-lines (53.4 s) are hard to read.
- **The scale disclaimer is unreadable.** "वीडियो के सिक्के पैमाने पर नहीं · नीचे के बार पैमाने पर हैं" is on screen for about 0.8 s (24.1–24.9 s) at 30 px in muted grey. Reading it takes about 4 s.
- **The panel footer uses jargon.** "1 अरब डॉलर = 150 px" is about 22 px tall at full resolution and means nothing to a viewer.
- **The cover (`cover.png`) has three problems:**
  - Its background is a visibly soft, upscaled controller frame.
  - The "$3.79B" label runs past x 918 into the action-rail zone.
  - It uses "B" while the reel uses "अरब".

  The 4–5-word headline and the to-scale bars are good.

**Fixes:**
- Move the end-card badge onto a dark rounded plate placed over the sky or the parapet, not over a face, and hold it ≥ 2.5 s with the question line removed or moved.
- Add a soft dark gradient behind the headline band in the bright scenes.
- Hold the disclaimer ≥ 3 s, or drop it and blur or crop the stacks instead.
- Replace "150 px" with "बार पैमाने पर".
- Rebuild the cover background from a sharp source, keep labels inside x ≤ 918, and use one unit system.

## 7. Realism: 7
**What works:**
- The clips hold up well at phone size. The clip gates are honest and well applied (01 trimmed, 02 trimmed before the warped hands, 05 trimmed past the screen materialising).
- Light, shadows and contact are believable in 03, 05 and 06.
- The faces in 06 are stable and the phone grip is correct.

**Problems:**
- **The controller is visibly airborne among the coins at 2.8–4.05 s.** It reads as part of the burst, so it is acceptable, but the floating-object issue is not fully gone.
- **The "GYRE" fake storefront sign is huge in frame (14 s).** A generated non-word reads as AI to gaming viewers.
- **The off-scale coin stacks (clip 04, about 1.9:1 instead of 1.29:1) are handled only half-way:**
  - The disclaimer is on screen for under a second.
  - The stacks stay visible on both sides of the panel at different heights, so the background contradicts the to-scale bars.
  - They reappear uncovered in the 43 s dissolve.
- **The cinema-hill man faces a blank black screen.** It is a weak stand-in for "the biggest film" and reads as abstract.

**Fixes:**
- Blur or darken clip 04 heavily behind the panel, or replace it with clip 03 or a crop where the two stacks aren't side by side.
- Mask or blur the GYRE sign.
- Put light or projection on the hill screen, still with no Marvel IP.
- Re-roll clip 04 at a true 1.29 ratio when generator access returns.

---

**SHIP: no**

## Top fixes, in order
1. **End card:** move the logo off the man's face onto a dark plate, enlarge LIKE · SHARE · SUBSCRIBE, and give it a clean ≥ 2.5 s hold.
2. **Honesty layer:**
   - Hold the Sensor Tower / not-profit card ≥ 3.5 s at full contrast.
   - Hold the coin-scale disclaimer ≥ 3 s, or blur clip 04 so it can't contradict the bars.
   - Remove "150 px".
3. **Script accuracy:** hedge L8's "world's highest-grossing" claim (Avatar is about $2.92B), give L11 a subject, and soften L13.
4. **Hook frame 0:** no "$0.00". Start on a non-zero rolling value or the "एक दिन > पूरी ज़िंदगी" tease, and add a scrim under the hook headline.
5. **Mix:**
   - Raise the bed 4–6 dB.
   - Fix the 10.8 dB minimum window.
   - Thin out the pops and widen the stereo field.
   - Add a sub on the two reveals and a whoosh at 49.1 s.
6. **Motion:** push or parallax on every clip, match cuts instead of uniform dissolves, and one kinetic signature move per beat.
7. **Voice:** trim about 15 words so the read can run at speed 0.9–1.0 with more stops, then do one native listen (g4, g8, g9; "एंडगेम", "हॉलीवुड", "करोड़").
8. **Cover:** use a sharp background, keep labels inside the safe zone, and use one unit system.

## Residual risks
- **The voice and mix have not been heard by anyone.** Pronunciation of Endgame, Hollywood and करोड़, plus any artefacts, is unverified.
- **The figures could change or be challenged:**
  - The $3.79B is a company estimate and could be revised before posting.
  - Endgame's $2.94B and its "highest-grossing" status depend on a single press source for the re-release total.
  - Commenters may point out that Avatar is higher.
- **The comparison is apples to oranges:** retail game gross against box-office gross. It is flagged only briefly on screen, so it risks a "misleading" pile-on in the comments.
- **The AI clips may be called out:** the GYRE sign, the airborne controller, the Western-looking crowd in an India-facing reel, and the clone voice. The clips and the voice are disclosed in the caption and the YouTube "altered content" box, which is required.
- **The coin stacks behind the panel are visibly off-scale.** That undercuts the reel's own "drawn to scale" promise if a viewer pauses.
- **The pace is high** (about 2.9 words/s overall, up to 3.9 in places) for a number-dense Hindi script, so retention may suffer.

---

# Round 2: re-review after fixes (5 Dec 2026)

**What I reviewed:**
- The re-rendered `reel.mp4`: 25 new frames in `review2/` (0.0–59.9 s) and the new contact sheet.
- `cover.png`.
- `audio/mix-report.json`: median 23.9 dB, p10 17.8 dB, min 10.0 dB, −14.0 LUFS, −2.16 dBTP.

As before, I could not hear the audio, and the rules are unchanged: 8 means benchmark level, and nothing is inflated.

## Fixes I confirmed on frames
- **End card:** now on a dark plate (f_57.20, f_59.90). The logo is clear of faces and LIKE · SHARE · SUBSCRIBE is readable on one line. It is held from 56.8 to 60 s (3.2 s), and the question sits on its own plate.
- **Honesty card:** now a readable dark plate holding all three lines, including Sensor Tower ~$2.36 अरब and "बिक्री है, मुनाफ़ा नहीं" (f_53.00).
- **Coin-scale note:** stays up for the whole panel beat (f_35.00). The footer now reads "सभी बार एक ही पैमाने पर".
- **Headline scrims:** headlines outside the panel now have a top scrim. "आज गेम, फिल्म से बड़ा है" (f_48.80) is now crisp.
- **Cover:** the bars and logo now sit inside x ≤ 918.
- **Mix:** the bed is up about 5 dB, there is stereo work and a sub under the reveals, and there are whooshes on the cuts. These are measured changes, not heard ones.

## Round 2 scores
| Axis | Round 1 | Round 2 | Evidence |
|---|---|---|---|
| 1. Hook | 7 | **7** | Frame 0 is still a closed, static dark vault. "$0.99 अरब" is better than $0.00 but still a sub-billion figure, and the caption is still fading in. The number lands by about 2.8 s as before. At 4.05 s the $3.79 headline still dissolves into flying banknotes and coins, and the scrim does not rescue that frame. |
| 2. Story | 7 | **7** | The script was not changed: the L8 "highest-grossing" claim, L11 with no subject, and the L13 generalisation all remain. The honesty layer is now properly shown (about 5 s, readable), which removes my biggest delivery complaint, but the wording risks keep this at 7. |
| 3. Motion | 6 | **6** | The 4–7 % push and pull moves add some life, but they are subtle at phone size. The structure is unchanged: six clips, about 19 s on one coin background, uniform 0.3 s dissolves, and the same pop/fade overlay grammar. The 43 s dissolve still double-exposes the off-scale coin stacks over the cinema-hill man, with the scale note already gone (f_43.20). |
| 4. Voice | 6 | **6** | Unchanged: speed 0.85, up to 3.9 words/s, pauses below the house band, Whisper doubts on Endgame, Hollywood and करोड़. It has not been listened to. |
| 5. Mix | 6 | **7** | The bed sits at a 23.9 dB median (audible but still under the voice), p10 is 17.8 dB, the stereo is widened, a sub was added and the 49 s cut now has a whoosh. The minimum of 10.0 dB at about 39.5 s is still below the 13 dB floor. Earshot was not re-run after the mix, so the hit-density and stereo scores are unconfirmed. Not auditioned. |
| 6. Polish | 5 | **7** | The two worst problems (logo over a face, unreadable caveats) are fixed. **What remains:** the end-card plate's bottom edge (y ≈ 470) grazes both men's hairlines, and the question plate crosses the top of their heads (f_59.90). The "AI वीडियो · प्रतीकात्मक दृश्य" tag disappears for the last ~3 s while the AI footage is still on screen. The hook headline still fades gold-on-gold over coins at about 4 s. The cover background is still a soft, upscaled controller frame. |
| 7. Realism | 7 | **7** | The clips are unchanged: the airborne controller at 2.8–4 s, the GYRE sign, the off-scale stacks still visible around the panel and again in the 43 s dissolve. I also now note that in clip 05 (≈ 47–49 s) the sun is visible through or onto the "screen" surface, which makes the screen look translucent. |

**SHIP: no.** No axis reaches 8. Polish and the mix improved by one and two points; everything else is unchanged, because the script, voice, clips and cut style were left as they were.

## Remaining fixes that need no script, voice or clip change
1. **Hook frame 0:**
   - Start the odometer at a large rolling value, or freeze-frame a coin-burst frame for frame 0 instead of the closed vault, with the caption already fully visible.
   - Give the $3.79 headline a hard exit at about 3.9 s (or a darker local plate) instead of fading it out over coins.
2. **End card:**
   - Move the logo plate up about 40–60 px (top near y 180, still below the top exclusion zone), or move the question plate below the logo plate onto the sky, so no plate touches a head.
   - Keep a small AI-video tag on the end card.
3. **The 43 s dissolve:**
   - Cut directly from the panel to the hill, or keep the panel up across the dissolve, so the off-scale stacks never show without the panel or note.
   - Darken and blur clip 04 behind the panel, so its 1.9:1 stacks don't compete with the to-scale bars.
4. **Mix:**
   - Duck the bed or the SFX a further 3 dB around 39.3–39.7 s so the minimum clears 13 dB.
   - Re-run earshot on the final file to confirm the hit density and stereo width.
5. **Clip cosmetics without a re-roll:**
   - Blur or mask the GYRE neon sign (around 10–15 s).
   - Crop or reframe clip 05 so the sun-through-screen patch is less prominent, or grade it down.
   - Shorten the hook clip so the airborne controller is on screen for less time (the coin burst already carries the beat).
6. **Motion:**
   - Replace at least the hook → queue and panel → hill dissolves with a whoosh-driven whip or match move.
   - Give one beat a kinetic signature, e.g. the odometer number flying into the bar label at 28 s.
7. **Cover:** rebuild the background from a sharp frame (a clip 03 vault still, or a clean coin close-up) instead of the soft upscaled controller.

## Items flagged to the creator (they need script, voice or clip work)
- L8 hedge or a tier-A check, a subject for L11, and softer wording for L13.
- A script cut of about 15 words, so the read runs at speed 0.9–1.0 with more stops.
- A native-speaker listen to groups g4, g8 and g9.
- Re-rolls of clip 04 (true 1.29 ratio), clip 01 (no floating controller) and clip 02 (no fake sign) once generator access returns.

## Residual risks (round 2)
- Voice and mix are still unheard.
- The figures are a company estimate, and the Endgame "highest-grossing" status depends on one press source, so expect "Avatar is higher" comments.
- Retail game sales against film box office is apples to oranges; this is now visibly caveated on screen but still voiced as "game > film".
- The AI tells remain: the controller, the sign, and the screen translucency.
- The off-scale background stacks undercut the "to scale" promise if a viewer pauses.
- The pace is fast for a number-dense Hindi script.
