# Love & War reel: handoff to the finishing session

Branch `claude/reel-love-and-war`, folder `reels/entertainment/reel-love-and-war/`. Publish Wed 20 Jan 2027 (film releases Thu 21 Jan). **Post, publish or schedule nothing.**

## Why it stopped here
This staging session couldn't reach huggingface.co (voice models) and has no browser to render with, as expected. Nothing was voiced, rendered or scored. **The page has never been seen rendered**, so every visual check below is still open.

## What the finishing session must do, in order

1. **Voice (OmniVoice).** `python3 voice/build_voice.py 1.0` (OmniVoice `k2-fsa/OmniVoice`, speed 1.0, never faster), cloned from `audio/takes/ref.wav`. Nine breath groups g1–g9 from `script.json` (`B` field), pause injection over room tone (`tools/pause_inject.py`, `voice/pause_rules.py`). Then the gates:
   - `python3 voice/coverage_gate.py` (Whisper coverage 0.93–1.08 on every group).
   - `python3 voice/pron_check.py` (every name and number: पायलट, उन्नीस सौ इकहत्तर, समर, करम, एयर फ़ोर्स, रोज़ी, रणबीर, आलिया, विक्की, सांवरिया, भंसाली, गंगूबाई, कैबरे, रिपोर्ट्स के मुताबिक, तीन सौ पचास, चार सौ पच्चीस, करोड़, मेकर्स, ऑफ़िशियल, क्रिसमस, मार्च, इक्कीस जनवरी, नर्डलॉजिक डॉट सी ओ).
   - The real voice overwrites the provisional `audio/timeline.json`.
   - **Overrun risk:** the 2.9 words/s estimate had to clip g1, g2, g3, g5, g6, g7 and g8 to their slot windows. If a group overruns at speed 1.0, trim words from `script.json` (keep "रिपोर्ट्स के मुताबिक" in g6 whatever else goes). Never speed up.
