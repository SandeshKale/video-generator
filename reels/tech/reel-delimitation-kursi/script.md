# "Kam bachche = kam kursi?" — the Delimitation package (Hindi VO, Roman captions, nerdlogic.co)
Working title for the cover/caption: **KURSI KIS-KI?** Brief supplied by the creator (4 Dec 2026, from a research dossier + a flat-2D/GSAP master prompt). Where the brief conflicts with standing rules in CLAUDE.md, the rules win (see "Departures from the pasted brief").

## Why this reel
News peg: Parliament passed the Constitution (132nd Amendment) Bill + Delimitation (Second) Bill on 1 and 3 Dec 2026. Packaged as an evergreen fairness question (a chair for every X people), not a news reaction. No fresh Instagram insights were pulled for this pick (`insights/ig-posts.json` not refreshed); topic chosen by the creator.

## Benchmark to beat (previous Blender explainer: `reel-pumice-raft`, then `reel-ram-setu-from-above` v2)
Ceiling: crisp supersampled Blender text, one authored camera path, honest labels. Weak: empty first frame, 12 fps source, flat props. This reel adds: (1) **every seat is a physical object** (543 → 824 chairs assembled piece by piece on a 36-tile India board, 1 chair = 1 seat, rule said once on screen); (2) **a pull-back from one chair to the whole board**; (3) **live, exact counters tied to chairs landed**; (4) first-frame already composed (board with 543 chairs, hook on screen at t=0). New technique: instanced chair pieces with a per-piece offset/yaw/gap, assembled by `t`, with material (not colour) separating "old" and "new" seats and one accent for the verdict.

## Style (Lemo-Opuscar record)
- **Slug: `data-physical`** (runner-up `isometric-picture-book` for an everyday-rule hall scene). Fits: the story is counts of seats; unit = object; growth = assembly; pull-back; source line in frame. Read in full incl. its "not" paragraph (no icons, no flat colour coding, no neon).
- **3 invariants kept:** one piece = one stated quantity (rule on screen once: "1 chair = 1 seat"; heavier material every tenth chair); studio light + real PBR materials, nothing glows; growth is placement with weight and sound.
- **Adapted:** vertical 1080x1920, tile board = the "base" (36 state/UT tiles, inlaid labels), Hindi VO + Roman captions, plain 44 px captions (standing rule), brand lime only on the end card, one accent (signal orange) for the verdict that matters.
- **Ours over the style:** no cartoon people (the only figures are faceless brick/voxel pawns for the village-line scene), crisp text via `scripts/blender_text.py`, honest labels.

## Departures from the pasted brief (rule wins) — tell the creator
| Brief | Done instead | Rule |
|---|---|---|
| Flat 2D HTML/GSAP, Open Peeps people | Blender 3D, voxel/brick pawns | Blender-first (19 Nov); no cartoon humans (14 Oct/3 Nov) |
| Handles `nerdlogic.co` + `nerdlogic_co` | `nerdlogic.co` only | brand rule (12 Nov) |
| Devanagari captions | Roman Hinglish captions (plain, 44 px) | creator caption/Roman feedback |
| "warm male TTS", 92 s fixed | OmniVoice clone, breath groups, timeline from voice; runtime follows the story (~2 min) | voice decision (1 Dec), storytelling gate |
| Poll CTA only | poll + "like, share, subscribe, nerdlogic dot co" | Hindi-reel CTA rule |
| UP 120 vs 137 etc. | kept (PRS Nov paper) | — |
| "13 vs 22 lakh per MP" | **dropped**: not in any primary source I read; PRS says TN 32% above / Bihar 22% below the average | tier-A only |
| "women ~275, target 2029" | "~275" = one third of 824 (our arithmetic); 2029 stated as an open question (PRS: delimitation may not finish in time) | honesty |

## Fact ledger (tier A = read first-hand on prsindia.org, 4 Dec; B = secondary reporting; D = our arithmetic)
| Claim | Tier | Source |
|---|---|---|
| 543 seats; +50% for every state and UT; max 550 → 850 (815 states + 35 UTs); assemblies 500 → 650 | A | PRS Summary 132nd CAB (30 Nov) |
| State shares frozen until 2051; the 1976 freeze (1971 census), 84th Amendment 2001; 87th 2003 | A | PRS Issues paper (Nov) |
| Constituencies redrawn on the latest published census (2011); Commission = SC judge (govt appoints) + CEC/EC + State EC; 5 MPs + 5 MLAs non-voting; draft, objections, public sittings, final order | A | PRS Summary Delimitation (Second) Bill |
| Women's one-third starts after the first delimitation after commencement; rotation by the Commission; 15 years from 16 Apr 2026 | A | PRS Summary 132nd CAB |
| UP 80→120 (137 by 2027 population), Bihar 40→60 (75), TN 39→59 (43), Kerala 20→30 (21); TN 32% above average, Bihar 22% below | A | PRS Issues paper (Nov), assumes NCP 2020 projection |
| If seats were by 2011 census at today's total: TN 39→32, Kerala 20→15, UP 80→89, Bihar 40→46 | A | PRS Issues paper (Apr) — a projection, never an outcome |
| 543 → 824 = every state/UT +50% rounded up (our sum of the 36 tiles) | D | tile table check: 543 and 824 exactly |
| 131st Amendment failed in Lok Sabha on 17 Apr 2026 (298–230) | B/A | PRS Issues (Nov) says "defeated"; counts from press |
| Lok Sabha 1 Dec 363–166 (132nd CAB); Rajya Sabha 3 Dec (PRS status "Passed"); RS count 177–65 | B | delimitation.in (self-described independent, cites AIR/DD), Wikipedia infobox; **RS count not voiced; LS count on screen as REPORTED** |
| Ratification by at least 14 of 28 states + President's assent pending; no state has voted | B | Art. 368(2) proviso; delimitation.in |
| Population 1971 ≈ 55 crore, 2011 = 121 crore | A | Census (public) |
| 74 women MPs, ~14% | B | reported (ECI 2024); on screen as REPORTED |
| Art. 329 limits court challenges to delimitation | A (Constitution) | stated as "bahut seemit" |
| Opposition fear of gerrymandering | attributed allegation | stated as "kuch vipakshi dalon ko dar"; govt claim "no state loses" is the Bill's design |
Not claimed: any party/leader name, Assam/J&K precedents, "ONOE", RS vote count, any lakh-per-MP figure.

