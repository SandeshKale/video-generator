# @nishit.ai avatar-explainer format (teardown, 27 Dec 2026)

## Evidence and confidence
Primary: **4 real video files** supplied by the user (all 720x1280, 30 fps, AAC): `DhWAtJoy5Zg` (40.4 s, "one key, 3 AIs"), `DhSYzUfI5Py` (51.1 s, "6 tools"), `DhRCv7II9ur` (57.0 s, "Wi-Fi"), `DhNazoVIxFe` (32.5 s, "Claude Code limit").
Method: frames at 2 fps (every tile inspected), 30 fps strips at cuts, full-res frames for geometry, ffmpeg scene detection, ebur128, faster-whisper `small` word times.
The videos are **not committed** (third-party copyright); only these notes are.
Secondary: ScrapeCreators listing of the account's last 10 posts (27 Dec): 9.1-64.4 s, median about 43 s; 197-2,645 plays; 58 followers at fetch time, so this is a **format reference, not proof that the format performs**.
A partial face/OCR pass over the 10 reels in a remote sandbox was never read back; nothing here relies on it.

## Observed

### Three layouts, hard-cut between them
| id | layout | what is on screen | captions |
|---|---|---|---|
| **S** split | graphic panel on top, presenter below, mint divider 6 px (at 1080 wide) with `#30D896`-ish colour | divider at **y = 0.455 H** (SY, RC) or **0.497 H** (WA, Nazo) | pill centred just above the divider |
| **F** full presenter | presenter full-bleed, punched in | face centre x 0.50, eyes about y 0.32, chin about 0.50 | pill at **y = 0.73 H**, often 2 lines; or a **numbered item card** ("2 ▢ Perplexity") at 0.73 H |
| **G** full graphic | motion graphic only, no presenter | UI mock, diagram or data object centred, y 0.05-0.65 | **none** in most G beats (voice carries it) |

Typical loop: **S (hook) → G (demo) → S → G → F (beat/section) → S → ... → S (CTA)**.

### Hook (first 2-3 s)
- Always **S** layout; voice starts at **0.00 s**; frame 0 already has a full graphic (payment notifications, chat window, speed readout, terminal) plus presenter plus caption.
- The graphic *changes on the words*: counter $55 → $214 and three rows stacking (WA 0-1.8 s), a red **STOP** stamp slams at 2.0 s; terminal lines append then "usage limit reached" (Nazo 0-1.5 s); 31 → 300 Mbps + "10X faster" chip (RC 2.8-3.5 s).
- Script opens on the viewer's pain or a claim: "Still paying for AI API keys? Stop!", "Your Claude Code limit just ran out mid-task.", "Most people only chat with Claude.", "Claude can now fix your slow Wi-Fi and make it 10x faster".

### Cut rhythm (ffmpeg scene > 0.12, seconds)
| reel | cuts | mean shot |
|---|---|---|
| WA | 3.90 7.10 10.57 14.73 16.17 18.30 21.30 26.60 29.63 34.87 37.50 | 3.4 s |
| SY | 4.77 5.97 10.60 11.87 16.17 18.10 19.93 23.83 25.93 31.00 32.67 37.37 39.37 45.33 | 3.4 s |
| RC | 2.87 5.00 8.47 15.30 18.73 20.43 26.60 33.17 37.33 41.33 42.60 51.53 | 4.4 s |
| Nazo | 2.80 5.77 9.37 19.50 22.17 27.00 | 4.6 s |
Inside a shot something keeps changing about every 0.5-1 s (typing, rows, highlights, cursor clicks).

### Transitions and motion
- Layout changes are **hard cuts**. The new caption fades in over about 3-4 frames; graphic elements slide, fade or scale in. A few G-to-G changes are short cross-fades (RC 4.0 s, WA 33.0 s).
- **No zoom ramp on the presenter** inside a shot. The "punch-in" is the S → F cut itself (same take, larger crop).
- Graphic vocabulary: browser window with typed URL, terminal with appended lines, chat box with typed prompt + send button, app cards, logo tiles with dotted connectors, node flows, comparison columns with FREE/VS badges, funnel with percentages, red circle annotations, rubber-stamp words, green check badges, mouse cursor clicking, toast/notification rows.
- Honesty labels exist: small "example" / "example data" tags.

