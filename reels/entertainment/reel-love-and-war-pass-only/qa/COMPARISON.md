# Love & War: main cut vs PASS-only variant (24 Dec 2026)

Self-review only: this session was told not to start any subagent, so there is **no independent reviewer**. Scores below are mine, with the objective evidence next to them; the main-cut column is the independent reviewer's r4 score (file `reel-love-and-war/qa/scorecard-r4.md`, on the file at commit 0bce048e).

## What changed in the variant
- Footage: only the five clips that PASS the strict semantic clip QC (s02, s05, s15, s17, s22). No RE-ROLL clip (s01 s03 s07 s09 s12 s14 s20) exists in the folder. Windows are inside the clean ranges (s15 only 0–4.4 s; every window ends before the 6.04 s clip end). `tools/semantic_clip_qc.py clips`: 5 PASS, 0 RE-ROLL.
- Shot 14 is gone entirely (no plane, no roundels, no smoke X). The war is shown by four code-drawn motion cards (radar map, marquee, sky radar, telegraph tape).
- The spoken hook now names the film: "लव एंड वॉर। दो पायलट। एक लड़की। और उन्नीस सौ इकहत्तर की जंग।" (take generated at speed 1.0, cloned from the liked opening take, no tempo change; coverage 1.03, 3.06 words/s).
- The 23 × 2.5 s grid is replaced by 24 cuts of 1.9–3.5 s placed on voice phrases, plus three mid-slot hard cuts (slots 3, 13, 21). SFX follow the new cuts.
- Hook plate carries the title "LOVE & WAR"; slot 1 has a rolling 1971 numeral.

## Objective evidence (delivered file)
See `qa/earshot/` and `qa/mix-stem-check.json`; file spec and gates are in `qa/FINAL-NOTES.md`.

## Verdict


## Delivered file `reel.mp4` (copy of `out/reel_final3.mp4`)
1080×1920, 30 fps, 1800 frames, 60.00 s, stereo, −14.2 LUFS, −2.0 dBFS peak, 70.8 MB, decodes clean. Slots 10 and 14 were re-windowed after a window audit (slot 10 had run into the ghosted part of s15; slot 14 ran past the clip end) and only those two slices were re-rendered and spliced (frames 25–28 s and 35–38 s).

| Check | Main cut (e7279694) | PASS-only variant |
|---|---|---|
| Clips in the file that failed the strict QC | six RE-ROLL clips in 12 of 24 slots (cropped windows) | **none** (5 PASS clips; `qa/semantic-qc/semantic_qc.json` 5 PASS / 0 RE-ROLL) |
| Film named in the voice | no | **yes**, "लव एंड वॉर" in the first second |
| Cut rhythm | 23 identical 2.5 s slots | 24 cuts of 1.9–3.5 s + 3 mid-slot cuts |
| Earshot (final file) | launch-grade, 92 % weighted, 0 critical, 0 major | launch-grade, 92 % weighted, 0 critical, 0 major; minors: realness p_real 0.71 "uncertain", near-mono, thin sub; 2 cuts (35.2 s, 50.2 s) carry no sound because a word sits on them |
| Mix stems (voice over rest, voiced windows) | median 30.1, p10 23.9, min 20.3 dB | median 30.7, p10 23.9, min 20.6 dB |
| Motion gate | 0 static windows | 0 static windows, min frame diff 3.69, median 14.9 |
| Overlay lint | 0 SAFE/CAP, 8 line-box overlaps | 0 SAFE/CAP, the same 8 line-box overlaps (6–11 px inside single plates, glyphs clear) |
| Pace (words/s, caption tokens) | ≤3.49 | ≤3.49 (g1 3.06 with the new hook) |

