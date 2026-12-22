# Scorecard — Golmaal 5 trailer-fix cut (22 Dec 2026) — build only, NOT posted

Delivered: `reel.mp4` (this folder) · cover `cover.png` · `caption.md` · `audio/narration_qc.json` · `qa/earshot-final.txt` · `qa/reroll-prompts.md` · frames `qa/frames-r3/`. Branch `claude/reel-golmaal-5`. Publish target Thu 7 Jan 2027; film release Fri 8 Jan 2027. Main `3f29feac` (19 Dec consolidation) is contained in this branch.

## VERDICT: NOT SHIPPABLE (bar = every axis >= 8). Single blocker: Physics 6 and Realism 6 — the AI clips themselves; they need new Grok clips (prompts in `qa/reroll-prompts.md`). Voice (7) also still needs one human listen.

Independent review, second pass on the final file (a first pass on the previous cut gave Hook 7, Script 7, Motion 7, Voice 7, Physics 6, Realism 6, Polish 7; every claimed fix was then verified on frames):

| Axis | Score | Basis |
|---|---|---|
| Hook | 7 | frame 0 composed, voice at 0.00 s; the first 2.5 s is laughing friends with no tension until the 2.5 s mystery-entry beat |
| Script | 7 | clean flow (gang, Sharman, Akshay withheld, CTA); Akshay framing correctly hedged, no villain wording anywhere; the "रहस्यमयी एंट्री?" burst and the Akshay card share the same placeholder man |
| Motion | 7 | genuine motion in every slot (motion gate: 0 static windows, min 4.25); uniform 2.5 s cut rhythm and static tickets feel mechanical |
| Voice | 7 | **measured only, never auditioned**: coverage 0.963-1.0 on all eight takes, speed 1.0, delivered 2.73-3.64 words/s (g2 3.64 is 0.04 over the 3.6 cap) |
| Mix | not assessable | measured: -14.2 LUFS, -1.8 dBTP, LRA 3.8; voice over music+SFX median 28.0 dB, p10 20.8, **min 12.5 dB (target 13)**; earshot launch-grade (20/23, 0 critical, 0 major) |
| Physics | 6 | shot05 car rolls ~30 degrees at the start of its window, car-on-car blending, distorted passengers |
| Realism | 6 | painterly AI-illustration look, smeared mouths, odd hands; the generic placeholder man is the dominant risk |
| Polish | 7 | clean type and end card; dead bottom third, tickets over some faces, 2-3 frame ghosts at the 2.5 s and 25.0 s cuts, duplicate pills for ~0.2 s at 57.1 s |

## Changes in this pass (line by line; full list in `script.md`)
- **g1** "...क्या सामने है एक नया विलेन?" -> "...चर्चा है एक रहस्यमयी एंट्री की।" (reported / mystery entry; slot-1 burst "रहस्यमयी एंट्री?").
- **g5** -> "ट्रेलर आया, पर अक्षय कुमार उसमें दिखे ही नहीं। मेकर्स ने उन्हें छुपा रखा है।" (no claim that the trailer revealed his role; slot-10 card "ट्रेलर में नहीं दिखे / अक्षय कुमार", slot-11 burst "मेकर्स ने छुपा रखा", ticket "ट्रेलर में नहीं!"). "makers ne chhupa rakha hai" states the makers' intent as fact, as instructed; a reviewer flagged it, so the creator should confirm the wording.
- **g7** -> "ट्रेलर आ गया, अक्षय गायब! दोस्त, दुश्मन, या सबसे बड़ा गोलमाल?" (past tense; slot-16 chip "ट्रेलर आ गया / अक्षय गायब! · JAN 08"). There was no literal "Trailer — 18 Dec" chip on this branch; this chip carried the stale "कल से सिनेमाघरों में" wording.
- **g8** question -> "आपको क्या लगता है, अक्षय को ट्रेलर से क्यों छुपाया गया?" (slot-18 ticket); rest of g8 unchanged. **g2, g3, g4, g6 unchanged.**
- Extra changes: slot-12 ticket "गैंग बनाम विलेन?" -> "अक्षय कहाँ हैं?"; dissolves -> near-hard cuts, overlays end 0.02 s before each cut; shot05 windows moved off the airborne frames; honesty tag on the placeholder man at every appearance (34 px) and the name card moved below his face; shot09 stays the generic placeholder (darkened), never captioned as Akshay's look; end card fades in from 57.0 s (holds ~2.7 s); top-left AI label 34 px.

## Voice and gates (see `audio/narration_qc.json`)
OmniVoice clone of the liked opening take (`audio/takes/ref.wav`), speed 1.0 on every take. Re-voiced g1, g5, g7, g8 (rate gate enforced in the take selection; coverage 0.93-1.08 passes on all eight). Pause injection with room tone, `pause_tok` {"में।": 0.95}. Second-opinion pronunciation (English-forced Whisper): Ajay, Arshad, Tushar, Shreyas, Kunal, Sharman Joshi, Rohit Shetty, Akshay Kumar, 2006, 8 January, nerdlogic.co heard correctly; "मेकर्स" heard as "Mackers". **g2 delivered 3.64 words/s is the one rate-gate miss**: its raw take has no silent gap to place a pause in, and four re-rolls came out faster (3.9-4.1 raw), so the earlier take was kept. A Hindi speaker must listen to g1, g2, g5, g7, g8 and the closing "नर्डलॉजिक डॉट सी ओ" (not auditioned).
Other gates: `overlay-lint` 1 finding (the deliberate "8 जनवरी / GOLMAAL 5" stamp line boxes); `pixel-safe` 0 flagged; Devanagari proofread on frames and `caption.md` (no typos); end card verified by eye on delivered frames (nerdlogic atom-bracket logo ring, NERDLOGIC.CO, LIKE/SHARE/SUBSCRIBE; no personal photo); file: H.264 1080x1920 30 fps, 60.000 s, AAC stereo 48 kHz, 58.9 MB, faststart; caption.md: exactly 5 hashtags, Facebook caption 211 characters, alt text 919 characters, sources/first comment updated.

## Still open
- Tagline on the end card, "फ़िल्म, विज्ञान और टेक की कहानियाँ", is unchanged and **still needs the creator's OK** (not finalised here).
- Realism/Physics: new clips needed (shot05 car, shot09 placeholder as a back view, optional shot01/22 friends). Exact prompts: `qa/reroll-prompts.md`. No Google Drive access in this session, so the file is not in the Drive folder yet; copy it there.
- Re-check on 7 Jan: release still 8 Jan; Akshay still absent from official material; swap shot09 only if an official villain moment exists.
