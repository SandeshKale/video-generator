# Independent review: reel-rapp-8-reactor ("पूरा साल, 7 सेकंड", 60 s, Hindi)

Method: ~60 frames extracted from reel.mp4 (0, 0.5, 1, 2.5 s, +-0.1 s around all 15 cuts, scene mids, the last 3 s), viewed at full size and in contact sheets. Audio judged only from qc3.json, timeline.json, mix-report.json and earshot-final.txt. NOT judged by ear: voice naturalness, pronunciation, mix balance, music taste.

## Scores (need >= 8)
| Axis | Score |
|---|---|
| Hook | 7 |
| Story | 7 |
| Motion | 8 |
| Voice | 6 (proxy only) |
| Mix | 7 (proxy only) |
| Polish | 7 |
| Realism | 7 |

### Hook (7)
- 0.0 s: frame 0 is already composed. Meter bar, giant headline "आपके घर की पूरे साल की बिजली?", bulb photo, and the voice starts at 0 (qc3 g1 word 0 at 0.00). Good.
- 1.0 s: the "1,200 यूनिट (kWh)" plate lands on the eyebrow line "औसत भारतीय घर · एक साल" and clips it. This is a visible overlap in the first second.
- 1.8-2.6 s: about 0.8 s of designed silence after "बिजली?". The payoff words "सात सेकंड" are spoken at ~3.6-3.8 s. Frame 2.5 shows only "ये रिएक्टर: सिर्फ़" over a blurry, out-of-focus photo of hands (no relevance to a reactor) and a ring at 2.5. The visual payoff (7 SEKAND stack at 3.5 s, ring) lands at the edge of the 3-s window.
- The hook is in the present tense: "ये रिएक्टर ... बना देता है" (this reactor makes it). The "not yet generating" disclosure comes only at ~10 s (chip at ~11-12 s). Viewers who swipe at 3-5 s leave with a false belief (see Realism).
- Timeline word 0 starts at -0.168 s, so the first word was trimmed. Onset clipping of "आपके" is plausible. Check the first 150 ms by ear.

### Story (7)
- The cause chain is clear: question, name, status, type and MW, "how many homes", 80% assumption, multiplication, per-home use, division, caveat, send and CTA. Numbers on the voice match the on-screen numbers, except 440 voiced vs 441 shown (below).
- The honest caveats are present: a "अभी परीक्षण जारी · ग्रिड से अभी नहीं जुड़ा" chip (~11-15 s), "ये गिनती ग्रिड के नुकसान से पहले की" (44-50 s), and "चित्रण" labels.
- No payoff is planted early and paid late. The hook's "7 seconds" is repeated only in the end loop; the 7 s is never explained mid-reel (the formula "1,200 ÷ 6,30,000 kW" is a tiny 2.5 s caption). Viewers get "7 s" but never see why.
- Two derivations conflict: the hook is at 100% net power (6.9 s), while the maths uses 80% (a home-year would take 8.6 s on average). It is not wrong, but nothing says "at full power".
- A "70 MW plant खुद चलाने में (पंप वगैरह)" chip (17.75 s) is not in research/sources.md. It is a reasonable inference (700 - 630), but it is unsourced.

### Motion (8)
- 15 cuts in 51 s (average ~3.4 s). Per-scene hero objects: ring, cascade tree, bars, 365-day strip, gauge, multiply stack, odometer, bar chart, 37 house icons, power line, recap table. Families: photos, SVG data objects, kinetic type, NASA map, ring.
- Scene entrances are staggered and eased; the headline types in over the first ~0.5 s of each scene (e.g. 25.13 s: headline greyed, gauge 0%).
- Weak spots: the 29.4-36.9 s multiply and odometer scenes keep the lower ~45% of the frame (y ~1000-1400) empty; the 47-50 s recap table scene has an empty lower third. Ambient layers (faint horizontal scan band) help but do not fill.
- Final 5 s (55-60 s): static end card with a ring/house row that keeps changing. The ring is at 6.0/7 at the very last frame (59.9 s), so the "7 s" loop echo never closes. That is a small miss on a loop-closing gesture.

