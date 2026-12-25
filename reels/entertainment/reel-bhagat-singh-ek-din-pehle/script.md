# भगत सिंह: 23 साल, एक दिन पहले — script, style record, shot table
Two-sentence test: the hanging was fixed for 24 March, so it happened on the evening of 23 March, a day early; the reel walks the viewer through who, how old, what he did and said in 1929, and lands on the date shifting back one day. Nothing is posted; build-only (25 Dec 2026). Script source: Drive `march-2027-v2-script-6-bhagat-singh-2026-12-22.md` (v2, creator-approved structure). Slug/branch `claude/reel-bhagat-singh-ek-din-pehle`; publish target Tue 23 Mar 2027 7 PM IG (backup Mon 22 Mar: swap line v15 to "कल, छियानवे साल पूरे होंगे। शहीद दिवस।").

## Why this reel (not from Instagram data this round)
The creator reported 5/5 re-rolls done for this reel on 25 Dec; no branch for the slug existed. Picked up in the existing RAPP-8 / Mangal / April-01 session; nothing of the other sessions' branches was touched. Facts: `research/sources.md`.

## Style record
- Lemo `archive-lighttable` (runner-up `newsreel`), adapted: objects with catalogue-style dates pinned to them, one signal colour (date-red) for every mark, quiet precise type. Not a light table (the footage is the world), and there are no real archive objects: every picture is symbolic AI video or drawn sheets, labelled "AI दृश्य · सांकेतिक".
- Three invariants kept: (1) one signal colour only (red = the date that happened; brass = measurements; cream = everything else); (2) every number lives on an object (a date sheet, a day counter, a clock dial, a 116-cell tracker); (3) one reading per screen.
- Own palette/type (new for this repo): ink `#0B0A0C`, parchment `#EADFC6`, brass `#C9A24A`, date-red `#E0482F`; Tiro Devanagari (headlines/dates) + Noto Sans Devanagari 700 (captions) + IBM Plex Mono 600 (labels, counters).
- Through-line object: a 22 | 23 | 24 March date strip at the top of every frame. 24 is struck through and 23 turns red on "एक दिन पहले"; it never leaves until the end card. Bespoke object per shot: struck calendar sheets (hook), three name cards, day odometer, quote card with a loudness trace (words light as spoken), "भाग जाना" crossed out + arrest stamp, 116-cell hunger-strike tracker, clock dial with a 7:15–7:30 arc, the date moving back one day, a 1931→2027 year counter, a comment box that types the tribute word, then LIKE/SHARE/SUBSCRIBE and the end card.

## Benchmark to beat (previous vertical reel in this session: RAPP-8 footage build, self-scored 8s)
New here: (1) a through-line date strip that changes state at the story's pivot; (2) words of the quote light up as the voice reaches them with a live loudness trace; (3) every one of 12 shots has its own object (RAPP-8 had 6 footage-backed objects); (4) voice built from 17 sentence-sized takes after a 22-word hook take could not be paced under 3.6 words/s as one take.

## Shot table (voice groups v1..v17 map to shots g1..g12; windows are speech-timed in `qa/used-windows.json`)
| shot | voice | footage (window of the Drive clip) | object | asset families |
|---|---|---|---|---|
| g1 hook | v1–v2 | shot01 re-roll (blank gridded parchment, slow push) | 24 sheet struck, "?" placeholder, 23 sheet slams in, chip "तय → हुआ" | AI video, DOM sheets, kinetic type |
| g2 who | v3–v4 | shot02 (silhouette walking a barred corridor) | three name cards, location + year cards | AI video, cards |
| g3 age | v5–v6 | shot11 (empty railway platform, a walker) | day odometer to ~8,577 | AI video, counter |
| g4 1929 | v7–v8 | shot05 re-roll (assembly-style building, push-in) | date headline + "उनका कहना था" quote card | AI video, type |
| g5 leaflet | v9 (quote and lead-in in one take) | shot10 re-roll (hands on a typewriter) | quote lit word by word + loudness trace | AI video, kinetic type, generative bars |
| g6 arrest | v11 | shot12 (a young man walks through a mustard field; stands in for the missing crowd shot) | "भाग जाना" crossed out, pin that stays, "गिरफ़्तारी दी" stamp | AI video, SVG/DOM |
| g7 fast | v12 | shot06 re-roll (a man seated, back to camera, untouched plate) | 116-cell day tracker | AI video, grid counter |
| g8 day | v13 | shot03 re-roll (man at barred window, sunset) | clock dial, 7:15–7:30 arc | AI video, SVG dial |
| g9 payoff | v14 | shot08 (a candle flame, window after the dissolve) | 24 struck → 23 sheet, three dots | AI video, DOM sheets |
| g10 peg | v15 | shot09 (modern tricolour; only on "आज") | 1931→2027 year counter | AI video, counter |
| g11 ask | v16 | shot07 (old book, pages turning) | comment box typing "श्रद्धांजलि" | AI video, DOM UI |
| g12 CTA | v17 | shot07 second window | LIKE · SHARE · SUBSCRIBE | AI video, buttons |
| end 57–60 s | — | none | nerdlogic roundel, handle, buttons, embers | brand, particles |
Families used: AI video, DOM/SVG data objects, kinetic type, counters, generative traces, brand end card, synth score + SFX, cloned voice = 8 (≥5). No stills with Ken Burns; the only non-footage scenes are the end card and the data objects over footage.

## Known deviations from the Drive script
- shot04 (shot list slot ARREST) was delivered as a sepia close-up of an elderly speaker, not a crowd seen from behind: **RE-ROLL** (see `qa/semantic-qc.md`); ARREST uses shot12 instead, and shot04's re-roll prompt is in `qa/reroll-prompts.md`.
- The hook line was split into two voice takes (v1, v2) and the long leaflet sentence into v9/v10, because the 22-word hook take ran at 3.9–4.3 words/s at speed 1.0.

## Voice record (25 Dec)
OmniVoice clone of the liked opening take (`voice/ref/h1_ref.wav`), 16 breath-group takes (`audio/qc3.json`), gate: Whisper coverage 0.93-1.08, terms, pitch/timbre, no internal gap > 0.75 s, <= 3.6 script words/s. **Deviation (the model's own speed setting, as the creator directed on 25 Dec):** four takes (v2 hook line, v8, v9 leaflet quote, v14) could not reach <= 3.6 words/s at speed 1.0 (they ran 4.0-4.7 because the lines are made of short function words) and were generated with the model's own speed parameter at **0.74** (slower, never faster); reworded alternatives, dandas and ellipses did not change the pace. v1 (hook) kept the take with the closer pitch although Whisper spelled "फाँसी" as "पासी" (ratio 71). Nothing was sped up or pause-cut after generation.

Second pass (25 Dec): v9 re-recorded for new wording ("पर्चे में लिखा था"; speed 0.74, 3.14 words/s). Two rewordings of v2, v8, v9 and v14 each (heavier words, more commas/dandas) were tried at speed 1.0: they still ran 4.3+ words/s, so the 0.74 takes stay. End card moved from 55.7 s to 54.4 s because the voice now ends at 52.1 s.
