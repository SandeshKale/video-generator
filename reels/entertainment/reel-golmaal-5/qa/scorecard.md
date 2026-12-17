# Scorecard — Golmaal 5 ("20 साल बाद, वही गैंग!") — build only, NOT posted

Delivered file: `reels/entertainment/reel-golmaal-5/reel.mp4` · cover `cover.png` · text `caption.md` · independent review `qa/review-independent.md` · contact sheets `qa/frames/sheet0-2.png`.
Publish target Thu 7 Jan 2027, film release Fri 8 Jan 2027.

## VERDICT: NOT SHIPPABLE (ship bar = every axis >= 8; Voice 6, Polish 7 and Realism 7 are below it)

Independent review round 2 (`qa/review-independent.md`; round 1 is `qa/review-independent-round1.md`) of the final delivered file:

| Axis | Score (round 1 -> round 2) | Basis |
|---|---|---|
| Hook | 8 -> 8 | frame 0 carries the "20 साल बाद, वही गैंग! ADMIT 05" ticket, voice starts at 0.00 s, five laughing friends |
| Story / Clarity | 8 -> 8 | readable with sound off; villain role hedged or a question; one unhedged name card "अक्षय कुमार" for about 1.2 s before the "रिपोर्ट्स के मुताबिक" burst |
| Motion | 8 -> 8 | `motion_gate` 0 windows below threshold (min 4.19, median 16.9), a cut every 2.5 s |
| Voice | 6 -> 6 | **measured only, never auditioned**: Whisper coverage 0.97-1.00 on all 8 takes, but g1 is 3.7-3.8 words/s (cap 3.6) |
| Mix | 7 -> 8 | measured only: -14.2 LUFS, -1.7 dBTP, LRA 5.7; voice over music+SFX median 27.7 dB, p10 22.0, **min 14.1 dB** (target 19 / 13) |
| Polish | 7 -> 7 | fixed: AI label 30 px, villain ticket moved off the face, end card centred. Remaining: dissolve cuts show 40-60 % ghosting (14.9, 27.4-27.6, 29.9 s), dark bottom third, small tags at 360 px |
| Realism | 7 -> 7 | smooth/painterly rather than ultrarealistic; the car is tilted about 35 degrees in dust near 10.5 s (slot 5); wide laughing mouths. Needs new clips |

Scores for Voice and Mix come from measurements; nobody has listened to this Reel (no audio playback in this environment).

## Delivered file (measured on `reel.mp4`)
H.264 1080×1920, 30 fps, 1800 frames, **60.000 s**, AAC stereo 48 kHz, exactly one audio stream (the AAC track of every Grok clip was dropped at assembly), faststart, 56.6 MB (<100 MB; first mux at CRF 18 was 108 MB, so the page render is muxed at CRF 23). Loudness **−14.2 LUFS, true peak −1.7 dBTP** (ebur128 on the decoded delivered file). Decode is clean.

## Voice
OmniVoice clone of the one liked opening take (`audio/takes/ref.wav`), base speed 1.0, never sped up; per-take slow-down only where a take exceeded 3.6 words/s (g1 at 0.85, g6 at 0.95). One take per breath group, no pause cutting, no tempo change, room-tone bed. Whisper coverage gate 0.93–1.08: g1 1.0, g2 1.0, g3 0.979, g4 1.0, g5 0.976, g6 1.0, g7 0.972, g8 0.973 (all OK). Rate (Whisper first-to-last word): g1 3.8, g2 3.61, g3 3.25, g4 3.56, g5 3.5, g6 3.3, g7 3.61, g8 3.33. **g1 stays above the 3.6 cap**; slowing it further would make the hook drawl. Second-opinion pronunciation (English-forced Whisper): Rohit Shetty, Ajay/Arshad/Tushar/Shreyas/Kunal, Sharman Joshi, Akshay Kumar, "20 years", "8th January", 2006 heard correctly; g7's closing "गोलमाल" heard as "golem", g8's brand heard as "nurlogic". **A Hindi speaker must listen to g1, g2, g6, g8 and the closing "नर्डलॉजिक डॉट सी ओ".**

## Gates
- Page lints: `overlay-lint` 1 finding = the line-box overlap inside the "8 जनवरी / GOLMAAL 5" stamp (checked on the frame: clean, deliberate); `pixel-safe` 0 flagged; `text-audit` breaches are the deliberate full-frame end-card container, the pill row box (text itself inside), and a 3 px spike tip.
- Devanagari proofread on delivered frames and caption: no typos or matra errors (independent reviewer agrees). Nit: "छुपी" is colloquial for "छिपी", kept to match the voice.
- Facts discipline: Akshay's villain role is only "रिपोर्ट्स के मुताबिक" or a question; no Bala Bhau, no Tripti Dimri, no plot, budget or booking figures. The "गैंग बनाम विलेन" ticket is unhedged (flagged below).
- End card verified by eye on delivered frames at 57.6–59.9 s: nerdlogic atom logo ring + NERDLOGIC.CO + LIKE/SHARE/SUBSCRIBE; no personal photo.
- Caption: Hindi + English, exactly 5 hashtags, Facebook caption 220 characters including hashtags, alt text 954 characters, YouTube sheet, sources comment. Nothing posted.

