# Golmaal 5 reel: handoff to the finishing session (Kohra code session)

Staged on 13 Dec 2026 in Claude Duet. Build only. **Post, publish and schedule nothing.** Publish target is Thu 7 Jan 2027; the film releases Fri 8 Jan 2027.
Branch `claude/reel-golmaal-5`, folder `reels/entertainment/reel-golmaal-5/`. Read `script.md` first: it has the facts ledger, shot list and build steps.

## Why it stopped here
This session couldn't reach huggingface.co (voice models), and Playwright's Chromium download was refused, so there was no browser to render with. Nothing was rendered, recorded or scored. **The page has never been seen rendered.**

## What remains, in order
1. **Voice.** `python3 voice/build_voice.py 1.0` (OmniVoice speed 1.0, never faster), cloned from `audio/takes/ref.wav` (the liked opening take; REF_TEXT is in the script). It runs in breath groups g1–g8 with pause injection over room tone (`tools/pause_inject.py`, `voice/pause_rules.py`). Then run the gates: `python3 voice/coverage_gate.py` (Whisper coverage 0.93–1.08 on every group) and `python3 voice/pron_check.py` (every proper noun and number: गोलमाल, रोहित शेट्टी, अजय, अरशद, तुषार, श्रेयस, कुणाल, शरमन जोशी, लक्ष्मण, अक्षय कुमार, पाँच, आठ, दो हज़ार छह, बीस, तीन, नर्डलॉजिक डॉट सी ओ). The real voice overwrites the provisional `audio/timeline.json`. Risk: at speed 1.0 the 163 words may overrun some 2.5 s slot windows (the estimate clipped most groups). If a group overruns, trim words; never speed up.
2. **Timing.** `python3 tools/make_timing.py` → `site/timing.js`. The current file is provisional, from `tools/est_timeline.py`.
3. **Render.** `bun ../../../scripts/render.mjs site out/page.mp4`, then `python3 tools/finish.py out/page.mp4 reel.mp4`. The delivered file must be 1080×1920, 30 fps, exactly 60.00 s, stereo, -14 LUFS (the music-only test came out at -14.4, so re-check with voice), with faststart. Check it with ffprobe and ebur128.
4. **Eyes-on QA** (follow Sandesh's reel-render-guardrails standard: source lint, live-page audit, mp4 check, frame review). Look at one frame per 2.5 s slot (`tools/shots.mjs`) and check:
   - Devanagari shaping in Yatra One and Khand (क्ष, ष्म, र्ट, फ़)
   - Safe zones (overlays x 150–930, y 150–1480; captions at y 1344–1476)
   - Small text
   - Motion gate on the delivered MP4 (`tools/motion_gate.py`)
   - The scene change on every 2.5 s cut
   - Physics and contact in each clip
   - shot01 and shot22 windows stay inside 0–2.5 s
5. **End card.** Slot 24 (57.5–60 s) uses `site/nerdlogic-logo.jpg`, the nerdlogic atom logo, never Sandesh's personal photo. Verify it by eye on a frame taken from the delivered `reel.mp4`. The end-card tagline "फ़िल्म, विज्ञान और टेक की कहानियाँ" is my wording, so get Sandesh's okay on it or replace it.
6. **Cover.** `bun cover-build.mjs` → `cover.png` (and `cover-bg.jpg` from shot01 at 0.8 s). The design is in `cover.html` and has never been rendered. Check the 1080×1440 grid crop, keep it to 5 words or fewer, and keep the bottom-left and top-right clear.
7. **Scorecard.** Write an independent 7-axis score (Hook, Story, Motion, Voice, Mix, Polish, Realism) in `qa/scorecard.md`. It's currently blank on purpose.
8. Commit and push to this branch. Post nothing.

## Changes from the brief (Sandesh to hear)
- **g7 rewrite:** "कल सिनेमाघरों में पता चलेगा, अक्षय दोस्त हैं, दुश्मन हैं, या सबसे बड़ा गोलमाल!" The reel posts 7 Jan, after the 18 Dec trailer, so the voice says "कल" (tomorrow). Re-check on 6–7 Jan that the release is still 8 Jan. g5 also drops the trailer line.
- **g6:** "गोलमाल के तीनों लक्ष्मण, पहली बार एक साथ" replaces the stunt line, so the reel makes no claims about the new film's action.
- **After the 18 Dec trailer (after this handoff):** check that Akshay Kumar's villain role is still only reported. If the trailer shows a different role, rewrite g5/g7 before recording. Never voice the reported character name, Tripti Dimri or any budget figures.

## Shot 09 swap (villain placeholder)
`clips/golmaal-shot09.mp4` is a generic bald man in a black suit, never Akshay Kumar's real look. It is tagged on screen "प्रतीकात्मक AI दृश्य · असली लुक नहीं". To swap it after the trailer:
1. Replace that file.
2. Delete `site/v/s09.webm`.
3. Run `tools/prep_clips.sh`.
4. Re-render.

Slots 2, 11 and 12 use it (the `SHOTS` table at the top of `site/index.html`, offsets 3.4, 0.3 and 2.9). Keep the tag true or reword it.

## Files the finishing session needs
In the repo, all on this branch:
- 12 clips (`clips/`)
- VP9 copies (`site/v/`)
- Fonts (`site/fonts/`)
- Logo (`site/nerdlogic-logo.jpg`, copied from the Quadrantids branch's `site/profile.jpg`)
- Voice reference (`audio/takes/ref.wav`, from the Gukesh branch)
- SFX bank (`audio/sfx/`)
- Brief and clip check (`src/`)

Not in the repo:
- **Voice and QA model weights**, fetched from Hugging Face on first run:
  - OmniVoice (`k2-fsa/OmniVoice`)
  - faster-whisper medium (`Systran/faster-whisper-medium`)
  - WavLM speaker check (`microsoft/wavlm-base-plus-sv`)
- **Python packages:** torch, omnivoice, faster-whisper, librosa, rapidfuzz, soundfile, scipy, transformers.
- **Playwright's pinned Chromium** for `playwright` 1.56.0 (run `bunx playwright install chromium` if the browser cache lacks it).
- **Original clips:** Google Drive folder "Golmaal 5" under "grok clips". These are already in `clips/`; byte sizes match.

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: none (merges cleanly).
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
