# Kalpana Chawla: 24 saal — proposed script revision (19 Dec 2026)

Proposed for branch `claude/reel-kalpana-24-saal`, which already has 12 clips, a script and voice takes in progress. This file does NOT change that branch.

Why: the branch's `script.json` is 169 spoken words (cap 165) and four sentences are set to TTS speed 0.85-0.93 (gate: speed 1.0). Both fail the VO gate.

What changes (see `script.json` / `script.md` here):
- g3 "उन्होंने हवाई जहाज़ उड़ाना भी सीखा।" → "उन्होंने हवाई जहाज़ उड़ाना सीखा।"
- g3b "…कोलंबिया शटल से अंतरिक्ष की ओर चल पड़ीं।" → "…कोलंबिया शटल से उड़ान भरी।"
- Every sentence at speed 1.0. Result: 165 words, static gate PASS.
- On-screen text keeps "पाईं / गईं" (the branch shows "पाई / गई" because its font drops the chandrabindu; that is a spelling error on screen). Use a font that renders them.
- Life line: show "करनाल → 2003" (or a range) instead of "1962–2003"; her birth year differs across records.

For the finishing session, if Sandesh approves: copy `script.json`, `lexicon.json`, `tools/vo_gate.py` over the branch's files, re-generate takes g3 and every take that was slowed (g1, g4, g5, g6, g9) at speed 1.0, run `python3 -I tools/vo_gate.py --takes audio/qc3.json --pron qa/pron_en.json`, then continue with that branch's own build steps. Voice, render and posting stay outside the staging lane.