## Physics / realism / contact gate per clip (contact sheets, 6 times per clip)
| clip | verdict |
|---|---|
| shot01 / shot22 (five friends on one bike) | pass: weight on the bike plausible, hands on shoulders; signboard glyphs soft in the early 2.5 s window used. Wide laughing mouths (flagged) |
| shot02 (cinema hall) | pass: slowest motion, projector beam stable |
| shot03 (bungalow slapstick) | pass: plausible slapstick |
| shot05 (car chase) | **FAIL in slot 5 (about 10.5 s)**: the blue car is tilted about 35 degrees in dust; slot 12's window (1.8-4.3 s, mirrored) looks grounded. Not re-rolled because no new clips can be generated here |
| shot07 (homecoming hug) | pass |
| shot09 (bald man, suit) | pass as a generic placeholder; walking contact fine |
| shot12 (three lookalikes) | pass |
| shot14 (bungalow, vintage car) | pass: car drifts slowly forward |
| shot15 (open jeep) | pass: blank white rear plate panel |
| shot17 (cake slapstick) | pass |
| shot20 (laughing audience) | pass |
No clip was replaced; no new clips can be generated in this environment.

## !! SHOT09 IS A PLACEHOLDER — swap after the 18 Dec trailer
Shot09 (generic bald comic villain in a black suit) is **not Akshay Kumar's look**; it is tagged on screen "प्रतीकात्मक AI दृश्य · असली लुक नहीं" in slots 1, 10 and 11 (about 2.6–5.0 s, 25–27.5 s, 27.5–30 s). To swap: replace `clips/golmaal-shot09.mp4` (480×854, 24 fps, 6.04 s), delete `site/v/s09.webm`, run `tools/prep_clips.sh`, then re-render (`REEL_FPS=30 bun ../../../scripts/render.mjs site out/page.mp4`) and `python3 tools/finish.py out/page.mp4 reel.mp4`. Keep or reword the tag; update the alt text and the first comment. After the trailer also re-check whether Akshay's villain role is still only "reported" (voice line g5, caption, `script.md`).

## Single biggest blocker per axis below 8, with the fix
- **Voice (6):** nobody has listened, and g1 is at 3.7-3.8 words/s. Fix: a Hindi speaker listens (g1, g2 "आठ जनवरी", g7 "गोलमाल", the closing "नर्डलॉजिक डॉट सी ओ", which an English-forced Whisper heard as "nurlogic"); if g1 rushes, re-take it at speed 0.8 (`script.json` `speed` on g1, `RETRY=g1 python3 voice/build_voice.py 1.0`, then `voice/coverage_gate.py`, `tools/make_timing.py`, re-render) and check its first word is not clipped.
- **Polish (7):** cross-dissolve cuts ghost the previous ticket and face over the next clip. Fix: change the scene-cut crossfade in `site/index.html` (`TRANS` / the slot fade code) to a hard or dip cut, and make the dark bottom band carry something (or accept it as the Instagram caption zone).
- **Realism (7):** needs new clips (below); the slot 5 car tilt is the clearest physics fail.

## Exact re-roll prompts if new clips are generated (Grok image-to-video, 9:16, ultrarealistic, handheld)
- Slot 12 car chase: "Ultrarealistic handheld street shot, a blue hatchback and a grey sedan drive side by side on a dusty Indian road, all four wheels always on the ground, light bumps only, dust behind the tyres, natural afternoon sun, soft grounded shadows under both cars, no jumps, no tilt, 6 seconds."
- Slot 22 friends on a bike: "Ultrarealistic handheld shot, five friends in colourful shirts ride one red motorbike through a narrow Indian lane, natural half-smiles and mid-laugh expressions with mouths only partly open, hands on shoulders, believable weight on the bike, soft grounded shadows, 6 seconds. No readable signboard text in the background."
- Shot09 swap: use the official 18 Dec trailer look only if rights are cleared; otherwise keep the generic placeholder.

## Honest flags
Voice and mix not auditioned; "कल" (tomorrow) needs the release to stay 8 Jan; villain role only "reported"; "तीनों लक्ष्मण, पहली बार एक साथ" has no first-hand source in the folder (the trailer on 18 Dec can confirm); sound-effect sources (earshot bank) have no recorded licence (see `sources-comment.md`); end-card tagline "फ़िल्म, विज्ञान और टेक की कहानियाँ" was Duet's wording and needs Sandesh's OK.
