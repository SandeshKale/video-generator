# Handoff: reel-gta6-vs-avengers

This file was started on 19 Dec 2026 to carry the delegate notice below. The reel's script, shot list and QA notes are in this folder (see `script.md`).

## Update 19 Dec 2026: delegate notice (main 81a40fbf and later)

Staging added this note only. Nothing was rebased, merged or force-pushed. The finishing session does the following:

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge the **latest** main into this branch before resuming on Tue 22 Dec. Main had already moved past 81a40fbf to e713b992 on 19 Dec (PRs #2, #15, #28, #38 merged). Report conflicts instead of forcing.
2. Expected conflicts from a staging merge test against e713b992: none now. On 19 Dec at 21:58 IST, main was merged into this branch with the 14 conflicts in `reels/science/reel-gta6-vs-avengers/` resolved, so it merges cleanly. Check which version of this reel the resolution kept before resuming.
3. Use GSAP **3.15.1** and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets as the notice describes; record the licence of every bioicon used and add attribution for any icon pulled from upstream. Note: on main, `package.json` says ^3.15.1 but `assets/animations/gsap/gsap.min.js` still carries the 3.15.0 header, so check which build the page loads. This branch's pages do not load GSAP today.
4. Follow the in-repo `__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
5. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel. Staging found no copied opuscar text on this branch.
6. VO gates A–J still apply. PRs to main are auto-approved per Sandesh (19 Dec); that changes repo merges only, and nothing is posted, scheduled or uploaded anywhere.
