# QA scorecard — reel-gukesh-shannon (independent fresh review, 11 Dec 2026)

Reviewed file: `reel.mp4` (60.000 s, 1080x1920, 30 fps, H.264 High; AAC LC 48 kHz stereo). Voice and Mix were judged from measured data only (mix-report, Earshot, Whisper timing); **nothing was listened to**.

| Axis | Score | Main evidence |
|---|---|---|
| Hook | 7 | Frame 0 fully composed, voice starts at 0.03 s, stake clear. Hero visual is a blurred black king (weak scroll-stop); Gukesh/Sindarov news only lands at 4.67 s. |
| Story | 7 | Cause chain (30 -> ~1,000 -> x40 -> 10^120 vs 10^80 -> 10^40 per atom -> possible, not played -> unsolved) matches voice and ledger. Pivot from the Geneva result to Shannon is abrupt; the hook's "सच या कहानी?" never gets an explicit verdict. |
| Motion | 7 | No static stretch (min 10 fps diff 3.47, `change-cadence` 0 stretches, longest gap 0.5 s). Reviewer flagged double-exposed dissolves at 4.67-5.6 s and the zero wall over rice at ~31.5 s, and a slow cut rhythm (~6 s). |
| Voice (measured) | 7 | Takes run 3.0-3.8 words/s (faster than the 2.5-3 target); coverage 0.96-1.03, similarity 0.92-0.98. Not auditioned. |
| Mix (measured) | 8 | -14.1 LUFS, -1.5 dBTP; voice over rest median 19.3 dB, p10 16.6, min 13.7. Earshot: 0 critical, 0 major; realness uncertain (0.68, minor). |
| Polish | 8 | Devanagari correct on all ~40 strings; safe zones pass; captions legible at phone size. Minor: log-bar numeral touching the red bar end; English tags in a Devanagari reel. |
| Realism | 8 | No face warping, no legible logos or sponsor text; rice, trophy, laptop, chai stall physically plausible; all people clips labelled AI-animated. |

## Hard gates
No static frame PASS · no legible logo/sponsor text PASS · Devanagari spelling PASS · safe zones PASS · end card uses nerdlogic ring PASS · ffprobe spec PASS.

## Verdict: NOT SHIPPABLE (Hook, Story, Motion, Voice below 8; 3 blockers)
Blockers raised by the reviewer:
1. **Photo author/licence credits missing** (the hand-over lists licences, not author names or URLs). Must be added to the first comment before posting.
2. Double-exposed face dissolve at ~5.3-5.6 s and the hook ghosting over Sindarov at 4.7-5.0 s.
3. Voice and mix never auditioned; ~3.5 words/s per take risks the "too fast" complaint on file.

## Fixes applied after the review (not re-reviewed)
- Footage cuts between people are now 0.08-0.1 s (was 0.3 s) and the hook overlays finish fading at the cut: frames at 4.5-5.8 s checked, no ghosted faces or text.
- Zero-wall to rice dissolve shortened (frames 31.3-31.8 s checked).
- Log-bar numerals raised off the bar end; double-exposed slip at the 45.9 s cut fixed earlier.
- Re-checked on the new file: motion gate 0 windows below 1.5 (min 3.48), duration 60.000 s.

## Still open (needs a new voice take or the creator)
- Hook hero visual / earlier Gukesh element, and a bridge line between the result and Shannon (script and voice change).
- Slower take pace; a listen to the proper nouns and number words.
- Photo author credits.
