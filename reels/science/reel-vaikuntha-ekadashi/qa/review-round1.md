# Independent review, round 1: reel-vaikuntha-ekadashi (60.0 s, 1080x1920, 30 fps)

Method: 51 frames from the MP4 (frame 0, every scene at entrance+0.7 s / mid / end-0.4 s, plus 44 frames inside the 22 cuts), viewed at full size and on a 216 px contact sheet. Also: 0.5 s frame-diff over the whole reel, ebur128, astats, and the reel's audio compared against audio/final.wav and the source clips. **Voice and Mix are scored from measurements only; nothing was listened to.**

## Scores
| Axis | Score | Cause / cheapest fix (if < 8) |
|---|---|---|
| Hook | 7 | Frame 0 is composed and the voice starts at 0.00 s. But the voice says "डेढ़ लाख" (1.5 lakh, Whisper heard 1500000) while the screen shows "1.59 लाख". Then there is a 0.85 s voiceless gap (1.95-2.8 s) straight after the hook. Frame 0 also has a 20 px dark strip at the top (rows 0-19 are about 13 luma against about 40 below). Fix: re-take s1 as "...सिर्फ़ करीब एक लाख साठ हज़ार टोकन" and trim the strip. |
| Story | 8 | One question, one calculation, a caveat and a CTA. The "registration is not a person" assumption is missing (see D3). |
| Motion | 8 | Only 1 of 119 steps of 0.5 s has a diff below 1.5 (t=7.0, mean 1.02, over a pause and a drifting light band). Several cut frames are near-empty, about 0.3 s each (D9). |
| Voice (measured) | 6 | See below. |
| Mix (measured) | 8 | See below. |
| Polish | 6 | The leaked internal note "publish-day check" is on screen (D1). Plus layout nits D5, D6, D8 and the small credit line. |
| Realism | 7 | Wikimedia-photo push-ins and drifts are plausible. AI clips (phone, diyas, token card, family) are plausible, but the token card is blank and the family's wide-open-mouth shock does not match a neutral question. Not a physics problem, but a tone mismatch. |

**Voice (measured, not auditioned).**
- Coverage gate passes (0.94-1.05).
- Per-sentence rate from timeline.json (whitespace words / sentence span) is 3.2-4.3 w/s. 7 of 12 sentences exceed the repo's 3.6 w/s ceiling: s3 3.70, s4 3.71, s5 4.08, s8 4.33, s9 4.10, s10 3.98, s11 3.76. The pauses between sentences are 0.85-1.3 s, so the read is fast-then-long-gap (staccato).
- ASR heard "द्वार" as "दौर" (g2) and "तारीख़ें" as "तारिकहें" (g10). Someone needs to listen to confirm that "वैकुंठ द्वार" is pronounced correctly.
- earshot realness is 0.58 (uncertain; 0:20-24, 0:44-48 and 0:52-56 lean synthetic).

**Mix (measured, not auditioned).**
- -14.0 LUFS integrated, true peak -1.4 dBTP (earshot says -1.5), LRA 2.1 LU.
- Voice over music, per mix-report: median 26.2 dB, p10 21.6 dB, min 16.1 dB. Targets are >=19 and >=13, so they are met.
- The clip audio is not in the reel. All 12 source clips have AAC tracks, but mix.py has no clip inputs. The reel's audio correlates 0.9998 with audio/final.wav (synth score, SFX, cloned voice).
- earshot: 21 of 22 metrics in range, 0 critical or major issues.

## Defects
**Blocker**
- **D1. Internal production note on screen, about 45-47 s, scene 10.** The tag reads "तारीख़ें बदल सकती हैं · publish-day check" (index.html line 259, element K.tg). It is visible in f_46.2 and the cut contact sheet. Fix: delete the element, or change it to "तारीख़ें बदल सकती हैं" (Hindi only).

**Major**
- **D2. Three different token figures between voice and screen.**
  - Hook voice: "डेढ़ लाख" (1.50) against the screen's "1.59 लाख" at the same moment.
  - s4 voice: "करीब एक लाख साठ हज़ार" (1.60).
  - Screen in E: 1,59,000.
  - On the exact-versus-rounded question: "करीब ~1.60" for 1.59 is acceptable. "डेढ़" understates by 6%, shows next to an exact number, and the captions print it ("डेढ़ लाख टोकन" under "1.59 लाख"). The spoken s4 rounding is not flagged on screen.
  - Fix, cheapest first: re-take s1 only with "करीब एक लाख साठ हज़ार" (or "पौने दो लाख"); then show "≈1.6 लाख" next to 1,59,000 in D/E, or print "करीब" on the slip.
