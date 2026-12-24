# SHOT 14 SWAP RUNBOOK · reel-love-and-war

**Status (23 Dec 2026): the delivered reel now ships with `SHOT14_MODE = 'fallback'`** (slot 9 = the clean s22 cabaret-from-behind clip, src 3.4-5.9 s, zoom 1.1, unflipped; the first stand-in, a third use of the s05 tram street, was replaced because the street already appears at 10 s and 17.5 s), because the independent semantic QC (qa/semantic-qc.json) found NO clean 2.5 s window in the original clip: jets morph into propeller planes at ~0.4-0.9 s, the contrails cross in an X and knot, planes tip vertical, US-style star roundels from 2.0 s. **The re-roll is still owed by the creator and the slot stays swappable**: when a clean take arrives, follow section 3 and set `SHOT14_MODE = 'orig'`. Original status text follows.

**Status before: shot 14 is a KNOWN RE-ROLL and is swappable without touching anything else.**
`clips/loveandwar-shot14.mp4` shows propeller planes (P-51-like) with smoke loops and **US-style star roundels** once the planes grow (~2.0 s on). That is the wrong aircraft and the wrong insignia for a 1971 Indian Air Force story. The build hides most of it (slot 9 only, slowed to `rate: .6`, so only source 0.0–1.58 s is ever shown, planes tiny, roundels not legible). If a clean replacement exists, swap it in; if not, the reel ships as it stands (HANDOFF accepts that). Build only, nothing is posted.

## 1. Where it is used (exact)

