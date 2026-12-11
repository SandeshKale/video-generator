# Scorecard — Sona gira (final, 11 Dec 2026)

**Shippability: NOT SHIPPABLE as scored.** Independent review (fresh reviewer, v4) gave Hook 7, Story 7.5, Motion 6, Voice 7 (provisional, unheard), Mix 7.5 (unheard), Polish 6, Realism/honesty 7.5; the rule is every axis >= 8. Small fixes were made after that review and were not re-reviewed: footnotes/source tags raised to 30 px, persistent "3D illustration · सांकेतिक" tag, 22-carat line already spoken in g6, hook number moved inside the safe zone.

| Axis | v3 (photos) | v4 (3D gold, independent) |
|---|---|---|
| Hook | 8 | 7 |
| Story | 8 | 7.5 |
| Motion | 5 | 6 |
| Voice | 7 | 7 (unheard) |
| Mix | 7 | 7.5 (unheard) |
| Polish | 7 | 6 |
| Realism / honesty | 8 | 7.5 |

## Measured (delivered reel.mp4)
- H.264 High, 1080x1920, 30 fps, AAC stereo 48 kHz, exactly 60.000 s, clean decode (`ffmpeg -xerror`).
- Loudness -14.2 LUFS, true peak -2.1 dBTP. Voice over bed+SFX (voiced 250 ms windows): median 26.9 dB, p10 21.8, **min 12.1 dB at 22.4 s** (target 13; the old 7.9 dB dip at 26.75 s is fixed: now 14.5).
- Motion check on the delivered file (6 fps frame differences): minimum 0.29, median 5.6, 0 static steps. No held stills.
- Earshot critique: "close", 19 of 23 metrics in range (87 %), 0 critical, 1 major (final moment 13.1 LU below the body: deliberate music-only ring-out after the last word), p_real 0.81, sync 84 %.
- overlay-lint (0.25 s step): only the deliberate overlays (drawn note stack, stamp on card, calendar sheets, line-box touches) and entry transients up to ~8 px outside x 150 remain.

## Changes against the previous blockers
- Photos: dropped (Wikimedia refused thumbnails with "Your request does not comply with our robot policy" and rate-limited originals; the privacy hook blocked adding a contact address to the User-Agent). The picture is now a 3D animation; no photo credits exist.
- Blue "DAS / CERTIFICATE" plate: gone (no photo; the 1 g bar is drawn).
- Spoken 50 g line: now "...चौदह हजार कम; बाईस कैरेट में, करीब बारह हजार आठ सौ।"
- Pronunciation re-rolls: g5 (now "साढ़े ग्यारह ग्राम"), g9 (छह; passed cov 1.00), g12 (CTA, terms 100), g6, g7, g10. Whisper still hears g6 "कागज" as "कागच".
- Dated: '4 Dec 2026' on the hook frame; caption opens with the 4 Dec statement; prices unchanged.

## Still open
- Nobody has listened to the audio: needs one human listen for the CTA "नर्डलॉजिक डॉट सी ओ", "कागज", "साढ़े ग्यारह", the mix at 22.4 s and 26.25 s.
- Visual density: the reviewer wants more distinct hero objects per scene and a bigger balance; the same three props repeat; the lower part of the frame is dark (y > 1536 is the reserved zone, but y 1300-1536 is also mostly floor).
- Hook caption is dim for the first frames; gold-bar shading is flat; Delhi price is press-reported tier B; RBI's own page could not be opened.
