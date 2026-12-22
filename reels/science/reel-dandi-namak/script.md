# Dandi namak — "A pinch of salt." (Hindi voice-over, English on screen, nerdlogic.co)

Publish target: 12 Mar 2027 (97th anniversary of the march's start). Build-only: nothing is posted.
Story in two sentences: a 60-year-old walked 24 days to the sea because the British law made it a crime for ordinary Indians to make salt, so he picked up salt on the shore and the law was broken in front of everyone; the law was not repealed at once, but the world had seen that an unjust law can be refused without violence.

## Why this reel / style record
- Opuscar style: `map-explainer` (route map that grows with a day counter), with `vintage-collage` paper cards; runner-up `teardown`. Invariants kept: one map through-line (the day strip + route), flat paper cards, one accent per meaning. Adapted: footage-first (Grok clips) with paper cards instead of a pure map.
- Look ("Khadi & Salt"): khadi paper `#EFE4CB` cards with ink `#1D1712`, brick red = the law / the ban, sea teal = nature, gold = Gandhi / the pinch, salt white for headlines. Fraunces 900 + Special Elite (typewriter, like 1930 documents) + Inter 800. Plain captions (no box), 42 px.
- Through-line: the **day strip** (top, 24 ticks) fills during the walk and shows DAY n / 24; 78 dots; route odometer; 60,000-square grid.
- New technique this reel: a **schematic route drawn by `t` with a km odometer and the day strip tied to it**, plus a deterministic falling-salt pile on canvas.
- Asset families used (7): Grok AI-animated video clips (10 of 12), DOM paper-card data objects (stamps, ledger, quote card), SVG route map, canvas salt-pile particles, tabler icons, film dust overlay (real-footage texture), kinetic type + synth score/SFX + cloned voice.
- Benchmark to beat (Basant/Guru): that reel's weak points were Motion 7 (push-ins on stills), a dark navy panel look and boxed captions. This reel: every scene carries a different bespoke object, plain captions, a through-line strip, and a swappable slot system for the owed re-rolls.

## Facts ledger (verified from Wikipedia = tier B; no tier-A page could be read in this environment)
| Claim in the reel | Source / tier | Note |
|---|---|---|
| Start 12 Mar 1930 from Sabarmati Ashram, arrival at Dandi 5 Apr, salt law broken 6 Apr morning | Wikipedia "Salt March" (B) | "24 days" = 12 Mar to 5 Apr |
| Gandhi was **60** | born 2 Oct 1869 (Wikipedia) | the brief's "61" was wrong |
| 78 companions set out with him | Wikipedia (B) | a route table lists 79 incl. Gandhi |
| About 385 km | Wikipedia body text (B); lead says 387 km / 240 mi | said "about 385"; never exact |
| 4 districts, 48 villages | Wikipedia (B) | tape on the map |
| Salt Act 1882: government monopoly, making/selling salt illegal; salt taxed | Wikipedia "Salt March", "History of the salt tax in British India" (B) | 1930 tax rate NOT claimed |
| Quote "most iniquitous of all from the poor man's standpoint", letter to Irwin 2 Mar 1930 | Wikipedia (B) | shown verbatim, attributed |
| "Over 60,000 jailed" | Wikipedia (B) only | on screen as REPORTED, Tier B |
| Gandhi-Irwin Pact Mar 1931: people near the coast may collect/make salt; law not repealed | Wikipedia (B) | pact date 5 Mar 1931 |
| Not claimed: crowd sizes, "78 reached Dandi", the 1930 tax rate, % of price, Karadi arrest, Dharasana |  | disagreement/unverified |

Open before posting: read PIB / Gandhi Heritage Portal / Britannica first-hand (blocked here) and confirm 78 vs 79, the distance wording, the 60,000 figure.

## Shot list (12 Grok clips in Drive folder `1JJLjbJiJZq9EoAUTXE5nTAQyus2AE6lw`; 480×854, 24 fps, 6.04 s, audio dropped)
| Group | Clip | Use |
|---|---|---|
| g1 hook | s01 archival Gandhi walk | AI-animated from a historic photo; labelled; first ~4 s only (face close-up not used) |
| g2 | s02 Sabarmati Ashram | real-place stand-in; 78 dots, postmark |
| g3 | s04 dusty road | under the route map. **Slot s05 (owed re-roll)** sits at g3 +3.0 s when enabled |
| g4 | s09 salt market | Salt Act ledger |
| g5 | s07 village woman with basket | the quote card |
| g6 | s06 salt pans | falling-salt pile |
| g7 | s11 Arabian Sea coast | 5 / 6 April stamps. A generic coast: not Dandi (disclosed) |
| g8 | s09 (flip, other part) + **slot s10 (owed re-roll)** at g8 +2.0 s when enabled | 60,000 grid |
| g9 | s12 white salt flat | what changed / what did not |
| g10 | s08 spinning wheel | "no weapons, one pinch" |
| g11 | s03 salt crystals (dimmed) | end card |

### OWED re-rolls (not done; not claimed)
- **s05** (bare feet on the path): the delivered clip is a pale foot with a warped ankle in a European bluebell forest. Not used.
- **s10** (crowd on the beach): the delivered clip is a B/W crowd with a tightrope walker and a floating band. Not used.
- The re-roll prompts are in the Drive folder (`REROLL-20dec.md`). **To swap them in:** save the new clips as `src/s05.mp4` / `src/s10.mp4` (replace), delete `site/v/s05.webm` / `s10.webm`, run `bash tools/prep_clips.sh` (add 05 and 10 to the list), set `OWED = {s05: true, s10: true}` in `site/index.html`, re-render the affected slices (g3 and g8), re-splice, re-measure, re-review.
- Until then g3 and g8 use other clips, so the cut is complete without them.

## Audio brief
Warm drone + tabla-free hand-drum pulse (a walking tempo, 72 BPM = steps), a low "sea" noise bed that rises at g7, a stamp thud on each slam, a soft coin tick on counters; hole before the 6 April line. Voice ducked 1.2-4.5 kHz carve, −14 LUFS.
