# Union Budget reel: handoff to the finishing session (Claude Code)

Staged on 13 Dec 2026 in Claude Duet. Build only. **Post, publish and schedule nothing.** Publish target is 31 Jan 2027 (evening) or 1 Feb 2027 (morning); Budget 2027-28 is *expected* Mon 1 Feb 2027, 11 AM IST (not officially announced when staged).
Branch `claude/reel-union-budget`, folder `reels/science/reel-union-budget/`. Read `script.md` first: facts ledger, changes from the brief, script, shot list, Budget-day switch, build steps.

## Why it stopped here
This session couldn't reach huggingface.co (voice and QA models), and Playwright's Chromium download was refused, so there was no browser to render with. Nothing was voiced, rendered or scored. **The page has never been seen rendered.** Its logic was run in jsdom (see `qa/scorecard.md`).

## What remains, in order
1. **Pick the mode** (on publish day or just before). In `site/index.html` set `BUDGET.mode` to `eve` (31 Jan), `day` (1 Feb before 11 AM) or `post` (after the speech). Copy the matching `g2_variants` entry from `script.json` into the g2 sentence (both `B` and `cap`). For `post`, fill `fy28_total_lakh_cr`, `fy28_per_day` and `fy28_interest_pct` from Budget at a Glance 2027-28 on the total-expenditure basis (per day = total ÷ 147.7 crore ÷ 365; interest % = interest ÷ total expenditure). Replace `[FY28_TOTAL]` in the `post` voice line with words. **No FY28 number before the speech; no predictions.**
2. **Voice.** `python3 voice/build_voice.py 1.0` (OmniVoice speed 1.0, never faster), cloned from `audio/takes/ref.wav`. It voices g1–g9 with pause injection (`tools/pause_inject.py`, `voice/pause_rules.py`) and writes `audio/voice.wav` and the real `audio/timeline.json` (the current one is an estimate from `tools/est_timeline.py`).
   - The g2 line is the Budget-day placeholder. You can voice everything now and re-voice only g2 on the day: `RETRY=g2 python3 voice/build_voice.py 1.0` after step 1.
   - Gates: `python3 voice/coverage_gate.py` (Whisper coverage 0.93–1.08 on every group) and `python3 voice/pron_check.py`.
   - At 2.9 words/s every group fits its slot with 0.2–0.4 s to spare. If a group overruns its window at speed 1.0, trim words; never speed up.
3. **Ear-check flags** (listen to each one in the voiced file): तिरपन लाख करोड़, एक सौ अड़तालीस करोड़, छत्तीस हज़ार, निन्यानवे, छब्बीस, चौदह लाख करोड़, तेईस, ब्याज, कर्ज़, उधारी, क़ीमत, ट्विस्ट, ख़र्च, केंद्र, नकद, नर्डलॉजिक डॉट को. Numbers must be heard exactly as shown on screen (₹53, 148, ₹36,200 as "लगभग छत्तीस हज़ार", ₹99, ₹26, ₹14 लाख करोड़, ₹23).
4. **Caption timing.** `python3 tools/make_timing.py` → `site/timing.js` from the real timeline. Counters and stamps cue on spoken words via `WS(group, index)` (cap-token indexes). The picture cuts are variable and land on word onsets: after any voice change run `python3 tools/make_bnd.py` (it reads `site/keys.json`; refresh that with `bun tools/_keys.mjs`), then re-render. `tools/finish.py` reads `site/bnd.json` for the cut SFX.
5. **Render.** `bun ../../../scripts/render.mjs site out/page.mp4`, then `python3 tools/finish.py out/page.mp4 reel.mp4`. The delivered file must be **1080×1920, 30 fps, exactly 60.00 s, stereo, -14 LUFS** (music-only test was -14.3 LUFS / -1.1 dBTP; re-check with voice), faststart. Check with `ffprobe` (size, rate, duration, channels) and `ffmpeg -af ebur128`.
6. **Eyes-on QA** (one frame per slot with `tools/shots.mjs`, plus `tools/motion_gate.py` on the delivered MP4, `tools/overlay-lint.mjs`, `tools/text-audit.mjs`, `tools/pixel-safe.mjs`):
   - Devanagari shaping in Martel and Kalam (पूंजीगत, ख़र्च, क़ीमत, ट्विस्ट, स्रोत, सब्सक्राइब, कर्ज़, ब्याज, बाँटो) and the ₹ sign in every font.
   - Safe zones: overlays x 150–930, y 150–1480; captions y 1344–1476.
   - Every number readable on mute and animating (counters, odometer stamp, the ₹100 strip split).
   - Motion in every slot; a scene change on every cut (1.9-3.5 s, on word onsets).
   - **shot09** (slots 10 and 20): the top shelf band is blurred (`band:820`); no pseudo-text readable.
   - **shot15** (slot 18): locomotive lettering stays soft.
   - **shot17** (slots 19 and 23): scaled and offset to crop the cow's head on the right. If it still shows, accept it or raise `ox`.
   - Any `[PLACEHOLDER]` box means step 1 was skipped.
