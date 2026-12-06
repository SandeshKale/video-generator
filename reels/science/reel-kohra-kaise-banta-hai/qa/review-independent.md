# Independent review: "कोहरे में कितना पानी?" (60 s, 1080x1920, Hindi)

Reviewer: independent, did not build it. Nobody listened to the audio (no playback here). Voice and Mix scores come only from the measurements in the QA files. Frames are 540x960 (half scale), so y values below are at 1080x1920 scale = 2x the 540-px pixel position.

## Verdict: NOT SHIPPABLE as it stands

Ship threshold is every axis >= 8. Only Mix gets near it, and that rests on numbers nobody has heard. The main reason is one science-honesty problem, plus a cluster of layout and polish defects that are cheap to fix.

| Axis | Score |
|---|---|
| Hook | 7 |
| Story | 7 |
| Motion | 6 |
| Voice (measured only) | 7 |
| Mix (measured only) | 7 |
| Polish | 6 |
| Realism | 5 |

Arithmetic check (all correct):
- 100 x 100 x 100 m = 1,000,000 m3.
- x 0.05 g/m3 = 50,000 g = 50 kg, about 50 L.
- 50 / 18 = 2.78 buckets.
- 0.05 mL = 50 mm3. A 0.02 mm sphere is pi/6 x 8e-6 = 4.19e-6 mm3. Ratio = 1.19e7. The on-screen "1 करोड़+" is honest (the counter shows 63,70,072 around 44.5 s while the voice says "एक करोड़", which is a minor sync nit).
- Bucket fills are consistent: 50 L = 2 full buckets + 14/18 = 78 %.
- The numbers inside the reel are fine. The problem is what they are attached to (see B1).

---

## Axis scores and evidence

### Hook: 7
- f00 (0.00 s): the full headline "3 बाल्टी पानी", three buckets and the foggy palm are composed at frame 0. The voice starts at t = 0. No greeting. Good.
- The hook scene is a calm still. The buckets are small, and the only motion is a slight water level and the drifting fog. Nothing "disappears" on screen at "पूरा खेत गायब" (f05, 1.72 s). The subline "और पूरा खेत गायब!" is printed under the shelf (y about 1070) and again as the caption (y about 1400), so the same words appear twice.
- timing.js: the first word "तीन" has w0 = -0.167 and ends at 0.102, so only about 0.10 s of it is inside the video. The onset may be clipped (Whisper still heard it; unverified by ear).
- f06 (2.33 s) is the first frame after the cut and shows only fog, the eyebrow, the credit and the caption. The IMD card is not there yet. This is a nearly empty frame about 0.4 s after the hook ends, which is exactly where a viewer decides whether to stay.
- To reach 8+: make the hook move (water pouring out, the field fading as buckets fill), have the IMD card already present at the cut, and make sure the first syllable is intact.

### Story: 7
- The chain is clear: stake (Agra and Kanpur 0 m, IMD <50 m) → question → how fog forms → the calculation → the one-drop comparison → why it still blinds → send prompt → CTA. Each number is on screen at its word. The loop echo ("3 बाल्टी पानी = पूरा खेत गायब") is present.
- Two stretches are explanation-heavy and visually thin: g5/g6 (13.4-23.7 s), a flat cloud, then arrows, then a thermometer.
- The story's logic is weakened by B1 below (water amount vs visibility). The reel implies that this 50 L is what makes Agra's 0 m fog, and that is not true (see B1).
- To reach 8+: fix B1 and give g5/g6 a real object instead of the flat-cloud diagram.

### Motion: 6
- Most scenes are a hero object over a slowly drifting fog layer. There are no camera moves, parallax or match-cuts. Scene entrances are mostly fades.
- Static stretches: the IMD card sits on "1,000 मीटर" from about 3.0 s to 5.4 s, with only the background fog changing (f07, f08). The question scene (10.9-13.4 s) holds a drop with a "?" with only a faint slosh.
- earshot-final: "visual events (cuts, big changes) 0.18 /s" against the reference range of 0.31 to 1.42 /s. This agrees with the slow impression. "Visual events with a salient hit ±100 ms: 0 % (chance 34 %)", and 2 of 11 visual events have no sound at all (0:02.27, 0:10.80). So cuts and sound are not locked.
- f06 and f12-f14 are blank or half-built frames inside cuts.
- The best motion is the counter 1,70,397 → 10,00,000 (f30-f32), the drop falling into the cube (f41) and the droplet burst (f44-f45).
- To reach 8+: add real camera or parallax motion on the photos and let each scene arrive already populated.

