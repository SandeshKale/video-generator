# Azad reel scorecard — fix round 23 Dec 2026 (independent strict reviewer on the final reel.mp4)
Hook 8 | Script/Story 8 | Motion 8 | Voice 7 | Mix 6 | Polish 7 | Realism 7 | Physics 8
Shippable: NO (Voice, Mix, Polish, Realism < 8).

Rulings applied: earshot is the voice/mix evidence (no "not auditioned" cap). Evidence: full mix qa/earshot-final.json = needs work 0.838 (critical music_frac 42% vs floor 62%; major final_lu −4.7 LU); voice stem qa/earshot-voice.json = needs work 0.757, p_real 0.61 (stem) / 0.69 (mix) vs 0.77 for "real or produced"; no 4 s window flagged synthetic inside speech. Earshot is therefore NOT launch-grade, so the voice gate is not passed.
Why the mix is not fixed: music_frac (music audible in ≥62% of 5 s windows) conflicts with the standing bar voice-over-music min ≥ 13 dB. Ten mixes tried (qa/earshot-v1..v10.json): the "close" ones (0.86) had min 12.5 dB; every mix with min ≥ 13 dB (final: 14.0 dB, median 24.4, −14.0 LUFS, −1.2 dBTP) lost music presence (42%). A glockenspiel layer made it worse (25%).
Single blocker: earshot critical music_frac (and, behind it, p_real < 0.77 for the cloned voice, 480p source softness).
Gates passed: semantic clip QC 12/12 PASS (qa/semantic-qc), all takes ≤ 3.53 words/s at speed 1.0 (never sped up), Devanagari proofread (vow card now matches voice), end card nerdlogic logo checked on frames, 1080×1920, 30 fps, 60.000 s, stereo, 85.9 MB, decode clean, 5 hashtags, Facebook 177 chars.
Owed: (1) music decision — accept voice-over-music min ~12.5 dB for earshot "close", or real recorded music (Openverse) instead of the synth bed; (2) Grok re-rolls at native 1080×1920 for the soft clips (courtroom, jail cell, empty bench): qa/reroll-prompts.md.