### Captions
- Sans, heavy (about 800), sentence case, **2-5 words** per chunk, 1-2 lines.
- **Dark rounded pill** (`#0E1420`, radius from full pill to about 14 px), height about 100 px at 1080, type about 50 px in S and 62 px in F.
- **Word-by-word reveal:** words not yet spoken are dim grey; spoken words turn white; **keywords are mint green** ("API keys?", "ran out", "a dollar more", comment words).

### Colour and type
Background very dark navy (`#0C1420`, sometimes a soft radial glow: teal, red for cost, purple); white cards; mint `#30D896` as the only brand accent; red for cost/problem. Display type is a rounded grotesque similar to Sora/Manrope 800 (family not identified); UI text is system-like; code is mono.

### Presenter
One person, chest-up, facing camera, holding a lapel mic in one hand, other hand gesturing, smiles often, eyes on lens. Bright office with glass walls and plants (two backdrops across reels), warm, sharp, background slightly soft. In S layout he sits centred in the lower half with head width about 0.22 W.

### Audio
| reel | LUFS-I | true peak | LRA | words/s | gaps > 0.3 s |
|---|---|---|---|---|---|
| WA | -16.1 | -2.1 | 2.5 | 2.95 | 23 |
| SY | -16.1 | -2.9 | 2.8 | 2.86 | 2 |
| RC | -16.1 | -2.8 | 2.8 | 3.19 | 26 |
| Nazo | -14.1 | -0.9 | 3.0 | 3.51 | 9 |
Language English (Indian accent). 20 ms RMS: p05 -38 to -48 dBFS, speech median -22 to -26.
**Music and SFX are not established:** nothing here can listen, and the levels alone do not separate a quiet bed from room noise. Treat "soft bed + UI clicks/whooshes" as inferred.

### Script structure
1. **Hook** 0-4 s: pain or bold claim.
2. **Bridge** 4-9 s: name the thing ("This is X", "There's a free tool called X").
3. **Mechanism** 9 s to about 75 %: numbered items or steps, one graphic each; second-person imperatives ("Open..., switch to..., type...").
4. **Payoff** about 75-88 %: the result ("Your session doesn't stop.", "you get a better answer").
5. **CTA** last 4-6 s: "Comment **WORD** and I'll send you ... Follow for more AI tricks like this." Graphic: Instagram comment box typing the keyword, then a "sent" reply bubble. Layout S.

## Inferred (not proven by the files)
- The graphics are built with a web/motion tool; the presenter is a real take or a high-quality avatar. **We cannot tell which from the pixels**, and the backgrounds look possibly AI-generated.
- Easing, exact font family, music bed, SFX design.
- Why it is paced this way (retention); the account is too small to validate it.

## Pipeline template (what `tools/avatar-explainer` implements)
Canvas 1080x1920, 30 fps, about 35-55 s, 3.0 words/s.
| # | share of runtime | layout | content | caption |
|---|---|---|---|---|
| 1 | 0-7 % | S (split 0.47) | hook object animating on words | pill at divider |
| 2 | 7-15 % | G | reveal the named thing | none |
| 3 | 15-22 % | S | why it matters | pill |
| 4 | 22-30 % | F + step card "1" | section beat | card |
| 5-10 | 30-75 % | alternate G / S / F, one numbered step each, shot 2.5-5 s | mechanism | pill in S and F |
| 11 | 75-86 % | G then F | payoff, honest limit | pill in F |
| 12 | 86-100 % | S | comment keyword + follow | pill |
Rules: hard cuts; caption fade 0.1 s; voice at 0.0 s; no presenter zoom ramp; mint only for keywords/accent; "example"/"illustration" tags on mocked UI; text inside x 90-990, nothing important below y 1536 (our stricter rule; the references put the F card around y 1400).

### Deliberate departures from the reference
- **Accent and handle:** brand lime/mint on navy, `nerdlogic.co`; we copy the grammar, not their assets, copy or likeness.
- **Caption pill:** the repo's standing rule (12 Nov) says plain captions with no background. The reference uses a pill and this task asks for the reference format, so the pill is on and `captions.pill=false` in the config restores the house style.
- **Blender-only animation rule (19 Nov):** not applied; the reference is 2D UI motion, built here as HTML driven by `__seek(t)`.
