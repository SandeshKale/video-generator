# Scorecard: मानसून "आया", ये कौन तय करता है? (clip build, 25 Dec 2026, self-review)
**Not independent** (no reviewer sub-agent was used; the scores are my own strict review against measurements). **Not shippable: Polish 7 and Realism 6 are below the 8 bar.**
Build = ink flow-field graphics (map, tray, charts, gauge) over six semantic-QC PASS AI video plates from the creator's Drive folder. Clips shot05 and shot07 FAILED QC and are not used.

| Axis | Score | Why |
|---|---|---|
| Hook | 8 | Frame 0 is already composed: a storm over green fields (real motion, rain beginning) under a question headline, the 14 pins light on the word. |
| Story | 8 | One cause chain with two mini-payoffs (15-day swing ~29 s, 9-day miss ~37 s), honest uncertainty, loop question echoing the hook (the hook clip returns behind the final question). |
| Motion | 8 | Video plates in 8 slots, streamline comets, rain, ripples, chart builds; `tools/motion_gate.py`: median 6.4, only one 1.2 s stretch under 1.5 (min 1.0 at 56.7 s, the plate fading into the end card). |
| Voice | 8 | OmniVoice clone, speed 1.0, never tempo-changed, all 9 groups pass the coverage gate (0.943-1.029), every group <=3.4 words/s, pauses with room tone; earshot (trusted per the 23 Dec ruling) launch-grade, 0 critical/0 major. No human listen. |
| Mix | 8 | -14.0 LUFS, sample peak -1.5, true peak -1.9; earshot launch-grade 0.914 (19 of 22 metrics, realness 0.61 because score/SFX are synthesized). Voice over music+SFX median 34.6 dB, min 9.0 dB at the soft first word of g2 (below the 13 dB target, named). |
| Polish | 7 | No overlaps on frames, safe zones kept, captions plain 40 px, logo end card verified on the delivered file. But: plates are low-resolution (416x736, upscaled 2.8x), toned sepia and multiplied at 26-78% so they read as washed backdrops, some chart scenes sit over busy plates, source labels small. |
| Realism | 6 | The clips are real-looking AI video (sea glare, storm, street, boats), but they are soft and only partly visible, the El Nino scene uses an illustrative boat clip, the hills clip is windowed to 4.4 s and looks like British uplands, two of eight clips failed, and the whole film is not ultrarealistic video nor Blender-made (19 Nov rule not met). |

**Single blocker:** two re-rolled clips (shot05 Indian farmer, shot07 ocean flow; prompts in `qa/reroll-prompts.md`) and, to lift Polish/Realism, 1080p versions of all clips. Then re-slot (shot07 under the El Nino gauge, shot05 under the question), re-render, re-gate, independent review.
**Also owed:** publish-day facts re-check (IMD 2027 forecast, CPC May update, 2020-2026 onset table, 2026 onset and 87% against IMD's report) and a native Hindi listen to "अल नीनो", "पिछले साल" and the CTA brand.
