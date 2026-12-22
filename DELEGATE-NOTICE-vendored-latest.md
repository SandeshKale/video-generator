# Delegate notice — vendored latest (19 Dec 2026)

All delegates (Claude Code sessions, Duet, subagents): `main` is now the consolidated base. Start/refresh work from latest `main` and use the latest vendored features wherever needed:

- GSAP **3.15.1** (`package.json` `^3.15.1`, `assets/animations/gsap/`) — use current GSAP APIs/timelines mapped onto `window.__seek(t)`; no club/bonus plugins.
- Icon/logo sets refreshed upstream as of Dec 2026: tabler-icons (19 Dec), simple-icons (17 Dec), gilbarbara/logos (22 Nov), bioicons (18 Nov, per-icon licence — record each icon used). Curated subsets in-repo are unchanged; pull individual new icons/logos from upstream per reel when a needed mark is missing, and add attribution.
- html-video render recipe upstream moved 17 Nov 2026 — follow the in-repo Hyperframes/`__seek` contract; check upstream docs for new render features before hand-rolling.
- **Opuscar (lemomo-ai/lemo-opuscar) is reference-only**: CC BY-NC 4.0, noncommercial. Never vendor or copy its prompts/styles verbatim into monetised nerdlogic.co reels.
- Active reel branches were deliberately NOT merged; rebase/merge latest `main` into your branch before resuming (Tue 22 Dec reset) so you inherit consolidation + vendored updates.
- PRs are auto-approved per user order 19 Dec 2026 — open PR to `main`, merge without waiting for review; report conflicts instead of forcing.
- VO deterministic gates A–J still apply to every build (see pipeline protocol); vendored updates do not waive quality gates.
