# reel-quadrantids — "Naye saal ki pehli baarish — aasmaan se." (60 s, Hindi, nerdlogic.co)

Shastra-ya-Science mode: **one scale question** (how fast is a shooting star, really?), **one verified calculation**, assumptions stated, **one concrete visual comparison** (Delhi→Mumbai), honest caveats kept. Publish target **3 Jan 2027** (the evening before the 3–4 Jan watch night). Re-check the two flagged figures on publish morning.

## Why this reel
The topic, draft script and 12 reference stills/clips came from the creator's brief (`brief-draft.md`, `GROK-PROMPTS.md`, 10 Dec 2026). **I did not refresh `insights/ig-posts.json` for this reel** (no fresh Instagram pull is possible from this sandbox, 429 as before), so the "pick from Instagram data" rule is satisfied only by the creator's own choice, not by a report row — flagged, not hidden.

## Benchmark to beat (previous vertical reel: `reel-el-nino-sardi`, last measured 8/8/7/7/8/7/8, NOT shippable)
El Niño's ceiling: NOAA/NASA stills + map camera + cut transitions (whip/rise/push), one cold palette, no moving footage at all. This reel must do visibly more:
1. **Moving footage in every scene** (12 generated/real clips seeked as a pure function of `t`) — El Niño had zero video.
2. **A through-line instrument that carries the one calculation**: the speed odometer / ruler that starts in scene 1 and is *the* object of the maths scenes (41 km/s → 147,600 km/h → 164× → 28 s).
3. **The truth-label rule from reel-04**: every illustrative element is tagged (AI clip, schematic Dipper, clock = mood shot) and the peak is drawn *after sunrise* on a real IST time ribbon.
4. A bespoke object per claim (night-clock ribbon, radiant fan, bar race on a log scale, Delhi→Mumbai race lanes, caveat card) — no reused card.

## Verified facts ledger (tier A = primary read first-hand; B = secondary/consistent across ≥2; C = single/unconfirmed)
| Claim | Value used | Tier | Source / note |
|---|---|---|---|
| Peak | IMO ≈ 03:25 UT Mon 4 Jan 2027 = **08:55 IST**, ±2.5 h | **B** | Quoted by the brief from IMO 2027 calendar via secondary sites; Star Walk ≈ 03:30 UT. **The IMO page itself could not be read here** (imo.net was added to the environment allow-list but the fetch was refused by the permission classifier). Script says "सुबह नौ बजे के आसपास", on-screen "≈ 8:55 IST (IMO)". |
| Alt. peak | EarthSky 05:47 UT = 11:17 IST | B | web search result; both are daytime in India → advice unchanged |
| Best India window | 03:30–05:45 IST, 4 Jan | B | brief (timeanddate Delhi: astro twilight 05:50, sunrise 07:14) — not re-derived here |
| ZHR | **80** (IMO), range 60–200 | B | IMO shower pages list ZHR 80; Wikipedia/AMS say 120; IMO figure used. "Under perfect sky; real counts lower" is spoken |
| Rate | 3600 ÷ 80 = **45 s** | calc | ideal sky only |
| Speed | **41 km/s** | B | Wikipedia (JRASC 47) 41 km/s; a 2003 EH1 theory gives 40.2 km/s — "इकतालीस" kept |
| km/h | 41 × 3600 = **147,600** | calc | |
| Plane | ≈ 900 km/h (cruise) | assumption | typical 850–950 |
| Ratio | 147,600 ÷ 900 = **164×** | calc | |
| Delhi–Mumbai | ≈ 1,150 km | assumption | air distance |
| Plane time | 1,150 ÷ 900 ≈ 1.28 h ≈ **77 min ("सवा घंटा")** | calc | **Draft said "about two hours" — that is gate-to-gate with taxi/climb; it contradicts the 900 km/h assumption, so the script uses 77 min.** |
| Meteor time | 1,150 ÷ 41 = **28 s** | calc | |
| Blink | 41 × 0.3 ≈ **12 km** | calc | blink ≈ 0.3 s assumption |
| Moon | waning crescent ≈ **12 %** lit (one source says ≈ 19 %; EarthSky ≈ 13 % at 3–4 am, Orbital Radar 11 %) | B | **re-check publish morning**; new Moon 7 Jan 20:24 UT |
| Parent body | 2003 EH1 (asteroid), "माना जाता है कभी धूमकेतु" | B | Jenniskens 2003; possibly related to comet C/1490 Y1 (Wikipedia) |
| Radiant | Boötes (RA 15h 28m, Dec +50°), near the Big Dipper handle | B | Wikipedia |
| Name | from Quadrans Muralis (Lalande 1795), not on the IAU list of 1922 | B | Wikipedia — on screen only |
| Active | 28 Dec – 12 Jan | B | Wikipedia |