### Voice (6, proxy only)
- qc3 scores: g1 94.6, g2 99.3, g3 84.8, g4 102.6, g5 89.7, g6 55.9, g7 89.0, g8 51.8, g9 100.3, g10 88.1. **g6 (the 630 x 8,760 x 80% sentence) and g8 (the final division sentence) are the weakest by far (ratio 81 and 77, terms 60 and 100)**. These are the two most important number sentences. Whisper heard g8 as "440 करोड भाग बारासो करीब 37 लाग घर": "बारह सौ" came out as "बारासो" and "लाख" as "लाग".
- "सात" was transcribed as "साथ" twice (hook at 3.6 s and the closing line at 54.4 s). The hook's key word may sound like "साथ" (with). This is the highest-risk pronunciation for the headline claim. Listen to it.
- "आठ" in "आर-ए-पी-पी आठ" was heard as "आथ" (ठ weakly aspirated). "रिएक्टर" was heard as "र्यक्टर/रेक्टर" (acceptable but check). "रावतभाटा" was heard correctly as "रावत भाटा". "मेगावॉट" is fine in the transcript, but the voiced "MW" in g6 and g3 is a risk of being spoken "एम डब्ल्यू".
- g1's rate is 4.0 words/s (repo target 2.3-3.6): the hook is fast. g3 3.3 is fine.
- Pause design: 0.5-0.95 s designed pauses; longest internal silence 0.35 s (g9). Good flow proxies; no tempo stretching claimed.
- Not judged: naturalness, prosody, "AI-clone" artefacts.

### Mix (7, proxy only)
- mix-report: -14.0 LUFS, -1.2 dBTP, voice over rest median 24.0 dB, p10 18.7, min 13.7 dB. This is above the repo target (median >= 19, min >= 13). The worst windows are at 10.62, 47.38, 43.38, 19.75 and 11.88 s: check those by ear.
- earshot: weighted 86%, 1 critical issue: realness 0.48 (the final 4 s window 56-60 s at 0.09 = "code-synthesized"). Minor: nearly mono (side -23.6 dB), thin sub (-20.8 dB). The music is a synth score; "uncertain" realness is a known limitation, not a ship-blocker.
- Voice is silent from 55.07 s to 60 s (about 5 s tail): the final 5 s rely on score and the ring only; cadence at the end is slow. The closing line ends well, but a 5-s music-only tail at the end of a 60-s reel is long.
- NOT measured: sync of SFX to visual events (earshot had no picture).

### Polish (7)
- Safe zone OK: all content boxes sit at x 151-918, captions at y ~1415-1510, the top meter at y ~151. Decorative pylons and photos are full-bleed (acceptable).
- Credits are on screen in tiny mono text (~20 px at 1080 wide, illegible at phone size). The Unsplash line "फ़ोटो: Unsplash (servicestack संग्रह)" is shown on the hook and the "servicestack" folder name is internal clutter (no attribution is needed for Unsplash).
- The hook's top meter, eyebrow, headline, bulb and lower caption stay readable at 360 px. Captions have enough contrast; highlight words in amber.
- The credit lines for the CC BY-SA photos are partly hidden (see defects 2).

### Realism (7)
- Checked against research/sources.md: 700 MWe gross / 630 net (F5), 30 Nov 2026 03:35 first criticality (F3), 4th IPHWR-700 ("इस तरह का चौथा", F2), 80.1% fleet CF (F8, own derivation, shown with its formula), 98 units/month (F9, shown as 98 on the meter scene), 441 crore and 37 lakh arithmetic (correct: 4,415,040,000 kWh / 1,200 = 36.8 lakh), 6.9 s (correct). 37 house icons x 1 lakh = 37 lakh (counted: 10+10+10+7).
- All numbers on screen are consistent with the ledger.
- Overclaim risks:
  1. The top meter reads "अब तक इतने घरों का पूरा साल · 630 MW पर" ("so far this many homes' full year"), ticking 1, 2, ... 7 घर throughout the reel, and the hook eyebrow says "असली रफ़्तार" ("real speed"). This looks like a live production counter for a reactor that is not generating. The "630 MW पर" qualifier is tiny. This is the single biggest honesty issue.
  2. The "ग्रिड से अभी नहीं जुड़ा" disclaimer first appears at ~11-12 s, after the hook has said "बना देता है".
  3. The 80% fleet figure is rated tier B in the ledger (primary pages never opened). The reel prints "NPCIL बेड़ा, 2024-25: 56,681 मिलियन यूनिट" as if first-hand. Open the primaries before posting.
- Illustrations: cascade ("चित्रण: न्यूट्रॉन → नाभिक टूटा → 2 नए न्यूट्रॉन"), 365-day strip ("चित्रण: दिन असली शेड्यूल नहीं") and power line ("चित्रण · तारों में नुकसान (प्रतीकात्मक)") are labelled. The city photo is labelled "प्रतीकात्मक". The "700 MWe PHWR model" is labelled "असली प्लांट नहीं". Good.
- The 7-neutron cascade shows a 1-2-4-8 doubling (illustrative, labelled). Real PHWR chains hold k~1, not doubling: it is labelled an illustration but a physicist may object to "doubling" as the picture of a controlled reactor. Consider a one-word label "(बम नहीं, नियंत्रित: औसतन 1)".

