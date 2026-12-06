# Scorecard — RAPP-8 · "पूरा साल, 7 सेकंड" (Hindi, 60.00 s, 1080×1920@30)

**Verdict: NOT cleared to post as-is. Build-complete, close, with named gaps below.** Nothing has been posted.

## Independent 7-axis review (two fresh reviewer agents, frames only, audio NOT heard)
Review 1 (`qa/review-agent.md`) found a major honesty problem (hook/meter read as live production) plus overlaps; all were fixed. Review 2 (`qa/review-agent-2.md`) scored the fixed cut:

| Axis | Review 2 | Status after the final fixes |
|---|---|---|
| Hook | 7 | Not raised: first 1.9 s still the bulb photo, "7 सेकंड" lands just after 3 s (needs a voice re-time) |
| Story | 8 | ok |
| Motion | 7 | Not raised: lower third thin in scenes 8, 9, 12 and the recap |
| Voice | 6 (proxy) | Unproven: calculation takes g6/g8 score lowest; Whisper hears "सात" as "साथ", "लाख" as "लाग". Must be heard by a Hindi speaker |
| Mix | 7 (proxy) | median 25.6 dB, p10 20.8, **min 12.7 dB (target 13)**; earshot "needs work" 86 %, 1 critical (realness 0.49: synthesised score) |
| Polish | 7 | Cascade label overprint, hook/dam photo identity, month letters, caption orphans, empty chart panel, end-ring value: **fixed** (below) |
| Realism / honesty | 8 | ok; hook photo and dam photo now say what they are |

Axes still below 8 (Hook 7, Motion 7, Voice 6, Mix 7) means the ≥8-everywhere gate is **not met**.

## Fixed after review 2 (verified on frames of the final MP4)
- Cascade label no longer crosses the tree (rows 150→128 px, label moved).
- Hook photo labelled "फोटो: ककरापार (गुजरात), इसी डिज़ाइन की यूनिट · RAPP-8 नहीं"; dam photo labelled "पास का राणा प्रताप सागर बाँध, रिएक्टर नहीं".
- Month labels are now जन फर मार अप्र मई जून जुल अग सित अक्ट नव दिस; dashed ghost bars fill the chart panel before the bars rise.
- Captions use `text-wrap: balance` (no single-word second lines).
- End ring completes before the last frame and reads 6.9 (same as the hook formula).

## Checks run on the final cut
- `reel.mp4`: 60.000 s, h264 1080×1920 30 fps, AAC stereo, decodes clean, ~29.7 MB (CRF 18 + faststart).
- `overlay-lint`: 0 findings (240 samples). `change-cadence`: 0 stretches (longest 0.5 s).
- Mix: −14.0 LUFS, −1.2 dBTP; voice over music+SFX median 25.6 dB, p10 20.8, **min 12.7 dB** (worst windows 47.4, 44.4, 7.6, 46.3, 10.9 s).
- Earshot (`qa/earshot-final.txt`, run before the last visual-only fixes; audio is unchanged): 19/22 in range, critical = realness 0.49 (code-synthesised score; last 4 s lowest), minor = near-mono, thin sub.
- Calculation re-checked by hand: 630,000 kW × 8,760 h × 0.8 = 4,415,040,000 kWh ≈ 441.5 crore (spoken "करीब 440 करोड़"); ÷ 1,200 = 36.8 lakh ≈ 37 lakh homes; 1,200 kWh ÷ 630,000 kW = 6.86 s.

## Known, unfixed
1. **Voice and mix were never listened to by a person** (no playback here). Check "सात सेकंड" (3.5 s, 54.4 s), the two calculation sentences (29.5–36 s, 40.8–43.6 s), "बारह सौ", "लाख", "आर-ए-पी-पी आठ", and the brand name.
2. Hook re-timing (0.9 s gap after "बिजली?") would need a new voice take; not done.
3. All facts are tier B; NPCIL/PIB/WNN primary pages were not opened first-hand. Open them before posting.
4. The transmission-line and cascade scenes are drawn illustrations (labelled). 3D and mocap families were not used.
5. The score is synthesised; no real recording.
6. End card shows nerdlogic.co only (no @handle) — matches the script; confirm intent.
