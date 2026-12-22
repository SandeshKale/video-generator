# IPL 2027 auction reel — QA scorecard (work in progress)

## Review 1 (first full render on the final facts; independent strict agent, frames + script text only)
**Verdict: DO NOT SHIP.** Hook 6 · Story 7 · Motion 6 · Voice 7 · Mix not assessable · Polish 7 · Realism 6.
Consistency with the creator's facts: pass (all numbers, no old numbers, areas measured honest: 18 inside 28 = 0.80, Joon 213 px vs 18 at 204 px, per-slot area ratio 2.19), except the two vote circles (pulsing, ratio 0.93 instead of 0.70).
Page-fixable findings: vote circles not area-true; construction grid lines cross text for ~1.5 s after card changes; team names missing on the 50.85/8.75 squares; one lavender for bid / above-limit / BCCI; no BASE label and no note that the cap does not apply to Joon; micro-labels ~9 px at 360 px; "19.75 19.75" labels touching; caption widow; "CR" vs "Cr"; "MI"/"अनकैप्ड" unexplained; no on-screen question in the first 2 s; long static holds (0-8 s, 24-31 s, 36-44 s).
Needs new clips: the coin clip (soft, clay-like stacks) and the forms-table clip (identifiable older faces, reads as an election, not an auction).
Script/voice (needs re-voice): g1 is a very long number sentence; "हर जगह" for "per slot" is ambiguous heard without the screen (g6, g7).

## Audio (measured, not heard)
Earshot **launch-grade**, 20/23 metrics in range (92%), 0 critical, 0 major. Minor: realness p_real 0.69 (<0.77), nearly mono, thin sub-bass. −14.0 LUFS, −1.2 dBTP; voice over music+SFX median 18.1 dB, p10 14.1, **min 9.4 dB (below the 13 dB target)**. Nobody has heard the voice; Whisper spells "अट्ठाईस/अठारह/पथिराना" oddly, so a human should listen to g1, g2 and the CTA "नर्डलॉजिक डॉट सी ओ".
Voice gates: OmniVoice clone, speed 1.0, Whisper coverage 0.93-1.08 on every chosen take (g1 1.05 after normalising Whisper's spellings of 28/18), delivered rate after pause injection 2.75-3.56 words/s (raw g7 take 3.74-3.9: short plain words read fast; fixed by injected pauses, disclosed).
