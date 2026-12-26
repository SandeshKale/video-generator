# Publishing-sheet audit (16 Dec 2026)

| Item | Result | Evidence |
|---|---|---|
| MP4 1080x1920, 30 fps, 60.00 s, stereo | PASS | ffprobe: 1080x1920, 30/1, 1800 frames, 60.000000 s, AAC 2 ch 48 kHz |
| Loudness -14 LUFS +-1 | PASS | ebur128 I -14.0 LUFS, LRA 1.9, TP -1.4 dBFS |
| Size < 100 MB | PASS | 54,550,110 bytes |
| Decodes clean | PASS | ffmpeg -xerror exit 0, no output |
| Cover <= 5 words | FAIL | 80 / 4 JAN . 2027 / टूटते तारे = 6 tokens (4 JAN 2027 is a mono date line) |
| Cover purpose-built, 3-up legible | PASS | cover-build.mjs static composition; giant 80 + band readable |
| Cover uses nerdlogic logo, no personal photo | FAIL | cover-build.mjs loads site/profile_creator.jpg (personal photo chip) |
| Hindi + English captions | PASS | caption.md lines 5-15 |
| Exactly 5 hashtags | PASS | python regex over whole file: 5 (#Quadrantids #MeteorShower #Astronomy #ShastraYaScience #nerdlogic); YouTube tags are plain words |
| Facebook caption < 250 chars | PASS | 212 chars |
| Alt text <= 1000 chars | PASS | 780 chars, but it names the old handle (see below) |
| First comment has sources list | FAIL | "First comment" holds setup tips only; sources are in a separate "Sources" section |
| YouTube Shorts sheet | PASS | title, description, tags present |
| AI voice / AI clip disclosure | PASS | caption.md l.10, 12, 15, YT description; on-screen AI tags per script.md |
| Handle nerdlogic.co, no old handle | FAIL | alt text l.32 "@sandesh_explains"; **rendered end card (frame at 58 s) shows "@sandesh_explains"** (site/scenes.js line 227) |
| End card uses nerdlogic atom logo | PASS | frame 58 s shows lime atom-in-brackets; site/profile.jpg is not the creator photo |
| Hindi CTA like/share/subscribe | PASS (spoken+shown) | script.json s20 "लाइक, शेयर, सब्सक्राइब — नर्डलॉजिक डॉट को"; LIKE/SHARE/SUBSCRIBE buttons. Note: spoken brand ends "डॉट को" (fine, "dot co"); needs human listen |
| Facts vs ledger | MOSTLY PASS | peak 4 Jan 03:25 UT = 08:55 IST, ZHR 80, 41 km/s, 147,600 km/h, 164x, 28 s, 12 km, 2003 EH1, Bootes RA 15h28m Dec +50, active 28 Dec-12 Jan all match ledger |

## Unverified / inconsistent
- Peak time (IMO page never opened) and Moon 12% (one source 19%) are tier B; caption states ~12% flatly. Re-check 3 Jan.
- caption.md Sources cites "AMS lists ~25/h" and "Star Walk ZHR 120": not in script.md ledger (ledger says Wikipedia/AMS say 120). Inconsistent: AMS is attributed 120 in ledger, ~25 in caption.
- Caption says "New Moon 8 Jan"; ledger says 7 Jan 20:24 UT (= 8 Jan IST): consistent only if stated as IST.
- Caption "रोड़ा" fine; "सप्तऋषि के पास" radiant is near the Dipper handle per ledger: ok.
- Large-v3 mis-heard "साढ़े तीन से पौने छह" and g10 tail; voice/mix unheard.

## Edits needed
1. site/scenes.js line 227: replace `'@sandesh_explains'` with `'nerdlogic.co'` (and then delete or change the h2 line 228, which already shows `nerdlogic.co`, e.g. make line 227 the big handle `nerdlogic.co` and line 228 a short tagline, or keep 228 and drop 227). Re-render the last slice (end card, ~54-60 s) and splice; re-verify frame at 58 s and loudness.
2. caption.md line 32: old `with the handle @sandesh_explains and Like, Share...` -> `with the handle nerdlogic.co and Like, Share...`.
3. cover-build.mjs: `const prof = b64('site/profile_creator.jpg');` -> `b64('site/profile.jpg');` and drop the date line or shorten: `<div class="dt">4 JAN · 2027</div>` -> remove (cover = "80" + "टूटते तारे" = 3 words), or change to `4 JAN` and accept 5 tokens... safest: remove. Then `bun cover-build.mjs`, re-view cover.png (chip logo has a dark bg; ember ring stays).
4. caption.md "## First comment": append a sources line, e.g. `Sources: Wikipedia "Quadrantids" (41 km/s, radiant, 2003 EH1); IMO 2027 calendar (ZHR 80, peak 4 Jan 03:25 UT, via search snippets); EarthSky; American Meteor Society; own arithmetic (41x3600=147,600; /900=164; 1,150/41=28 s).`
5. caption.md Sources "Real counts" line: change `American Meteor Society (lists ~25/h for dark skies)` to match the ledger or verify; ledger says AMS/Wikipedia give 120, so reword to `Real counts are lower than ZHR (AMS and Star Walk list 120 as ZHR; IMO 80 used)` unless ~25/h is verified first-hand.
6. caption.md "New Moon 8 Jan" -> "New Moon 8 Jan (IST; 7 Jan 20:24 UT)".
