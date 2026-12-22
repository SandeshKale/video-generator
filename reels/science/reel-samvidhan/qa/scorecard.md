# Samvidhan reel: independent 7-axis scorecard (delivered reel.mp4)

Reviewer did not build this. Voice is UNHEARD (no audio playback here): judged from data only. Checked: ffprobe, ebur128, 50 frames (2 per 2.5 s slot, plus 58.8 s and 59.9 s) at 360 px, and full-size crops at 3.2, 38.9, 40.9, 51.5, 56.5, 58.8 s.

| Axis | Score | Basis |
|---|---|---|
| Hook | 8 | Frame 0 already shows the blurred Preamble with "छपा नहीं था!" and the voice starts at 0.0 s; hand-writing + "हाथ से लिखा" seal by 2.5 s. Strong claim, clear. Seal text defect (below) dents it. |
| Story/Script | 8 | Clear chain: not printed, then one man, then Raizada, then no fee, then the condition, then the arithmetic, then the artists, then where the original is now, then "can you do it?" CTA. Facts are hedged (range 220-250, "औसतन", 800/day marked as our own average). |
| Motion | 7 | Frame-diff every 2.5 s slot is 1.6-22 (nothing frozen), cuts every 2.5 s, glass-case shot (shot14) does drift/move. Weak points: end card 57.5-60 s is nearly static (diff 1.6, min 1.15, a held logo with only a faint pulse); slot 20 (50-52.5 s) footage is an unreadable brown blob with hands. |
| Voice | 7 (UNHEARD) | Data only: Whisper coverage g1-g9 = 1.033, 1.0, 0.976, 1.0, 0.97, 1.0, 1.0, 0.935, 1.024 (all inside 0.93-1.08, g8 close to the floor); ~158 words / ~57 s = ~2.8 w/s (<=3.6 OK); speed 1.0 clone. Whisper mis-hears several Hindi words (सम्विदान, चपा, लिखावत, भिहारी, राइजादा, महिने), which is normal for Whisper-Hindi but means the pronunciation gate is not independent proof. `qa/pron_en.json` is a garbled English back-translation, so it is not a usable gate. The HANDOFF ear-check list (रायज़ादा, खुशनवीस, ढाई सौ, नर्डलॉजिक…) has not been done by any human. |
| Mix | 8 | ebur128 on the file: I = -14.1 LUFS, LRA 5.8, true peak -0.9 dBFS (target <= -1.0: misses by 0.1; mix-report states -1.2, a different measurement). Voice over rest: median 24.3 dB, p10 9.3 dB, but the report's min is -33.6 dB (n=198), so at least one window has music/SFX louder than voice; locate it. Stereo AAC, 60.000 s, 30 fps, 1080x1920, 77.9 MB (<100). |
| Polish | 6 | Persistent seal-text defect (see D1). Otherwise Devanagari shaping is good (nuktas in रायज़ादा, फ़ीस; conjuncts in शर्त, कृष्ण, अनुच्छेद; chandrabindu in अनुसूचियाँ, शुभकामनाएँ), overlays are inside the safe zone, and the captions are clear of the overlays. Transient mid-entrance clips ("फ़ीस कित", "संसद की लाइ", "गणतंत्र दिवस" at the edge, "प्रेम बिहारी नारायण रायज़ादा" card clipped) resolve within ~0.3 s; not counted as defects. |
| Realism/physics | 7 | Preamble shots are blurred and unreadable (good). Pen/hand, nibs, parliament, India Gate and flag read as real. AI tags are present on slots 0, 1, 3, 6, 11, 14, 16, 21 and the glass case says "असली केस नहीं". Defects: slot 20 (see D2); the hand-writing shot is a generic hand with an odd grip (tagged as symbolic, OK). |

**SHIPPABLE: NO** (Polish 6, and Motion, Voice and Realism at 7; Hook, Story and Mix at 8). Not shippable as delivered.

