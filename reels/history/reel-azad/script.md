# मेरा नाम आज़ाद — Chandrashekhar Azad, 27 Feb 2027 (96th death anniversary), Hindi, 60 s

**Two-sentence story:** A 15-year-old answers a magistrate with "Azad / Swatantrata / Jail", so the country starts calling him Azad; he keeps that name to his last breath, 96 years ago today.

## Benchmark to beat
Dunesday (previous in this run): graphics over clips with no photographed identity. This reel (1) has no on-screen human at all (symbolic-only brief), every scene an AI video clip with a bespoke data object (ledger rows, a 15-stroke tally, a 0→96 counter); (2) ties each beat to a spoken word; (3) states in the caption and on every frame that the footage is AI-generated and symbolic.

## Style / identity
Ink-black ground, saffron (#F59A23) as the only accent, chalk off-white; Yatra One (Devanagari display) + Mukta + JetBrains Mono; plain 40 px captions with the spoken word in saffron; cards with a saffron rule. Different from Dunesday (green/amber, Barlow/Yatra, wipe stings): no wipes, fade-through cuts only.

## Hard constraints from the Drive brief (`GROK-PROMPTS.md`)
No face or body of Azad, no person who could read as him, no statue-as-him, no weapon, no violence. All names, dates, numbers are motion graphics. Footage = 12 symbolic clips (courtroom, jail cell, high bench, village fields, pen on blank paper, park bench, marigold garland, tricolour, park library building, diya, students from behind, courtroom echo).

## Fact ledger (tier: A primary / B multi-outlet / reported anecdote)
| Claim on screen / voice | Source | Tier |
|---|---|---|
| Born 23 Jul 1906, Bhabra (MP) as Chandrashekhar Tiwari | Wikipedia, PIB New India Samachar Feb 2022, several news pages (district spelling varies; district not stated) | B |
| 1921, aged 15, student at Banaras Sanskrit College, arrested in the Non-Cooperation Movement | ThePrint, Wikipedia, PIB | B |
| Name "Azad", father's name "Swatantrata", home "Jail"; 15 lashes | Widely retold anecdote (magistrate usually named Khareghat); versions differ on date and wording | anecdote; voice says nothing as fact beyond "सज़ा मिली", the card says "कहानी मशहूर है" |
| "Said Bharat Mata ki Jai at each stroke" | popular retelling, unconfirmed | voiced as "कहते हैं" and card "कहा जाता है" |
| Worked with Bhagat Singh and comrades | Wikipedia/PIB | B |
| Vow never to be captured alive | popular account | voiced as "कहा जाता है" |
| Died 27 Feb 1931, Alfred Park, Allahabad (Prayagraj); park renamed Chandrashekhar Azad Park | Wikipedia, PIB, news | B |
| 96th anniversary on 27 Feb 2027 | 2027 − 1931 = 96 | calc |
Not claimed: how he died (no weapon/violence shown or voiced), exact district of Bhabra, the court date.

## Scene table
| t (approx) | Voice group | Clip (symbolic) | Bespoke graphic |
|---|---|---|---|
| 0–3 | g1 court, "नाम?" | 01 courtroom | "15 साल" card |
| g2 | answers | 02 jail cell | 3-row ledger, rows land on their words |
| g3, g3a | 15 lashes | 03 empty bench | 15-stroke tally filling with the voice |
| g3b | student, Banaras | 07 pen/blank paper | "बनारस का छात्र" card |
| g4 | birth | 05 village dawn | "23 JUL 1906" card |
| g5 | the name | 14 tricolour | "आज़ाद" block |
| g5b, g5c | comrades, vow | 20 students from behind, 17 diya | cards |
| g6 | 27 Feb 1931 | 09 park bench | "27 FEB 1931" card |
| g7 | park today | 12 marigold, 15 park building | park-name card |
| g8 | 96th anniversary + question | (15/22) | 0→96 counter, question card |
| g9 | CTA | 22 courtroom echo | end card (nerdlogic logo, like/share/subscribe) |
Asset families: AI video footage, DOM data objects, kinetic type, typed ledger/tally, counter, synth score + foley, cloned voice (7 families).

## Voice
OmniVoice, speed 1.0, cloned from the one liked opening take (`reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav`), `RATEMAX=3.55`, Whisper coverage gate 0.93–1.08, pronunciation terms gate, no pause cutting and no tempo change. Not auditioned by a person.

## Revision 23 Dec 2026 (fix round)
- **Voice:** g1 re-taken with the hedge "कहते हैं," so the voice, the card ("कहानी मशहूर है") and the caption agree that the courtroom exchange and the 15 lashes are a retold account. All 14 groups ≤ 3.53 words/s (OmniVoice speed 1.0, clone of the liked take; some takes lengthened with OmniVoice's own duration control, never sped up). Large-v3 read-back of g1: "कहते हैं 15 साल का लड़का अदालत पहुचा. जज ने पूछा तुम्हारा नाम?".
- **Footage:** semantic clip gate (scripts/semantic_clip_qc.py, branch claude/semantic-clip-qc 3649ace6): 12 of 12 assembly clips PASS (`qa/semantic-qc/`). Shot 20 (students, people from behind) is no longer in the cut: slot 7 now plays shot 09 reversed + mirrored (empty tree-lined path). Shot 22 enters at 1.7 s (morph trimmed). Clips re-encoded at 1080×1920 (lanczos + unsharp, crf 34) for a visibly crisper image than the earlier 720 p encode.
- **Hook:** frame 0 is a saffron flash, the video punches in (scale 1.16→1.0 in 0.7 s), a saffron line wipes across and the "15" counts up with a hit sound on the first beat.
- **End card:** lime orbit dot around the logo ring, 44 rising embers, pulsing LIKE / SHARE / SUBSCRIBE pills, lighter shade so the courtroom dolly stays visible; logo sting at the last word.
- **Vow card** now reads exactly as spoken: "ज़िंदा कभी गिरफ़्तार नहीं होऊँगा".