## Script (Devanagari, 171 words — voice never sped up; pauses designed)
Group → text (script.json is the source of truth).

| g | text | words / picture |
|---|---|---|
| g1 | नए साल की पहली बारिश — आसमान से। चार जनवरी — एक घंटे में अस्सी तक टूटते तारे। | HOOK: shot 01 meteor + headline from frame 0 |
| g2 | ये हैं क्वाड्रैंटिड्स — साल की पहली बड़ी उल्का वर्षा। अस्सी प्रति घंटा, अँधेरे आसमान में — यानी हर पैंतालीस सेकंड में एक। असल में, कम। | shot 02 watcher + shot 03 fireball + ZHR dial |
| g3 | पीक सुबह नौ बजे के आसपास है — सूरज निकल चुका होगा। देखना है, तो साढ़े तीन से पौने छह जागिए। | shot 05 clock (dial covered by stamp) + IST ribbon |
| g4 | ठिकाना — रेडिएंट — सप्तऋषि के पास, बूटीज़ तारामंडल में। आधी रात के बाद, उत्तर-पूर्व में चढ़ता है। | shot 07 + schematic Dipper + radiant fan |
| g5 | ये कण किसके? दो हज़ार तीन ई एच वन — एक क्षुद्रग्रह, माना जाता है कभी धूमकेतु। उसकी छोड़ी धूल, हर साल। | shot 09 asteroid (AI illustration, tagged) + parent card |
| g6 | रफ़्तार? इकतालीस किलोमीटर प्रति सेकंड। यानी एक घंटे में, एक लाख सैंतालीस हज़ार छह सौ किलोमीटर। | odometer (the ONE calculation, step 1) |
| g7 | जहाज़ — करीब नौ सौ किलोमीटर प्रति घंटा। ये कण, उससे एक सौ चौंसठ गुना तेज़। | shot 12 plane + log-scale bar race (step 2) |
| g8 | दिल्ली से मुंबई — जहाज़ को सवा घंटा, इस कण को अट्ठाईस सेकंड। पलक झपकते, बारह किलोमीटर। | shot 14 mountains + race lanes (step 3) |
| g9 | चाँद सिर्फ़ बारह प्रतिशत। कभी टूटता तारा देखा है? चार जनवरी, सुबह चार बजे उठेंगे? | shot 20 Moon + shot 15 + caveat card + question |
| g10 | उसे भेजिए, जो आसमान देखता है। लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को। | shot 17 sky → shot 22 loop echo → end card (photo, @sandesh_explains, LIKE·SHARE·SUBSCRIBE) |

Caveats on screen (not only spoken): ZHR is the *ideal* rate; peak ±2.5 h; January fog on the north-Indian plains hides the sky, the hills (Ladakh, Spiti, Himachal) are best; face north-east, lie down, 20 min for the eyes, no telescope.

## Clip gate (all 12 viewed; ffprobe + frame diff)
All 480×854, 24 fps, 145 frames; every clip moves (frame-diff mean 0.55–10.5). Re-encoded to VP9 all-intra, Lanczos to 720×1280, audio dropped.
- shot 05 clock: numerals fully readable, hands ≈ 10:08 — **mood shot only; the dial is covered by an MG time stamp** so the viewer never reads 10:08 against "8:55".
- shot 07: **only six stars visible, not the seven of the Dipper** — not presented as the Big Dipper; a drawn schematic Dipper is overlaid and tagged "तारा-नक्शा सांकेतिक".
- shot 09 asteroid: AI illustration, tagged "सांकेतिक: कलाकार की कल्पना", not 2003 EH1.
- shot 12: reads as an airliner with a red engine glow — tagged "सांकेतिक (AI क्लिप)". No airline text.
- shot 14: Grok added meteors to the still — fine, AI clip tag. Shots 01/02/03/05/09/12/14/15/17/20/22: all carry an on-screen "AI क्लिप / सांकेतिक" or are real-photo-derived; the credit line in caption.md says so.
- Clip audio dropped (shot 03 and 12 were loud).

## Style record — "Eyepiece Log" (new identity, not El Niño's Teko/cold-blue map system)
Night ink `#050914` ground, frost-white text `#e8f0ff`, **ember `#ff8a3d` = the meteor / speed**, **ice `#7fd8ff` = the watch window / time**, **lemon `#ffd166` = caveat**, steel `#9fb2c8` = the plane. Fonts: **Rozha One** (Devanagari + Latin display, newly vendored), Noto Sans Devanagari 700 (body), IBM Plex Mono 600 (labels), Inter 700 (numerals). Components: circular **eyepiece reticle** (ring with degree ticks), angular corner brackets, a mono bearing readout, ticked rulers — not cards/pills. Texture: a faint drifting parallax star-dust + slow reticle sweep (pure `t`). Through-line: the **night-clock ruler** (00:00–09:00 IST) at the top and the **speed odometer**.

