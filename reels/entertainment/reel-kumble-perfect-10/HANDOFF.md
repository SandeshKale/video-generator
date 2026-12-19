# HANDOFF — Kumble ka Perfect 10, aur WPL final ka din (staged 19 Dec 2026)

Publish target: **Sun 7 Feb 2027 (28 years since 7 Feb 1999)**. Staging only: nothing has been voiced, rendered, posted, scheduled or uploaded. Not shippable; nothing here is self-certified.

## Done on this branch

- `script.json` / `script.md`: 10 breath groups, spoken text with numbers spelled as said, on-screen Devanagari, draft windows, facts ledger, calls for Sandesh.
- `SHOTS.md`: shot list mapping each breath group to its Grok clip(s) and the motion-graphic overlay text.
- `lexicon.json`: proper nouns and numbers with their spoken spelling and the Roman string the pronunciation check should hear.
- `tools/vo_gate.py`: deterministic VO gate. Static mode passes now (see the end of `script.md`).

## What the finishing Claude Code session must do

1. **Read the calls** at the end of `script.md`. Do not voice a line Sandesh has not cleared; if he changes words, re-run step 4 before any voice.
2. **Clips.** Download the 12 clips `kumble-shotNN.mp4` from Drive `grok clips (Kumble folder, id 1xpqQY_gOTrtaqiy80gKe9LQ8xr9uJraQ)` into `source/clips/` unchanged (prompts: `GROK-PROMPTS.md`, file id `1kPeWqwVy0smk0A0MZJFENeKRsrADswN5`). Run the clip gate (format, hard cuts, motion in every second, no text/logos/digits/recognisable faces). Write `qa/clip-gate.md` and list any clip to re-roll. If clips are missing, stop and report which.
3. **Publish-week re-checks:** WPL 2027 final date and venue (reports say the season ends 7 Feb; venue reports differ). If the final is not on 7 Feb, rewrite g9. That no fourth bowler has taken all ten in a Test innings since Ajaz Patel (g8 "अब तक … सिर्फ़ तीन बार"). Jim Laker figure on screen (10/53 vs the slate's 10/56); use the scorecard figure.
4. **Static VO gate:** `python3 -I tools/vo_gate.py` must print `VO GATE: PASS` before any take is generated.
5. **Voice (handoff item; voice happens outside the staging lane).** OmniVoice clone from the liked reference take (`audio/takes/ref.wav` on `claude/reel-quadrantids` or `claude/reel-kalpana-24-saal`, with its REF_TEXT). Copy the voice tools from `reels/science/reel-kalpana-24-saal/voice/` on that branch (build_voice.py, coverage_gate.py, pause_rules.py, pron_check.py). One take per breath group, **speed 1.0**, never time-stretch or speed up; pace is fixed by cutting words. Then run `python3 -I tools/vo_gate.py --takes audio/qc3.json --pron qa/pron_en.json`: coverage 0.93-1.08, 2.3-3.6 words/s, no internal gap over 0.55 s, every lexicon term heard. A failing take is re-generated, not edited.
6. **Re-time** each group's `win` in `script.json` to the real take lengths, then re-run the static gate.
7. **Render (handoff item).** Build `site/` with its own palette and components (not a copy of another reel's look). Motion on every frame; ultrarealistic clips only; each overlay in `SHOTS.md` drawn as an animated object that reads on mute; Devanagari proofread on rendered frames exactly as `SHOTS.md`/`cap` spell it (nukta, chandrabindu, anusvara; pick a font that renders "ईं/आँ"). 1080x1920, 30 fps, exactly 60.00 s, stereo −14 LUFS, faststart. Use the reel-render-guardrails skill (source lint, live-page audit, mp4 check, eyes-on frame review) if it is installed; if not, say so in the scorecard.
8. **SFX licences (earshot gate):** every file in `audio/sfx/` gets a row in `audio/sfx/SOURCES.md` with source and licence; `tools/vo_gate.py` fails E1 otherwise.
9. **End card:** nerdlogic profile logo (`reels/science/reel-quadrantids/site/profile.jpg` or `reels/science/reel-kalpana-24-saal/site/nerdlogic-logo.jpg`), never Sandesh's personal photo or `profile_creator.jpg`. Check it by eye on a frame pulled from the delivered mp4.
10. **Cover and captions:** `cover.png` (no personal photo); `caption.md` with a Facebook caption under 250 characters including hashtags and an Instagram caption with exactly 5 hashtags; unconfirmed claims keep "रिपोर्ट्स के मुताबिक", contested figures stay ranges.
11. **Scorecard:** `qa/scorecard.md`, independent 7 axes (Hook, Story, Motion, Voice, Mix, Polish, Realism). Mark voice and mix "not auditioned by ear". Do not call the reel shippable; Sandesh decides.
12. **Never** post, schedule, upload or publish anywhere. Do not delete files, branches or Drive items. Shared pipeline files on main stay untouched.

## Files this branch does not contain

- Clips (Drive), voice reference and voice tools, pipeline tools (`tools/` on `claude/reel-kalpana-24-saal` or `claude/reel-quadrantids`: pause_inject.py, finish.py, make_timing.py, shots.mjs, overlay-lint.mjs, pixel-safe.mjs, text-audit.mjs), fonts, logo. Copy with `git checkout origin/<branch> -- <path>` and move into this folder.
- COORDINATION.md / SESSION-RULES.md (`~/nerdlogic-content`) were not available in the staging environment; read them if your environment has them.

## Update 19 Dec 2026: main is now 81a40fbf

This branch was staged on main ed04bec8, before 81a40fbf. The finishing session does the following (staging did not rebase or force-push anything):

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge latest main into this branch before resuming (Tue 22 Dec). Report conflicts instead of forcing.
2. Render with GSAP **3.15.1** (`assets/animations/gsap/`, mapped onto `window.__seek(t)`, no club/bonus plugins) and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets. Record the licence of every bioicon used and add attribution for any icon pulled from upstream.
3. Follow the in-repo Hyperframes/`__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
4. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel.
5. The pipeline protocol VO gates A–J apply to this build. `tools/vo_gate.py` is an extra pre-check; where the two differ, gates A–J win. (The protocol file was not on main or in the staging environment, so the mapping was not checked.)
6. PRs to main are auto-approved per Sandesh (19 Dec). That changes repo merges only: nothing is posted, scheduled or uploaded anywhere.
