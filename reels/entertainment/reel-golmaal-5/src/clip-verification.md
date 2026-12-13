# Golmaal 5 — Grok clip verification (13 Dec 2026)

Verification only. Clips downloaded from Drive folder "Golmaal 5" (1oXcZ3naR0VOkz9zRYs4NJx9QJVzhW51Y) to `clips/`; byte sizes match Drive listing exactly. Frames in `qc-frames/` (early 0.5 s, mid 3.0 s, late 5.5 s + contact sheets).

## Specs — all 12 identical, as expected

H.264, 480×854 (9:16), 24 fps, 145 frames, 6.042 s, AAC audio track (drop at assembly). No deviations.

## Motion — all pass the hard gate

Pixel-diff, frames at 2.8 s vs 3.2 s (mean absolute greyscale difference / % pixels changed >10):

| clip | mean abs diff | changed px |
|---|---|---|
| shot01 | 51.33 | 78.1% |
| shot02 | 10.07 | 21.8% |
| shot03 | 50.21 | 79.1% |
| shot05 | 47.14 | 78.4% |
| shot07 | 36.10 | 65.8% |
| shot09 | 23.93 | 60.1% |
| shot12 | 20.87 | 46.7% |
| shot14 | 29.91 | 57.3% |
| shot15 | 22.78 | 46.8% |
| shot17 | 44.98 | 71.9% |
| shot20 | 31.99 | 53.0% |
| shot22 | 55.42 | 80.0% |

No static/frozen clip. Shot02 (cinema projector beam) is the weakest motion but still clearly moving (beam + dust drift).

## Eye-check per clip (early/mid/late frames vs brief shot intent)

- **shot01 gang on bike — PASS, minor flag.** Five friends piled on one red bike, laughing/waving, street chaos; matches hook intent. No actor likeness, blank number plate, generic wing emblem on tank (no wordmark). Flag: in the late frame (~5.5 s) background shop signboards show semi-legible gibberish Devanagari-like glyphs (not a real brand/word). Assembly should use an early ~2.5 s window, before the signs sharpen.
- **shot02 old cinema — PASS.** Nostalgic hall, projector beam, empty red seats; matches intent. No text/logos. Slowest motion of the set, still passes.
- **shot03 mansion slapstick — PASS.** Man tumbles onto sofa, gang pointing/laughing, snacks/cards spilled; matches intent. Contact/physics plausible for slapstick. No text.
- **shot05 car chaos — PASS.** Known flag confirmed and acceptable: blue car starts tilted/airborne coming off the slope (Rohit Shetty-style comic stunt, matches "tilted car" intent), lands and drives grounded with dust and contact shadows by mid/late frames. Both plates blank, no logos, no legible text.
- **shot07 homecoming hug — PASS.** Suitcase arrival at doorway, group rushes in and hugs; matches "Sharman wapas" intent (generic people incl. two women — never caption as the actual cast). No text.
- **shot09 villain entrance — PASS as placeholder.** Bald man in black suit + sunglasses, smirk, walks down mansion steps toward camera. Stays generic — no identifiable Akshay Kumar likeness, no text/logos. Per brief it remains a PLACEHOLDER: must not be presented as Akshay's real look; replace/re-roll from a trailer-frame reference after the 18 Dec trailer if the real look differs.
- **shot12 three Laxman — PASS.** Three men in near-identical shirts pointing at each other, confused; exactly the intent. No text.
- **shot14 bungalow — PASS.** Grand old bungalow, golden hour, vintage green car, slow push-in. Plate tiny/illegible, no text.
- **shot15 jeep road trip — PASS.** Open jeep, misty tea hills, friends laughing/waving. Known T-shirt-print flag does not materialise — plain olive tee, no print. Rear plate panel blank white, no numbers/text.
- **shot17 dinner chaos — PASS.** Cake-on-face slapstick at a messy dinner table, ensemble laughing; matches intent. No text.
- **shot20 cinema audience — PASS.** Audience laughing with popcorn; screen is a blank glow at top of frame (known flag, harmless — no text/logo on screen or tubs).
- **shot22 loop echo — PASS, minor flag.** Same gang/bike as shot01, wider street shot, waving; good loop echo. Background shop signs small/illegible gibberish at this distance; prefer early/mid window at assembly.

## Re-roll list

**None required.** All 12 clips pass specs, motion and eye-check.

Assembly notes only:
1. Shot09 stays a placeholder until the 18 Dec trailer — re-roll from trailer frame then if the look differs; never caption as Akshay Kumar's actual look.
2. Shot01/shot22: pick the 2.5 s window from the early/mid part of the clip so background signboard glyphs stay soft.
3. Drop the AAC track on every clip at assembly (standard).
