# Reel — "Ball kyon mudti hai?" (IPL 2027 swing + dew physics) — May sports slot

**Two-sentence line:** A cricket ball has two different sides, so air lets go of it at different points and it curves; at high speed or when one side is scuffed the curve flips, and dew on IPL nights wets the ball and changes the game. (May 2027: IPL final reported for 30 May.)

## Why this slot (calendar inspection, 24 Dec 2026)
- Remote branches claimed: Dunesday, Azad (Feb), Quadrantids (Jan), perihelion, RBI surplus (**May finance**), Eid/Holi, Akshaya gold (April), Kumble perfect 10 (cricket history), Bumrah (parked, Dec).
- No branch is a **May sports** slot. IPL 2027 window reported 27 Mar–30 May, final reported 30 May (Outlook India / CricTracker, Dec 2026; venue TBC; full fixtures not yet released). French Open and the FA Cup final (22 May) are alternatives; IPL has the strongest Indian audience and a physics story that does not need match footage.
- Claimed slot: **May 2027 · sports · IPL final week ("30 May")**. Branch `claude/reel-may-sports-ipl-swing`.

## Facts ledger (tiers)
| Claim | Tier | Source |
|---|---|---|
| IPL 2027 runs 27 Mar–30 May, final 30 May; venue TBC | B reported | outlookindia.com, crictracker.com (Dec 2026) |
| Swing: boundary layer on seam side is tripped turbulent, separates later; asymmetric separation → side force | A | Cambridge "review and reassessment of the aerodynamics of cricket ball swing" (2024/26); Cambridge repository; physicsworld |
| Reverse swing at higher speeds, about 85 mph (~137 km/h) for a new ball; lower if one side is rougher | A/B (sources differ) | same review; ESPNcricinfo "truth conventional reverse contrast swing" |
| Dew wets ball, harder to grip, helps skid onto bat; IPL allows one ball change in 2nd innings after 10th over | B | ESPNcricinfo (2025), mykhel (2026) |
| Wisden: 2nd-innings post-11-over strike rate lower than 1st since 2023 — fear of dew > its effect | B (single outlet) | wisden.com — NOT voiced as fact; kept in caption comment as caveat |
Not claimed: any match/player result, any real bowler's action, any speed for a named bowler.

## Physics notes (what the picture must obey)
- Conventional swing: the seam trips the boundary layer on its side to turbulent, so it separates later; the smooth side separates earlier. The wake is deflected toward the smooth side, so the reaction force pushes the ball toward the **seam side** (the ball swings the way the seam points). Drawn: later separation on the top (seam) side, wake bent down, push arrow up. Lateral offset grows with distance; speed only declines.
- Reverse swing: opposite direction; the trajectory flips. Labelled "~137 km/h (sources differ)".
- Picture is **an illustrative simulation**, labelled on screen: no match footage.

## Benchmark to beat (block required by CLAUDE.md)
Previous cricket-physics reel (`reel-bumrah-ball`) = real stock photos + overlays. This reel: (1) a deterministic **potential-flow streamline engine** with particles riding flow lines and a wake that moves with separation angle; (2) a rotating ball with real seam geometry and a **rough/smooth hemisphere** teaching object; (3) a speed gauge that crosses the reverse-swing threshold and flips the live trajectory; (4) dew as a particle system wetting the ball.

## Style (Lemo record)
`precise-mechanism` (runner-up `data-physical`): night-stadium navy `#070b16`, floodlight cream, ball red, dew cyan = water, amber = seam/rough side, periwinkle = smooth side. Teko 700 + Mukta + JetBrains Mono. Own identity: not navy-green-gold of Dunesday/azad saffron.

## Asset families (≥5): (1) Canvas2D flow/particle engine, (2) rotating-ball 2D 3D-ish render with seam, (3) data objects (speed gauge, 20-over bar, calendar), (4) kinetic type + cards, (5) synth score + SFX arrangement bed, (6) cloned voice, (7) brand end card (logo). **No stock/AI footage exists for this reel — see "Blockers".**

## Storytelling (But/Therefore) + open loops
1. Hook (0–3 s): same ball, same bowler, why does it curve? (open loop: *what is on its two sides?*)
2. Therefore: two sides: smooth vs rough (+ seam) → air separates at different points → push.
3. But: go fast (≈137 km/h) or scuff one side → curve flips (reverse swing).
4. But: IPL nights bring dew → wet ball → slips → rule: ball change after 10th over (2nd innings).
5. Loop close: IPL final reported 30 May — watch which side they polish. CTA: like/share/subscribe, nerdlogic.co. Last line of hook is re-answered in the last scene (loop).

## Shot list (all rendered as Canvas2D "simulation", 11 scenes, one per voice group)
g1 top-view pitch + curving ball, "सीधी? या मुड़ी?" | g2 big ball, two hemispheres, labels | g3 streamlines, separation angles | g4 push arrow + inset trajectory | g5 speed gauge to 137 km/h, trajectory flips | g5b rough-side flow + reverse trajectory | g6 dew drops on ball | g6b 20-over bar with 10th over marker + ball swap | g7 30 MAY calendar (reported) | g7b ball with polished/scuffed sides | end card.

## Blockers / honesty
- **No video clips**: user's rule "ultrarealistic video only" cannot be met by a Canvas2D simulation. Exact re-roll prompts in `qa/reroll-prompts.md`; the build is a clearly marked proxy (strap + corner tag "ILLUSTRATIVE SIMULATION · NOT MATCH FOOTAGE"). Realism will be scored accordingly.
- Venue and fixtures TBC; voice/mix are earshot-measured, not heard by a person.