2. **Caption timing.** `python3 tools/make_timing.py` → `site/timing.js`. The current file is provisional (from `tools/est_timeline.py`). Overlay cues read word times from it (`WS(group, word)`), so reveals move with the real voice automatically. If you trim words, re-check the word indices used in `site/index.html` (searches for `WS('g4', 8)`, `WS('g6', 4)`, `WS('g7', 11)`, `WS('g9', 21)` etc.).
3. **Render.** `bun ../../../scripts/render.mjs site out/page.mp4` (scale 1), then `python3 tools/finish.py out/page.mp4 reel.mp4`. Deliver **1080×1920, 30 fps, exactly 60.00 s, stereo, -14 LUFS**, faststart. Verify with ffprobe and ebur128. The music+SFX-only test here measured -14.2 LUFS, true peak -1.1 dBTP; re-check with voice. The score (santoor-like pluck, strings, war drums g4–g8, heartbeat in g1/g8) has never been heard.
4. **Eyes-on QA** (Sandesh's reel-render-guardrails standard: source lint, live-page audit, mp4 check, frame review). `node tools/overlay-lint.mjs`, `node tools/pixel-safe.mjs`, `node tools/text-audit.mjs`, one frame per 2.5 s slot with `tools/shots.mjs`, and `python3 tools/motion_gate.py reel.mp4`. Check in particular:
   - Devanagari shaping in Rozha One, Martel and Noto (र्ट, ट्र, क्क, फ़, ज़, ऑ, आँ, ₹). Glyph coverage was checked here with fontTools for every string; shaping was not.
   - Safe zones: overlays x 150–930, y 150–1480; caption pill y 1344–1476. Long lines to watch: reunion rows (slots 7–9), telegram dialogue (slot 18), send card (slot 20).
   - **No actor name on or beside a visible person.** Slot 6 (s20 punch-in, `sc 1.28, oy 220`) is meant to show only the marquee top; if faces show under "रणबीर · आलिया · विक्की", change the offset or scale. Slots 7–9 (reunion card) sit over tram, jet and sky.
   - Budget card (slots 12–14) sits above s01/s22 close-ups (`oy 140`); make sure it doesn't cover a face, and that "रिपोर्ट्स के मुताबिक" is visible every time the figure is.
   - Slot 22 stamp over s12: check it clears faces.
   - A scene change on every 2.5 s cut; physics and contact in each clip; small text.
5. **End-card eye-check.** Slot 23 (57.2–60 s) must show `site/nerdlogic-logo.jpg`, the nerdlogic atom profile logo, **never Sandesh's personal photo**. Verify on a frame taken from the delivered `reel.mp4`. The tagline "फ़िल्म, विज्ञान और टेक की कहानियाँ" is reused from earlier reels; keep it only if Sandesh is happy with it.
6. **Cover.** `bun cover-build.mjs` → `cover.png` (frame from shot01 at 0.8 s). "दो पायलट, एक लड़की" + "1971" = 5 tokens. Never rendered; check the 1080×1440 grid crop and keep the bottom-left and top-right clear.
7. **Scorecard.** Write an independent 7-axis score (Hook, Story, Motion, Voice, Mix, Polish, Realism) in `qa/scorecard.md` from the final MP4. It is blank on purpose.
8. **Ear-check flags** (listen for these on the final mix):
   - g7 "और अब कल, इक्कीस जनवरी" is only true if the reel posts on 20 Jan.
   - Numbers read as words: उन्नीस सौ इकहत्तर, तीन सौ पचास, चार सौ पच्चीस, इक्कीस.
   - Names: सांवरिया, गंगूबाई, भंसाली, रोज़ी; समर and करम must sound clearly different.
   - "आप किसके साथ हो" lands as a question; "नर्डलॉजिक डॉट सी ओ" is clear.
   - g6 must sound like a report ("रिपोर्ट्स के मुताबिक"), not a stated fact.
   - Music not too loud under g4's name list; heartbeat thumps don't mask g1/g8 words.
9. Commit and push to this branch. Post nothing.

## Shot 14: known re-roll (swappable)
`clips/loveandwar-shot14.mp4` shows propeller planes with US-style star roundels, wrong for a 1971 IAF story. It is used in **one slot only (slot 9, 22.5–25.0 s)**, slowed to `rate: .6` so only 0–1.7 s shows, where the planes are tiny. To swap:
1. Replace `clips/loveandwar-shot14.mp4` with the re-rolled clip (distant vintage jets above clouds, no legible insignia).
2. Delete `site/v/s14.webm`.
3. Run `bash tools/prep_clips.sh`.
4. In the `SHOTS` table at the top of `site/index.html`, set slot 9 to `{ f: 's14', off: 0.2, rate: 1, ... }` if the new take is clean for its first 2.7 s.
5. Re-render and re-check that slot by eye.

## New clip findings (not in the earlier clip check)
- **shot07:** from ~3.2 s the jet morphs into a twin-tail jet with white US-style star roundels. Only 0.0–2.8 s is used (slots 1 and 8). Worth a re-roll if Sandesh wants the full clip.
- **shot09:** a helmet clip pops in at ~2.8 s. Only 0.0–2.64 s used (slots 11, 18).
- **shot12:** smoke appears from nowhere at ~2.8 s. Only 0.0–2.64 s used (slots 5, 22).
Details in `qa/clip-gate.md`.

## Changes from the brief (for Sandesh to hear)
- g2 names the characters and the Air Force ("समर और करम, एयर फ़ोर्स के जिगरी दोस्त") instead of the brief's cabaret line; Rozy's cabaret moves to g5.
- g4 is the reunion line (Ranbir after Saawariya, Alia after Gangubai, Vicky's first Bhansali film).
- g7 adds the two postponements (Christmas, March) before "कल, इक्कीस जनवरी".
- The trailer dialogue appears on screen only (slot 18), labelled "रिपोर्ट्स के मुताबिक"; it is not voiced. Re-check the exact wording on publish day.

## Files the finishing session needs
In the repo, on this branch: 12 clips (`clips/`), VP9 copies (`site/v/`), fonts (`site/fonts/`, OFL), logo (`site/nerdlogic-logo.jpg`, from the Quadrantids branch), voice reference (`audio/takes/ref.wav`), SFX bank (`audio/sfx/`), brief and clip check (`src/`), captions (`caption.md`).

Not in the repo:
- Model weights from Hugging Face: OmniVoice (`k2-fsa/OmniVoice`), faster-whisper medium (`Systran/faster-whisper-medium`), WavLM speaker check (`microsoft/wavlm-base-plus-sv`).
- Python packages: torch, omnivoice, faster-whisper, librosa, rapidfuzz, soundfile, scipy, transformers.
- Playwright's pinned Chromium for `playwright` 1.56.0 (`bunx playwright install chromium` if the browser cache lacks it).
- Original clips: Google Drive folder "Love and War" under "grok clips" (already in `clips/`; sizes match).

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: none (merges cleanly).
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