### Voice: 7 (measured only, nobody listened)
- coverage.json: all 14 groups pass, cov 0.967-1.04. No group is cut off.
- Rate from timing.js is about 2.8 to 3.2 words/s (g3: 12 words in 3.7 s; g5: 18 words in 5.6 s). It is brisk for Hindi but not rushed. The repo's older note says about 2.7 w/s.
- Realness (voice-only stem): p_real 0.58, uncertain, 6 of 15 windows lean synthesized (0:12-0:16, 0:28-0:32, 0:36-0:48, 0:56-1:00). The final mix scores 0.60. Both are "minor" in earshot but not clean.
- Pauses are injected with room tone (35 % silence, 17 stops >= 0.4 s). The "stop-downs 20 per min" in the final mix is above the reference range (0 to 9.1 per min), so the delivery may feel start-stop. Unverified by ear.
- Known unverified spots: g10 "बीसवाँ" (Whisper heard "बीसमा" and "बीस्वा"; g8 "बीस्वा" was fine) and g4 "कोहरे" (heard "कोह्रा", "कोरे"). A clone mispronouncing the key number word ("बीसवाँ हिस्सा") would hurt. Someone needs to listen to g8 and g10.
- To reach 8+: a human listen to g4, g8, g10 and the first word; re-take any that fail.

### Mix: 7 (measured only, nobody listened)
- -14.0 LUFS, true peak -1.65 dBTP.
- Voice over music+SFX: median 27.4 dB, p10 20.1, min 13.9 dB over 184 windows. This is above the repo targets (median >= 19, min >= 13).
- earshot-final: "launch-grade, 21 of 23 in range", 0 critical, 0 major. Minor: realness 0.60 (the synthetic score and SFX sound synthetic, weakest windows 0:24-0:28, 0:44-0:48, 0:56-1:00) and "thin bottom" (sub share -18.9 dB, below the range).
- Sync with visuals is the weak part (see Motion). The voice stem is mono (correlation 1.00); the final mix is stereo (0.93, close to mono).
- I score it 7, not 8, because the objective sync result is poor and none of it has been heard.

### Polish: 6
See defects. Highlights:
- An invented "9°C" chip that is also drawn badly (f21).
- The hectare diamond touching the photo credit (f26).
- The photos in the calculation scenes are darkened so much that they hardly read as photos.
- A low-contrast tagline on the end card.
- The eyebrow dot sitting on the first letter in every scene.
- Tiny text for the key payoff in scene M.
- Flat, circles-based cloud.

### Realism: 5
- B1 (water amount vs visibility) is the main problem.
- Other drawn-object issues: the cloud "descends" (f19), the "9°C" is invented, the IMD card starts at an IMD-attributed "1,000 मीटर" that was never an IMD reading, and the opening photo of the Taj is labelled "आगरा, पिछली सर्दी" as if it were that day.
- To reach 8+: fix B1, remove or source the temperature, relabel the 1,000 m start, draw radiation fog forming near the ground rather than a cloud falling.

---

## Defects

### BLOCKER

**B1. The 50 L answer is tied to visibility it cannot explain.**
- Scenes B-C use IMD "very dense" fog (<50 m, 0 m in Agra). g4 asks "इस कोहरे में कितना पानी?". The answer uses 0.05 g/m3, and g12 says light scatters "इसलिए पचास मीटर आगे कुछ नहीं दिखता".
- Check with the standard Kunkel relation (extinction = 144.7 x LWC^0.88 per km, visibility = 3.912 / extinction): 0.05 g/m3 gives visibility of about 380 m (moderate fog, not dense). Visibility of 50 m needs about 0.5 g/m3, which means about 500 L, or 28 buckets, not 3. That is the top of the reel's own caveat range (0.01-0.5), so the caption caveat is honest but the reel's story is not.
- The reel's own droplet figures agree: 1.2e7 droplets/m3 of 20 µm diameter gives an extinction of about 7.5e-3 per m, which is about 500 m visibility.
- So "three buckets make the field vanish / 0 m" overstates the claim by about 10x for the fog that is shown.
- Minimal fixes (pick one): (a) reframe g4/g9 as "a typical fog", keep 50 L and drop the causal "इसलिए पचास मीटर" in g12 (needs a re-take of g12, maybe g3/g4 wording); (b) use 0.3-0.5 g/m3 for the dense case and say 300-500 L (about 20 buckets) with 50 L labelled as light fog; (c) show both on one range bar. Add the visibility link to caption.md.

