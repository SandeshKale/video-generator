# Independent review: reel-el-nino-sardi ("एल नीनो वाली सर्दी", 60 s, Hindi)

Method: 40 frames at 1.5 s plus 72 frames around all 18 scene boundaries, plus 24 full-size frames, viewed at about 720 px and 360 px wide. I also read script.md, script.json, caption.md, qa/*.txt, qa/coverage.json, audio/mix-report.json, audio/qc3.json and audio/timeline.json.
**I could not listen to the audio.** Voice and Mix scores come only from measurements and ASR transcripts.

## Scores (8 = ready to post)

| Axis | Score | One-line reason |
|---|---|---|
| Hook | 8 | The number is on frame 0, the voice starts at 0.00 s, and there is no greeting. The overlay sub-line is illegible, and the spoken "सात" in the hook was heard as "साथ" by ASR. |
| Story | 7 | The cause chain is clear and the numbers are attributed. The 5-8 °C claim is a weeks-long spell stated as the whole winter, and the "दो आए" and "0 सक्रिय" lines contradict each other on screen. |
| Motion | 7 | Scenes change every 1.5-3 s, but the thermometer holds 30.2-33.8 s, and every cut is the same dip-to-dark fade. |
| Voice | 7 | Numeric gates pass (coverage 12/12, no pause over 0.55 s apart from designed ones). Several ASR mismatches sit on key words, so an ear check is still needed. |
| Mix | 7 | Targets are met (-13.99 LUFS, -1.5 dBTP, voice over music median 24.6 dB, min 14.6 dB). Earshot flags it as mono and synthetic, and it was not auditioned. |
| Polish | 6 | Several overlaps and low-contrast overlays, wide text outside the safe zone, sparse scenes, cropped map labels and a double minus sign. |
| Realism | 6 | The calculations are correct, but the TOPEX image and the false-colour MISR smoke map are used as proxies and tagged only in tiny source lines. |

**VERDICT: NOT CLEAN.** Two blockers are visual and one is audio and unconfirmed. All of them are cheap to fix and re-render in slices.

## BLOCKER

1. **The ONI chart's record value is covered (about 10.9-11.3 s).** The "1950 से सबसे ऊँचा" sticker sits on top of the "+2.6" label and the 2026 "+2.7" label.
   - The one scene that proves "highest ever" never shows 2.7 legibly. The 2026 bar is still counting up from +1.6 at 10.6 s, and the sticker lands on the labels before they are readable.
   - Fix: move the sticker to the right of the bar or above the whole chart, and hold the final "+2.7" for at least 0.8 s before the cut at 11.3 s.
2. **False-colour satellite products are used as stand-ins without a visible label.**
   - **30.2-35.7 s (thermometer) and 41.5-43.3 s (visibility):** the background is the NASA MISR PIA21100 smoke/aerosol product, 16 Nov 2016. It is pixelated red/yellow/blue with a black swath gap. Behind an orange thermometer, a viewer will read it as a temperature or cold map.
     - At 41.8 s the inset shows a clipped legend ("Aeros / Optical D") and the words "New Delhi".
     - The only disclosure is a roughly 20 px source line ("... NASA MISR, 16 नव 2016 (सांकेतिक)"). It never says "smoke, not fog".
   - **4.4-7.5 s:** TOPEX/Poseidon is a sea-surface-height product shown under "भूमध्य रेखा पर गरम पानी की पट्टी". There is no colour legend. The dominant feature in the crop is the magenta low, not the warm band.
   - Fix: add an on-image tag such as "ILLUSTRATIVE: 2016 smoke, not fog" and "sea-level height, not temperature", or swap in neutral photos.
3. **The voice cannot be signed off for key numbers.** The Whisper large-v3 proxy mis-hears the clone in places that carry facts (qa/coverage.json).
   - "सात" came back as "साथ" in g1 ("दो दशमलव सात डिग्री", the hook number) and g9 ("पाँच से सात").
   - "नोआ" came back as "नवा" (g2).
   - "शीतलहर" lost its ह in g6 and g10.
   - g7 "पाँच से आठ" came back as "पाँच -आठ", so the "से" may be swallowed.
   - g8 ended in "कोह्". The energy trace shows the word ending about 43.15 s with an abrupt -30 to -60 dB drop in 100 ms. That may be a clipped ending.
   - Most of these are ASR weakness on Hindi, but "सात" is the hook's headline number. A native ear must confirm g1, g7, g8 and g9 before posting.

## SHOULD-FIX

**Legibility and layout**
- **0-4.4 s (hook):** "प्रशांत का एक टुकड़ा, सामान्य से गरम" is white text on light-blue map. "नीनो-3.4 क्षेत्र" is orange on orange. The legend ticks "+0.5 ... +4°C" are tiny and low contrast.
- **4.6-6.5 s:** the sub-line "ऐसी ही पट्टी 1997 के एल नीनो में भी बनी थी" is grey on green and unreadable. The "एल नीनो" title (6.0 s) is orange-red on red/green and weak.
- **13.5-16 s (measuring):** the "10°" label sits on the equator line, collides with the "5°N" and "5°S" tags, and is outside x ≥ 150. The "50°" label is white on pale blue and nearly invisible. The "नीनो-3.4 क्षेत्र" tag is illegible.
- **16.9-19.4 s:**
  - "1 भारत" is dark text on dark red, and "0.88" is grey on dark red.
  - The footnote "आयत = भारत के बराबर क्षेत्रफल (आकार नहीं) · 6,174,312 ÷ 3,287,263 = 1.88" is small white text over the light map. It wraps and runs into the map edge.
  - The "लगभग 2 भारत (1.88×)" headline touches the top edge of the map.
- **Safe zone (overlay-lint):**
  - "कितना बड़ा?" (11.5-12.4 s) spans x 26-1054.
  - The state rows (24-26 s) start at x 122-146.
  - "एल नीनो" at 6.25 s starts at x 144.
  - A 1028 px headline cannot sit inside the x 150-918 zone, so it needs a smaller size.
- **34.5-35.7 s:** the "−5 से −8°C" chip is a translucent box laid over the thermometer tube and mercury, with grey-white text on pale blue, so contrast is low. The sub-label wraps badly ("(29 / दिसंबर से)").
- **36-39 s:**
  - The orange strike line runs through "19.2°" in the header, so it looks crossed out (it reads as "19.2 is wrong").
  - At 39.0-39.9 s the tag reads "– −5 से −8°", a double minus.
- **45-49 s (western disturbances):**
  - The block is small text and clouds in the top third, with about 40% of the content area empty.
  - Secondary text ("IMD: दो आए...", "पश्चिमी हिमालय, दिसंबर 2023: वर्षा") is roughly 22-24 px.
  - "वर्षा" collides with "करीब −80%" at 47.8 s.
  - The background photo is dimmed almost to black.
- **52.5-56 s (chat):** the card's lower half is empty. The ISS hardware (solar array and station modules) behind it is distracting and unlabelled as such.
- **30-34 s and 41.5-43.3 s:** remnants of the source image's text are cropped at the left edge ("elhi", "hi", "New D"), and a "100 km" scale bar shows at the bottom.
- **Repeated photos:** ISS-70 Himalaya appears at 28.8, 43.5 and 49.5 s, and ISS-73 at 23.5, 36 and 49.5 s. The 49.5 s recap reuses two earlier images.
- **The "कोहरे में काँपते दिन" chip (51-52.5 s)** sits on a snow-mountain photo with no fog, and the "गरम रातें" chip sits on an aurora-horizon night image.

**Story and honesty**
- g7 says "उत्तर भारत के दिन, पाँच से आठ डिग्री ठंडे रहे". The ledger and the IMD text say plains maximums were 5-8 °C below normal "since 29 December" for weeks. That qualifier appears only in a small on-screen line ("हफ़्तों तक (29 दिसंबर से)") and not in the voice. Add "कुछ हफ़्तों तक" to the voice or the caption.
- **46.5-48 s:** the screen says "IMD: दो आए, असर गुजरात, पूर्वी राजस्थान, मध्य प्रदेश तक" next to "0 एक भी सक्रिय नहीं". The voice says "एक भी सक्रिय नहीं". Without the word "active" on both, the two contradict.
- The forecast framing ("यह पूर्वानुमान है, गारंटी नहीं") exists only in caption.md. In the video itself, g5 and g6 read as statements ("रहेंगी", "कम"). Add a short "पूर्वानुमान" or "अनुमान" to the voice, or a visible tag on the IMD cards (19.6-28 s).
- The 11-14 °C Delhi figure is labelled "अनुमान: 19.2 − 8 से 19.2 − 5" at 39.5 s, which is good. The voice states it as fact ("ग्यारह से चौदह पर"), so say "लगभग".

**Motion**
- **30.2-33.8 s:** the thermometer is the same state for about 3.6 s. Only the caption and the Ken Burns move. The mercury drop at 33.8 s is the first real change.
- All 15 or so scene boundaries use the same dip-to-dark fade (about 0.3 s). Earshot's "visual events with salient hit" is 17%, against 32% by chance.
- No clip, no parallax, no carry-over camera move between photo scenes beyond a slow zoom.

**Audio (numbers only)**
- The mix is mono (L/R correlation 0.99, side -23.3 dB).
- The earshot realness score is 0.57 (below 0.77), and the sub-bass share is -33.7 dB.
- There are 92 SFX events in 60 s. Salient-hit density is 1.60/s against a ceiling of 1.86/s. Stop-downs are 28/min against a reference of 0-9/min, which may sound choppy.
- g3 "पर कितना बड़ा?" has the lowest take score (76.4, sim 0.845) and is only 1.19 s long.

**caption.md**
- The Hindi Instagram caption is about 1,058 characters, over the 300-700 template.
- There is no creator handle or profile photo on the end card, only nerdlogic.co. The Hindi-reel standing rule asks for the profile photo and @sandeshexplains next to the buttons. Confirm with the creator that the series is purely nerdlogic.co.

## NIT

- Frame 0 shows the map's top-left latitude/longitude lines and a legend that is clipped at "+4°C".
- 27-28.8 s: ISS hardware silhouettes sit behind the cold-wave day cards. Two cards are crossed solid and one dashed, which is a nice touch, but "2-3 कम" is shown as exactly three cards.
- The 22.5 s cross-dissolve shows a muddy ghost of the old text (a red arrow and "सामान्य से गरम") over the new scene. Use a cleaner cut.
- The scale axis (0-20 °C) at 36-39 s ends at 20, while the "सामान्य 19.2°" bar ends at about 19.2, which is correct but looks crowded against the tick.
- The caption pill is nearly invisible in dark scenes (52-56 s). The text stays legible.
- Source lines at about 20 px on every scene are too small for phone-size reading.
- The end card's three buttons stagger in (LIKE 56.2 s, SHARE 56.4 s, SUBSCRIBE 56.9 s). The panel is empty for 0.2 s at 55.6 s.
- The cover is clean (+2.7°, 4-word title, map with box, nerdlogic.co). Check it in a 3:4 grid crop, since the title sits low.

## What is good (keep)

- The 62 लाख km² and 1.88× figures were recomputed and match: 6,174,312 / 3,287,263 = 1.878. The India-equivalent rectangle is correctly drawn at 0.53 of the box width and labelled "आकार नहीं" (area, not shape).
- The NOAA map and box are registered to the map's own grid. Hawaii and the equator line up with the 170°W-120°W box.
- The loop echo works: the end card returns to the same map and the +2.7°C headline.
- The CTA is held 56.0-60 s, which is about 4 s.
- Credits are in caption.md, including "NASA does not endorse". Illustrative photos are labelled "सांकेतिक", but only in the small source line.
- The first voiced word starts at 0.00 s. The pause report shows only designed pauses (for example 0.74 s after "गरम!" and 0.94 s after "कारण?").
- No AI-generated people and no cartoon humans.