## Self-review scores (no independent reviewer was allowed this session; my own scores, biased toward my own work)
| Axis | Main cut (independent r4) | Variant (self) | Why |
|---|---|---|---|
| Hook | 8 | 8 | title plate + film name spoken at 0.0 s, frame 0 fully composed |
| Story | 7 | 7 | name now spoken and no grid; still a cast rundown from 15–31 s and "1971 की जंग" has no hedge in the voice |
| Motion | 8 | 8 | gate 0 static windows; four drawn cards move on their own (radar sweep, marquee chase, sky radar, tape) |
| Voice | 7 | 7 | earshot launch-grade, pace ≤3.49 w/s, never sped up; Whisper still hears सांवरिया as "Samaria" and भंसाली as "Bhanchali" (earshot cannot judge names) |
| Mix | 8 (borderline) | 8 (borderline) | stem check 30.7 / 23.9 / 20.6 dB; earshot minors on stereo width and low end |
| Polish | 7 | 7 | better cuts and cover; hedge chip still small, line-box overlaps inside plates |
| Realism | 7 (stand-in) / 6 (original shot 14) | 7 | no failed clip and no aircraft, but all AI footage at a soft 480p upscale and s22 is reused in many slots |

Not all ≥ 8, so **neither cut is shippable**. Single blocker for ≥ 8 on Story/Polish/Realism: more distinct clips (the seven re-roll prompts in `reel-love-and-war/REROLL-PROMPTS-ALL.md` and Drive "Love and War"), plus a native listen for the two names.

## Which cut to keep
**Keep the PASS-only variant as the working candidate.** It is equal on every measured axis and better on the rules: it is the only cut that satisfies "only PASS clips enter assembly", it names the film, it breaks the grid and it has no shot 14 caveat. It loses some scene variety (jets, helmet, dance and cinema-crowd shots become drawn cards), which is the right trade while those clips are RE-ROLL. The main cut stays on its branch unchanged for the day the re-rolls arrive.

## Independent reviews of this variant (24 Dec)
| Axis | r5 (before one-pass fix) | r6 (delivered file after fix) | Main cut r4 (e7279694, for reference) |
|---|---|---|---|
| Hook | 7 | 7 | 8 |
| Story | 6 | 6 | 7 |
| Motion | 6 | 6 | 8 |
| Voice | 6 (cap 7, unheard) | 6 (cap 7, unheard) | 7 |
| Mix | 7 | 7 | 8 |
| Polish | 6 | 7 | 7 |
| Realism | 5 | 5 | 7 with stand-in / 6 original |
The independent reviewers score this PASS-only variant lower than the main cut on Motion, Hook, Story, Mix and Realism (five clips fill 24 slots, 480p source). **The main cut `claude/reel-love-and-war` (e7279694) is still the better cut; keep it as the lead candidate.** This variant stays NOT SHIPPABLE.
Delivered-file checks after the one-pass fix: 1080x1920, 30 fps, 60.00 s, stereo, -14.1 LUFS, -2.1 dBTP, 73 MB, decodes clean; earshot launch-grade 92 % (0 critical / 0 major; minor: realness 0.74 uncertain, near-mono); stem check voice over rest median 31.3 dB, p10 25.4, min 21.3 dB; motion gate 0 static windows; overlay-lint 0 SAFE/CAP, 8 line-box overlaps of 6-11 px inside single plates (glyphs clear).
r6 verified fixed: streak glow off faces, chip off the head, label 30 px, plates inside x 918, trailer quote replaced, slot 14 no longer a repeat of 13b, "1971" kicker/tag removed and counter starts 1960.
r6 remaining, code-fixable (not done: the request was one pass): reunion card hides the singer's head 22.4-23.6 s; end-card buttons on the hairline 53.6-54.8 s; Telegram release slip overlaps the AI label 40-43.5 s; end card fully lit for ~2.3 s; marquee/sky/wire cards sparse; "दोस्ती या प्यार?" repeated; plate/caption text repeated in slots 8, 17, 19, 20. Needs clips: only five source clips, 480p, glossy faces. Needs a human: names (सांवरिया, भंसाली), "कैबरे" (Whisper heard "camera"), brand pronunciation, flat "1971 की जंग" in the voice, "कल" only true on 20 Jan 2027.
