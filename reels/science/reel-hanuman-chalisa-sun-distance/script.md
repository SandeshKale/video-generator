# Hanuman Chalisa Sun distance — "सूरज कितना दूर है?" (Shastra ya Science, 60 s, Hindi VO, nerdlogic.co)

Folder: `reels/science/reel-hanuman-chalisa-sun-distance/`. One scale question + one verified calculation, simple Hindi for a 10th-pass village audience.

## Stage 1 — Refined script (pace gate PASSED before any voice work)
- Spoken words: **164** (the brief's "173" counted dashes and symbols). At 3.18 w/s = 51.6 s voiced + 7.2 s designed gaps = **58.8 s** (budget 60 s). Voice is never sped up (OmniVoice speed 1.0); if the measured takes run long, the **designed gaps** are tightened (`pause_after`), then words are cut, never tempo.
- Text lives in `script.json` (B = spoken Devanagari with numbers spelled; cap = caption text, identical). Ten breath groups g1..g10, 1–2 sentences each.
- The honesty line is kept in g9, verbatim in meaning: "एक सच, जोजन की लंबाई हर ग्रंथ में एक नहीं, इसलिए कुछ लोग इसे संयोग कहते हैं।" It is also on screen as a chip. Never claims NASA confirmed anything.

## Fact ledger (read 5 Dec 2026 by the brief; tiers: A = primary/standards body, B = reported/popular reading)
| Claim | Tier | Note |
|---|---|---|
| Chaupai 18, "जुग सहस्र जोजन पर भानू, लील्यो ताहि मधुर फल जानू" (Tulsidas c.1532–1623, Awadhi) | A | text of the Chalisa |
| yug = 12,000, sahasra = 1,000, 1 yojan = 8 miles in the popular calculation | **B** | yojan varies by text (3.5–15 km); yug is a unit of time. Shown as "the popular calculation" |
| 12,000 × 1,000 × 8 = 96,000,000 mi = 154,496,640 km ≈ 15.4 crore km | derived | arithmetic checked: 96e6 × 1.609344 = 154,497,024 km; with 1.60934 = 154,496,640 ✔ |
| 1 AU = 149,597,870.7 km (IAU 2012) | A | difference (154.4966 − 149.5979) / 149.5979 = **+3.27 %** |
| Sun diameter 1,392,700 km (≈109 Earths); volume ≈ 1.3 million Earths | A | NASA fact sheet values |
| Chalisa is ~400 years old (late 16th c.) | B | say "चार सौ साल", never 500 |
Not claimed: "the verse encodes the distance" is a popular modern **reading**, not scholarly consensus (said on screen).

## Stage 2 — Visual strategy
### Style record (Lemo index)
- **Style:** `flat-space-explainer` (Scale Zoom Explainer). **Why:** the whole reel is one scale question (a distance, a ratio, a size), and the style's grammar is "true scale inside each frame, readout from the same numbers". **Runner-up:** `bauhaus-shapes`.
- **Invariants kept:** flat opaque shapes with one shade step; sun-yellow = "look here" only; every on-screen quantity is computed from the same numbers that draw it (bar lengths 15.4 : 14.96, 109 dots across the Sun's diameter, 520 dots stand for 13 lakh and are labelled).
- **Adapted:** Devanagari type (Mukta 800), subtitles in Devanagari bottom-centre (the reel's own caption rule, 46 px, no plate), no Chinese line; the "guide" is only the yellow sight-line/ring (no character; no cartoon people).
- **Our rules win:** 1080×1920, safe zones (content y 150–1270, captions 1342–1470, x 150–918), AI clips labelled, no NASA logo.
### Hero / b-roll = Grok Imagine clips (provided separately), overlays = deterministic (this repo)
| # | Voice group | Time (target) | Hero clip (no text in the prompt) | Deterministic overlay | Asset families |
|---|---|---|---|---|---|
| 1 | g1 hook | 0–3.6 | giant blazing Sun, camera pulls back to tiny Earth, a child's hand reaching | headline "सूरज 15 करोड़ km दूर है!", Sun pull-back (flat fallback) | AI video, kinetic type |
| 2 | g2 stakes | to ~13 | glowing palm-leaf manuscript dissolving into an observatory dome | "चौपाई 18" card, "400 साल" chip | AI video, bespoke DOM |
| 3 | g3 verse | to ~21 | (none: verse is the picture) child leaps? kept for g4 | verse revealed word by word | kinetic type |
| 4 | g4 leap | to ~27 | small joyful child leaping toward a huge red rising Sun over green hills, golden light | dotted sight line + "सूरज = मीठा फल" | AI video, flat shapes |
| 5 | g5 units | to ~35 | glowing road from Earth into space with distance markers | chips drop on their words: जुग = 12,000 · सहस्र = 1,000 · 1 जोजन = 8 मील | AI video, UI chips |
| 6 | g6 calc | to ~44 | same road, camera zooms out toward the Sun | formula builds: 12,000 × 1,000 × 8 → 9.6 करोड़ मील → ≈15.4 करोड़ km stamp | kinetic type, numeric |
| 7 | g7 modern | to ~52 | Earth and Sun with a glowing measuring line | two bars to scale (15.4 / 14.96), coral gap ruler, "फ़र्क: सिर्फ़ ~3%" | data object (to-scale) |
| 8 | g8 size | to ~58 | 109 small Earths along the Sun's diameter | 109 dots across the disc, then 520 dots fill it ("13 लाख") | data object, flat shapes |
| 9 | g9 payoff | to ~64 | Sun rising over an Indian village at dawn | "15 करोड़ km · 400 साल पुरानी चौपाई" + the honesty chip | AI video, type |
| 10 | g10 send+loop | end | two friends on a rooftop, one shows a phone; last frame echoes the opening Sun | send card, nerdlogic.co end card held ≥2.5 s | AI video, branded card |
**Families used: 6** (AI video, flat vector shapes/data objects, kinetic Devanagari type, bespoke DOM cards, synth score + SFX, cloned voice). Audit: no family in more than 5 scenes, every scene has ≥2 families. (Fewer than the 8–10 of the 3D films: this is the "one scale question" reel the brief asked for; the clips carry the realism.)

## Stage 3 — Character consistency (for the Grok clips)
One continuous cast: the same **child Hanuman** (small boy, bare-chested, saffron cloth, tilak) in shots 1 and 4 only; the two friends in shot 10 are different people who never appear before. The Sun and Earth are objects (no consistency risk). Prompts must carry the same wardrobe/age line verbatim. Reject any clip whose child changes age/clothes between shots 1 and 4. No real person likeness, no deity iconography beyond a child leaping.

## Stage 4 — Ultra realism (what the clips must show; to be checked on arrival)
Golden low sun (3–5° elevation) behind the child, long shadows toward camera, atmospheric haze at the horizon, bare feet pressed into soil with dust at the push-off, believable lens (35–50 mm, shallow depth of field). Overlays are flat by style, so they sit on their own plates (no attempt to blend).

## Stage 5 — Physics gate (mandatory on every arriving clip, before assembly)
Review each clip against: gravity/weight (a leap has an arc and a landing), momentum, light/shadow direction consistent with the Sun's position, fire/water (the Sun glare, no flame behaviour errors), scale (the Sun cannot be touched by a hand in a real-size frame: it must read as a distant disc or a dream/tale framing), contact (feet grounded, hands gripping, contact shadows, nothing floating or intersecting). Violation → re-roll or change the shot. Result goes in `qa/scorecard.md`.

## Stage 6 — Deep QA
Voice: Whisper coverage 0.93–1.08 per take, flow check, pause injection, earshot critique, **every proper noun/number read in the heard text** (तुलसीदास, चौपाई, जोजन, सहस्र, पंद्रह करोड़, छियानवे लाख, तेरह लाख). Visual: `overlay-lint`, Devanagari proofread of every on-screen string, contact sheets at full and phone size. 7-axis scorecard in `qa/scorecard.md`; ship only when every score ≥ 8.

## Benchmark to beat
The brief names "Hanuman's Leap" as the bar. **That reel is not in this repository** and its sources are not available to me, so I cannot compare frame by frame; the comparison below is against what this repo's benchmarks require, and the human comparison against Hanuman's Leap is still open. Things this reel does that the repo's earlier Hanuman/Ramayana reels (`reel-hanuman-ansh-two-crore`, `reel-ramayana-miracle-bill`) did not:
1. **A calculation built on its spoken words** (units drop on their words → product → stamp) with every number derived from the same variables that draw the bars (computed 3.27 %, shown as "~3 %").
2. **A to-scale comparison object**: two bars at 15.4 : 14.96 plus a measured coral ruler for the 3 % gap, so "almost the same" is seen, not asserted.
3. **A 109-dot ruler across the Sun's diameter that then fills** to stand for 13 lakh Earths (labelled "520 drawn").
4. **An on-screen honesty chip** timed to the spoken honesty line, plus a tiered ledger with the contested yojan units named.
5. **New technique:** a per-group word-time spread (display words timed by character share inside the real spoken span) driving both Devanagari captions and cue timing, so cues survive Whisper's many spellings of Hindi words.

## Pipeline notes (honest)
- The brief says to follow "the pipeline skill": no skill of that name exists in this repo or session, so I followed the repo's own rules (CLAUDE.md standing rules) instead.
- Voice: OmniVoice clone of the liked opening take (`reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`), breath groups, no pause cutting, no tempo change.
- Grok clips: **not provided yet**. The page has a flat-shape fallback for every scene so the film is complete without them; clips drop into `clips/` (names in `site/index.html` `SLOTS`).
