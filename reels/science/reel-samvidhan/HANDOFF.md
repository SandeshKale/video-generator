# Samvidhan haath se likha reel: handoff to the finishing session (Claude Code)

Staged on 13 Dec 2026 in Claude Duet. Build only. **Post, publish and schedule nothing.** Publish target is Mon 25 Jan 2027 (Republic Day eve; the voice says "कल गणतंत्र दिवस है").
Branch `claude/reel-samvidhan`, folder `reels/science/reel-samvidhan/`. Read `script.md` first (facts ledger, shot list, shot09 swap, build steps), then `qa/clip-gate.md`.

## Why it stopped here
This session couldn't reach huggingface.co (voice and QA models) and had no Chromium to render with. Nothing was recorded, rendered or scored. **The page has never been seen rendered.** The `reel-render-guardrails` skill wasn't available to this session (it isn't in the repo either), so its standard couldn't be loaded; follow it in the finishing session if you have it.

## What remains, in order
1. **Voice (OmniVoice).** `python3 voice/build_voice.py 1.0`: speed 1.0, never faster, cloned from `audio/takes/ref.wav` with its REF_TEXT 'ब्लिंकिट और ज़ेप्टो से कहा गया, दस मिनट बोलना बंद करो।' (the same liked take as the other reels). It runs breath groups g1–g9 from `script.json` (field `B`), with pause injection over room tone (`tools/pause_inject.py`, `voice/pause_rules.py`). Re-roll single groups with `RETRY=g3,g7`.
   - Gates: `python3 voice/coverage_gate.py` (Whisper coverage 0.93–1.08 on every group; it already maps 1,45,000 / 800 / 395 / 250 to their spoken words) and `python3 voice/pron_check.py`.
   - **Ear-check flags** (listen to each, re-roll the group if wrong): रायज़ादा, प्रेम बिहारी नारायण, खुशनवीस, नेहरू, फ़ीस, एक लाख पैंतालीस हज़ार, पंचानवे (तीन सौ पंचानवे), ढाई सौ, औसतन, अनुच्छेद, वसंत कृष्ण वैद्य, शांतिनिकेतन, लाइब्रेरी, कॉपी पेस्ट, नर्डलॉजिक डॉट सी ओ. Also listen for a respectful, warm tone in g3–g4 and g8 (no jokey read of the "एक पैसा नहीं" line).
   - **Overrun risk:** 158 words in about 57 s. g7 (7.0 s window, 22 words) and g9 (14 s, 39 words) are the tightest. If a group overruns its window, trim words in `script.json` (both `B` and `cap`) and re-run; never speed up. If you trim, keep the caveats in `script.md` (ranges only, "औसतन … करीब आठ सौ").
   - The real voice overwrites the provisional `audio/timeline.json`.
2. **Caption timing.** `python3 tools/make_timing.py` → `site/timing.js`. The current file is provisional, from `tools/est_timeline.py` at 2.9 words/s. Overlays cue off word times (`cue(i, WS(g,k))`), so re-check that each overlay lands on its word after the real timing goes in.
3. **Render.** `bun ../../../scripts/render.mjs site out/page.mp4`, then `python3 tools/finish.py out/page.mp4 reel.mp4` (score at 84 BPM, A minor, SFX cue list mirrors the page). The delivered file must be **1080×1920, 30 fps, exactly 60.00 s, stereo, -14 LUFS**, with faststart. The music-only test came out at -14.9 LUFS and -1.0 dBTP, so re-check with voice. Check it with ffprobe and ebur128.
4. **Eyes-on QA.** `bun tools/overlay-lint.mjs site`, `bun tools/pixel-safe.mjs`, `bun tools/text-audit.mjs`, one frame per 2.5 s slot (`bun tools/shots.mjs`) and `python3 tools/motion_gate.py reel.mp4`. Check:
   - Devanagari shaping in Tiro Devanagari Hindi, Kalam and Noto Sans Devanagari: the nuktas in रायज़ादा, फ़ीस and आख़िरी, the conjuncts in शर्त, सुरक्षित, कृष्ण and अनुच्छेद, the chandrabindu in अनुसूचियाँ and शुभकामनाएँ, and the digits in captions (Noto Sans Latin fallback).
   - Safe zones: overlays x 150–930, y 150–1480; captions at y 1344–1476; nothing under the band at y 92–142 that matters.
   - **s01 and s22 text stays unreadable** (AI-garbled "Indin", "amang"; blur 11). If any word reads, raise `soft`.
   - **s20 crop hides the leaking cup bottom and the matchbox** (slot 20, 50.0–52.5 s).
   - s07 never before 1.6 s; s03 between 0.6 and 4.4 s; s14 never past 5.0 s.
   - AI tags show on slots 0, 1, 3, 6, 11, 14, 16, 21 and read right.
   - Gaps with footage and captions only (no overlay): 0.0–0.1, 7.6–7.7, 10.1–10.3, 12.6–13.1, 22.6–22.7, 40.1–40.7, 55.1. Fine if they read as breaths; fill if any looks empty.
5. **Shot 09 re-roll** (slot 14, 35.0–37.5 s). If Sandesh has the re-roll: replace `clips/samvidhan-shot09.mp4`, delete `site/v/s09.webm`, run `bash tools/prep_clips.sh`, check it frame by frame, set the offset, re-render. If not: set `USE_ALT_14 = true` in `site/index.html` and drop the Abrsinha credit from the first comment in `caption.md`.
6. **End-card eye-check.** Slot 23 (57.5–60 s) uses `site/nerdlogic-logo.jpg`, the nerdlogic atom logo, **never Sandesh's personal photo** (`profile_creator.jpg` must never be used). Verify by eye on a frame taken from the delivered `reel.mp4`. The tagline "इतिहास, हिसाब के साथ" is my wording, so get Sandesh's okay on it or replace it.
7. **Cover.** `bun cover-build.mjs` → `cover-bg.jpg` (shot01 at 0.4 s, blurred) and `cover.png`. "संविधान / हाथ से लिखा था!" (4 words). It has never been rendered: check the 1080×1440 grid crop and keep the bottom-left and top-right clear.
8. **Independent 7-axis scorecard** (Hook, Story, Motion, Voice, Mix, Polish, Realism) in `qa/scorecard.md`, scored on the delivered file by a reviewer who didn't build it. It's blank on purpose.
9. Commit and push to this branch. Post nothing.

## Publish-day re-checks (morning of 25 Jan 2027)
- It goes out on 25 Jan, or "कल गणतंत्र दिवस है" and the "26 जनवरी" seal are wrong.
- No chief guest is named anywhere (none is, by design).
- No weight, case gas, nib count, exact page count or signing date has crept into voice, screen or captions.

## Captions (ready, in `caption.md`)
Instagram caption in Hindi and English with an AI disclosure, exactly 5 hashtags; Facebook caption at 191 characters including hashtags; first comment with sources and credits for every CC BY and CC BY-SA still; alt text (952 characters). Sandesh posts; nothing here posts.

## Files the finishing session needs
In the repo, all on this branch:
- 12 clips (`clips/`) and VP9 copies (`site/v/`)
- Fonts (`site/fonts/`, all OFL: Tiro Devanagari Hindi, Kalam, Instrument Serif, Noto Sans Devanagari, Noto Sans Latin)
- Logo (`site/nerdlogic-logo.jpg`, from the Quadrantids branch's `site/profile.jpg`)
- Voice reference (`audio/takes/ref.wav`) and SFX bank (`audio/sfx/`)
- Brief, clip check and Grok prompts (`docs/`)

Not in the repo:
- **Model weights**, fetched from Hugging Face on first run: OmniVoice (`k2-fsa/OmniVoice`), faster-whisper medium (`Systran/faster-whisper-medium`), WavLM speaker check (`microsoft/wavlm-base-plus-sv`).
- **Python packages:** torch, omnivoice, faster-whisper, librosa, rapidfuzz, soundfile, scipy, transformers.
- **Playwright's pinned Chromium** for the repo's `playwright` version (`bunx playwright install chromium` if the cache lacks it).
- **Original clips:** Drive folder "Samvidhan haath se likha" under "grok clips". Already in `clips/`; byte sizes match.

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: none (merges cleanly).
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
