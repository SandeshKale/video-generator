# "Aapka sona taaron ki raakh hai" — Akshaya Tritiya reel (nerdlogic.co)

**Two-sentence line:** Your ring's gold was forged when two dead stars collided, so Akshaya Tritiya's "imperishable" metal is literally older than the Earth. The honest catch: how much gold one collision makes is still an estimate (about 1 to several hundred Earth masses), and mergers may not be the only source.

**Slot claimed:** **May 2027 · Akshaya Tritiya (Sunday 9 May 2027, India), publish target Friday 7 May 2027** (two days before the buying rush). April/May 2027 were unclaimed on every remote branch (no calendar/queue file exists in the repo; claims were read from the 32 branches' topics and dates: Jan–Mar 2027 are covered). Alternatives rejected: Eta Aquariids (6 May, new Moon; astronomy already heavy in Jan), IPL 2027 final (schedule unconfirmed), Buddha Purnima.
**Status: BUILD, revision 3 (24 Dec 2026). Independent reviews: rev 2 and rev 3 both scored 6–7 on every axis (qa/independent-reviews.md, qa/scorecard.md); NOT shippable. Nothing posted, scheduled or published; voice not heard by a person; tagline draft needs creator OK.** Final file `reel.mp4`; renders in `blender/film.py`; clip table `qa/clip-status.md`.

## Why this reel (traction-first)
Festival buying peaks around Akshaya Tritiya; the share ask is built in ("send to the friend who is buying gold"). Account data in `insights/` is from the old account and was not re-fetched here; evidence used instead: the repo's own benchmarks (film-tie-in / real-thing / honest-limit / twist reels retained best: Jatayu, Sone ki Lanka), the CLAUDE.md growth playbook (question hook, first fact by 8 s, follow ask before last payoff). Re-run `scripts/ig_insights.py report` before posting.

## Benchmark to beat (previous reel = Golmaal 5, 8/8/8/8/8/7)
Golmaal was AI-clip-driven with ticket overlays and had faces that read painterly. This reel: (1) **real NASA footage** (kilonova simulation, public domain) + **four Blender Cycles hero shots** (ring, 197-sphere nucleus that actually builds Au-197, rigid-body coin pour, NASA Earth) — no faces at all, so no AI-face realism blocker; (2) **new technique: live nucleus counters** — the p⁺/n⁰ counters on screen are computed from the same arrival/decay timetable as the Blender render (26→79 protons, 30→118 neutrons, 197 total), plus a **chirp waveform** drawn from the real inspiral formula and a **log-scale range bar** that shows the estimates' disagreement as geometry; (3) new identity "Forge Ledger" (teal-black, molten gold, hallmark plates, Rozha One + Mukta + Martian Mono) — not Golmaal's plum/magenta/ticket system.

## Style record (Lemo `microscope` → adapted; runner-up `satellite-briefing`)
One continuous change of scale: a ring (hand) → a nucleus (femtometres) → two stars 13 crore light-years away → Earth → India's household gold → one stable isotope → a magnetar. Invariants kept: one subject per scene, a data object that builds on its word, labels as plates, honesty tag on every non-real picture. Adapted: Blender macro instead of lab footage; our palette/fonts; no style demo layouts copied.

## Beat sheet (But/Therefore) and open-loop ledger
1. **Hook (0–4 s)** — "Your gold is mostly made by two dead stars colliding." *Open loop A: how can a collision make gold?*
2. BUT stars can only fuse up to iron → THEREFORE gold needs a rain of neutrons. *(closes nothing, opens B: where is that rain?)*
3. THEREFORE on 17 Aug 2017 detectors caught two neutron stars colliding 13 crore ly away. *(B answered)*
4. THEREFORE the light shifted blue → red: the fingerprint of heavy elements. *Open loop C: how much?*
5. BUT the estimate is a range, 1 to hundreds of Earth masses. *(C answered honestly)*
6. THEREFORE gold from ancient collisions *like this one* drifted into the gas that formed Sun and Earth: the atoms in your ring are older than the Earth. (rev 3: the 2017 event is not claimed to have made our gold; hook now says "शायद") *(payoff of hook)*
7. India's households hold ~31,000 t (WGC estimate, was 25,000 t in rev 1–2: superseded); gold has one stable form, Au-197 → "akshay". *Pun payoff*
8. BUT the debate continues: magnetar flares add ≥1–10 %. *(honest twist)*
9. Loop/CTA: "look at your ring… ash of stars" + send to a friend buying gold; like, share, subscribe.

## Script (≈163 words; B = TTS text; per-group speed factor 0.85–0.9, never faster)
See `script.json`. Pauses injected after generation (`voice/pause_rules.py` rules; room tone), no tempo change.

## Scene table — one question, built in spoken order; **asset families** (≥5–6) per scene
| # | Group | Question answered | Visual built on the words | Families |
|---|---|---|---|---|
| 0 | g1 hook | what is the claim? | Blender ring spinning on dark satin; Au tile (79/196.97); 2-star orbit plate spirals together | Blender 3D · data tile · canvas · kinetic type |
| 1 | g2 | why can't stars make gold? | Fe tile (26) vs Au tile (79), gold arrow fills; Blender nucleus: 141 neutrons rain in, 53 turn to protons; live p⁺/n⁰/total counters (26→79, 30→118, 197) | Blender 3D · data counters |
| 2 | g3 | where/when did it happen? | NASA merger footage (band); date plate 17·08·2017; odometer 0→13 crore ly; chirp trace that ends in a flash at the merger | NASA footage · data object · canvas |
| 3 | g4 | what did they see? | NASA ejecta (tall crop); blue→red colour bar with marker; Au + Pt tiles pop on their words | NASA footage · data bar · tiles |
| 4 | g5 | how much gold? | Blender Earth (NASA Blue/Black Marble); log-scale range bar 1…1000 Earth masses: shaded band grows to "hundreds"; "teams disagree" | Blender 3D · NASA imagery · log bar |
| 5 | g6 | where did it go? | NASA expanding shell; chain plates gold → gas cloud → Sun+Earth; "माना जाता है"; ring-older-than-Earth plate | NASA footage · chain plates |
| 6 | g7 | how much in India, why "akshay"? | Blender rigid-body coin pour; odometer 31,000 t (WGC estimate); Au-197 plate (79p+118n); AKSHAY stamp slams on its word | Blender physics · odometer · stamp |
| 7 | g8 | is that the whole story? | procedural magnetar (dipole field, flare shock, gold ejecta dots); 1–10 % ring; date tag | canvas/procedural · donut chart |
| 8 | g9 | loop + ask | ring clip echo, dimmed; end card: nerdlogic profile ring, handle, tagline, LIKE · SHARE · SUBSCRIBE on their words, date chip | Blender 3D · brand · kinetic type |
Families used: NASA footage, Blender (4 renders, incl. rigid-body physics), data objects (counters, bars, odometer), procedural canvas (orbit, chirp, magnetar, ember dust), brand/end card, kinetic type, synth score + SFX + cloned voice = **7 (≥5)**. Humans: none.

## Shot list (camera = authored in Blender; page only seeks video)
| Time | Line | Camera | Object | Label |
|---|---|---|---|---|
| 0–~4 | g1 | pull-out from macro to mid, slight rise (Blender) | gold ring spinning on satin | CG रेंडर · असली अंगूठी नहीं |
| g2 | orbit left→right, dolly back | 197 spheres; neutron rain; 53 beta decays | CG रेंडर · परमाणु-नाभिक का मॉडल |
| g3 | NASA's own camera (fixed band) | inspiral → merger | NASA/GSFC सिमुलेशन |
| g4 | NASA tall crop, slow push (page drift 3 %) | ejecta ball | NASA/GSFC सिमुलेशन |
| g5 | Blender slow spin Earth | NASA Blue/Black Marble | CG रेंडर · NASA Blue Marble |
| g6 | NASA expanding shell (band) | orange → blue shell | NASA/GSFC सिमुलेशन |
| g7 | Blender high-angle push over coins | 90 coins dropped with rigid bodies | CG रेंडर · सिक्के प्रतीकात्मक |
| g8 | procedural, locked | magnetar field + flare | कलाकृति · असली फ़ुटेज नहीं |
| g9 | echo of the ring shot, dimmed | end card | CG रेंडर |
Camera moves are locked/authored; the page adds only a ≤4 % drift scale.

## Honesty & caveats on screen
Every non-real picture carries a tag (above). Yields are shown as a range with "टीमों के अनुमान अलग-अलग". India's 31,000 t is "WGC अनुमान". g5 now voices both NASA figures separately (≈1 Earth mass of gold at most per HEASARC; hundreds for gold + platinum per Goddard). Hook says "बड़ा हिस्सा" (not all). Kilonova colour bar and chirp are labelled illustrations. NASA credit on screen and in caption; no NASA logo; no endorsement.

## Clip generation prompts (none are required — this reel needs no Grok clips)
All footage is real NASA animation or our own Blender renders, so there is **no re-roll blocker**. Optional upgrades (only if you want a live-action beat): see `qa/clip-prompts.md`.

## Audio brief (earshot + Openverse standing rule)
Earshot bank renders placed on picture moments: soft chime on each tile pop, low swell under the NASA merger, a bright "ting" on the flash, coin-drop hits timed with the Blender coin impacts (approximate), a stamp thud on "अक्षय", room-tone bed under voice. Openverse downloads were blocked in this sandbox on earlier reels (403/429); none used unless a new fetch works — then credit in `audio/CREDITS.md`. Mix targets: voice over music median ≥ 16 dB, min ≥ 13 dB where possible, −14 LUFS.
