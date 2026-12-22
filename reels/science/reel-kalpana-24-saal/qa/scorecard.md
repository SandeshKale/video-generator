# Scorecard: "24 साल" Kalpana Chawla tribute (reel.mp4)
Branch `claude/reel-kalpana-24-saal`. Build only: nothing posted, no PR. Independent review round 1 (`qa/review-independent-round1.md`, of the first render) and round 2 (`qa/review-independent.md`, of the delivered file). Neither reviewer nor I have heard the audio: Voice and Mix are scored from measurements only.

## Verdict: NOT SHIPPABLE (Voice 6, Mix 7, Polish 7, Realism 6; bar is every axis >= 8)
**Single blocker: Realism.** At 32.5-35 s ("foam struck the left wing") the picture is a reused, mirrored airliner wing (first seen at 5-10 s) with a small symbolic diagram: no foam is shown. At 35-40 s ("contact lost") it is the Earth-from-orbit clip for the third time. The two original clips were removed on purpose (round 1: the foam clip read as whipped cream; the contrail clip's jagged trail echoed breakup imagery). Fix = the two Grok re-rolls below. All clips are also 480p AI, which caps Realism at about 7 even after that.
**Second gate (cannot be closed by me): a native Hindi listen.** Voice and Mix stay capped until a person has heard the whole Reel.

| Axis | Round 1 | Round 2 (delivered file) |
|---|---|---|
| Hook | 8 | 8 |
| Story/Script | 7 | 8 |
| Motion | 8 | 8 |
| Voice (measured only) | 6 | 6 |
| Mix (measured only) | 7 | 7 |
| Polish | 6 | 7 |
| Realism | 6 | 6 |

## Delivered file (measured on `reel.mp4`)
H.264 1080x1920, 30 fps, AAC stereo, 60.000 s, 46,246,388 bytes (~46 MB), clean decode. Loudness -14.1 LUFS integrated, LRA 4.4 LU, true peak -1.7 dBFS. Motion gate: min frame diff 1.87 (end card), median 9.46, 0 windows under 1.5. earshot: launch-grade, 20 of 23 metrics in range, 0 critical, 0 major; music presence 75%, sync onset on visual events 92%. Overlay lint 0 findings (240 samples); change-cadence 0 stretches over 2 s. Mix: voice over music+SFX median 27.5 dB, p10 22.7, min 13.4 dB (target 19 / 13: pass; weakest windows are soft sentence endings, 12.05 s, 16.23 s). Cover: "24 साल कल्पना चावला" (4 words), checked at 3:4 and phone-tile size. Caption: 5 hashtags, Facebook caption 202 chars, alt text within 1000 chars (revised after the clip swaps; length in `qa/caption-lengths.txt`).

## Voice facts
OmniVoice clone of the opening reference take, 10 breath-group takes, no tempo change, no sped-up audio. Disclosure: groups g1, g4, g5, g6, g9 carry a per-group `speed` of 0.85-0.93 in `script.json`, i.e. slowed only, so it is not one constant speed 1.0. Whisper coverage 0.941-1.018 on every group (gate 0.93-1.08). Highest rate 3.5 words/s (g5 borderline), none above 3.6. g4 was re-taken after round 1 (3.2 w/s, coverage 0.982).
Pronunciation gate NOT demonstrably passed: Hindi Whisper heard कर्पना (कल्पना), माये पंक (बाएँ पंख), शुद्र ग्रा (क्षुद्रग्रह), "nerd logic" (नर्डलॉजिक); an English-forced pass was inconclusive. These may be Whisper errors, but only a Hindi speaker can clear them. Check g2, g6, g8, g10 first.

## Round-1 defects, status in the delivered file (round-2 reviewer, checked on frames)
Fixed: "16 days on the arm" overstatement (re-voiced g4b: "सोलह दिन के उस मिशन में रोबोटिक आर्म चलाना उन्हीं की ज़िम्मेदारी थी", cells relabelled "मिशन के 16 दिन"); arm headline vs arm line overlap; CTA headline scrim; Karnal plate vs rings; seven lights now persist through the lamp slot; the jagged contrail clip is gone; counters land on their words ("24" on the word, "80" about 0.35 s early). Mostly fixed: crew-roll names readable on plates. Partly fixed: the foam beat (blocker above).

## Still open (none needs new clips except 1)
1. Foam and contact-lost beats use reused footage (Realism blocker).
2. The foam diagram fades at 34.9 s on the word "टकराया".
3. The lantern pops out and back at 55.0 s inside the CTA (a dip cut within one clip).
4. Small labels unreadable at phone size: "मिशन के 16 दिन", "7 · क्रू", the end-card line.
5. "आज भी ऊपर देखने वाले" is amber on the orange lantern glow at 45-47 s.
6. Crew names are Latin text; the planned flame on the life line is not shown.
7. The launch plume at 16-19 s curls into a hairpin arch (optional re-roll).
8. On-screen spelling गयीं/पायीं (display fonts cannot draw "ईं") vs spoken/caption गईं/पाईं.
9. The hook lantern leaves at 2.47 s, mid-sentence.
10. Mix is effectively mono (L/R correlation 1.0); the SFX files were copied from the Golmaal pack and have no licence record: resolve before posting. The end-card tagline ("विज्ञान और टेक की कहानियाँ") and "एक फ़रवरी को कल्पना चावला को याद करें" are my wording and need Sandesh's OK.
Realism ceiling: 480p AI imagery; no real person is presented as Kalpana Chawla and the "AI दृश्य · असली फुटेज नहीं" label is on screen the whole film.

## Exact re-roll prompts (also in the Drive folder as `kalpana-reroll-prompts.md`, and in `qa/reroll-prompts.md`)
Required: shot 14 (foam) and shot 15 (straight-contrail sky); optional: shot 07 (plume), shot 12 (station), shot 17 (lamp), shot 22 (lantern). The prompt text is in those two files. After replacing a clip: put it in `clips/`, run `tools/prep_clips.sh`, point slot 13 / slots 14-15 of `site/index.html` back at it, re-render (~35 min), `python3 tools/finish.py out/page.mp4 reel.mp4`, re-run the gates.

## Notes for posting day (31 Jan 2027)
Re-check "24 years" (1 Feb 2003 to 1 Feb 2027) on the day. The NASA bio and the CAIB report were not read first-hand (hosts blocked); facts are tier A (NASA photo-caption records) and tier B (Wikipedia). History note: three ~95 MB intermediate `out/page*.mp4` renders are in the pushed history of commits `ea67678c` and `179506a0` (now untracked via `.gitignore`); history was not rewritten.
