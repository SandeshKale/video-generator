# HANDOFF — Perihelion reel (staged 13 Dec 2026, not rendered)

Target: Shastra ya Science, publish **Sat 2 Jan 2027**. Nothing has been posted, scheduled or uploaded anywhere.

## Done on this branch
- `source/clips/`: all 12 Grok clips from Drive, unchanged. `site/clips/`: VP9 WebM copies for the render.
- `qa/clip-gate.md`: format, hard-cut, motion and physics checks. **s22 has a hard cut at 3.75 s** and s12 has an unsourced smoke puff from about 2.5 s; windows avoid both.
- `script.json` / `script.md`: 16 sentences in 10 breath groups, 154 words (budget ~165), numbers ledger, picture plan per group, clip windows.
- `caption.md`: cover text, Hindi and English captions, exactly 5 hashtags, Facebook caption (197 characters), publish-day re-checks.
- `sources.md`: fact sources, still credits and licences, on-screen truth tags, alt text.

## Blocked in the staging session (needs a session with model downloads and a browser)
1. **Voice.** Hugging Face downloads were refused, so OmniVoice, Whisper and WavLM could not load. Next: copy `voice/` and `tools/` from `reels/science/reel-quadrantids`, clone from the liked opening take (`audio/takes/ref.wav` there), speed 1.0, one take per breath group, room-tone pauses from `script.json` `pause_after`, Whisper coverage 0.93–1.08, pronunciation check on every proper noun and number (तीन जनवरी, आठ बजकर तीन मिनट, चौदह करोड़ इकहत्तर लाख, पंद्रह करोड़ इक्कीस लाख, पचास लाख, एक सौ पच्चीस, सत्रह, साढ़े तेईस, ऑस्ट्रेलिया, नर्डलॉजिक).
2. **Render.** No Chromium (Playwright download blocked). Next: build `site/` with its own look (not Quadrantids' palette), `bun scripts/render.mjs`, then mix to −14 LUFS stereo and finish to 1080x1920, 30 fps, exactly 60.00 s, faststart.
3. **Cover render** (`cover-build.mjs`) and **end-card eye check** on a frame pulled from the delivered MP4: nerdlogic logo `site/profile.jpg` style, never the creator photo.
4. **Scorecard** (`qa/scorecard.md`, 7 axes): can only be written after the render. No scores have been given.

## Rules to keep
- On-screen tilt **23.5°** (footnote 23.44°) to match the spoken "साढ़े तेईस".
- "50 लाख km / 3.3%" is always against the **July** farthest point, never the average.
- Never say distance has zero effect: keep the line "दूरी का असर छोटा है, पर है".
- s03 is UV false colour; s20 is from a 1985 B&W photo. Their tags are in `sources.md`.
- Hook "कल धरती…" is true only for a 2 Jan publish. If the date moves, re-record g1 with "आज".
- Shared pipeline files on main were not touched.
