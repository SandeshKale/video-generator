# Clip gates — 12 AI video clips (Grok Imagine, 480x854, 24 fps, 6.04 s, audio dropped)

Checked on contact sheets (5 frames per clip at 240 px, then 3 frames of the people/vehicle shots at 360 px) and by frame-difference (motion throughout: every clip has a 0.5 s mean difference ≥ 1.9 on a 0–255 scale; slowest are shot01, shot09, shot12, shot22, all with a steady push-in or drift, none frozen). Converted to VP9 WebM 768x1366 in `site/clips/`.

| Shot | Content | Motion | Physics / contact | Realism / text | Verdict and use |
|---|---|---|---|---|---|
| 01 | man (back view) on a flat rooftop pointing at a small red dot, water tank, village lights | slow push-in (diff 3.0) | feet on the floor, arm steady, parapet, tank and wires keep their shape | red dot stays star-small with a little bloom; no text | PASS, hook (0–3 s window) |
| 02 | telescope silhouettes at dusk, push-in | diff 14 | tripod legs and mount stay rigid; a second scope at right | faint, unreadable lettering on the tube at the start: cropped at conversion (x 40–480, y 72–854) and the page must keep it unreadable at 1:1 (ink patch if needed) | PASS-CROP |
| 03 | Mars surface, rocks, hills, butterscotch sky | diff 11 (forward drift) | rocks keep their size and shadows; no floating | no text; reads as a rover-camera view | PASS (Mars-end inset) |
| 05 | green field, golden horizon, drifting clouds | diff 10 | clouds drift, field stable | no text, no people | PASS |
| 07 | motorcycle riding away on a dark village road, headlamp, dust plume | diff 7.4 | wheels on the road, dust trails behind the bike, bike keeps a constant size, no wheel slip visible | plate dark and unreadable, no signs | PASS |
| 09 | Milky Way over a tree silhouette, slow upward drift | diff 2.8 | stars steady, tree fixed | no text; tree resembles a eucalyptus (not specifically Indian, harmless) | PASS |
| 12 | telescope view of the Mars disk, slowly rotating | diff 3.3 (rotation) | disk rotates with features, polar cap stays at the pole | looks like a large space-telescope picture, not what a small backyard scope shows at 13.8 arcsec: label it "दूरबीन से (प्रतीकात्मक) · AI वीडियो" | PASS with label |
| 14 | family on a rooftop at dusk, tiny red dot in the sky | diff 6.3 | seated people in contact with the roof, arms rest naturally | the red dot stays tiny; at 5.8 s a child's hand holds a phone at the right edge, so use the window 0–5 s | PASS-TRIM |
| 15 | star field, Milky Way, a bright point over a red rock hill | diff 6.9 | the hill is fixed, the point rises slowly with the push-in | the hill resembles Uluru (not Indian): keep the frame on the sky/point; the point looks yellow-orange (fine for Mars) | PASS-CROP |
| 17 | Mars rover, push-in | diff 21 | wheels sit on the soil | **identity drift:** the first frames show a Curiosity-like rover, by 3 s it turns into a tidier rover with different wheels: use 0.0–2.6 s only; label "रोवर: प्रतीकात्मक · मंगलयान ऑर्बिटर था" | PASS-TRIM |
| 20 | two friends with chai on a rooftop, one holds a phone | diff 22 | seated, glasses held naturally, phone back toward the camera (screen not shown) | hands slightly smoothed but plausible; no readable text | PASS (use 0–4.5 s) |
| 22 | loop echo of shot 01 (push-in then pull-back) | diff 4.1 | same as 01 | red dot star-small | PASS, end card background |

**No re-rolls owed.** Standing labels: every clip is AI-generated video and is tagged "AI वीडियो" on screen where it fills the slit, and in the caption. The red dot in all sky clips stays star-small; shot 12 is the only disk, and it is a telescope view.

Open item for the final QA pass: check the frames of 02 (tube lettering) and 17 (rover identity) on the delivered MP4 at 1:1 and at phone size.

## Correction after the semantic QC (23 Dec 2026) — see `qa/semantic-qc.md`
- **shot22 was wrongly noted "red dot star-small"**: in the used window a second red light grows to ~5x star size. It is replaced by shot01 (ping-pong) behind the end card.
- **shot17** (rover) morphs and imitates NASA Curiosity: not used in the film; scene 8 is an orbit diagram.
- **shot20** (selfie): the hand and phone smear at clip 3.4–4.7 s: only clip 0.3–3.3 s is shown (forward then reversed). A re-roll would be cleaner (prompt in `qa/reroll-prompts.md`).