## Story beat sheet (But/Therefore) — gate
1 Hook: fewer kids = fewer chairs? (open loop: is that the rule?) → 2 THERE are 543 chairs, each a voice → 3 SO the rule is equal people per chair; redraw after census (delimitation) → 4 BUT in 1971 the split was frozen, to reward states that controlled population → 5 THEREFORE population 55 → 121 crore while chairs stay 543 → 6 BUT unfreezing would cut TN 39→32 and raise UP 80→89 (PRS projection); the South's worry → 7 THEREFORE Parliament's new formula: +50% for everyone (543→824), shares frozen to 2051 → 8 BUT that leaves votes unequal (TN +32%, Bihar −22%) → 9 AND a third of chairs reserved for women (≈275) — when depends on the Commission → 10 AND the real game is the lines around your village; Commission chaired by a govt-appointed judge; allegations vs claim → 11 NOT law yet (14 states + President) → 12 Ask: A or B? like/share/subscribe.
One-sentence story: *Parliament gave every state 50% more chairs to end a 50-year fight over fairness, but the fight moved to the lines drawn around your village and to whether one vote still counts the same.* Open loops planted: hook question (paid at beat 4/7), "who draws the lines" (beat 10), "does one vote count the same" (beat 8).

## Scene table (Blender families per scene; ≥5 families, none >4 scenes)
| # | Beat | Picture (one object per claim) | Families |
|---|---|---|---|
| 1 | hook | frame 0: tile board, 543 acrylic chairs on tiles; seesaw with 3 baby blocks vs 1 chair | Blender PBR objects, kinetic type |
| 2 | 543 chairs | camera dolly along UP's stack of 80 chairs, 1 chair = 1 seat plate, brass every tenth | Blender instanced pieces, counter |
| 3 | rule + delimitation | one chair, a balance with two equal crowds of brick pawns; board lines redrawn (inlay cut) | brick pawns, Blender, rough.js-style cut lines |
| 4 | 1971 freeze | acrylic ice block encases the seat counter, calendar plate flips to 1971 | Blender transmission, particles |
| 5 | 55→121 crore | population stack of brick units grows beside 543 static chairs | Blender instancing, counters |
| 6 | PRS projection | chairs slide TN→UP tiles (39→32, 80→89) tagged ESTIMATE | Blender, label plates |
| 7 | +50% | every tile sprouts chairs (assembly feed), counter 543→824, stamp PASSED | Blender, SFX |
| 8 | votes unequal | seesaw/plates: TN +32% above avg bar, Bihar −22% below | data-physical bars |
| 9 | women | 1 in 3 chairs swap to the accent material, dial 14%→33% | Blender, material swap |
| 10 | lines | pencil lines inlaid around brick village pawns, Commission table with 3 seats | brick pawns, Blender |
| 11 | not law yet | 28 state tiles with 14 required marker; President's pen | Blender |
| 12 | CTA | board pull-back, A/B poll plates, end card (page, nerdlogic.co, LIKE/SHARE/SUBSCRIBE) | page DOM |
Families used: Blender PBR/instancing, brick pawns, transmission/particles, data bars, kinetic type/captions, audio (earshot bank + Openverse + cloned voice) = 6 (≥5).

## Audio brief
Marimba/vibraphone score (data-physical palette); the material's own foley: acrylic chair "toks", brass tenth-chair mallet note climbing a pentatonic scale with the count; ice-crack on the freeze, stamp on PASSED, a held low hit before the "not law yet" beat. Voice: OmniVoice clone, 17 breath groups, no pause cutting; earshot `critique` on the final MP4 is a gate (sync ≥45%, music present ≥62%, no dead air).

## Worker pool (standing rule 4 Dec 2026: reuse existing cloud sessions via create_trigger persistent_session_id)
| Session id | Title | Has installed |
|---|---|---|
| session_01TNPvSpgYiQBcRnopEcf3rj | MBH render: hook | bpy, pillow, repo checkout (stale: git pull first) |
| session_01TNPvSoBYAvQaCK2dpHseQE | MBH render: patti | bpy |
| session_01TNPvSpujxnjM3etjzfSrbg | MBH render: totals | bpy |
| session_01TNPvSq2v4HPnqz4yBtuA1i | MBH render: army + toll | bpy |
| session_01TNPvSnuG93WomVme7S4hPq | MBH render: eighteen + ask | bpy |
| session_01TNPvSmqPSZDaY2BNcdDZmi / session_01TNPvSosDsnU5fVgkE6q6qj / session_01TNPvSnD5uw6nUavU9JJXex / session_01TNPvSnob4ixQ7NQqHhc8jq | DELIM voice A / B(g6-9) / C(g10-13) / D(g14-17) | OmniVoice, torch, whisper (no bpy yet) |
| session_01TNPvSoUbbMCTSZuHv3TqA9 / session_01TNPvSm4wFHUfWDvKEvd9g4 / session_01TNPvSpJXtADvLaSBq5KPEU | PETRICHOR voice a / b / c | OmniVoice |
Archived (Kauva voice, MBH v2 renders) are not part of the pool unless unarchived.
