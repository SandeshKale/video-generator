# Scorecard — reel-rbi-repo-hike ("Repo Rate 6% — Aapki EMI Kitni Badhegi?")

Verdict: **NOT SHIPPABLE YET.** Two independent axes are below the 8 bar (Voice 7, Polish 7) and one needs a human ear. Nothing has been posted.

## Delivered file
`reels/science/reel-rbi-repo-hike/reel.mp4` — H.264 CRF 18, 1080x1920, 30 fps, 1800 frames, exactly 60.000 s, +faststart, AAC stereo 48 kHz. Decodes clean (`ffmpeg -xerror`). Measured on the delivered file: -14.1 LUFS, true peak -1.3 dBTP.

## Independent 7-axis review
Two reviews by fresh sub-agents that did not build the reel, working from frames decoded from the MP4. Review 1 found two blockers (end-card hold 1.1 s; empty lower thirds), a hard scrim edge at y 1640, stamps/odometer on faces, tiny labels, a caption/voice mismatch. Those were fixed and the file re-rendered. Review 2 scored that cut:

| Axis | Review 2 | Basis |
|---|---|---|
| Hook | 9 | frame 0 fully composed: family, readable ₹1,595 odometer, headline, dated chip, captions from 0 s |
| Story | 8 | clear cause chain; every figure dated 4 दिसंबर 2026; assumptions on screen at 24 s and 37-39 s |
| Motion | 8 | scene change every ~2.5 s, slab wipes, odometer/gauge/bars/tiles animate on words; motion audit PASS |
| Voice | 7 | **unauditioned**; report flags "उन्नीस", "छह", CTA brand as possibly clipped/misheard |
| Mix | 8 | **unauditioned**; -14.0 LUFS; voice over bed median 26.3 dB, p10 16.5, min 11.9 dB (< 13 target) |
| Polish | 7 | dead band between content and caption on several graphics scenes; placeholders shown 1-2 s |
| Realism | 8 | clean faces, no overlays on faces, no seam, nothing readable on notes/coins; every clip labelled |

After review 2 a third round was applied and **not re-reviewed**: placeholders now carry skeleton lines and a shimmer, AI/source/chip labels enlarged (AI label 28→32 px, source 30→34, chips 28→32), the "≈₹3.83 लाख" scene now also says "यानी करीब पौने चार लाख" to match the voice, and the "अगला रील" card arrives at 56.9 s. Scores above are therefore review 2's, not a fresh pass.

Open defects from review 2 that were not fixed: empty lower-middle band on some graphics scenes (~y 1050-1330); small text is still ~11 px at 360 px width; tractor grille badge (shot 15) is covered by a card for the whole shot; cover profile chip overlaps the headline panel corner and "बढ़ेगी?" sits tight on its block.

## Earshot verdict
- `earshot measure` (base install + librosa) on narration, final mix and the audio of the delivered MP4: narration 60.0 s, peak -1.5 dBFS, -14.1 LUFS, LRA 3.1 LU, noise floor -68.7 dBFS; final mix -14.0 LUFS, LRA 2.9 LU; delivered AAC -14.1 LUFS / -1.3 dBTP. No clipping, loudness on target.
- `earshot critique` / `timeline` / `describe` (listening commands) **could not run**: they need torch + transformers and `download.pytorch.org` is blocked by the sandbox proxy. So there is **no earshot listening verdict**. Measured evidence only.
- **Not auditioned by ear** (no playback in this environment).

## Gates
| Gate | Result |
|---|---|
| Overlay lint (safe zone x150-918, y140-1536, text overlap, text-in-card, caption band; 0.25 s steps, 184 samples) | 0 findings |
| Motion audit (frame diff 0.4 s apart, every 0.2 s; caption band masked) | PASS on all shots |
| Decode / duration / fps | clean / 60.000 s / 30 |
| Devanagari audit of every on-screen string (110 strings + captions + caption.md) | no double vowel signs, stray halants or orphan matras found by script; read through by eye; no typos found. Month abbreviations in the calendar (जन, फ़र, अप्रै, जुला, अग, सित, अक्टू, नव, दिस) are intentional truncations |
| Physics / realism / contact on the 12 AI clips | no re-rolls needed. Shot 7 uses a window without legible notes; shot 9 edge numerals blurred; shot 15 tractor badge covered by a card; shot 3 empty table boxes intended; shot 22 early window. Every clip labelled "AI VIDEO · ILLUSTRATIVE" |
| End card | nerdlogic profile picture (lime ring, 170 px radius), nerdlogic.co typed by 57.25 s, LIKE/SHARE/SUBSCRIBE on their spoken words (56.2 / 56.58 / 57.04 s); fully built from ~57.3 s, held ~2.7 s. Voice ends at 59.09 s and is not sped up |
| Frames from the delivered MP4 | contact sheets `qa/sheet_final_0.png`, `qa/sheet_final_1.png` (frame 0, +0.9 s of each shot, end card) |

## Must do before posting
1. A human listens to the voice: ₹1,595 (read "पंदरसो"), "उन्नीस" (in "उन्नीस हज़ार" and "तीन सौ उन्नीस"), ₹43,391 / ₹44,986, फिक्स्ड, भेजिए, शेयर, छह, and the spoken brand "नर्ड लॉजिक डॉट सी ओ". Re-roll any group that is wrong (`voice/build_voice.py`).
2. Open the RBI press release (rbi.org.in was unreachable from this sandbox, so the 4 Dec 2026 figures come from the secondary sources in `research/sources.md`) and re-check the rate and the repo/SDF/MSF numbers.
3. Re-review the final cut for Polish (and re-check the min 11.9 dB voice-over-bed window at 48.6 s).
