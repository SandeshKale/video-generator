# Eetha / Vithabai — clip verification (13 Dec 2026)

Verified for build Tue 15 Dec 2026. Clips downloaded from Drive folder "Eetha - Vithabai" (1Cf-Bd1guPsd_XOAfN1tmeprDZ0mG_aHy) to `clips/`; byte sizes match Drive exactly. Mid-frames in `qc-frames/shotNN-mid.jpg`.

## Technical — all 12 PASS

Every clip: H.264, 480×854 (9:16), 24 fps, 6.04 s. AAC audio track present on all (standard Grok — drop at assembly). No deviations.

## Motion — all 12 PASS (hard gate)

Pixel-diff (mean luma difference, frames at 2.0 s vs 2.4 s), all > 0:
shot01 25.45 · shot02 20.31 · shot03 22.96 · shot05 19.77 · shot07 28.11 · shot09 25.84 · shot12 26.98 · shot14 23.09 · shot15 7.12 (slow Himalaya drift, still clearly moving) · shot17 30.41 · shot20 22.60 · shot22 34.13. No static/frozen clips.

## Eye-check (mid-frame, t=3.0 s)

| Clip | Shot intent | Verdict | Notes |
|---|---|---|---|
| eetha-shot01 | Hook: Lavani dancers, nauvari, stage | PASS | Three dancers, cloth overhead, hands gripping, feet grounded on stage. Mic stand bottom-left. No text/logos. Generic performers. |
| eetha-shot02 | Pandharpur temple gateway + devotees | **FLAG — re-roll advised** | Garbled pseudo-Devanagari inscription over the arch and lettering on the left wall are prominent mid-frame (larger/clearer than the tiny inscription in the still). Not cleanly readable, but clearly AI lettering on screen for 2.5 s. Shiva painting on wall. Devotees seated in foreground fine. |
| eetha-shot03 | Bullock cart, troupe journey | PASS | Cart moving on dirt track, dust at hooves, reins in driver's hands. Driver reads as an adult woman (AI aged the still's girl) — sensitivity-safe, nobody presented as young Vithabai. Blue-painted horns plausible. No text. |
| eetha-shot05 | Dholki player, white kurta/topi | PASS | Hands at drum head, strap over shoulder, crowd behind. No text/logos. |
| eetha-shot07 | Lavani dancer close, turn to camera | PASS | Red saree, jewellery, mudra hands plausible. Generic performer, not identifiable as Vithabai/Shraddha. No text. |
| eetha-shot09 | Ghungroo feet mid-step, dust | PASS | Feet grounded on wooden planks with contact shadow, bells clear. No text. |
| eetha-shot12 | Yatra crowd, tanpura, riverbank | PASS | Tanpura held overhead, hands gripping neck, faces upturned. No legible text. |
| eetha-shot14 | 1950s studio gate, camera, empty chair | PASS | Vintage camera on tripod, director's chair, period cars blurred behind gate. No readable plates/text/logos. |
| eetha-shot15 | Snow Himalaya dawn (mood only) | PASS | Golden dawn on snow peak, no people/text. Never caption as 1962 location. |
| eetha-shot17 | Village Tamasha stage at night | PASS | Dancer centre stage, musicians seated, crowd from behind, string bulbs, marigold garlands. Feet on platform. No text. |
| eetha-shot20 | Two friends at chai stall, phone | PASS | Phone back to camera, screen not visible. Chai glasses/biscuits on table. No legible text/logos. |
| eetha-shot22 | Loop echo: Lavani dancers | PASS | Same staging as shot01, cloth overhead, joyful. No text/logos. |

## Re-roll list

- **eetha-shot02 only** — re-roll with the temple wall plain / inscription removed ("plain stone wall, absolutely no writing, letters or symbols anywhere"). Everything else is build-ready. If the re-roll does not land before the 15 Dec build, the fallback is to use shot02 as-is (lettering is garbled, not readable words) or shorten its window — builder's call, flag carried into the brief.

## Sensitivity check

All performers generic; nobody identifiable as Vithabai or Shraddha Kapoor. Shot03 has no child. Shot15 is landscape mood only. No Maatrubhumi/Nana Patekar content anywhere in the clips.
