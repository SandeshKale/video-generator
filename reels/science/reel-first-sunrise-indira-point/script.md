# "Nayi saal ka pehla suraj, Arunachal mein nahin" — build-ready pack (plan only)

**Status 31 Dec 2026: BUILT (see `qa/scorecard.md` for what ran and the honest scores). Publish target: Thu 31 Dec 2026 ~20:00 IST (Muse schedules; nothing is posted from this folder) for the sunrise of Fri 1 Jan 2027.** Handle on every card: `nerdlogic.co`.

Pack index: this file (script, story gate, style, shot list, asset audit, audio brief, schedule, decisions) · `research/sources.md` (fact ledger with tiers) · `research/sun_calc.py` + `sun_results.txt` (reproducible numbers) · `assets-and-audio-plan.md` (licence-clean sourcing) · `caption.md` (IG/FB/YouTube/alt text/first comment) · `qa/qc-and-scorecard.md` (gates, earshot checklist, score targets) · `clip-prompts.md` (**optional** upgrade only; no clips are owed) · `script.json` (machine-readable script).

---
## 0. Decisions (final, 31 Dec 2026 standup) and what is still the creator's
**Settled (built to these):**
- **Wording = hedged and calculated.** "By the clock, 5:26 vs 5:53, calculated"; never "official", never "easternmost", never "first in the world". The place is named **Great Nicobar first**; Indira Point only as "India's southernmost point" (Wikipedia; DGLL page via search snippet); never "Indira Point is first" unqualified.
- **East lead = about 13 minutes** (solar-noon difference 12.7 min). The earlier "12 minutes" line was a wrong rounding and is removed everywhere (voice, captions, caption pack).
- **Blender-only** (no clips owed to anyone); NASA Blue Marble / Black Marble for the Earth; the lighthouse is a drawn model, labelled.
- **Future tense kept** ("कल … उगेगा") for a 31 Dec evening post; no past-tense takes are planned. **No tagline** on the end card.
- **Access framing:** nobody is invited to go; the voice says "पाबंदियों की ख़बरें हैं, स्क्रीन से देखिए" and the on-screen tag says "रिपोर्ट के मुताबिक · आदेश हमने नहीं देखा". Lighthouse line is only "लाइटहाउस आज भी है" (repair status unresolved across sources).

**Still the creator's (user-only):**
| # | Item | Why |
|---|---|---|
| **U1** | Native Hindi listen + cold read (neither has happened; earshot is the voice gate, 23 Dec ruling). First check "ग्रेट निकोबार", "डोंग", "तिरपन", "नर्डलॉजिक". | Whisper (medium) hears several Devanagari numbers and names loosely (e.g. "बचकर चब भीस" for "बजकर छब्बीस"); this is probably ASR noise but it cannot be told from a mispronunciation without a person. |
| **U2** | 31 Dec checks that cannot be done from here: IMD forecast for the Nicobars on 1 Jan; A&N Administration notice on access; DGLL lighthouse page; Business Today article text. If cloud is forecast add "may be hidden" to the first comment. | hosts unreachable from this sandbox |
| **U3** | Set the platform's "AI / altered content" toggle by hand. | not available from here |
| **U4** | Independent review: the reviewer subagent was blocked earlier in this session, so every score is a self-score. | auto-mode denial, not worked around |

**Clips owed: none.** (`clip-prompts.md` is an optional upgrade for real-looking dawn plates, not a dependency.)