- **D3. The stated assumption (one registration = one person) is not in the reel.** The video says "भक्तों ने नाम लिखवाया" and "लोगों ने". The assumption appears only in caption.md. script.md claims an on-screen note "आवेदन ≠ अलग व्यक्ति" in scene D, but index.html has no "आवेदन" anywhere (grep found 0 hits). The ledger itself notes "1,59,132 names in 63,791 registrations", so 33 lakh registrations compared against name-based tokens is a unit risk. The format requires stated assumptions. Fix: add one small line under the D slips, "हर आवेदन = एक नाम माना (अनुमान)", or soften the headline to "आवेदन".
- **D4. "वैकुंठ द्वार" caption words sit over the gopuram/dome clip.** At 4.5-6 s the caption "तिरुमला में वैकुंठ द्वार" shows over the clip03 gold dome, next to a "10 दिन · 20-29 दिसंबर" chip. No label names the clip as the Dwara, so the hard rule is not literally broken. But a viewer will read the dome as the Dwara. Fix: add "प्रतीकात्मक छवि" next to the chip in B, or cut to the calendar before the caption word "द्वार" lands.
- **D13. Licence risk is still open.** The 8 Wikimedia-derived clips have no per-author credit and CC BY-SA applies. The creator knows (caption.md flags it). Not a render defect, but not clean to post.

**Minor**
- **D5. Scene D slips are misaligned and crowded.** The "TTD ऐप" and "वेबसाइट" labels sit at the top of their slips while the values sit lower. The WhatsApp slip bottom (y~1165) touches the diya glow (y~1165-1215). The dot field ends at y~890 and the first slip starts at 900 (10 px).
- **D6. The hero comparison in D is hard to read.** 3,300 dots are about 2 px with pale-on-pale texture. The 159 marigold dots are the point of the visual but read as noise at phone size. The 100-person grid in F is clear.
- **D7. The credit line is small.** It is about 22 px on a 1080 px canvas (about 7 px at 360 px width). It is legally fine but illegible on a phone. The AI label is all there is on data-only scenes (no footage, so no label).
- **D8. English labels leak into a Hindi reel:** "STEP 1/2", "LOTTERY", "NO TOKEN", "DEC". Mostly acceptable, but "NO TOKEN" on the calendar duplicates the Hindi "बिना टोकन" and could be Hindi.
- **D9. Sparse frames at cuts, about 0.3 s each.** Near-empty at about 14.1 s (only the "0" counter and ghost panel), about 17.4 s and about 52.8 s. These are brief transition dips, and the cadence rule is met elsewhere.
- **D10. The stairs clip under "सर्व दर्शन की कतार"** (scene 10) is a walking path, not a queue. The caption reads as if it were the queue. Acceptable with the AI label.
- **D11. Scene 8 hand holds a blank white card.** The scene reads as "token = blank card". Fine as an abstract object, but it adds nothing.
- **D12. The question slip in scene 11** has empty space below its text, and the "कमेंट करें" chip sits on the man's face.

## Verified OK
- **Safe zone:** content stays inside x150-918, y>=190 (the top strip is only the eyebrow), and the caption band is y~1340-1480. No content collides with the caption pill. The lower 400 px is intentionally empty.
- **End card:** nerdlogic ring, nerdlogic.co, and LIKE / SHARE / SUBSCRIBE are fully shown from about 53.4 s to 60 s (about 6.5 s, which is >=2.5 s). The voice says "लाइक, शेयर और सब्सक्राइब करिए". The subscribe button right edge is at x=895.
- **No per-day token split** is voiced or shown. The odds are of a token, not of darshan: s8 is voiced and shown as "21 में 1 ≠ दर्शन".
- **No cartoon humans and nothing frightening.**
- **Labelling:** footage labels are present on every footage scene ("AI-जनरेटेड, प्रतीकात्मक, असली नहीं" or "AI-एनिमेटेड फुटेज · मूल फ़ोटो: Wikimedia Commons"). The family and phone clips carry the AI label.
- **Arithmetic:** 33,00,000 ÷ 1,59,000 = 20.75 and 4.8% check out. "पौने पाँच" (4.75) matches 4.8%.
- **Proofreading:** no Devanagari typos found in a pass of every on-screen string against script.json.
- **caption.md** agrees with the screen numbers and uses 5 hashtags.

## Verdict
**Not shippable yet.** D1 is a blocker and D2/D3 are factual-consistency majors. All are fixable without a full rebuild. Build-only is fine for the 19 Dec target.

**Top 3 fixes**
1. Remove "publish-day check" (index.html line 259) and re-render the 42-47 s slice.
2. Make the token figure consistent: re-take s1 with "करीब एक लाख साठ हज़ार", and show "≈1.6 लाख" or "करीब" beside 1,59,000 in D/E.
3. Put the assumption on screen (one line in D), and mark the dome clip "प्रतीकात्मक" during "वैकुंठ द्वार". Then rerun check.mjs and visual validation.
