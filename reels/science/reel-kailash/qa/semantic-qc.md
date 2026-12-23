# Semantic clip QC — Kailash (23 Dec fix round)

Method: ffmpeg frame strips (0.1 / 1.5 / 3.0 / 4.5 / 5.9 s plus three frames inside each clip's fastest second), contact sheets in `qa/semantic-qc/`, every strip viewed by eye. Checklist per clip: warped face or hands; floating feet and contact shadows; gravity and momentum; likeness, logo and text errors (Devanagari glyphs); ultrarealism. Machine-readable verdicts and reasons: `qa/semantic-qc.json`. `scripts/semantic_clip_qc.*` does not exist in main (3f29feac), so this was done by hand.

| Clip | Used in | Verdict | Reason |
|---|---|---|---|
| shot01 | g1, g9, g11 | RE-ROLL (minor) | Hut changes shape between 0 and 5 s; hidden by headline and dimming. Gate says RE-ROLL. |
| shot02 | g2 | PASS | Clean, slow cloud drift; camera push added on the page. |
| shot03 | g3 | PASS | Light and shadow follow the sun. |
| shot04 | not used | NOT USED | Monochrome, pseudo-script on flags. |
| shot05 | g7 | PASS after mitigation | Re-windowed to the walk-to-shore and drinking segment, slowed 2.03x; lake visible, hooves have contact shadows. |
| shot06 | g8 | RE-ROLL (mitigated) | Re-windowed to original 0.08-2.38 s, slowed 2.6x, so he stays far/mid; the head is still a faceless fur hood, which the gate scores as a warped face. |
| shot07 | not used | RE-ROLL if used | Pseudo-Devanagari print on cloth; replaced by shot11. |
| shot08 | g10 | PASS | Star trails coherent; zoom crops the sky edge. |
| shot09 | not used | NOT USED | Duplicate of shot05. |
| shot10 | g4 | PASS | Stable buildings; push added on the page. |
| shot11 | g6 | PASS | Cairns stable, shadows consistent. |
| shot12 | g5 | PASS (warn) | Red patch at the left edge hidden by layout. |

Official gate run (scripts/semantic_clip_qc.py from claude/semantic-clip-qc 3649ace6) on the nine clips that are in the cut: 7 PASS, 2 RE-ROLL (shot01, shot06s). The two RE-ROLL clips stay in the cut only because no replacement exists and no new paid clip was authorised; the re-roll prompts are current in qa/reroll-prompts-blocker.md and Drive. Sheets and JSON: qa/semantic-qc/.
