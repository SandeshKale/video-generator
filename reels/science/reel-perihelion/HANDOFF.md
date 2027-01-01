# HANDOFF — Perihelion reel (staged 13 Dec 2026; built and rendered 15 Dec 2026)

**Update 15 Dec:** `reel.mp4`, `cover.png`, `caption.md`, `qa/scorecard.md` are done. Not shippable yet (voice/mix unheard; Hook/Polish/Realism scored 7). **The hook word "कल" is correct only for a 2 Jan post: if publishing slips to 3 Jan, re-take voice group g1 with "आज" (and the caption's first line), then re-time and re-render.** The reel-render-guardrails skill named below does not exist in this environment.


**Update 1 Jan 2027:** fix pass done and re-rendered; see `qa/scorecard.md`. The 15 Dec note below is history.

Target: Shastra ya Science, publish **Sat 2 Jan 2027**. Nothing has been posted, scheduled or uploaded anywhere.

## Done on this branch
- `source/clips/`: all 12 Grok clips from Drive, unchanged. `site/clips/`: VP9 WebM copies for the render.
- `qa/clip-gate.md`: format, hard-cut, motion and physics checks. **s22 has a hard cut at 3.75 s** and s12 has an unsourced smoke puff from about 2.5 s; windows avoid both.
- `script.json` / `script.md`: 16 sentences in 10 breath groups, 154 words (budget ~165), numbers ledger, picture plan per group, clip windows.
- `caption.md`: cover text, Hindi and English captions, exactly 5 hashtags, Facebook caption (197 characters), publish-day re-checks.
- `sources.md`: fact sources, still credits and licences, on-screen truth tags, alt text.

## What remains (for the finishing Claude Code session)
Finishing session: Sandesh's El Niño Claude Code session, after the 15 Dec 07:30 IST quota reset. Build only: post, schedule or upload nothing.

1. **Voice.** OmniVoice clone, speed 1.0, one voice from the liked opening take, one take per breath group (10 groups in `script.json`), room-tone pauses from each sentence's `pause_after`, Whisper coverage gate 0.93–1.08, pronunciation check on every proper noun and number (तीन जनवरी, आठ बजकर तीन मिनट, चौदह करोड़ इकहत्तर लाख, पंद्रह करोड़ इक्कीस लाख, पचास लाख, एक सौ पच्चीस, सत्रह, साढ़े तेईस, ऑस्ट्रेलिया, नर्डलॉजिक). ~165-word budget; never speed narration up.
2. **Render.** Build `site/` (index.html, scenes.js, timing.js) with its own palette and components, not Quadrantids'. Motion on every frame; numbers as animated visuals that read on mute; Devanagari proofread on frames; safe zones. `bun scripts/render.mjs`, mix to stereo −14 LUFS, finish to 1080x1920, 30 fps, exactly 60.00 s, faststart → `reel.mp4`. Use the reel-render-guardrails skill (source lint, live-page audit, mp4 check, eyes-on frame review).
3. **Cover.** Render `cover.png` with `cover-build.mjs`; text "सूरज पास, फिर सर्दी?" (in `caption.md`).
4. **End card.** nerdlogic logo (`site/profile.jpg`), never `profile_creator.jpg`; check by eye on a frame pulled from the delivered `reel.mp4`.
5. **Scorecard.** `qa/scorecard.md`, independent 7 axes (Hook, Story, Motion, Voice, Mix, Polish, Realism), in the Quadrantids format. Not started; no scores given yet.

## Files the finishing session needs that are not in this folder
All are in the repo, on branch `claude/reel-quadrantids` (not on main). Copy them with `git checkout origin/claude/reel-quadrantids -- <path>` and move them into this folder:
- Voice reference take: `reels/science/reel-quadrantids/audio/takes/ref.wav` (the liked opening take; REF_TEXT is in that folder's `voice/build_voice.py`, line 86).
- Voice scripts: `reels/science/reel-quadrantids/voice/` (build_voice.py, asr_check.py, coverage_gate.py, hnum.py, pause_rules.py).
- Pipeline tools: `reels/science/reel-quadrantids/tools/` (pause_inject.py, mix.py, finish.py, make_timing.py, events.mjs, shots.mjs, overlay-lint.mjs, pixel-safe.mjs, text-audit.mjs, prov_timing.py, pause_rules.py) and `cover-build.mjs`.
- End-card logo: `reels/science/reel-quadrantids/site/profile.jpg` (nerdlogic logo). Do not use `profile_creator.jpg`.
- Fonts: `reels/science/reel-quadrantids/site/fonts/` (Devanagari fonts; pick a different display face for this reel's own look).

Inputs now in this folder: `docs/brief-draft.md` and `docs/clip-verification.md` (Sandesh's brief and clip check, copied 13 Dec). Clip originals are also in Google Drive folder "grok clips / Perihelion - Suraj sabse paas"; all 12 are already in `source/clips/`. Model weights (OmniVoice, faster-whisper medium, WavLM) download from Hugging Face on first run.

## Rules to keep
- On-screen tilt **23.5°** (footnote 23.44°) to match the spoken "साढ़े तेईस".
- "50 लाख km / 3.3%" is always against the **July** farthest point, never the average.
- Never say distance has zero effect: keep the line "दूरी का असर छोटा है, पर है".
- s03 is UV false colour; s20 is from a 1985 B&W photo. Their tags are in `sources.md`.
- Hook "कल धरती…" is true only for a 2 Jan publish. If the date moves, re-record g1 with "आज".
- Shared pipeline files on main were not touched.

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: `assets/fonts/LICENSE-OFL.txt` only. Main settled the same clash on 19 Dec by keeping main's merged copy of the file.
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
