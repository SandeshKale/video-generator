# 17 Dec morning — fill the placeholders and re-voice (about 1 hour, mostly voice generation)
Placeholders: [PLAYER], [TEAM], [TOP_BID] (g2 line, g2 chip), [X]% (g8 line, g8 chip). Gujarat purse ₹8.75 vs ₹9.05 changes g1, g5, g6 lines and chips.
1. Check the official top bid and the Gujarat purse (brief-draft.md "Publish-day re-check list").
2. `python3 tools/fill.py --player "Name" --player-hi "देवनागरी नाम" --team "Team" --team-hi "टीम" --top 14.5 [--gt 9.05]`
   (rewrites the g1/g2/g5/g6/g8 script lines in Devanagari with spelled numbers and `site/fill.js`; with no arguments it restores the placeholder version).
3. From the repo root, re-voice only the changed groups, then re-assemble:
   `cd reels/science/reel-ipl-2027-auction && RETRY=g1,g2,g5,g6,g8 python3 voice/build_voice.py 1.0` (drop g1/g5/g6 from RETRY if Gujarat stays at 8.75),
   `cd ../../.. && python3 scripts/pause_inject.py reels/science/reel-ipl-2027-auction`, then
   `cd reels/science/reel-ipl-2027-auction && python3 voice/build_voice.py 1.0 && python3 tools/make_timing.py`.
4. Read the Whisper heard text of the new takes (audio/qc3.json), check every name/number, gate 0.93-1.08.
5. Re-run `bun ../../../scripts/overlay-lint.mjs site 0.25`, render both 30 s slices, `python3 tools/finish.py`, check the 60.00 s length, update `caption.md` (placeholders in brackets) and `qa/scorecard.md`.