7. **End card eye-check.** Slot 24 (57.5–60 s) uses `site/nerdlogic-logo.jpg`, the green nerdlogic atom logo, **never Sandesh's personal photo**. Verify it by eye on a frame taken from the delivered `reel.mp4`, not the page.
8. **Cover.** `bun cover-build.mjs` → `cover.png` (and `cover-bg.jpg` from shot02 at 1.0 s). "आपके हिस्से रोज़ ₹99?" is 4 words. Never rendered: check the 1080×1440 grid crop and shaping.
9. **Scorecard.** Write an independent 7-axis score (Hook, Story, Motion, Voice, Mix, Polish, Realism) in `qa/scorecard.md` from the delivered file. It is blank on purpose.
10. **Captions.** `caption.md` is ready: Instagram (Hindi + English, exactly 5 hashtags), Facebook (213 characters including the hashtag), first comment with sources and photo credits, alt text, YouTube sheet. Switch the first sentence to the chosen mode.
11. Commit and push to this branch. **Post nothing.**

## Changes from the brief (Sandesh to hear)
Listed in `script.md` under "Changes from the brief's draft". In short: ₹99 is voiced as "निन्यानवे" (not "लगभग सौ") so voice matches screen; g1 labels the figure as last year's Budget from the first line; "हर इंसान" for "हर आदमी"; capex is "सड़क, रेल जैसे निर्माण" (school dropped, mostly state spending); g2 has three mode variants; the end card has no tagline.

## Discipline to keep while finishing
FY27 figures are labelled "पिछले साल" and are Budget Estimates; per-person figures are illustrative, never cash received; Centre only; no investment advice ("ये हिसाब समझने के लिए है, निवेश सलाह नहीं" is on screen in slot 19 and in the first comment); no political commentary; no party or minister named.

## Files the finishing session needs
In the repo, all on this branch:
- 12 Grok clips (`clips/budget-shotNN.mp4`) and VP9 copies (`site/v/sNN.webm`, from `tools/prep_clips.sh`)
- Fonts with OFL licences (`site/fonts/`)
- Logo (`site/nerdlogic-logo.jpg`, same file as the Quadrantids `site/profile.jpg`)
- Voice reference (`audio/takes/ref.wav`) and SFX bank (`audio/sfx/`)
- Brief, clip verification and Grok prompts (`docs/`), clip gate (`qa/clip-gate.md`)

Not in the repo:
- **Voice and QA model weights**, fetched from Hugging Face on first run: OmniVoice (`k2-fsa/OmniVoice`), faster-whisper medium (`Systran/faster-whisper-medium`), WavLM speaker check (`microsoft/wavlm-base-plus-sv`).
- **Python packages:** torch, omnivoice, faster-whisper, librosa, rapidfuzz, soundfile, scipy, transformers.
- **Playwright's pinned Chromium** for `playwright` 1.56.0 (`bunx playwright install chromium` if the cache lacks it).
- **Original clips:** Google Drive folder "Union Budget - 53 lakh crore" under "grok clips". Already in `clips/`.

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: none (merges cleanly).
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
