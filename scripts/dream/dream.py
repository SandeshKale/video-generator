#!/usr/bin/env python3
"""Dream pass CLI.

  dream.py run [--dry-run] [--fetch] [--no-branches] [--as-of YYYY-MM-DD]
  dream.py validate
  dream.py note --type lesson "text" [--subject reel-x]
  dream.py search TERM

Exit codes: 0 ok (or another pass holds the lock), 1 failure.
"""
import argparse
import datetime as dt
import fcntl
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import common  # noqa: E402
import consolidate as cons  # noqa: E402
import ingest  # noqa: E402
import render  # noqa: E402

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LIMITS = {"contradictions": 8, "rules": 14, "lessons": 8, "blockers": 8, "max_bytes": 9000}


def load_config(root):
    path = root / "memory/config.json"
    cfg = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    cfg["limits"] = {**DEFAULT_LIMITS, **cfg.get("limits", {})}
    return cfg


def load_store(root):
    store = root / "memory/store"
    items = common.read_jsonl(store / "items.jsonl") + common.read_jsonl(store / "archive.jsonl")
    path = store / "contradictions.json"
    contradictions = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    return items, contradictions


def build(root, today, use_branches):
    """Compute every output file for this pass without writing anything."""
    cfg = load_config(root)
    base = cfg.get("base_ref", "origin/main")
    if not common.git(root, "rev-parse", "--verify", "-q", base):
        base = None
    docs = ingest.collect_docs(root, base, use_branches, today)
    notes, note_paths = ingest.from_inbox(root, today, cfg.get("ingest_local_spool", True))
    fresh = ingest.extract(docs) + notes
    old_items, old_contra = load_store(root)
    curation = common.read_jsonl(root / "memory/curation.jsonl")
    items, events = cons.consolidate(old_items, fresh, curation, today)
    evidence = ingest.facet_evidence(docs, cfg.get("facets", []), today)
    contradictions = cons.resolve_contradictions(evidence, curation, old_contra)
    themes = ingest.fix_commit_themes(root, base, use_branches)
    pats = cons.patterns(items, themes)

    files = {
        "store/items.jsonl": common.jsonl(i for i in items if i["status"] != "archived"),
        "store/archive.jsonl": common.jsonl(i for i in items if i["status"] == "archived"),
        "store/contradictions.json": json.dumps(contradictions, ensure_ascii=False, indent=1) + "\n",
        "DIGEST.md": render.digest(items, contradictions, pats, cfg["limits"]),
        **render.topics(items, contradictions, pats),
    }
    before = {c["id"]: c["status"] for c in old_contra}
    events["contradictions"] = [f"{c['id']}: {c['status']}" for c in contradictions
                                if before.get(c["id"]) != c["status"]]
    stats = {"documents": len(docs), "branches": len({d.branch for d in docs if d.branch}),
             "inbox_notes": len(notes), "records_extracted": len(fresh)}
    return items, files, events, stats, note_paths


def changed_files(root, files):
    out = []
    for name, text in files.items():
        path = root / "memory" / name
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            out.append(name)
    return out


def log_entry(items, events, stats, today, changed):
    by_id = {i["id"]: i for i in items}

    def names(rows, fmt, cap=12):
        out = [f"  - {fmt(r)}" for r in rows[:cap]]
        return out + ([f"  - …and {len(rows) - cap} more"] if len(rows) > cap else [])

    def label(ident):
        it = by_id.get(ident)
        return f"[{ident}] {it['type']}: {render.short(it['text'], 100)}" if it else f"[{ident}]"

    out = [f"## {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC (as of {today})",
           f"Read {stats['documents']} documents ({stats['branches']} other branches), "
           f"{stats['inbox_notes']} inbox notes; {stats['records_extracted']} records extracted."]
    sections = [
        ("Added", events["added"], label),
        ("Merged", events["merged"], lambda r: f"{r[0]} → {r[1]} ({r[2]})"),
        ("Contradictions (new or status change)", events["contradictions"], str),
        ("Superseded", events["superseded"], lambda r: f"{label(r[0])} — {r[1]}"),
        ("Archived", events["archived"], lambda r: f"{label(r[0])} — {r[1]}"),
        ("Revived", events["revived"], label),
    ]
    for title, rows, fmt in sections:
        if rows:
            ordered = sorted(rows, key=lambda r: -by_id[r]["rank"] if isinstance(r, str) and r in by_id else 0)
            out += [f"- {title}: {len(rows)}", *names(ordered, fmt)]
    if not any(rows for _, rows, _ in sections):
        out.append(f"- Re-ranked or re-rendered only: {', '.join(changed)}")
    return "\n".join(out) + "\n"


