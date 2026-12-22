# Scorecard: Union Budget reel "आपके हिस्से रोज़ ₹99?" (build only, nothing posted)

Branch `claude/reel-union-budget`. Delivered file: `reel.mp4`. Two fully independent reviews were run on delivered renders (round 1 on `6c488edf`, round 2 on `b7fb7426`), plus a Devanagari/fact proofread. A last fix pass (below) was rendered after round 2 and has not been re-scored by a fresh reviewer. **No audio was heard by anyone.** Voice and Mix are scored from numbers only.

## Scores (round 2, then what the last fix pass changed)
| Axis | Round 1 | Round 2 | Evidence |
|---|---|---|---|
| Hook | 7 | 7 | Voice starts at 0.00 s and the ₹53 counter lands on the spoken "53" (2.4 s vs 2.55 s). Frame 0 is only the emblem and the AI label; the question card arrives by ~4.4 s. |
| Script/Story | 8 | 8 | One cause chain with every number traced to the PRS ledger. No FY28 figure is rendered. |
| Motion | 6 | 7 | The three near-static slots (ledger, RBI tower, blurred tea man) were swapped for moving clips; motion gate: min diff 2.87, 0 windows below 1.5; `change-cadence` 0 stretches over 2 s. Several slots are still camera push over a near-still subject (emblem, kirana woman). |
| Voice | 7 (cap) | 7 (cap) | Coverage 0.951-1.0 on every take, all groups ≤3.6 words/s after the g5 fix, large-v3 hears the numbers and names (148, 36,000, 99, 26, 14 lakh crore, 23). Unheard. |
| Mix | 7 (cap) | 6 (cap) | −14.1 LUFS, −1.7 dBTP (delivered file). Voice over rest: median 25.2 dB, p10 17.2 dB, **min 6.8 dB at one soft window near 29.9 s (target 13 dB)**. Unheard. |
| Physics | n/a | 7 | Contact and light plausible; the AI emblem's lion heads morph in close-ups; kirana woman's head/neck is smeared. |
| Realism | 6 | 6 | AI emblem and kirana woman read as AI; clip reuse (10 clips fill 24 slots); heavy sepia on the tea clip. |

**Verdict: NOT shippable.** Six of seven axes are below 8 (Hook 7, Motion 7, Voice 7, Mix 6, Physics 7, Realism 6); only Script reaches 8.

## The single blocker, and why
Realism/Physics: the build needs **new clips** (a distortion-free Lion Capital close-up and a faceless kirana shot) and the library only has 10 usable clips for 24 slots. Exact re-roll prompts are in `qa/reroll-prompts.md` and in the Drive folder "Union Budget - 53 lakh crore". After that: one human listen to the voice and mix (Voice and Mix cannot be lifted by any measurement), then one more independent review.

## Last fix pass (after round 2, rendered into the delivered `reel.mp4`)
- g5: the first "ये" removed from the script text and caption, because both speech passes show it was never spoken (it had been displayed). Cue indexes and the SFX cue shifted by one word.
- Slot 19 swapped from the kirana woman to the road clip (her head was smeared).
- Alt text rewritten to what is on screen (no RBI tower, no red ledger, no children); first-comment credits reduced to the six clips that are used (RBI credit and the schoolchildren credit removed); "All 10 video clips"; capex source made consistent (PRS analysis, "defence included").
- Earlier in the session: g9 spoken CTA "डॉट सी ओ" (was "डॉट को"), g6 "कर्ज़े" (the larger speech pass heard "कर्च" for "कर्ज़"), handle line removed (brand rule: nerdlogic.co only), "लगभग" on the ₹36,200 and 148-crore lines, strip label "पूंजीगत", larger labels, a g8 designed pause so "सिर्फ़ केंद्र का ख़र्च" lands on its word, soft SFX lowered.

## Checks on the delivered file
- 1080×1920, 30 fps, 1800 frames, exactly 60.000 s, stereo AAC, 74.2 MB, decodes clean.
- −14.1 LUFS, −1.7 dBTP. Voice over rest: median 25.2 dB, p10 17.2 dB, min 6.8 dB.
- End card (57.5-60 s) viewed on frames of the delivered MP4: nerdlogic atom-in-brackets logo, nerdlogic.co, LIKE/SHARE/SUBSCRIBE; no personal photo, no @handle.
- Cover `cover.png`: "आपके हिस्से रोज़ ₹99?" (4 words), inside the 3:4 crop.
- Caption: exactly 5 hashtags in the paste line; Facebook caption 221 characters including its hashtag; alt text under 1000 characters; first comment 1,979 characters with no hashtags.
- FY28: no FY28 figure appears in this build (mode `eve`). In `post` mode the three FY28 values render as red "[PLACEHOLDER]" boxes until filled from Budget at a Glance 2027-28; they are never final.

## Known remaining issues (not blockers)
- Not heard: the pronunciation of "तिरपन", "अड़तालिस", "छत्तीस हज़ार", "निन्यानवे", "कर्ज़े", "ट्विस्ट" and the closing "नर्डलॉजिक डॉट सी ओ" (the larger speech pass heard "…डॉट सी ओ" correctly but never the whole CTA in the earlier take) needs one native listener.
- AI-rendered State Emblem of India appears in 4 slots: the State Emblem Act restricts use; consider replacing it with a neutral object before posting.
- SFX source/licence unrecorded (earshot bank); replace with CC0 cues if posting commercially.
- Rolling counters show intermediate wrong values while they roll (by design); the hook tease tag (₹74/₹72/…) can read as an answer.
- Publish-day: `BUDGET.mode` and the g2 line must switch together ("कल" vs "आज"); re-check the Budget date from PIB.
Drive copy of the re-roll prompts: folder "Union Budget - 53 lakh crore", file "Union Budget re-roll prompts (build-only notes).md".