### FIX

**F1. Invented numbers on screen.** f21 (18.76 s) shows a "9°C" chip. The code runs the value from 14 to 6 °C as a decoration. It is not in the fact ledger. Remove it or label it as illustrative, and fix the box (the text sits top-left in an oversized box).

**F2. The IMD card shows "1,000 मीटर" under "मौसम विभाग (IMD) · 18 दिसंबर 2025" and a source chip** (f07, 3.15 s; f08, 4.42 s), before counting down to 0. IMD never reported 1,000 m. Label the start as "आम दिन" or start the card at 0.

**F3. The hero object is in the bottom third and the top 55 % of the frame is empty in scene H (24.1-26.6 s).** f26 and f27: the hectare diamond sits at y about 1000-1260 under a plain dark photo. Contact-3 frames 7-9 show the same. Move it up or scale it up.

**F4. The hectare diamond touches the photo credit text.** f26 (24.16 s): the bottom vertex (y about 1290) meets the credit line at y about 1294. Move one of them.

**F5. Scene B (IMD card) has a dead block, y about 800-1280.** f07/f08: card at y 300-730, then nothing until the credit line at y 1294. Scene C's ladder (f13) uses only the left third (thin tube at x about 250-280), the right half is empty. Scene F's thermometer (f22) also leaves the right half and y 1050-1300 empty.

**F6. Calculation scenes darken the photos until they are barely visible.** f30-f38, f42-f46: Humayun's Tomb, the palm and the Delhi street read as dark grey gradients. The brief's "real photos behind every calculation" is not delivered visually. Use less grading on the photos or accept and drop the claim.

**F7. Scene E (g5, 13.4-19.0 s): flat circle-cloud and flat green ground.** f18, f19: the cloud is overlapping translucent ellipses with visible overlap rings, and the lower 40 % is a plain green gradient with only a caption. The cloud falls from the sky (f19, then f20), while radiation fog forms in place near the ground. The visual contradicts the stated mechanism (the ground cools the air). Draw fog thickening from the ground up.

