# Scorecard — reel-makar-sankranti ("Makar Sankranti is 15 Jan, not 14 Jan")

Final file: `reel.mp4` — 60.00 s, 1080×1920, 30 fps, H.264 (CRF 18), AAC stereo, −14.0 LUFS, −1.2 dBTP, 24.5 MB.
Nothing has been posted. Voice and Mix were **not auditioned** (no audio playback in this environment); they are scored from measurements only.

## Review history
1. Review 1 (render 1): Hook 8 · Story 6 · Motion 7 · Voice 6 · Mix 7 · Polish 6 · Realism 6 → not shippable. Fixed: zodiac-wheel geometry/labels, "औसत" wording, "उत्तरायण शुरू" label, 0h0m counter, AI-artifact kite-boy clip (swapped for lantern clip), caveat/window overlap, folk claim, light-sweep strength, new 14/15-drift note.
2. Review 2 (render 2, fresh reviewer): Hook 8 · Story 6 · Motion 8 · Voice 7 · Mix 7 · Polish 7 · Realism 6 → not shippable. Blockers B1 (voiced "सरकारी छुट्टी 14" unverified), B2 (drift note on screen < 1 s, unreadable). Fixed afterwards (render 3, this file): note starts at 36.8 s, 34 px, 2 lines, held to the scene end (~2.3 s); "21:05" → "21:06–21:14"; stamp now "छुट्टी-सूची में 14"; "1 घंटा"; larger AI tag on end card; send icon moved off the face; ghat clip eyebrow now "गणना: दिल्ली".
3. Render 3 was **not** independently re-reviewed after the last fixes. The scores below are my own estimate from review 2 plus a frame check of the fixed scenes (0.3, 20.2, 37, 48.3, 53, 58 s).

## Scores (7 axes) — after the last fixes
| Axis | Score | Basis |
|---|---|---|
| Hook | 8 | Frame 0 composed (title, 14/15 tiles, caption); voice at 0.0 s; "15 को है" lands ~1.9–2.5 s, strike + circle by 2.6 s. |
| Story | 7 (est.) | Clear sunset-then-entry logic; 24° drift now tied to the date creeping later (≈20 min/yr, ≈70 yr/day) and readable, but only on screen ~2 s and not spoken; day-length scenes remain a side-tangent. |
| Motion | 8 | Longest near-static stretch 0.4 s (review 2); change-cadence 0 stretches over 2 s (longest gap 1.25 s). |
| Voice (proxy) | 7 | Cloned voice, speaker similarity 0.96–0.98, no internal pause > 0.46 s, Whisper coverage 0.93–1.03. Not heard; "इकतीस"/"छोटा"/"उन्नीस" flagged by the recogniser. |
| Mix (proxy) | 7 | −14.0 LUFS, −1.2 dBTP, voice over music+SFX median 22.4 dB, p10 19.8, min 13.7 (meets ≥19/≥13). Earshot: launch-grade, 0 critical, 1 major (salient-hit density 1.88/s vs ≤1.66), realness 0.62 (minor). Lowering SFX gain (FX .10) did not change the metrics, so the committed mix is FX .15. |
| Polish | 7 (est.) | Consistent "Panchang Patra" system, clean wipes; secondary micro-text (ribbon ticks, source line, recap rows, caveat) is still small at 360 px width. |
| Realism / honesty | 7 (est.) | Clips disclosed (caption + larger on-screen tag); broken-axis bars labelled; "≈", "औसत" labels; spread 21:06–21:14 shown. Held back by B1 below. |

**Axes below 8: Story, Voice, Mix, Polish, Realism.** Voice and Mix cannot reach a proven 8 without a human listen.

## Verdict: NOT shippable yet — blockers
1. **B1 — voiced claim "सरकारी छुट्टी चौदह" (g2, ~11.8–12.9 s) is unverified.** The DoPT 2027 O.M. (16 Jul 2026) has 17 gazetted + 32 restricted holidays; Makar Sankranti is probably only a *restricted* holiday, if listed. The DoPT host/mirrors were blocked from the build sandbox. The audio cannot be edited without regenerating the g2 take (which re-times everything after it). Decision for the creator: verify on 13 Jan against the DoPT annexure; if restricted, regenerate g2 with "छुट्टी-सूची में चौदह" (or drop the clause), re-time, re-render. The brief itself mandated the "sarkari chhutti 14" wording, so this was not changed unilaterally.
2. **Native-speaker listen** for the voice (pronunciation of इकतीस, छोटा, उन्नीस, लोहड़ी, नर्डलॉजिक) and the mix (music audibility on a phone).
3. **13 Jan re-checks:** Sun's Makara entry time and that it is still after Delhi sunset (~17:45); the DoPT list entry.

## Gates
- Cadence: `change-cadence` 0 stretches > 2 s. `overlay-lint`: 62 findings, all within 0.45 s of scene-cut wipes (deliberate); no content/caption collisions.
- Layout: content inside x 150–918, caption band y ≈1375–1520, bottom 20 % clear; caveat plate clear of the couple window.
- End card: roundel + @nerdlogic.co + LIKE/SHARE/SUBSCRIBE + recap card held ~10 s, AI tag.
- Clips: all 12 move on the final MP4; no physics/contact artifacts found by review 2 (kite-boy clip replaced).
- Devanagari: no tofu / broken matras on delivered frames (reviews 1 and 2); "1 घंटे" fixed to "1 घंटा".
- Facts: 17:45 sunset, ≈21:10 entry (sources 21:06–21:14), 10h19m → 10h31m (+12 min, ≈30 s/day avg), 24° ≈ 24 days, ≈1° per 72 years; own PyEphem figures in `research/`; ≈20 min/yr drift computed (sidereal 365.2564 d − Gregorian 365.2425 d). My own sidereal calc gives ≈20:56 (panchang sources are later); all after sunset.
- Known headroom: g9 speaking rate 3.9 w/s (fast); calendar clip slow (camera-only); scene 10 packs 4 cuts into ~5 s; salient-hit density.
