# Perihelion Reel — Grok clip verification (13 Dec 2026)

Drive folder "Perihelion - Suraj sabse paas" (1RiApJThKh7dWLQpv372BUTQKlw_Udvb1).
12 clips downloaded to `clips/`, byte sizes match Drive exactly. Mid-frames in `qc-frames/`.
Publish target Sat 2 Jan 2027. Verification only — nothing built, posted or scheduled.

## Technical (ffprobe) — all 12 identical, as expected

H.264, 480×854 (9:16), 24 fps, 145 frames, 6.042 s. No deviations.

## Motion (pixel-diff, frames at 2.8 s vs 3.2 s, PSNR — lower = more motion)

All 12 move clearly; no static/frozen clip. Range 17.0–27.1 dB:
shot01 17.4 · shot02 21.4 · shot03 24.9 · shot05 24.9 · shot07 20.9 ·
shot09 17.0 · shot12 17.1 · shot14 17.6 · shot15 27.1 (slow ISS drift, still
clearly moving) · shot17 17.1 · shot20 17.2 · shot22 18.8.

## Eye-check (mid-frame t=3.0 s, vs brief shot intent)

| clip | intent | verdict |
|---|---|---|
| shot01 | Winter village path, low sun rays, man walking, cow beside | PASS — man with bowls on head, cow beside, sun rays through trees. No text. Hand on bowl edge, cow grounded. |
| shot02 | Earth full disc from space, slow push-in | PASS — Blue Marble disc (Americas), no text. |
| shot03 | Sun full disc (SDO), surface activity | PASS with known flag — teal false-colour as briefed; never claim true colour. No timestamp text. Minor: AI starburst flares at both limbs, acceptable. |
| shot05 | Pale winter sun through fog, lone tree | PASS — matches intent, no text. |
| shot07 | Tilted desk globe, lamp light, slow orbit | PASS — known flag cleared: no letters/labels anywhere on globe or meridian ring. Continents blank (Americas), simplified — never caption as exact map. |
| shot09 | Bondi Beach crowd, summer sun, waves | PASS — crowded beach, surf moving, no legible signs. |
| shot12 | Frost-covered path and fence, morning light | PASS — matches intent, no text. |
| shot14 | Low winter sun through bare trees, long shadows | PASS — matches intent, no text. |
| shot15 | Earth horizon from ISS cupola, slow drift | PASS — robotic arm + horizon + sun starburst; no legible labels. Minor: faint rectangular window reflection bottom-right, not text. |
| shot17 | Campfire at night by a lake, people silhouettes | PASS — fire, chairs, lake reflections; faces soft but plausible; no text. Generic Western-looking group, fine as mood shot. |
| shot20 | Tea stall, vendor serving, steam rising | PASS with known flag — monochrome kept (B&W 1985 photo); never claim current footage. Pouring action and hands plausible, no readable text. |
| shot22 | Loop echo: winter path again | PASS — same man/bowls/path as shot01, cow at left edge. No text. |

No legible text, logos or readable numbers in any clip. No physics/contact
violations spotted at mid-frame (feet/hooves grounded, hands gripping,
fire/water behaviour plausible).

## Re-roll list

**None. All 12 clips pass** — technical, motion and eye-check. Ready for build
when the session is assigned (publish 2 Jan 2027; keep g1 "Kal" only if
publishing 2 Jan, change to "Aaj" if it slips to 3 Jan).