def run(root, args):
    today = args.as_of or dt.datetime.now(dt.timezone.utc).date().isoformat()
    lock_dir = common.git(root, "rev-parse", "--absolute-git-dir").strip() or str(root)
    with open(os.path.join(lock_dir, "dream-pass.lock"), "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("another dream pass is running; skipping")
            return 0
        if args.fetch and not args.no_branches:
            res = common.subprocess.run(
                ["git", "-C", str(root), "fetch", "--filter=blob:none", "origin",
                 "+refs/heads/*:refs/remotes/origin/*"], capture_output=True, text=True)
            if res.returncode:
                print("warning: fetch failed, using refs already present:", res.stderr.strip()[:300])
        items, files, events, stats, note_paths = build(root, today, not args.no_branches)
        errors = [f"{i['id']}: {e}" for i in items for e in common.validate_item(i)]
        errors += [f"{n}: secret or email present" for n, t in files.items() if common.has_secret(t)]
        if errors:
            print("validation failed, nothing written:", *errors[:20], sep="\n  ")
            return 1
        changed = changed_files(root, files)
        tracked_notes = [p for p in note_paths if p.parent.name == "inbox"]
        summary = {**stats, **{k: len(v) for k, v in events.items()},
                   "live_items": sum(i["status"] != "archived" for i in items),
                   "changed_files": changed}
        print(json.dumps(summary, indent=1))
        if args.dry_run:
            print("dry run: nothing written")
            return 0
        if not changed and not tracked_notes:
            print("no change")
            return 0
        for name in changed:
            path = root / "memory" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(files[name], encoding="utf-8")
            os.replace(tmp, path)
        for note in tracked_notes:  # consumed: the store now holds them
            dest = root / "memory/archive/inbox" / note.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                dest.write_text(dest.read_text(encoding="utf-8") + note.read_text(encoding="utf-8"),
                                encoding="utf-8")
                note.unlink()
            else:
                os.replace(note, dest)
        if changed:
            log = root / "memory/log/DREAM-LOG.md"
            log.parent.mkdir(parents=True, exist_ok=True)
            head = "# Dream log (newest first)\n"
            old = log.read_text(encoding="utf-8")[len(head):] if log.exists() else ""
            entries = ("\n" + log_entry(items, events, stats, today, changed) + old).split("\n## ")
            log.write_text(head + "\n## ".join(entries[:61]).rstrip() + "\n", encoding="utf-8")
        return 0


def validate(root):
    items, contradictions = load_store(root)
    errors = [f"{i.get('id')}: {e}" for i in items for e in common.validate_item(i)]
    ids = [i.get("id") for i in items]
    errors += [f"duplicate id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    errors += [f"contradiction {c['id']} has one side" for c in contradictions if len(c["positions"]) < 2]
    common.read_jsonl(root / "memory/curation.jsonl")
    digest = root / "memory/DIGEST.md"
    limit = load_config(root)["limits"]["max_bytes"]
    if not digest.exists():
        errors.append("memory/DIGEST.md missing")
    elif len(digest.read_bytes()) > limit:
        errors.append(f"digest over {limit} bytes")
    for path in (root / "memory").rglob("*"):
        if path.is_file() and "local" not in path.parts and common.has_secret(path.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"secret or email in {path.relative_to(root)}")
    for err in errors:
        print(err)
    print(f"validated {len(items)} items, {len(contradictions)} contradictions: {len(errors)} error(s)")
    return 1 if errors else 0


def note(root, args):
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    text = common.clean(args.text)
    if common.PRIVATE_TOPICS.search(text):
        print("refused: looks like private, non-repo information (this repo is public)")
        return 1
    rec = {"type": args.type, "text": text, "date": today, "confidence": args.confidence,
           "subject": args.subject,
           "source": common.source("session" if args.session else "inbox",
                                   args.session or "cli-note", today)}
    path = root / "memory/inbox" / f"{today}-notes.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(common.jsonl([rec]))
    print(f"noted in {path.relative_to(root)} (commit it with your work)")
    return 0


def search(root, term):
    items, _ = load_store(root)
    for it in sorted(items, key=lambda i: -i.get("rank", 0)):
        if term.lower() in f"{it['text']} {it.get('subject')} {it['topic']}".lower():
            print(f"{it['status']:<10} {render.line(it, 280)}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--fetch", action="store_true", help="fetch every origin branch first")
    p.add_argument("--no-branches", action="store_true")
    p.add_argument("--as-of", help="date used for decay (default: today UTC)")
    sub.add_parser("validate")
    p = sub.add_parser("note")
    p.add_argument("text")
    p.add_argument("--type", choices=common.TYPES[:-1], default="lesson")
    p.add_argument("--subject")
    p.add_argument("--session", help="source session id")
    p.add_argument("--confidence", type=float, default=0.7)
    p = sub.add_parser("search")
    p.add_argument("term")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.cmd == "run":
        return run(root, args)
    if args.cmd == "validate":
        return validate(root)
    if args.cmd == "note":
        return note(root, args)
    return search(root, args.term)


if __name__ == "__main__":
    sys.exit(main())