**F8. f21 (18.76 s): the chips "साफ़ आसमान" / "शांत हवा" have arrows passing through them** (the arrow at x about 270 and at x about 320 cross the chips' lower edges), and the "ज़मीन गर्मी छोड़ती है → ठंडी" label sits right next to the 9°C chip. Space these out.

**F9. The key payoff (scene M) is tiny.** f49 (51.52 s): the "0 ——— 50 मीटर" ruler label is about 22 px text, and "50 मीटर" is small red on grey (low contrast). The beam tip also ends before the ruler's 50 m mark, so the two don't line up. Enlarge to 40+ px, white or amber, and match the beam to the ruler.

**F10. End-card tagline "3 बाल्टी पानी = पूरा खेत गायब" is cyan over a palm photo and is hard to read** (f55-f59; contact-6 last 3 frames). At 57+ s the photo brightens to near white, so contrast falls further. Add a scrim or switch to the off-white used elsewhere.

**F11. Empty cut frame at 2.3 s (f06).** See Hook. Build the IMD card before the cut finishes.

**F12. Counter vs voice mismatch (44.5 s).** The counter reads 63,70,072 while the voice says "एक करोड़ से ज़्यादा". Make the counter reach 1 crore by that word.

**F13. Credit lines: license changes not stated on screen.** Credits are "फ़ोटो: name · CC BY-SA x · Wikimedia Commons", at about 20 px text (f00, f08...). CC requires indicating that changes were made (darkened, cropped, with a fog layer), and ShareAlike applies to adaptations. caption.md mentions this, but the IG caption text itself carries no photo credits; only the YouTube description lists names. Add "(संपादित)" to the on-screen credit and the names to the IG caption.

**F14. Scene B's eyebrow "आगरा, पिछली सर्दी" sits over the Taj photo.** The photo is not from 18 Dec 2025 (unknown date; the metadata says 1899, which is a data glitch). The label implies it is. Use "आगरा (फ़ोटो प्रतीकात्मक)" or add "प्रतीकात्मक" to the credit.

### NIT

- N1. The eyebrow dot sits on top of the first glyph in every scene (f00, f08, f14...): at (78, 78) in the 540 frame, touching the text. Move it 10 px left.
- N2. Frame rate: reel.mp4 is 30 fps (ffprobe `30/1`). The repo's render contract says 60 fps. 30 fps is acceptable for Instagram but is a deviation from the stated contract; confirm it is intended.
- N3. The hook headline and the caption say the same line (f05, "और पूरा खेत गायब!" twice).
- N4. "1,000 / 50-199 / <50" ladder (f13) is not to scale and skips IMD's 200-499 and 500-1000 bands. It is not labelled as a schematic.
- N5. f14 (10.85 s): the headline "कोहरे में कितना पानी?" fades in behind tree branches and is hardly legible for a few frames.
- N6. The send card (f50-f54) is plain: a small rounded rectangle on a palm photo. It satisfies the named prompt but is visually the weakest scene. It is held about 4 s.
- N7. The last frame (59.9 s) is bright/white while frame 0 is dark and grey. The loop does not match.
- N8. No frame was found with text outside the safe zone: captions are at y about 1400 (inside 150-1536), content x within 150-918, and the bottom 20 % is empty. Hindi text proofread from qa/onscreen-text.txt; no typos found ("राज़" is the eyebrow for the droplet scene, a valid word).
- N9. earshot: 2 of 11 visual events have no sound (0:02.27, 0:10.80) and "visual events with a salient hit" is 0 %. Not a defect in itself, but the cuts feel unsupported.
- N10. The CTA is held about 5 s (54.5-60 s) with LIKE / SHARE / SUBSCRIBE and nerdlogic.co: meets the 2.5 s requirement. It uses the nerdlogic logo mark rather than a photo; the brief says "profile mark", so acceptable.

## Checklist against the brief

| Item | Result |
|---|---|
| Hook in first 2 s, no greeting | yes (first syllable possibly clipped) |
| 60.00 s, 1080x1920 | yes (30 fps) |
| Captions small, clear of the Instagram UI | yes |
| No overlapping components | no: F4, F8 (arrows through chips); minor |
| No Devanagari typos | none found |
| Real photos credited on screen | yes, but tiny, changes not stated (F13) |
| Numbers traceable and honest | arithmetic yes; B1 and F1/F2 no |
| No cartoon people / nothing frightening | yes |
| Visible change every ~2 s | mostly; IMD card 3.0-5.4 s is nearly static (ambient fog only) |
| CTA LIKE/SHARE/SUBSCRIBE + nerdlogic.co held >= 2.5 s | yes |
| End/loop echo | present, low contrast (F10), mismatched brightness (N7) |
| Named send prompt | yes |
| Own visual identity, bespoke object per scene | mostly; scenes E and F are generic diagrams |
| No large dead regions | no: F3, F5, F7 |
| Through-line fog layer | yes, but weak and hard to see on the dark calculation scenes |

## SHIPPABLE or NOT SHIPPABLE

**NOT SHIPPABLE.** The main blocker is B1: a viewer is told a 3-bucket fog has zero visibility, but at 0.05 g/m3 the visibility would be several hundred metres. Fix that wording (it needs at least one re-recorded sentence, g12, and ideally g3/g4), then fix F1-F10 and the cut frame (F11), which are all layout or label changes that need no new voice. After that the reel should re-score about 8 on Hook, Story, Polish and Realism, but Motion (6) and the audio axes still need a camera/parallax pass and a human listen to g4, g8, g10 and the first word before sign-off.