## Visual defects (with timestamps)
1. 1.0 s: "1,200 यूनिट" plate overlaps and clips the eyebrow "औसत भारतीय घर · एक साल".
2. 7.03-7.23 s: the NASA night-map inset overlaps the "रावतभाटा · ज़िला चित्तौड़गढ़" tag (tag text cut at "चित्तौड़गढ़") and covers the end of the Wikimedia photo credit line (RohitYogi274 ... CC BY-SA 4.0 cut off), a licence-credit legibility problem.
3. 15.06 s: the D2O chip wraps with a single orphan word "है" on a second line.
4. 17.75 s: "70 MW प्लांट खुद चलाने में" chip: unsourced (see Story).
5. 2.5 s: hook background photo is an unreadable blur of hands; nothing reactor-related until 5 s.
6. 29.58-36.9 s and 47.4 s: large empty lower-third regions.
7. 40.76-44.5 s: caption "करीब 37 लाख / घर!" breaks with an orphan "घर!" and also shows 440 in the caption but 441 in the headline above ("441 करोड़ ÷ 1,200 =" at 40.96-44.5 s). Voice and caption say 440, odometer and headline say 441 (a rounding the viewer will notice).
8. 50.88-51.08 s: the caption "nerdlogic.co।" renders the danda after a Latin domain as "co I" (looks like a typo "nerdlogic.coI"). End-card wordmark fades in dim at 51.08 s.
9. 59.9 s: the end ring is at 6.0 of 7: the loop echo does not complete.
10. Credit text everywhere is ~20 px (illegible on a phone).

## Typos / copy
- "nerdlogic.co।" danda after the domain (see 8). Remove the danda or put the domain on its own line.
- Hook caption uses "7 सेकंड" while the spoken form is "सात"; fine.
- The eyebrow "ईमानदार बात" on the losses scene is acceptable (content-specific).
- Devanagari otherwise clean: "डिज़ाइन", "परीक्षण", "सब्सक्राइब", "ग्रिड", "रावतभाटा", "चित्तौड़गढ़" correct in the frames viewed. Not every frame was read letter by letter.
- caption.md: uses "630 MW (ग्रिड को)" and "441 करोड़"; the reel voices 440. Align on one.

## Top 5 fixes (by impact)
1. Fix the live meter and hook tense. Rename the top meter to a hypothetical ("अगर 630 MW पर चले तो" / "IF RUNNING AT 630 MW"), drop "असली रफ़्तार", and move the "अभी परीक्षण जारी, ग्रिड से नहीं जुड़ा" tag into the first 3-5 s (or change "बना देता है" to "बना सकेगा"). This removes the main honesty risk.
2. Listen to (or regenerate) g6 and g8 and the "सात" in the hook and the close. Whisper heard "साथ", "बारासो", "लाग": if the ear agrees, re-take with the spelled-out phonetic forms (e.g. "सात" with a clearer final त, "बारह सौ", "लाख"). Also check the first 150 ms of "आपके".
3. Fix the layout collisions: the 1.0-s plate over its eyebrow; the NASA inset over the district tag and the CC BY-SA credit (7.0-7.3 s); the D2O orphan; the danda in "nerdlogic.co।". Make credit lines >= 26 px or move them into the caption only.
4. Make the number consistent: pick 441 or 440 for headline, odometer, voice and caption; and add one beat in the middle that explains the 7 s (the ring formula as a real object, not a 2.5-s footnote). Label the hook "at full power".
5. Fill the dead zones: the lower third of the multiply/odometer scenes, the recap scene, and the silent 55-60 s tail (complete the ring to 7.0 at the last frame and shorten the tail by ~1.5-2 s). Replace the blurry hands photo at 2-3.5 s with something reactor-related so the first 3 s shows the subject.

## Verdict
NOT SHIPPABLE as is. The reel is structurally strong (clean maths, caveats present, labelled illustrations, safe zones respected, good mix proxies), but the always-on "home-years so far / 630 MW / असली रफ़्तार" meter plus a present-tense hook reads as if RAPP-8 is generating now, which contradicts the reel's own caveat; the two key number sentences scored lowest in voice QC and the "सात" hook word may be misheard; and there are visible overlaps (1.0 s, 7.0-7.2 s). Fix 1-3 above, re-validate, and audition the voice and mix by ear (not possible here); then it should clear 8 on every axis.
