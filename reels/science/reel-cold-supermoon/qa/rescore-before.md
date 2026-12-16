# Independent re-score (before ship) - reel.mp4, 60.000 s, 1080x1920, 30 fps
Method: 1 fps contact sheet at 360 px, full-size frames at 0, 14, 56 s, qc3.json / pause_report.json. Audio not heard.

| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 6 |
| Motion | 8 |
| Voice | 7 (unheard; content breach in g7) |
| Mix | 8 (numbers from mix-report, unverified by ear) |
| Polish | 7 |
| Realism | 7 |

NOT SHIPPABLE: forbidden 14% / 30% figures present; Story, Voice, Polish, Realism below 8.

## Blockers
1. 14% / 30% in the VOICE: script.json g7 "चौदह प्रतिशत बड़ा, तीस प्रतिशत उजला, ये सबसे छोटे चाँद से तुलना है। हमने औसत से की।" (about 28-34 s).
2. 14% / 30% ON SCREEN: sheet seconds ~31-33 (14% बड़ा / 30% उजला chips on the water-reflection clip) and ~36-39 (baseline card "14% बड़ा · 30% उजला").
3. 14% / 30% in caption.md (English version, first comment, YouTube description). The brief forbids them everywhere, so remove or rewrite all of it.
   Fix: delete g7 and the two on-screen beats; re-time 6.5-7 s of voice and visuals (g6 perigee -> g8 "जनवरी 2018"). Caption: drop the "14%/30% headline baseline" sentences, keep "औसत चाँद के मुक़ाबले".

## Other findings
- Voice: coverage 0.96-1.07 (g9 1.071 is in band), but g9 runs 3.76 words/s (>3.6, too fast); g6 3.41, g1 3.35, g4 3.30 are brisk; qc3 flags g1, g3, g6, g9, g11 as ok=false. Pause report in band. Concerns: g7b wording clumsy (moot if g7 is cut); Whisper hears the CTA brand oddly ("nerdlogic .co"); the numeral takes g2/g3 are garbled in the transcript ("सुबच चेबजकर", "सथाइस हसार") and need a human listen. Unproven by ear, so Voice stays at 7.
- Realism: hook Moon (0-3 s) is small and sits above flat apartment blocks; the orange mega-Moon at 3-5 s looks AI-composited with a hard disc and is a different Moon from the hook (the hook Moon is tiny and flat orange). The coin-in-hand clip (~14-20 s): the coin is a flat black disc with no thickness/shadow, and the held-up fingers do not convincingly cover the Moon (contact/size cue weak, Moon not shrinking as it would). The family-rooftop clip is a still-like image. Labelled AI so honest, but not "ultrarealistic".
- Polish: "384,400 ÷ 356,740" scene (~22 s) is thin: a faint Moon over a mountain with two lines; the semi-transparent grey title box over the bright Moon at ~44 s is busy; the 1.078 scene (~24-26 s) has a flat beige disc that reads as illustrative, not real. At ~38 s the pale-blue wipe bar shows partially covering text ("परिजी" clipped at 32 s sheet). Source/chip text is small at feed size.
- Safe zone: no hard breaks seen in the frames; main text sits at x 75-460 of 540 (150-920 of 1080). The 5th-row source lines ~y 1560-1600 of 1920 sit slightly below the 1536 line (e.g. "गणना: PyEphem..." at ~8 s; end-card caption at y~1380 is fine). Check lint's y limit.
- End card OK: nerdlogic logo ring, nerdlogic.co, LIKE/SHARE/SUBSCRIBE, no person photo. The typewriter cursor block after "co" at 56 s is fine. The recap box shows 7.8% / 16% only (good).
- Devanagari: no typos seen in readable frames (not native-checked).
- Hook: 7.8% / 16% chips and the headline are in frame 0; strong. The hook Moon is small, which undercuts "बड़ा".
- Story: after removing g7 the chain (what - when - how far - ratio - %, why cold supermoon, rarity, when to look, CTA) is clean; with g7 it muddies the baseline.

## Exact fixes
1. Remove g7 (voice, shots 14-16, "baseline card" scene) and every 14%/30% string in caption.md, first comment, YouTube description; re-run pause_inject/premix/timing/mix/render.
2. Enlarge the hook Moon (crop closer or show the 3-5 s orange Moon in frame 0).
3. Re-cut the coin clip or add a drop shadow/thickness, or replace with a real-looking occlusion; or drop it.
4. Beef up the 22 s ratio scene; remove the grey box over the Moon at 44 s.
5. Re-record the CTA/g2/g3 and listen once; then re-score.
