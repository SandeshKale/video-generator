# 2027 is a prime year — "Ek saal jise koi nahi baant sakta" (Hindi voice-over, English-free on-screen except numerals, 1 Jan 2027 slot)

Build-only. Nothing posted or scheduled. Facts and checks: `research/facts.md`, `research/verify.py`.

## Why this topic (and its honest limit)
New-year slot. The number 2027 is a real mathematical curiosity (a prime year; the twin of 2029). It is NOT luck or astrology; the reel says so (g11). It is a short, countable idea a viewer can check on a phone.

## Story gate (docs/STORYTELLING-GUIDE.md section 3 filter)
- Protagonist: the number 2027, drawn as 2027 cubes.
- Obstacle: it tries to hide in equal rows, the way last year (2025 = 45×45) formed a perfect square.
- Reversal: 2025 was the tidiest year possible; 2027 is the opposite, 45×45 plus two spare cubes that fit nowhere.
- Showable mechanism: cubes re-sort into n rows; the leftovers (vermilion) are the remainders.
- Honest ending: it is arithmetic, not fortune; the next such year is 2029 (twin), then a 10-year wait.
One-sentence test: *2027 tries every row size from 2 to 43 and always has cubes left over, so it is prime, and the next prime year, 2029, arrives only two years later.*

### But/Therefore beat sheet (connectors)
1. Hook: a year no number can divide evenly (g1).
2. BUT last year was a perfect 45×45 square; THEREFORE two cubes are left over this year (g2, g3).
3. THEREFORE try rows: 2→1 left, 3→2, 5→2, 7→4 (g4); BUT keep going 11…43, always leftovers (g5).
4. THEREFORE 14 tries, none work (g6); WHY stop at 45? 45×45 is already 2025 (g7).
5. THEREFORE 2027 is prime (g8). Open loop "when next?" closes in g9: 2017, 2029 (twin), 2039.
6. BUT the calendar year itself divides (365 = 5×73, begins Friday) (g10); honest close (g11); CTA (g12).
Open-loop ledger: "why do we stop at 45?" opened g6, closed g7; "when is the next one?" opened g8, closed g9.

## Style block (docs/LEMO-STYLE-INDEX.md, "numbers shown as shapes to scale")
- Slug: `bauhaus-shapes`. Why: every quantity is a shape drawn to scale (a cube is one unit; 2027 cubes literally are the year), no characters.
- Invariants kept: (1) shapes are amounts (area is count), (2) colour roles never change (teal = fits, vermilion = leftover/remainder, brass = the prime result), (3) a visible construction grid that draws first and retracts.
- Adapted: the style is flat Canvas2D; here the same shapes are matte clay cubes lit in Blender (Cycles) on warm paper, because the repo requires Blender-rendered, lit 3D worlds. Few words, large type; text is DOM at final resolution.
- Runner-up: `oscilloscope-math` (rejected: dark, no shapes-as-quantities).
- Palette (new for this repo): paper `#EDE4D0`, teal `#0E6E6B`, vermilion `#E4572E`, brass `#C9962A`, ink `#1B2733`. Type: Bricolage-free pair, Noto Sans Devanagari + Inter + DM Mono (vendored).

## Benchmark to beat (repo floor: docs/QUALITY-FLOOR.md)
Previous bar for number reels here = flat data animation (`reel-rbi-surplus-may`, Realism 6-7 for having no footage). This reel does three things that one did not: (1) a lit, camera-travelling Blender 3D world of 2027 real instanced cubes (the data object is physical), (2) a mechanism the viewer can verify by eye (rows and leftovers), (3) a two-year/ten-year timeline built as 3D pillars. New technique: per-frame vertex re-layout of one 2027-cube mesh as a pure function of t.

## Shot list (time | line | camera | object | label)
| t | Line | Camera | Object | Label (DOM, anchored to projected 3D points) |
|---|---|---|---|---|
| 0–3 | g1 | low push-in over a 45×45 teal square + 2 vermilion cubes | 2027 cubes | "2027", "1 जनवरी 2027" |
| 3–10 | g2–g3 | pull-back to top view; the square is tinted to show 2025 | the square | "2025 = 45×45", "+2" |
| 10–19 | g4 | cubes re-sort into 2, 3, 5, 7 rows; whip along each strip to the short last column | strips | "2 पंक्तियाँ → बचा 1" … ledger |
| 19–27 | g5–g6 | rapid sweep of 11…43; ledger fills to 14/14 | strips | ledger "14 में से 14 फ़ेल" |
| 27–34 | g7–g8 | cubes reform the 45×45 square (ghost grid), then pull into one long brass line to the horizon | line | "45×45 = 2025", "सिर्फ़ 1 × 2027" |
| 34–46 | g9 | glide along a number line of pillars | pillars 2017, 2027, 2029, 2039 | gaps "10", "2 (जुड़वाँ)", "10" |
| 46–53 | g10–g11 | calendar block: 73 columns × 5 rows of day cubes | 365 cubes | "365 = 5 × 73", "शुक्रवार" |
| 53–60 | g12 | the square settles; end card (DOM) over it | square | nerdlogic ring, LIKE/SHARE/SUBSCRIBE |

## Asset families (≥5): Blender Cycles 3D (cubes, pillars, calendar), construction-grid line art (Blender curves), DOM numerals/labels at final res, caption rig (plain), cloned Hindi voice (OmniVoice), earshot-composed score + SFX, nerdlogic brand end card. No footage, no people, no stills.

## Audio brief
Score: one continuous bed (soft marimba/pluck, 96 BPM) ducked under voice; a click/tick for each remainder reveal, a bright chord on "अभाज्य", a soft pitched pair on the twin primes; no music louder than the voice (target voice-over-bed median ≥ 15 dB, min ≥ 10 dB per memory contradiction "clearly audible bed"). Sources: code-made SFX (earshot bank); no Openverse files used.

## Delivery notes
Not auditioned by ear (no playback here); earshot is the voice/mix gate (user ruling 23 Dec).