## Asset families (≥5–6, one per scene primary)
1 generated video clips (12) · 2 SVG/DOM instruments built from the data (ribbon, radiant fan, odometer, bar race, race lanes, dials) · 3 schematic star-chart (drawn Dipper + Boötes) · 4 kinetic type (Rozha) · 5 Phosphor/tabler icons (plane, moon, clock, send) · 6 nerdlogic logo + brand (end card) · 7 film-grain overlay (`film-grain.webm`, multiply, low) · 8 synth score + CC0 UI/whoosh SFX + cloned voice.

## Build results (10 Dec 2026)
- **Final spoken script:** `script.json` (20 sentences, 10 breath groups, 171 words, ~167 spoken Hindi tokens). Deliberate change vs `brief-draft.md`: the plane time is "सवा घंटा" (1,150 km ÷ 900 km/h ≈ 77 min) instead of "about two hours", because two hours is gate-to-gate and contradicts the stated 900 km/h assumption. The on-screen check line reads "जहाज़: 77 मिनट (1,150 ÷ 900)".
- **Voice:** OmniVoice clone of `audio/takes/ref.wav`, one take per breath group, never sped up, no tempo change. Pauses injected with room tone (`tools/pause_inject.py`, rules shortened for this fast-paced reel: clause .13 s, sentence .28 s, question .42 s). Voice ends at 55.89 s, leaving a 4.1 s end card. Whisper-medium coverage (0.93–1.08): all 10 groups pass; **g10 (the CTA) was re-rolled (new seed) and now reads 0.946** (was 0.919); g5 0.939 (thin margin, kept). The coverage transcription pads each take with 1 s of room tone because Whisper drops short tails at the file end; large-v3 (unpadded) still drops the g10 tail. Large-v3 also heard "साढ़े तीन से पौने छह" as "3.30 से 4.45" (Whisper-medium heard it correctly); needs a human ear.
- **Clips:** 12 AI-generated clips, all labelled "AI क्लिप · सांकेतिक" on screen (hook, watch, parent, speed, plane, race, moon, ask and end scenes) or covered by a drawn graphic: shot 05 (clock reads ≈10:08) is blurred behind a drawn dial; shot 07 shows 6 stars so a drawn schematic Big Dipper is used and tagged "clip stars ≠ chart"; shot 09 asteroid carries "सांकेतिक: कलाकार की कल्पना · 2003 EH1 की तस्वीर नहीं"; shot 12 airliner carries the AI tag. Clip audio is dropped.
- **Source status:** the IMO calendar page and EarthSky could not be opened from the build sandbox (proxy refused; not worked around). The peak time 03:25 UT is therefore tier B (search snippets), and the on-screen label says "IMO अनुमान, ±2.5 घंटे". Wikipedia (read in full) covers 41 km/s, radiant, dates, naming and 2003 EH1.
- **Instagram data:** not refreshed in this environment (the topic was chosen by the creator's brief).
- **Asset families (10):** AI video clips (12), SVG/DOM data objects (clock, ruler, dial, bar race, orbit), generative star-dust canvas, kinetic Devanagari type, drawn constellation schematic, photographic Moon clip, procedural film grain + light sweep, event-driven synth score, CC0/earshot SFX, cloned voice. No cartoon humans. No Blender 3D in this reel.
- **Validation:** `change-cadence` 0 stretches over 2 s (longest 1.0 s); `overlay-lint` (0.5 s) leaves only transient entrance/exit overshoots during scene transitions; mix −14.2 LUFS, −1.5 dBTP, voice over music + SFX median 25 dB, min 15.9 dB; earshot (final mix) launch-grade, 0 major.
- **Ledger additions (reviewer note):** Everest 8.849 km (commonly cited summit height) and a cruising airliner ≈ 11 km (typical, approximate) are reference rulers on the 12 km scene, labelled "≈". The Delhi radiant altitudes 17° / 27° / 46° at 02:30 / 03:30 / 05:30 IST are our own calculation (Delhi 28.6° N, 77.2° E; radiant RA 15h28m, Dec +49.5°) and are labelled "हमारी गणना" on screen. The moonrise time and the IMO moonlight line from the brief were removed from the screen because they could not be verified first-hand here.