| Item | Value |
|---|---|
| Clip file | `clips/loveandwar-shot14.mp4` (H.264, 480x854, 24 fps, 6.04 s) → `site/v/s14.webm` (VP9, 1080x1920, 30 fps) |
| Slot | **9 only** = **22.5–25.0 s** (the 10th of the 24 x 2.5 s slots; `SHOTS[9]` is the object `SHOT14`, defined in the "SHOT 14" block of `site/index.html`, lines ~96–111, switched by the constant `SHOT14_MODE`) |
| Current entry | `SHOT14_MODE = 'orig'` → `SHOT14.orig = { f: 's14', off: 0.0, rate: .6, tint: '#e2e8ee', sc: 1.06, drift: .04 }`. The same block also has `SHOT14.fallback` (s05 Bombay tram street, zoomed crop, no aircraft; repeats slot 4's clip) for a "without shot 14" render: set `SHOT14_MODE = 'fallback'` or preview with `index.html?shot14=fallback` |
| Source in / out as built | in **0.00 s** (at 22.5 s); out **1.50 s** at 25.0 s, **1.58 s** at the end of the 0.14 s cross-fade tail (25.14 s). Source seconds 1.58–6.04 are never shown |
| Formula | `src = off + rate * max(0, t - 22.5)`, frame-snapped to 1/30 s, capped at 5.95 s |
| Fades | fades in over 22.36–22.5 s, out over 25.0–25.14 s (`FADE = .14`); a hard cut with a tap + whoosh SFX at each end |
| Before it | slot 8, 20.0–22.5 s: `s07` @0.15 mirrored, scale 1.14 (jet, clean window 0.15–2.79 s) |
| After it | slot 10, 25.0–27.5 s: `s15` @3.2 mirrored (convertible on a coastal road) |
| On top of it | the Bhansali reunion plate (slots 7–9, 17.5–25.05 s, `left:150 top:290 width:780`, three rows) and the persistent label "AI दृश्य · असली कलाकार नहीं" (top-left) and the caption pill (y 1344–1476) |
| Voice during the slot | g4, words 21–25 "विक्की की पहली भंसाली फ़िल्म" (provisional timeline 22.30–24.29 s; slot window 15.2–25.0 s). g5 starts after the slot (25.2 s) |

## 2. Dependency check (read from `site/index.html`, `tools/finish.py`, `tools/prep_clips.sh`; nothing rendered)

- **Only one place references `s14`:** the `SHOT14` block (`index.html`, `SHOT14.orig`; the header comment repeats this runbook). `tools/prep_clips.sh` converts `14` with the other eleven clips. Nothing else in `site/`, `tools/` or `voice/` names it.
- **No baked-in text:** the clip gate (`qa/clip-gate.md`) found no text, logos or numbers in shot 14. No overlay reads from the clip, and the page has no OCR-style dependency. A replacement must also be free of any text.
- **No audio dependency:** `prep_clips.sh` drops the clips' AAC track (`-an`) and the page videos are `muted`. The aerial whoosh in the mix is a separate SFX file (below), not the clip's sound.
- **Overlay cues inside 22.5–25.0 s:** only the reunion plate, and its three rows are timed to **voice words** (`WS('g4', 8)`, `WS('g4', 16)`, `WS('g4', 20)`; the third row "विक्की / पहली भंसाली फ़िल्म" lights at g4 word 20, about 22.0 s provisional, i.e. just before the slot starts). Their timing depends on the voice, not on the picture. The plate exits at `sb(9) + .05` = 25.05 s. **Nothing is keyed to the clip's content, so no overlay or voice cue depends on it.** The next overlay (slot 10, "10 दिसंबर / ट्रेलर आ चुका है") starts at `cue(10, WS('g5', 0))`, about 25.1 s, after the slot.
- **SFX at the slot (`tools/finish.py`):** `pro_whoosh_big_windy` at **22.45 s** (comment "aerial shot (slot 9)"), plus the grid-wide `whoosh_fast_crisp` at 22.22 and 24.72 s and `pro_tap_soft` at 22.49 and 24.99 s. These sit on the 2.5 s cut grid, not on the clip content. A windy whoosh suits distant jets too, so keep it; only if the new clip has no sense of speed, lower it (`.35` to `.2`).
- **Layout:** the reunion plate covers roughly y 290–720 and the caption pill y 1344–1476. The clip should not hide its subject there: keep the jets in the open sky, not behind the plate (check by eye on the frame).

## 3. Swap steps (exact)

Run from `reels/entertainment/reel-love-and-war/`. Do not render while the voice job is running (CPU).

1. Get the re-rolled take (prompts in section 4). Accept it only if, over **source 0.2–2.84 s**, it passes the gate in section 5.
2. Replace the file: `cp <new-take>.mp4 clips/loveandwar-shot14.mp4`. Probe it: `ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 clips/loveandwar-shot14.mp4`. 9:16 portrait is required; any size works because the prep step scales to 1080x1920, but a 480x854 / 24 fps / ~6 s take keeps the other clips consistent.
3. Delete the old conversion: `rm site/v/s14.webm`.
4. Re-run the prep (it skips files that already exist, which is why step 3 matters): `bash tools/prep_clips.sh`. Expect `s14 done` and `prep done`.
5. Edit `SHOT14.orig` in the SHOT 14 block of `site/index.html` (keep `SHOT14_MODE = 'orig'`). If the new take is clean and moving for its first 2.8 s, use real speed:
   `orig: { f: 's14', off: 0.2, rate: 1, tint: '#e2e8ee', sc: 1.06, drift: .04 },  // aerial: distant IAF-era jets above clouds`
   Source shown: 0.20 s at 22.5 s to 2.70 s at 25.0 s (2.84 s at 25.14 s). Keep `rate: .6` only if the new take is itself very fast, and then the visible window is 0.0–1.58 s again. Update the comments that call shot 14 a re-roll (the header block above `SHOTS` and the SHOT 14 block, both of which describe the old window 0.00–1.58 s). Do not change `tint`, `sc`, `drift` unless the frame check in section 5 asks for it.
6. Update the notes that say it is pending: `HANDOFF.md` ("Shot 14: known re-roll"), `script.md` section 5 (the s14 line), `qa/clip-gate.md` (s14 row) and `sources-comment.md` (shot14 row, still an AI clip). The alt text in `sources-alt.md` still holds ("distant planes above clouds").
7. Check: `node tools/overlay-lint.mjs site 0.25`, then frames at t = 22.4, 22.7, 23.5, 24.5, 24.95 with `bun tools/shots.mjs <outdir> 22.4 22.7 23.5 24.5 24.95` and look at them at full size and at ~360 px wide (what to look for: section 5).
8. Re-render the reel through the normal path (HANDOFF steps 3–5). Only slot 9 changes picture; the voice, timing and audio mix are unaffected, so re-render, not re-voice. Re-run the eyes-on frame check for 22.5–25.0 s on the **delivered `reel.mp4`**.
9. If anything fails the gate in section 5, either restore the original (re-run steps 2–4 with the original clip from Drive "Love and War" under "grok clips" and put `SHOT14.orig` back to `off: 0.0, rate: .6`) and ship as built, or set `SHOT14_MODE = 'fallback'` for a render with no aircraft in slot 9 (it repeats slot 4's tram clip in a different crop; a clean re-roll is still the better fix).

## 4. Re-roll prompts (Grok Imagine; generic AI imagery, no real film frames)

Shot 14 first. The original problem started in the **still**, so make a new still, then image-to-video it. If the tool offers text-to-video only, use the video prompt alone.

**4a. Shot 14, new reference still (portrait 9:16, 1152x2048):**

> Photorealistic aerial photograph, portrait 9:16. Two small distant swept-wing jet fighters from the 1960s–70s Indian Air Force era (Hawker Hunter and Folland Gnat style silhouettes, plain unpainted metal and olive-grey camouflage), flying in loose formation very high above a wide layer of white cumulus clouds, far from camera so they are small dark shapes against a pale hazy sky, late afternoon golden light, soft atmospheric haze, natural lens flare. Ultrarealistic live-action look, real cinematic photography, accurate aircraft proportions, correct perspective and scale. No visible insignia, no roundels, no flags, no tail numbers, no text, no letters, no logos, no markings of any kind. No propellers, no smoke trails, no explosions.

**4b. Shot 14, video prompt (image-to-video from 4a, 6 s, 9:16 portrait):**

> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. Two distant 1970s-era Indian Air Force jet fighters (Hawker Hunter / Gnat / MiG-21 / Su-7 era, swept or delta wings) cruise high above a sea of white clouds, small in frame. Slow, steady drift: the camera pans very slowly to follow them, the jets glide in a gentle shallow banking turn, soft haze, golden light. Realistic physics and motion: correct speed and scale, smooth continuous flight, jets keep the same shape, size, number and colour for the whole clip. Real film camera feel, no morphing, no sudden changes, no new objects appearing.
>
> **Negative constraints:** no legible insignia, no roundels (no star, no circle marking), no national flags, no text, letters, numbers or logos, no tail codes; no propeller aircraft, no P-51 / WWII look; no US, European or any real national markings; no smoke loops or aerobatics; no explosions, missiles, tracer fire or cartoon effects; no morphing, warping, flicker or melting; no extra aircraft popping in or out; no camera shake; no watermark or subtitles; no people.

**Acceptance for 4b:** the take must hold together for **source 0.2–2.84 s** (the window used at rate 1). Everything after that is unused, so a take that breaks at 4 s is still fine. If the jets look too large to hide marking details, ask for "even more distant, tiny silhouettes".

**4c. Optional, shot 07 re-roll (`clips/loveandwar-shot07.mp4`, used 0.0–2.8 s in slot 1 at 2.5–5.0 s and slot 8 at 20.0–22.5 s):** the jet morphs into a twin-tail jet with white US-style star roundels from about 3.2 s. It is already clean in the used windows, so this swap is optional and **gains nothing visible** unless the full 6 s is wanted. Only if you do it:

> Ultrarealistic live-action footage, 9:16 portrait, 6 seconds. A single-engine 1970s jet fighter takes off at sunset from a dusty airstrip, afterburner glow, a cloud of dust behind it, landing gear still down at lift-off, then it climbs steadily away. Realistic physics: the jet keeps the same single tail, the same shape and the same paint for the whole clip; correct speed, weight and ground contact. Warm golden light, long shadows, real film camera feel, steady slow follow shot.
>
> **Negative constraints:** no legible insignia, no roundels (no star), no flags, no text or numbers, no tail codes; no twin-tail aircraft, no F/A-18 or other modern jet; no morphing, no shape change, no extra aircraft; no smoke loops; no people close to the camera; no watermark or subtitles.

Same steps as section 3 with `s07`: delete `site/v/s07.webm`, run `bash tools/prep_clips.sh`, then re-check slots 1 and 8 (`SHOTS[1]` `off: 0.0`, `SHOTS[8]` `off: 0.15`, both unchanged) and update the clean-window comments (header block and the slot 1 / slot 8 lines). The `pro_whoosh_big_windy` SFX at 2.45 s is tied to this take-off.

## 5. Acceptance gate for any replacement (eyes on, frame by frame)

Look at source frames over 0.2–2.84 s (and at 22.4, 22.7, 23.5, 24.5, 24.95 s in the page):
1. Jets (not propeller aircraft); swept or delta wings; 1960s–70s silhouettes.
2. **No roundel, star, flag, tail code, number or any text at any frame.** If you can read or guess a marking, reject.
3. Motion throughout, no freeze, no morph, no objects appearing or vanishing, constant shape and count.
4. Physics and contact believable (scale vs. clouds, smooth bank, no teleporting).
5. Ultrarealistic live-action look (not CGI-cartoon, not painted); matches the grade of slots 8 and 10 after the `#e2e8ee` tint.
6. Subject clear of the reunion plate (y 290–720) and the caption pill (y 1344–1476), inside x 150–930.
7. The hard cut into it (22.5 s) and out of it (25.0 s) look like the other cuts (no jarring brightness jump).

## 6. Decision

- Replacement passes → swap (section 3) and log it in HANDOFF.md.
- No clean replacement before posting → ship as built (or `SHOT14_MODE = 'fallback'` if the planes are judged too risky): slot 9 shows only source 0.0–1.58 s at `rate: .6` where planes are tiny and roundels are not legible; keep the AI-label and "AI footage, not film footage" disclosure as is, and name the shot as a known limitation in the delivery note.
