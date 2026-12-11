# Review round 2: reel-vaikuntha-ekadashi (new reel.mp4, 60.0 s, -14.0 LUFS, -1.5 dBTP)

Method: 29 frames of the NEW file in /tmp/vaik/rev2 (hook 0-3.5 s, 4.5-6.8 s, scene D 15-17 s, 42-47 s, end card, plus one per other scene), a contact sheet, a 0.5 s frame-diff over the whole reel, ebur128, and mix-report.json. Voice and Mix are measurement-only; nothing was listened to.

## Fix verification
| ID | Result |
|---|---|
| D1 note | FIXED. At 46.2 s the tag reads only "तारीख़ें बदल सकती हैं"; "publish-day check" is gone from the file and the frame. |
| D2 token figure | FIXED. The s1 voice and caption now read "टोकन सिर्फ़ करीब एक लाख साठ हज़ार", consistent with s4. The screen's "1.59 लाख" is covered by "करीब". The hook caption is one line ("टोकन सिर्फ़ करीब एक") with no wrapping. The hook is now 2.87 s and the timeline shifted correctly. |
| D3 assumption | FIXED. "हर आवेदन = एक नाम माना (हमारी मान्यता)" shows in D (y~580-625), with no typo. It sits 8 px above the dot legend (y~630-672), tight but not overlapping, and inside x150-918. It is small mono type (about 22 px), so it is barely readable at 360 px. |
| D4 dome label | FIXED. "प्रतीकात्मक छवि · मंदिर का गोपुरम" sits under the 10-day chip (y~400-437), with no overlap and no typo. The dome is not called the Dwara. |
| Credit line | FIXED. It is now 26 px, spans x150-876 and stays inside the safe zone. |

## Scores (0-10)
Hook 8 (was 7), Story 8, Motion 8, Voice 6 (measured), Mix 7 (measured; was 8), Polish 7 (was 6), Realism 7.

- **Hook (8):** no number mismatch now. Frame 0 still has a 20 px dark strip across the top (rows 0-19 about 13 luma against about 39 below). There is a 0.7 s voiceless gap from 2.87 to 3.57 s.
- **Voice (6):** the rate fix is not possible without re-recording. Per-sentence rates are still 3.2-4.3 w/s, and s3, s5, s8, s9, s10 and s11 are above 3.6; s1 is now 3.49. "द्वार" and "तारीख़ें" still need a human listen.
- **Mix (7):** -14.0 LUFS, -1.5 dBTP, median voice over music 26.1 dB, p10 22.0 dB. But the minimum is **11.2 dB at 53.0 s**, below the >=13 dB target, at the CTA's first words. The reel's audio correlates 0.9998 with audio/final.wav, so it is the same mix. Cheapest fix: duck the music another 2-3 dB around 52.9-54.0 s (CTA onset), or push the CTA melody back about 0.3 s.
- **Polish (7):** D1 is fixed. Slip layout nits remain (see below).
- **Motion (8):** 2 of 119 steps of 0.5 s have a diff below 1.5: 12.0 s (0.34, slips hold) and 20.5 s (1.35). Both are brief and not a 2 s stall.
- **Realism (7):** unchanged (blank token card, family expression).

## Remaining defects
- **Major, creator action:** CC BY-SA per-author credit for the 8 Wikimedia-derived clips is still missing (D13).
- **Major, measured:** Mix minimum 11.2 dB at the CTA onset (53.0 s), under the 13 dB target.
- **Minor**
  - D6: the 159 marigold dots in the 3,300-dot field are hard to see at phone size.
  - D5: scene D slip labels (TTD ऐप / वेबसाइट) sit higher than their values, and the WhatsApp slip nearly touches the diya glow (y~1165-1170).
  - D3 follow-on: the assumption tag is small and the legend is only 8 px below it.
  - 20 px dark strip at the top of frame 0.
  - A near-empty frame at about 47.5 s, between scene 10 and scene 11. Only the eyebrow and the old caption "पर जाँच लीजिए।" show. The dips at about 14 and 17 s also remain.
  - End card: LIKE / SHARE / SUBSCRIBE fade in during 53.2-54.5 s, then hold about 5.5 s, which meets the 2.5 s rule.
  - The English "STEP / LOTTERY / NO TOKEN" labels remain.
  - The voice rate, the pronunciation of "द्वार" and the earshot realness of 0.58 are not auditioned.
- **No typos found** in the new strings or elsewhere.
- **No new overlaps or safe-zone hits.**

## Verdict
**Shippable: yes, conditionally, for a build-only reel with the 19 Dec publish.** The blocker and the factual-consistency majors are resolved.
Before posting, the creator must:
1. supply the Wikimedia file list for the CC BY-SA credits;
2. listen once to the voice, especially "वैकुंठ द्वार", the numbers and the fast sentences s5, s8 and s9;
3. optionally apply the 2-3 dB duck at 52.9-54 s.

**Top 3 remaining fixes:** (1) the 53.0 s mix minimum; (2) CC BY-SA credits; (3) a human listen for voice rate and pronunciation.