## Verified OK
- End card (58.8 s, 59.9 s): the nerdlogic atom-in-brackets logo in a roundel, "nerdlogic.co", "इतिहास, हिसाब के साथ", and LIKE/SHARE/SUBSCRIBE buttons. It is NOT a personal photo. The tagline is the builder's wording; the creator still has to approve it.
- Forbidden content: grep of on-screen text, `script.json` and `caption.md` finds no chief guest, weight, case gas, nib count, exact page count or signing date. Pages appear only as "220-250 पन्ने" / "दो सौ बीस से ढाई सौ". The 395 and 8 counters (अनुच्छेद, अनुसूचियाँ) are not in the forbidden list.
- `caption.md`: exactly 5 hashtags (#RepublicDay #Samvidhan #ConstitutionOfIndia #IndianHistory #nerdlogic); Facebook caption 191 characters including hashtags (<250); alt text 911 characters (<=1000); sources and credits present. Facebook caption has only 2 hashtags (fine, not a violation).
- Typo proof of `qa/onscreen-text.txt`: no spelling errors found. Notes: the overlay at 17.6 s repeats "रायज़ादा" x3 deliberately; the caption at 31.1 s shows "395" before the overlay counter; "कमेंट" is the standard spelling.

## Defects (timestamps)
- **D1 (persistent, Polish):** the curved text on the round seals spills outside the circle and is clipped/illegible at the top edge. "हाथ से लिखा" is at 2.5-5.0 s (the white arc text sits half outside the red seal, overlapping the sky/page). "संविधान" seal with "हाथ से लिखा" above it is at 55.2-57.5 s (the small arc text is outside the circle, cut off). "सुरक्षित" seal is at ~41-42.5 s (word touches/clips the top rim). This is a layout bug, not an entrance transient: it holds for the whole display.
- **D2 (Realism/Motion, slot 20, 50-52.5 s):** a brown grinding/cutting blob with hands (s20 footage: the chai/cup clip) under "ये उस दोस्त को भेजो / जिसकी लिखावट सबसे सुंदर है". It does not read as anything, it is off-topic for "beautiful handwriting", and it looks like an AI melt. It has no AI tag. This is the weakest 2.5 s of the reel.
- D3 (Motion): end card 57.5-60 s is a near-static hold (frame diff 1.6).
- D4 (Mix): true peak -0.9 dBFS vs the target <= -1.0; a voice-vs-rest window at -33.6 dB must be located and checked (could be a silence, could be a SFX over a pause).
- D5 (Voice, cannot verify): g8 coverage 0.935 sits on the gate's lower edge; the audio has not been heard. The person posting must listen once before posting.
- D6 (minor): the lower ~20% of the frame (y > 1536) is an empty dark band for the whole reel, with no footage there. This is the safe-zone convention, but the footage is cropped to about 75% of the height, so it reads a little letterboxed.

## Single most important blocker
Slot 20 (50.0-52.5 s) footage, plus the seal-text clipping (D1) which is a quick fix. Both pull an axis below 8. If only one is fixed first, fix D2, because it is the only frame that looks like a failed AI render.

## Exact fixes / re-roll prompts
1. **D1 (no re-roll needed):** in `site/index.html`, shorten the seal's arc text or enlarge the seal. Constrain the seal text to a circle of radius <= 0.9 of the seal (SVG `textPath` on a radius smaller than the seal rim, or drop the arc and put "हाथ से लिखा" on two straight centred lines as slot 1 already does). Re-render slots 1, 23 and 12. Check the 2.5-5.0 s, 55.2-57.5 s and 41-42.5 s frames at full size.
2. **D2 (replace the clip in slot 20):** either reuse a clean existing clip for 50.0-52.5 s (e.g. s05 pens/nibs at 3.0-5.5 s, or s15 India Gate 3.0-5.5 s, which is already used in the CTA slots), or re-roll with this prompt: "Vertical 9:16, 6 s, photoreal. Close-up of a friend's hands holding a smartphone, thumb tapping the paper-plane share icon, behind it a desk with a handwritten page in a beautiful blue-ink calligraphy script and a dip pen resting on an inkwell. Soft warm window light. Slow gentle push-in. Hands anatomically correct, five fingers each, no text readable on the page, no morphing, no liquids, no logos." Put the re-roll file in the Drive folder "Samvidhan haath se likha / grok clips" as `shot20_reroll.mp4`.
3. **D3:** add a slow 4% scale push or a slow parallax drift on the logo roundel for 57.5-60 s, plus a pulse on the three buttons. Keep the logo static in position.
4. **D4:** lower the master limiter ceiling by 0.3 dB (target -1.2 dBTP measured oversampled), re-normalise to -14 LUFS, and re-run `ffmpeg -af ebur128=peak=true`. Print the window where voice-over-rest < 6 dB and confirm it is a silent gap.
5. **Voice:** the creator listens once to g3 (प्रेम बिहारी नारायण रायज़ादा, खुशनवीस, नेहरू, फ़ीस), g5 (एक लाख पैंतालीस हज़ार), g7 (तीन सौ पंचानवे, ढाई सौ, वसंत कृष्ण वैद्य, शांतिनिकेतन) and g9 (नर्डलॉजिक डॉट सी ओ). Re-roll only a group with `RETRY=gN python3 voice/build_voice.py 1.0`. Never speed up.

After D1-D4 are fixed and the voice is heard once, Polish 8, Realism 8 and Motion 8 are plausible, which would make the reel shippable.
