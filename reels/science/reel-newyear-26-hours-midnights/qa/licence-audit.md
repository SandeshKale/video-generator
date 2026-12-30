# Licence audit — every asset in the final cut and branch tip (29 Dec 2026)

Final file audited: `reel.mp4` (sha256 prefix 27477183406faec5), tip commit = the one containing this file. Evidence = what I opened/measured on 26 and 29 Dec.

| # | Asset | Where | Source | Licence / evidence | Verdict |
|---|---|---|---|---|---|
| 1 | Moving picture, 4 windows (`site/v/nA..nD.webm`) | in final MP4 | NASA Goddard "Lights of Human Activity Shine in NASA's Image of Earth at Night", `GSFC_20170412_Lights_m12573_EarthAtNight`, images.nasa.gov | NASA media: public domain / factual use, credit NASA, no logo, no endorsement. Logo cropped, subtitles cut out; byte-identical to the QC'd files. | OK |
| 2 | Night-lights texture (globe) | in final MP4 (`site/tex.js`) | NASA Visible Earth Black Marble 79765, Blue Marble 73909 | NASA public domain, credit NASA (`assets/space/README.md`) | OK |
| 3 | Cloud layer (globe) | in final MP4 (`site/tex.js`) | NASA cloud map `assets/space/earth/clouds-combined-2048.jpg` | NASA public domain per `assets/space/README.md` | OK |
| 4 | Music bed (A-minor club pulse, pad, arp, lift) | in final MP4 audio | **Synthesised in numpy by `tools/mix.py`**; no sample file is read (the only `load()` call is for the voice) | Own work, no third-party audio | OK |
| 5 | SFX (clock ticks, bells, hollow tone, sting) | in final MP4 audio | Same: code-synthesised in `tools/mix.py` | Own work | OK |
| 6 | Voice-over | in final MP4 audio (`audio/takes/g1..g11.wav`) | OmniVoice synthetic voice, cloned from the liked voice-design opening take `audio/takes/ref.wav` (from `reel-quick-commerce-itna-jaldi`; **not a recording of the creator**, corrected 30 Dec) | The reference is our own generated take. OmniVoice pre-trained weights are **CC-BY-NC**; the creator chose to keep OmniVoice knowing this (standing decision, 1 Dec 2026). The one non-commercial-licence item in the chain; stays the creator's call. | OK by standing decision |
| 7 | Fonts: Mukta 800, Unbounded 800/900, Martian Mono 600, Inter 700 | in final MP4 | `assets/fonts/` via @fontsource | SIL OFL (`assets/fonts/LICENSE-OFL.txt`) | OK |
| 8 | nerdlogic atom-bracket logo | in final MP4 end card, cover | `assets/brand/nerdlogic-profile.jpg` | The creator's own brand | OK |
| 9 | Cover (`cover.png`) | tip | Own layout + a crop of the page's NASA-textured globe | As rows 2-3 | OK |

**Mixkit:** the final MP4 and the tip tree contain no Mixkit video and no Mixkit audio. `grep -ri mixkit` hits only documentation text that records the removal (`research/sources.md`, `script.md`, `qa/scorecard.md`, `HANDOFF.md`).
**Mixkit AUDIO:** never in this branch at any commit. The only audio files ever committed are the voice takes, `ref.wav`, `voice.wav` and `final.wav`, all synthetic/own. The six Mixkit webm transcodes in history have no audio stream (checked with ffprobe on the history blobs).

## Where Mixkit material still exists
- **History only (commit `efcd90c2`, parent of the tip):** `site/v/toast.webm`, `club.webm`, `city1..city4.webm` (video-only transcodes of six Mixkit Restricted clips: 48636, 14116, 12026, 11816, 12028, 12022) and the first `reel.mp4`, which contained that footage. Mixkit Restricted = personal use only for the free 720p download (read on each clip page, 26 Dec).
- **Branch tip / final MP4:** none.
- Local scratch files outside the repo are not tracked.

## Safest non-publishing route for 31 Dec (the user's decision; nothing done)
1. Do not publish or open a PR from this branch as is: any PR or fork of it would carry `efcd90c2`.
2. Preferred: make a **new branch from `main` containing only the tip tree** of this reel (one fresh commit, no `efcd90c2` ancestry), e.g. `git checkout -b claude/reel-newyear-clean origin/main && git checkout claude/reel-newyear-26-hours-midnights -- reels/science/reel-newyear-26-hours-midnights tools/post-runway/seed.sql && git commit`. That is a new branch, not a rewrite of this one, so no force-push is needed.
3. Alternative: the creator may delete this branch on the remote themselves, or use only the `reel.mp4`, `cover.png` and `caption.md` files from the tip (all clean) and never merge the branch.
4. I did not create or push the clean branch: you asked me not to publish; say the word and I will.
