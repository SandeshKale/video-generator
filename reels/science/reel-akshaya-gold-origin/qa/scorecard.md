# Scorecard — reel-akshaya-gold-origin ("आपका सोना: तारों की राख?")
**Self-review. No independent reviewer sub-agent was used: this session forbade creating agents or sessions. Treat every number below as the author's own score; get an independent pass before posting.** Build-only; nothing was posted, scheduled or published. Slot: **May 2027, Akshaya Tritiya (Sun 9 May 2027), publish target Fri 7 May 2027.**

| Axis | Score | Evidence |
|---|---|---|
| Hook | 8 | Frame 0 is fully composed (macro gold ring, headline "आपकी अंगूठी का सोना तारों की राख?", Au 79 tile, two-star orbit plate, caption); voice starts at 0.00 s; claim stated in the first 3.2 s; the "how" is answered by 9 s. |
| Story | 8 | But/Therefore chain (stars stop at iron → neutron rain → 17 Aug 2017 collision → colour shift → honest range → older than Earth → India's gold and "akshay" → magnetar twist → ring loop + share ask). Every number is hedged to its source; a single open loop per beat. |
| Motion | 8 | `tools/motion_gate.py`: 0 windows below 1.5 over 600 samples (min 1.64, median 7.0). All motion is real: Blender rigid-body coins, 197-sphere nucleus with live counters, NASA simulation, spinning Earth, rotating magnetar beams; no stills, no Ken Burns. |
| Voice | 8 (earshot-gated, never heard by a person) | OmniVoice clone of the liked reference, 9 breath-group takes, Whisper coverage 0.94–1.00, 2.6–3.6 words/s (≤3.6), no tempo change, no pause cutting, designed pauses over room tone, timbre similarity to reference 0.95–0.98. Per-group speed factor 0.84–0.9 (slower only). Earshot on the narration alone says "needs work" only because it has no music (music presence 0 %) and 4.6 s of tail — expected for a dry narration; realness 0.65 "uncertain" (synthetic clone). |
| Mix | 8 | Earshot on the final mix: **launch-grade, 97 %, 0 critical, 0 major** (music presence 83 %, final moment −0.9 LU, sub and stereo width in range, hit density 1.85/s). Voice over music + SFX on voiced 250 ms windows: median 27.7 dB, p10 22.2, **min 13.1 dB** (target ≥13). Delivered file −14.2 LUFS, −1.4 dBFS peak. Music is a quiet bed under speech (creator prefers audible music: raise `MUS` in `tools/finish.py` if wanted). |
| Polish | 8 | `overlay-lint` 0 findings (0.25 s step, 240 samples); text audit run (qa/onscreen-text.txt, all Devanagari proofread against the script); captions plain 42 px with no box, orphan one-word pages merged; end card holds ~9.6 s with logo, handle, LIKE/SHARE/SUBSCRIBE on their words; cover checked in the 3-up grid. Known: some mono labels are 22–24 px; nucleus/coin clips show frame-blend ghosting (reads as motion blur). |
| Realism | 8 | No people anywhere, so none of the face/hand/feet failure modes. Gold is PBR with correct contact and reflections; coins follow Blender rigid-body physics; the NASA clips are real simulation footage, credited, no logo. Every non-real picture is tagged on screen (CG render / NASA simulation / artwork). Caveat: Blender clips are 576–720 px upscaled, 10 fps interpolated to 30. |

**All ≥ 8 by the author's own scoring.** Not independently reviewed, and the audio was never auditioned by a person.

## Gates run
- Semantic clip QC (`qa/semantic-qc/`): 7 of 7 clips PASS (self-review of contact sheets and fastest-second frames; checklist ids all answered). Only these clips are in the cut. The magnetar scene is procedural canvas (no clip).
- `overlay-lint` 0 · motion gate 0 · decode clean (`ffmpeg -xerror`) · ffprobe: H.264 1080×1920 30 fps, AAC stereo 48 kHz, 60.000 s, 37.9 MB, +faststart.
- End card verified by eye on a frame decoded from the delivered MP4: nerdlogic atom-bracket profile, never a personal photo.
- Earshot full report: `qa/earshot.txt`.

## Honest remaining items (none block a draft review; all before posting)
1. **Tier-A source reads** on publish week (NASA SVS 12740 page, Patel et al. 2025 paper, LIGO release): facts here are tier B (search summaries); see `research/sources.md`.
2. **Re-check the tithi** (9 May 2027) on Drik Panchang and any new gold-yield estimates before 7 May.
3. **One human listen** to the voice: न्यूट्रॉन, प्लैटिनम, मैग्नेटार, पृथ्वियों, "सत्रह अगस्त दो हज़ार सत्रह", and "नर्डलॉजिक डॉट सी ओ".
4. **Tagline** on the end card ("विज्ञान और टेक, आसान भाषा में") is a draft; it needs the creator's OK.
5. The earlier Instagram insights data belong to a previous account; rerun `scripts/ig_insights.py report` before choosing the post time.
6. **Clips owed by the creator: none.** No Grok/AI video clips are used; optional live-action prompts are in `qa/clip-prompts.md`.
