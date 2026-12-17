# Independent scorecard (reviewer) - reel.mp4, 60.000 s, 1080x1920, 30 fps, 28.2 MB, stereo
Method: 1 fps contact sheet (60 frames), full-size frames at 0.5/20/38.5/41/57 s, qc3.json, pause report, ebur128, caption.md read. Audio NOT heard.

| Axis | Score |
|---|---|
| Hook | 8 |
| Story | 8 |
| Motion | 8 |
| Voice | 7 (unheard) |
| Mix | 8 |
| Polish | 7 |
| Realism | 7 |

SHIPPABLE: NO (Voice, Polish, Realism < 8)

## Verified clean
- 14% / 30% grep: no hits in script.json, site/*.js, caption.md, cover.html; none visible on any frame. Chips read 7.8% bigger / 16% brighter; baseline = average Moon.
- Voice numbers: all takes <= 3.41 words/s (g6 highest); coverage 0.961-1.056, all in 0.93-1.08. Pause report: silence 30%, a stop >= 0.4 s every 3.5 s, nothing > 1.5 s.
- Mix: -14.0 LUFS, TP -1.5 dBFS, voice-over-bed median 18.1 dB, p10 15.4, min 13.1 (>= 13 target).
- End card: nerdlogic atom-bracket logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE; no person photo. Caption: exactly 5 hashtags, FB caption < 250 chars, alt text and credits present.
- Safe zone: headlines/cards inside x 150-918; no overlaps seen. Source lines near y~1380-1400 fine.

## Blockers
1. Voice (7): cannot be verified by ear; qc3 still flags g1, g3, g6, g11 ok=false (rate/pitch/pause heuristics, g11 2.2 w/s is slow), and Whisper hears g2 ("सुबच चेबजकर अथावन मिनट") and g3 ("आमतार", "सथाइस हसार") garbled, so the numeral/time words may be mispronounced. Fix: one human listen to g2, g3, g11 and the CTA brand; re-roll any mispronounced take (OmniVoice speed 1.0 clone, numerals spelled in Devanagari words) until Whisper hears them correctly.
2. Realism (7): the orange rooftop Moon (~40-46 s, shot22) is the largest and clearly the least camera-real: it grows ~3x against the buildings and reads as a composited disc; the first hook Moon is tiny and flat. Several scenes rest on graphics over a bare Moon image, labelled AI VIDEO. Fix: replace the 40-46 s clip with a real-looking telephoto rise (re-roll below), and trim its push-in.
3. Polish (7): thin scenes at ~22-27 s ("384,400 / 356,740" over a faint Moon; 1.000 -> 1.078 odometer with an empty ring); semi-transparent grey box over the Moon at 40-46 s ("जनवरी 2018 के बाद") is busy and covers the subject; end card lower third (y > 1150) is empty while the CTA stack sits high. Fix: drop the grey panel behind the headline (use text shadow), fill the 1.078 scene with the two-disc comparison earlier, and re-balance the end card.

## Exact re-roll prompt (Realism)
"Vertical 9:16 handheld-free tripod telephoto video, a huge pale-orange full Moon slowly rising behind a rooftop of an Italian apartment building at dusk, chimneys and antennas in sharp silhouette crossing the lower edge of the Moon, light haze dimming the Moon's lower limb, a few thin clouds drifting across it, real camera compression, subtle sensor noise, Moon size constant (no zoom), 6 seconds, no text, no people."
