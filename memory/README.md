# memory/ — the repo's "subconscious"

```
sessions ──► hooks (Stop/PreCompact/SessionEnd) ──► inbox/local/   (gitignored, this container)
sessions ──► dream.py note  ────────────────────► inbox/*.jsonl   (committed)
routine  ──► other sessions' turn summaries ────► inbox/*.jsonl
all origin branches: HANDOFF, scorecard, CLAIM, NOTES, CLAUDE.md, fix commits
                                   │
                      dream.py run  +  curation.jsonl
                                   ▼
   store/ (records) ─► DIGEST.md (SessionStart hook) + topics/ + log/DREAM-LOG.md
```

## How memory reaches main
Each scheduled run syncs the memory branch with `main`, runs the pass, and if `memory/`
changed, `scripts/dream/publish.py publish` opens a PR and merges it. The PR may only touch
`memory/`: anything else in the diff, a licence file, a closed contradiction on the hold list, a
merge conflict or a red check stops it, with the PR left open or not opened. Nothing is
force-pushed. No change means no PR and no commit.

**This repo is public.** Only repo work goes in. Emails and tokens are redacted and
`validate` fails on them; transcript lines from hooks are never committed directly.

## Use
| Need | Command |
|---|---|
| Preview a pass | `python3 scripts/dream/dream.py run --fetch --dry-run` |
| Run it | `python3 scripts/dream/dream.py run --fetch` |
| Check files | `python3 scripts/dream/dream.py validate` |
| Record a lesson | `python3 scripts/dream/dream.py note --type lesson "…"` |
| Search | `python3 scripts/dream/dream.py search caption` |
| Sync the memory branch with main | `python3 scripts/dream/publish.py sync` |
| Open and merge the memory-only PR | `python3 scripts/dream/publish.py publish` |
| Full procedure (with session harvest) | skill `dream-pass` |

## Record (one JSON object per line in `store/`)
`id` (stable hash) · `type` (rule, preference, decision, lesson, failure, win, blocker,
open_question, score) · `text` · `topic` · `subject` (reel slug) · `status` (active,
contested, superseded, archived) + `reason` · `confidence` 0-1 · `first_seen` / `last_seen` ·
`sources[]` {kind: file|session|inbox|commit, ref, branch, line, date} · `scores` {axis: n} ·
`variants` / `aliases` (merged wordings and ids) · `pinned` · `durable` · `unmerged` · `rank`.

Inbox notes need `type`, `text`, `date`; optional `confidence`, `subject`, `source`, `pinned`.

## How it decides
- **Dedupe:** same normalised text = same id. Near-duplicates (word overlap ≥ 0.72, or ≥ 0.55
  with sequence ratio ≥ 0.88) merge only with the same type and reel, identical numbers and
  the same polarity. Meaning-level merges are curated (`op: merge`). There are no embeddings.
- **Contradictions:** only the facets in `config.json` are checked. Both sides stay with
  provenance; status `open`, `resolved` (curated) or `reopened` (a new file backs the loser).
- **Patterns:** score axes below 8 across current scorecards; topics with blockers/lessons on
  3+ reels; counts of fix/re-render commits.
- **Rank:** type weight × confidence × (1 + log2 independent sources) × recency
  (half-life: blocker 30 d, question 45, score 90, failure/win 120, lesson 150, decision 180;
  rules, preferences and pinned never decay).
- **Promotion:** `durable` when pinned or seen in 3+ independent sources.
- **Archive:** unseen for two half-lives (superseded: 30 days) with fewer than 3 sources.
  Archived records stay in `store/archive.jsonl` and revive if seen again.
- **Digest:** at most `limits.max_bytes`; skips what `CLAUDE.md` already loads (except wins)
  anything that reads like a permission grant, and unconfirmed hook captures (one source,
  confidence under 0.6).
