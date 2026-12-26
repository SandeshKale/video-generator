# February 2027 reel scripts — staging index (19 Dec 2026)

Staging only: nothing voiced, rendered, posted or scheduled. Nothing here is certified shippable.

| Reel | Publish | Branch | Spoken words | Static VO gate |
|---|---|---|---|---|
| Kalpana Chawla: 24 saal | Sun 31 Jan | claude/reel-kalpana-24-saal (existing) + revision here | 169 now / 165 revised | FAIL now (words, speed) / PASS revised |
| Grahan wali Mauni Amavasya | Fri 5 Feb | claude/reel-grahan-mauni-amavasya | 151 | PASS |
| Kumble ka Perfect 10 | Sun 7 Feb | claude/reel-kumble-perfect-10 | 147 | PASS |
| Basant Panchami / Guru | Wed 10 Feb | claude/reel-basant-guru (existing, reviewed here) | 159 | FAIL S8 (English on screen) |
| Naagzilla / saanp ka sach | Thu 11 Feb | claude/reel-naagzilla-saanp-ka-sach | 160 | PASS |
| Mangal ki raat | Thu 18 Feb | claude/reel-mangal-ki-raat | 157 | PASS |
| Mera naam Azad | Sat 27 Feb | claude/reel-mera-naam-azad | 148 | PASS |
| Samudra neela kyon (Raman) | Sun 28 Feb | claude/reel-samudra-neela-raman | 164 | PASS |

Each new branch has script.md, script.json, SHOTS.md, lexicon.json, tools/vo_gate.py and HANDOFF.md. Grok prompts for all eight are in Drive "grok clips/<reel>/GROK-PROMPTS.md".
- Review doc: https://claude.ai/artifact/AwSvLkJJKZEVHpkH9rbzVa

## Update 19 Dec 2026: main is now 81a40fbf

This branch was staged on main ed04bec8, before 81a40fbf. The finishing session does the following (staging did not rebase or force-push anything):

1. Read `DELEGATE-NOTICE-vendored-latest.md` on main, then rebase or merge latest main into this branch before resuming (Tue 22 Dec). Report conflicts instead of forcing.
2. Render with GSAP **3.15.1** (`assets/animations/gsap/`, mapped onto `window.__seek(t)`, no club/bonus plugins) and the refreshed tabler / simple-icons / gilbarbara logos / bioicons sets. Record the licence of every bioicon used and add attribution for any icon pulled from upstream.
3. Follow the in-repo Hyperframes/`__seek` render contract; check the html-video upstream docs (moved 17 Nov 2026) before hand-rolling a render feature.
4. Opuscar (lemomo-ai/lemo-opuscar) is reference-only under CC BY-NC 4.0: never copy its prompts or styles into this reel.
5. The pipeline protocol VO gates A–J apply to this build. `tools/vo_gate.py` is an extra pre-check; where the two differ, gates A–J win. (The protocol file was not on main or in the staging environment, so the mapping was not checked.)
6. PRs to main are auto-approved per Sandesh (19 Dec). That changes repo merges only: nothing is posted, scheduled or uploaded anywhere.