## 1. Story gate (docs/STORYTELLING-GUIDE.md) — filled before the script
**One sentence:** *The whole country has one clock, so people assume the east gets the first sunrise; but in winter the south wins, because a short northern day beats an eastern head start by 27 minutes, so on 1 January it is a lighthouse at India's southern tip, not a mountain village in Arunachal, that sees the sun first.*
**Two-sentence test:** (1) New Year's first sunrise is "obviously" in the far east, Arunachal. (2) But the clock is one for all of India, and a shorter day in the north makes the sun rise later than in the far south.
**Protagonist** = a place (Indira Point's lighthouse, rebuilt after 2004); **want** = to be the first to see the new year's light; **obstacle** = the popular belief (Dong) and the clock; **turn** = latitude beats longitude (day-length arcs); **payoff** = the lighthouse at 5:26; **honest ending** = it is a calculation; clouds; access rules.

### Beat sheet (every join is a but/therefore)
| # | Time | Beat | Join | Carried number |
|---|---|---|---|---|
| g1 | 0–3 | HOOK: tomorrow's first sunrise is **not** in Arunachal | — | "5:26 vs 5:53" on screen at frame 0 |
| g2 | 4–9 | It rises at the southern tip, Indira Point, 5:26 | **therefore** the question | 5:26 |
| g3 | 10–14 | **But** Dong's sunrise is 27 minutes later | but | 5:53, 27 min |
| g4 | 15–19 | **Because**: one clock; the sun looks at two things (east, north) | therefore | 2 factors |
| g5 | 20–27 | **But** Dong's east lead is only about 13 min; its January day is 10 h 24 m vs 11 h 45 m | but | 13 min; 10:24; 11:45 |
| g6 | 28–34 | **Therefore** a shorter day means later sunrise; the south leads 14 Oct → end Feb | therefore | 14 Oct – Feb |
| g7 | 36–41 | Who is at that point: Indira Point's lighthouse, which survived 2004 | but (the human beat) | 2004 |
| g8 | 42–47 | **But** it is a calculation; clouds; access rules | but | — |
| g9 | 48–55 | Reframe + ask: send it to the friend who says Dong; like/share/subscribe | therefore | — |

**Loop ledger:** open at 0 s "which place?" (closed g2); open at 10 s "why 27 min?" (closed g5–g6); planted at 0 s "Dong lore" → paid at g9 ("send it to the friend who says Dong") ; "lighthouse" planted g2 (the pin) → paid g7/dawn shot. **Reversal** at g3 (the number against the popular claim). **Dark moment + pause** g7 (the 2004 land sinks; 1.2 s gap before). **Light moment** g9 (New Year greeting). **Honest limit** before the CTA: g8. **Core concept shown once** at the turn: the two sun-arcs (g5). Cold-read review: owed to the build session (not done here).

---
## 2. Style record (docs/LEMO-STYLE-INDEX.md; `assets/lemo-styles/styles/map-explainer/STYLE.md` read in full)
- **Style:** `map-explainer` (3D map explainer: real imagery + terrain lit by **one warm low sun**, a glowing data layer on true geography, one camera from the globe down to the point and back out). **Runner-up:** `dark-documentary` (world black until a scan passes: the terminator is that scan). Why: the story *is* geography plus a low sun; the style's one low warm sun is literally the subject.
- **Three invariants kept:** (1) the ground is real data (NASA imagery; schematic items labelled); (2) two layers, the terrain says what the place is, only the glowing layer carries the data (the terminator, the two pins, the arcs); (3) one camera, one world: globe → region → island → back out with dissolves through the atmosphere, no cuts to a different map.
- **Our rules win where they conflict:** vertical 1080×1920 at 30 fps, safe zones, captions plain 40 px (the style's bottom-left shelf is dropped), Devanagari headlines, authored camera with locked holds (the style's "slow drift" is replaced by named moves), no cartoon people (none appear), honesty labels, handle `nerdlogic.co`.
- **Own identity (not the demo's colours):** ground **night ultramarine `#0A1230`**, sea **deep teal `#0F3A4A`**, **gold `#FFB02E` = first light / Indira Point / the earlier time**, **ice `#BCD4FF` = later light / Dong**, **coral `#FF6B5B` = the honest caveat**, ink-cream `#F4EBDD` text. Display **Khand 700** (Devanagari + Latin), body **Hind 500**, clock digits **DM Mono**. All three are vendored in `assets/fonts/`. Brand lime `#b4f000` appears only on the end card.

### Benchmark to beat (standing rule)
Previous vertical ceiling = `reel-maa-ki-awaaz` (hook over real footage, bespoke data objects per scene, earshot launch-grade; Realism 7 because of 416p clips) and the NavIC / ray-tracing 3D explainers. This reel must do things those did not: (1) **a physically correct moving terminator**: the day/night line, computed from the exact solar vector, sweeps the Bay of Bengal in real proportion and *is* the explanation (it reaches the Nicobars before Arunachal because it is tilted in winter); (2) **a year-long "who leads" gap chart** drawn from our own computation with the two flip dates (14 Oct, 1 Mar); (3) **sun-arc diagram built in spoken order** (axes → noon ticks → two arcs → horizon crossings → the 27-min bracket); (4) a closing **real-time dawn** at the lighthouse with civil-dawn → sunrise timing correct (05:03 → 05:26, azimuth 113°); (5) every number on screen is from `sun_results.txt`.

---
## 3. Script (Hindi, voice = "B"; planning timings at ~3.3 words/s per take, gaps as listed; replaced by Whisper times after the take)
Voice rules for the build: OmniVoice clone cloned from the one liked opening take, **speed ≤ 1.0 (never sped up; slower is allowed)**, one breath group per take, Whisper coverage 0.93–1.08, ≤ 3.6 words/s, pronunciation gate on every proper noun and number, pauses by `scripts/pause_inject.py` rules (a long gap after the hook and after the 27-minute reveal). Number words are spelled as they should sound. Nukta clusters avoided (lexicon). The brand is spoken "नर्डलॉजिक" (short spoken form, lexicon BR-4 option A; display `nerdlogic.co`) and shown `nerdlogic.co`. Subtitles mirror the voice word for word; numbers as digits (`cap` column).

| Take | t (s) in the delivered voice | Voice text (B) | On-screen subtitle (cap) | words/s |
|---|---|---|---|---|
| g1 | 0.0–3.2 | कल नए साल का पहला सूरज, हिसाब से, अरुणाचल में नहीं उगेगा। | कल नए साल का पहला सूरज, हिसाब से, अरुणाचल में नहीं उगेगा। | 3.71 |
| g2 | 4.5–8.0 | हमारी गणना में वो उगेगा ग्रेट निकोबार में: पाँच बजकर छब्बीस मिनट। | हमारी गणना में वो उगेगा ग्रेट निकोबार में: 5 बजकर 26 मिनट। | 3.41 |
| g3 | 9.0–12.7 | डोंग में सूरज पाँच बजकर तिरपन पर: सत्ताईस मिनट से ज़्यादा बाद। | डोंग में सूरज 5 बजकर 53 पर: 27 मिनट से ज़्यादा बाद। | 3.31 |
| g4 | 14.2–18.4 | वजह: घड़ी एक है, पर सूरज कितना पूरब और कितना उत्तर, दोनों देखता है। | वजह: घड़ी एक है, पर सूरज कितना पूरब और कितना उत्तर, दोनों देखता है। | 3.34 |
| g5 | 19.5–25.4 | डोंग करीब तेरह मिनट पूरब आगे है। पर वहाँ जनवरी का दिन दस घंटे चौबीस मिनट का है, यहाँ ग्यारह घंटे पैंतालीस का। | डोंग करीब 13 मिनट पूरब आगे है। पर वहाँ जनवरी का दिन 10 घंटे 24 मिनट का है, यहाँ 11 घंटे 45 का। | 3.84 |
| g6 | 26.5–31.6 | छोटा दिन माने देर से सुबह। इसलिए चौदह अक्टूबर से फ़रवरी तक पहला सूरज दक्षिण में उगता है। | छोटा दिन माने देर से सुबह। इसलिए 14 अक्टूबर से फ़रवरी तक पहला सूरज दक्षिण में उगता है। | 3.54 |
| g7 | 32.9–39.0 | ग्रेट निकोबार का इंदिरा पॉइंट, भारत का सबसे दक्षिणी बिंदु। दो हज़ार चार की सुनामी में ज़मीन धँसी, लाइटहाउस आज भी है। | ग्रेट निकोबार का इंदिरा पॉइंट, भारत का सबसे दक्षिणी बिंदु। 2004 की सुनामी में ज़मीन धँसी, लाइटहाउस आज भी है। | 3.65 |
| g8 | 40.8–46.2 | ये हिसाब है, गारंटी नहीं। बादल हुए तो सूरज छिप जाएगा। वहाँ जाने पर पाबंदियों की ख़बरें हैं, स्क्रीन से देखिए। | ये हिसाब है, गारंटी नहीं। बादल हुए तो सूरज छिप जाएगा। वहाँ जाने पर पाबंदियों की ख़बरें हैं, स्क्रीन से देखिए। | 3.88 |
| g9 | 50.4–56.4 | नया साल मुबारक! इसे उस दोस्त को भेजिए जो कहता है, डोंग पहला। लाइक, शेयर और सब्सक्राइब कीजिए, नर्डलॉजिक। | नया साल मुबारक! इसे उस दोस्त को भेजिए जो कहता है, डोंग पहला। लाइक, शेयर और सब्सक्राइब कीजिए: nerdlogic.co | 3.17 |

**160 words** (budget ≤ 165; `script.json`). Planned voice end ≈ 56.7 s; **end card enters with the first CTA words, held to 60.0 s (≈ 3.3 s after the last word, ≥ 2.5 s required; LIKE · SHARE · SUBSCRIBE light on their words, handle on "नर्डलॉजिक")**; total **exactly 60.00 s**. If the real takes run long, move g8's last clause to on-screen text only (never speed the voice up). **Wording notes:** "कल … उगेगा" is future tense (see U4); "दक्षिणी छोर" not "पूर्वी"; the reel never says "easternmost" or "official first sunrise". Facts per line: g2/g3/g5 `sun_results.txt`; g6 flip dates 14 Oct and 1 Mar; g7 Wikipedia (4.25 m is shown on screen only, labelled "reported"); the lighthouse's "functional again" is Wikipedia (tier B).

---
## 4. Scene-by-scene visual plan (Blender renders everything that moves; page = captions + end card + `__seek`)
Camera law (3 Nov rule): every camera move is a named, authored move with start/end poses, word-tied times and an ease; between moves the camera is **locked**; no idle drift. Motion in every scene comes from the **object itself** (terminator sweeping, arcs drawing, bars growing, sea moving, light changing), not from sliding stills. Labels are crisp PNG planes via `scripts/blender_text.py` (Devanagari shaped), rendered in a no-denoise overlay pass at 1080×1920.

| S | Plan t | Question the scene answers | Built in this order (words → objects) | Camera (named move) | Families | Audio cue |
|---|---|---|---|---|---|---|
| S1 | 0.0–3.6 (g1) | "Where does the new year's sun arrive first?" | **Frame 0 already composed:** night globe (NASA Black Marble: India's city lights), the terminator line already crossing the Bay of Bengal; amber pin on Great Nicobar and ice pin on Dong, each with its time, **5:26** (gold) vs **5:53** (ice); headline "पहला सूरज · अरुणाचल में नहीं?" | **Push-in from orbit** (dolly, ease-out), 0–3.6, then locked | Blender globe + NASA imagery (PD); kinetic type | low sub swell at 0.0; ticks as the clock counts |
| S2 | 3.6–10.2 (g2) | "Where, exactly, at 5:26?" | the terminator **time-lapse** runs (label "समय-लैप्स ×900 · IST"): the line sweeps east→west; the clock readout runs 05:20→05:26; the line touches the pin at Great Nicobar and a **gold ring pulse** fires on "इंदिरा पॉइंट"; coordinates chip "≈6.8°N 93.8°E" | **Dive and level out** (log distance, pitch 80°→45°) to the Bay of Bengal / Nicobar view, lock | Blender globe → Blender terrain (30 m imagery if U3 is granted, else schematic); glowing data layer | whoosh into the atmosphere; chime on the ring |
| S3 | 10.2–14.7 (g3) | "And Dong?" | camera **tracks north-east along the line to Dong** (a dashed amber→ice ribbon grows; true distance chip "≈2,400 km"); Dong pin lights on "डोंग"; the line reaches it **27 min of film later**: a bracket draws between 5:26 and 5:53 and "27 मिनट" lands on the word | **Low tracking shot along a line** (pedestal up at the end), lock on the bracket | Blender map + data layer | tick train while the clock runs; bracket snap |
| S4 | 14.7–19.9 (g4) | "Why would an east-more place be later?" | "THIS IS CALLED" card **"समय क्षेत्र (IST): एक घड़ी पूरे भारत की"**, then two labelled axes drawn on the globe: a **west–east arrow** (longitude) and a **south–north arrow** (latitude); the single IST dial (UTC+5:30) sits above both pins | **Pull back** (crane up) to the whole-country view, lock | Blender map + HUD parts | soft pad enters; pizzicato per arrow |
| S5 | 19.9–27.7 (g5) | "How much does each factor change sunrise?" | **Sun-arc diagram built step by step (the core object):** (1) clock axis 05:00–17:30 on a dark plate; (2) two solar-noon ticks, 11:05 (Dong) and 11:18 (Indira Point), a "12 मिनट" bracket; (3) **two real sun-altitude arcs** drawn from the computed altitudes (Indira Point tall and wide, Dong short and low); (4) horizon line; the arcs' left feet land on 5:26 and 5:53; (5) the day-length chips "10 घंटे 24 मिनट" / "11 घंटे 45 मिनट" grow along the arcs | **Near-locked oblique** (reading a measurement) with one slow **orbit of 20°** at the arcs' reveal | Bespoke data object (altitudes from PyEphem) | one pizzicato per arc; low drum on the bracket |
| S6 | 27.7–35.5 (g6) | "Does the south always win?" | **Year chart "who leads"**: a 12-month strip; gap line (minutes) drawn from our scan, +27.6 on 1 Jan, −55 on 21 Jun; the zero crossings at **14 Oct** and **1 Mar** light up; the band 14 Oct → 28 Feb is gold ("दक्षिण पहले"), 1 Mar → 13 Oct is ice ("डोंग पहले"); a marker slides to **1 जनवरी** | **Square-on side view** of the chart (honest comparison), lock | Bespoke chart | marker tick; chime at the crossing |
| S7 | 35.5–43.0 (g7) | "Who is standing there?" | dissolve through the atmosphere back to the island; the lighthouse (procedural, 35 m, red-white bands, modelled from the Wikipedia description, labelled "चित्रण · असली मीनार नहीं") on the tip; the land **drops 4.25 m** (animated, label "रिपोर्टेड"), water rises to the base (5 m → <1 m); **1.2 s silence**; then the drawn lamp glows and its beam sweeps (the lighthouse "is still there"; we do **not** claim it was repaired or when: Wikipedia says repaired, one search result says submerged, DGLL page unread) | **Crane down** to the base, then **locked** during the sink; slow **push** as the lamp lights | Blender lighthouse + sea (procedural) / Option B clip | music thins to a pedal; low rumble, silence, lamp hum + chime |
| S8 | 43.0–50.9 (g8) | "Can I be sure?" | the same dawn scene with a **cloud bank** crossing (cloud slider "साफ़ / बादल") hiding the sun; coral chips: "हिसाब · समतल क्षितिज" and "बादल हो सकते हैं"; small coral line "रिपोर्ट के मुताबिक आवाजाही पर पाबंदियाँ · आधिकारिक आदेश नहीं देखा · स्क्रीन से ही देखें" | **Near-locked** (a verdict) | Blender sky/sea + type | wind bed; cloud pad |
| S9 | 50.9–56.7 (g9) | "So what do I do?" | **payoff:** real-time dawn at the lighthouse: indigo → civil dawn (5:03) → gold band → **the sun's upper limb clears the horizon at 5:26 azimuth 113°**; lens bloom; the clock readout hits 05:26:00; the headline "नया साल मुबारक"; the Dong-vs-Nicobar pins return as tiny chips ("शेयर करें") | slow **push-in** (cinematic), lock at the sun | Blender dawn (HDRI-lit) / Option B clips; dust webm overlay | score resolves; kick on sunrise; first bird SFX |
| S10 | 56.7–60.0 (end) | CTA | dark plum card: **nerdlogic atom logo**, `nerdlogic.co`, LIKE · SHARE · SUBSCRIBE (light on their words), no tagline unless the creator approves one (U1) | locked | brand | logo sting; pulses every ~2 s |

**Personal anchor at both ends:** the viewer's own phone clock — frame 0 shows the IST clock "05:26" as a UI chip; the last frame returns to the same clock reading "05:26" changed (it is now the moment). **Terms with cards:** समय क्षेत्र (IST), टर्मिनेटर/सूर्योदय रेखा ("दिन-रात की रेखा"), सौर दोपहर. **Truth labels on screen:** "समय-लैप्स ×900", "चित्रण", "रिपोर्टेड", "हिसाब: समतल समुद्री क्षितिज", "ऊर्ध्वाधर × " none needed unless terrain is exaggerated (state ×3 if used).

### Motion audit (every scene moves by itself)
S1 terminator creeping + dolly; S2 time-lapse sweep + ring pulse; S3 ribbon growth + camera track; S4 arrows drawing + crane; S5 arcs drawing + orbit; S6 line plotting + marker slide; S7 land sinking + beam sweep; S8 clouds drifting; S9 sun rising + sea swell; S10 pulses. No still plate and no Ken Burns anywhere; any photo (optional, not planned) is used only as a lit Blender plane with parallax **and** moving elements, never as a stand-alone still.

---
## 5. Asset-family audit (≥ 5–6 families; none used in more than 4 scenes; no scene with < 2 families)
1 Blender globe/terrain with **NASA imagery** (S1–S4, S7) · 2 **bespoke data objects** from our own computation: terminator sweep, sun arcs, gap chart (S1, S2, S5, S6) · 3 **Blender procedural lighthouse, sea, sky, dawn** lit by a CC0 HDRI (S7–S9) · 4 **kinetic Devanagari type** (`blender_text.py`) (all) · 5 **real-footage dust overlay** (`assets/animations/video-overlay/dust-particles.webm`, not the strobing light-leak) in S9 · 6 **earshot code-made score + SFX + the cloned voice** (all) · 7 optional **AI dawn clips** (S7–S9, Option B) · 8 optional **real photograph** (Option C). **Families used: 6 (Option A), 7 (B).** No cartoon people anywhere; no human figures at all.

## 6. Schedule (post 31 Dec ~20:00 IST; U3/U4 are the only timing-relevant open items)
| When | Job | Who/where |
|---|---|---|
| Tue 29–Wed 30 Dec | this pack; standup decisions D1/D2/access framing | done |
| (no clips owed) | Option B only if the creator volunteers clips: they would go in a Drive folder "Indira Point first sunrise - 1 Jan clips" | optional |
| Wed 30 Dec (today) | voice: 9 takes (OmniVoice, ~3–5 min per take on CPU; `reels/science/reel-surya-tilak/voice/build_voice.py` is the template; run on an idle existing worker, not a new session); semantic QC of any clips; Blender shot scripts (`blender/film.py` pattern from `reel-supermoon-illusion`) | build session |
| Wed 30 Dec night | Blender renders in resumable blocks (~720 frames at 12 fps source; the supermoon reel measured 4–10 s/frame at 720×1280; overlay pass at 1080×1920) | worker pool |
| Thu 31 Dec 09:00–14:00 | page chunks (12), mix, gates, earshot, frame review, cover, caption proofread | build session |
| Thu 31 Dec 16:00 | check IMD forecast + A&N notice (U5); creator proofreads the Devanagari | creator |
| Thu 31 Dec ~20:00 | Muse schedules/posts. **Nothing is posted from this session.** | Muse |
**Risk:** the supermoon reel took ~1.7 h of Blender; this one has two heavy scenes (terrain dive, dawn). If the render slips, the cut-down fallback is S1–S6 + S10 over a still-lit dawn plate? **No** (no stills): the fallback is dropping S7's sinking animation and S8's cloud pass, which saves ~10 s of frames.

## 7. Audio brief (full detail in `assets-and-audio-plan.md`)
Score: one low plucked pulse from frame 0; a bowed-vibraphone/harp "light" voice enters at each gold event (S2 pin, S5 arcs, S9 sunrise); thins to a pedal for S7's silence; resolves on the sunrise; **no lead melody under the voice**. SFX from the earshot bank placed by measured moments (`earshot kit/check`): whoosh/airy at dives, tick/glass on the clock, `swell/air` into the dawn, `cymbal/reverse` into sunrise, `wings/flap` for a single bird at 5:26, logo sting. Sea ambience is synthesised (no sea recording in the earshot bank). Mix: voice over music+SFX median ≥ 19 dB (creator also wants the bed audible: aim 16–20 dB median, min ≥ 13), −14 LUFS, TP ≤ −1 dB.
