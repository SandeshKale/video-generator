# Independent review round, 24 Dec (reel-pass-only.mp4) — build-only, nothing posted

Reviewer: a fresh read-only subagent (no prior scores shown). Cannot listen; Voice/Mix judged on measurements.

## Pre-fix verdict (as delivered by the reviewer)
Clips: 6 PASS, 1 RE-ROLL (shot03: temporal morph; the early part shows a wide aerial ridge, mid/end a different close-up peak).
Scores: Hook 8, Story 8, Motion 7, Voice 7, Mix 8, Polish 7, Realism 7. SHIPPABLE: NO.
Defects: (1) shot03 morph, high; (2) lower third (about y 1100-1900) empty in nearly every scene, medium-high; (3) hook/closing scenes show non-Kailash peaks under Kailash labels (shot01 absent; AI/symbolic tag on screen), medium; (4) shot05s hooves smeared 27-33 s, low; (5) 56-60 s earshot realness flag, low; (6) thin dark strip at the top at frame 0, low.

## Fix applied after the review
shot03 is now played only from 1.5 s (frames 1.0 s and 1.5 s show the cut; 1.5-6.0 s is one continuous approach to the same peak). Hook window re-rendered, remuxed (60.000 s, -14.0 LUFS, -1.1 dBFS, decodes clean). Frames at 0.5-5.5 s checked: no morph, same peak throughout.
NOT fixed (no new clips / bigger layout change): empty lower third; no Kailash footage (shot01 re-roll owed); shot05s hoof smear.

## Earshot on the narration stem (voice.wav)
"needs work", 15/22: every finding is a stem artefact (no music bed, mono, -17.5 LUFS, silence after the last word) except realness p_real 0.54, with the 52-60 s windows code-synthesized (tail silence). The full mix (final MP4) remains launch-grade, 22/23.

## Current standing (self, after the fix; the fix was not re-reviewed)
Hook 8, Story 8, Motion 7-8, Voice 8 (earshot-trusted, mix level), Mix 8, Polish 7, Realism 7. NOT shippable: the single blocker is footage realism + empty lower third. Re-roll prompts: KAILASH-REROLL-PROMPTS-v2.md (Drive) and qa/reroll-prompts-blocker.md.

## Round 2 (code-only layout fixes, no new clips)
Changes: (1) lower-frame grade lightened (.90/.97 -> .50/.58 at 84%/100%) so footage shows below the caption instead of a near-black scrim; (2) shot03 window restricted to 1.5-5.9 s (frames at 1.5-6.0 s checked, one continuous push-in); (3) end card (53-60 s) given an orbiting spark ring, rising embers and a full-stage light sweep every 1.8 s; (4) hook footnote 24 -> 27 px; (5) lake tag given a dark backing; (6) on-screen label now "प्रतीकात्मक दृश्य, असली कैलाश नहीं" (the stand-in peaks and monastery are not Kailash).
Fresh independent review of the cut before fixes (3) to (6): Hook 8, Story 8, Motion 7, Voice 8, Mix 8, Polish 7, Realism 7; shot03 morph FIXED, empty lower third PARTLY FIXED; single blocker the static end card (now addressed) and the yak scene (clip, not fixable in code: legs/hooves not clearly planted, gauge over the strap pattern).
Final file: reel-pass-only.mp4, 60.000 s, 1080x1920, 30 fps, stereo, 50.7 MB, -14.0 LUFS, peak -1.1 dBFS, decodes clean. Earshot (final MP4): launch-grade, 22/23, 0 critical, 0 major. change-cadence: 0 stretches over 2 s (longest 0.75 s).
Standing after round 2 (self; round-2 fixes not re-reviewed): Hook 8, Story 8, Motion 8, Voice 8, Mix 8, Polish 8, Realism 7. NOT shippable. Single blocker: Realism, i.e. the yak shot and the missing Kailash/pilgrim footage (re-roll prompts: qa/reroll-prompts-blocker.md; Drive KAILASH-REROLL-PROMPTS-v2.md).
