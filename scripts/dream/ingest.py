"""Collect source documents (working tree + remote branches + inboxes) and extract records."""
import datetime as dt
import re

from common import (PRIVATE_TOPICS, clean, git, make_item, read_jsonl, source, topic_of)

DOC_PATTERN = re.compile(
    r"(^|/)(CLAUDE\.md|HANDOFF\.md|CLAIM\.md|NOTES\.md|BUILD-NOTES\.md|MOCKUP-NOTES\.md|"
    r"scorecard[\w-]*\.md|DELEGATE-NOTICE[\w-]*\.md)$|^docs/[\w-]+\.md$")
AXES = {"hook": "hook", "story": "story", "script": "story", "motion": "motion",
        "voice": "voice", "mix": "mix", "polish": "polish", "realism": "realism"}
MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


class Doc:
    def __init__(self, path, text, date, branch, on_base, root=None):
        self.path, self.text, self.date = path, text, date
        self.branch, self.on_base = branch, on_base
        self.root, self._blame = root, None

    def line_date(self, line):
        """Date a line was last written (git blame); the file date is far too coarse."""
        if self._blame is None:
            self._blame = blame_dates(self.root, self.path) if self.root else {}
        return self._blame.get(line, self.date)

    @property
    def subject(self):
        m = re.search(r"(?:^|/)((?:reel|gif|video)-[\w-]+)/", self.path)
        return m.group(1) if m else None

    def src(self, line=None, date=None):
        if not date:
            date = self.line_date(line) if line else self.date
        return source("file", self.path, date, self.branch, line)


def blame_dates(root, path):
    dates, times, current = {}, {}, None
    for row in git(root, "blame", "--porcelain", "--", path).splitlines():
        head = re.match(r"([0-9a-f]{40}) \d+ (\d+)", row)
        if head:
            current = head[1]
            line = int(head[2])
            dates[line] = current
        elif row.startswith("committer-time "):
            stamp = dt.datetime.fromtimestamp(int(row.split()[1]), dt.timezone.utc)
            times[current] = stamp.date().isoformat()
    return {line: times[sha] for line, sha in dates.items() if sha in times}


def commit_date(root, ref, path, fallback):
    return git(root, "log", "-1", "--format=%cs", ref, "--", path).strip() or fallback


def collect_docs(root, base_ref, use_branches, today):
    """Working-tree documents, plus documents that differ on any remote branch."""
    docs, seen = [], set()
    for path in git(root, "ls-files").splitlines():
        if not DOC_PATTERN.search(path) or path.startswith("memory/"):
            continue
        file = root / path
        if file.is_file():
            blob = git(root, "hash-object", path).strip()
            seen.add((path, blob))
            docs.append(Doc(path, file.read_text(encoding="utf-8", errors="replace"),
                            commit_date(root, "HEAD", path, today), None, True, root))
    if not use_branches or not base_ref:
        return docs
    refs = git(root, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").split()
    for ref in sorted(refs):
        if ref in ("origin", "origin/HEAD", base_ref):
            continue
        changed = git(root, "diff", "--name-only", "--diff-filter=AMR", f"{base_ref}...{ref}")
        wanted = [p for p in changed.splitlines()
                  if DOC_PATTERN.search(p) and not p.startswith("memory/")]
        if not wanted:
            continue
        for row in git(root, "ls-tree", ref, "--", *wanted).splitlines():
            meta, path = row.split("\t", 1)
            blob = meta.split()[2]
            if (path, blob) in seen:
                continue
            seen.add((path, blob))
            text = git(root, "cat-file", "blob", blob)
            if text:
                docs.append(Doc(path, text, commit_date(root, ref, path, today),
                                ref.removeprefix("origin/"), False))
    return docs


def date_in(text, fallback):
    """'(user, 12 Nov 2026)' or 'Oct 2026' -> ISO date. Dates after the file date are
    event dates (a release, a festival), not when the line was written."""
    m = re.search(r"(?:(\d{1,2}) )?\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (20\d\d)", text)
    if not m:
        return fallback
    try:
        found = dt.date(int(m[3]), MONTHS[m[2].lower()], int(m[1] or 1)).isoformat()
    except ValueError:
        return fallback
    return fallback if fallback and found > fallback else found


def explicit_date(doc, *texts):
    """A date written in any of the texts, else None (so blame decides)."""
    for text in texts:
        found = date_in(text, None)
        if found and found <= doc.date:
            return found
    return None


def sections(text):
    """Yield (heading, start_line, body_lines) for every markdown heading."""
    head, start, body = "", 1, []
    for n, line in enumerate(text.splitlines(), 1):
        if re.match(r"#{1,4} ", line):
            yield head, start, body
            head, start, body = line.lstrip("# ").strip(), n, []
        else:
            body.append((n, line))
    yield head, start, body


def bullets(body):
    """Join wrapped bullet / numbered items: [(line, text)]."""
    out, cur = [], None
    for n, line in body:
        m = re.match(r"\s{0,3}(?:[-*]|\d+\.) (.*)", line)
        if m:
            cur = [n, m[1]]
            out.append(cur)
        elif cur and line.startswith("  ") and line.strip():
            cur[1] += " " + line.strip()
        else:
            cur = None
    return [(n, t) for n, t in out]


def first_sentences(body, limit=200):
    text = " ".join(l.strip() for _, l in body if l.strip() and not l.startswith(("|", "```")))
    text = re.sub(r'^\*"[^*]+"\*\s*', "", text)  # drop the quoted complaint, keep the rule
    text = clean(re.sub(r"^(?:\d+\.|[-*]) ", "", text), 600)
    out = ""
    for part in re.split(r"(?<=[.!?])\s+", text):
        if out and len(out) + len(part) > limit:
            break
        out = f"{out} {part}".strip()
    return out


def from_claude_md(doc):
    items, subject = [], None
    for head, start, body in sections(doc.text):
        bench = re.search(r"(?:benchmark|BENCHMARK)[^`]*`([^`]+)`", head)
        if head.startswith(("Reel benchmark", "GIF benchmark", "TOP ", "Video benchmark")):
            subject = bench[1].rstrip("/").split("/")[-1] if bench else None
        standing = re.match(r"STANDING (RULES?|DECISION|NOTE)\s*(?:—|:|-)\s*(.*)", head)
        if standing:
            title = re.sub(r"\s*\((?:user|creator)[^)]*\)\s*", " ", standing[2]).strip()
            kind = "decision" if standing[1] == "DECISION" else "rule"
            items.append(make_item(
                kind, f"{title}: {first_sentences(body)}",
                doc.src(start, explicit_date(doc, head)), 0.95,
                key=f"rule|{re.sub(r'[^a-z0-9]+', ' ', title.lower())}", pinned=True))
            continue
        for n, text in [(n, l.strip()) for n, l in body]:
            text = re.sub(r"^(?:[-*]|\d+\.) ", "", text)
            pit = re.match(r"\*{0,2}(Pitfalls?[^:*]*|Gotcha[^:*]*)(?::|\*\*)\*{0,2}:?\s*(.{30,})", text)
            head_room = re.match(r"\*{0,2}(Headroom|Not validated|Open)\b[^:*]*[:*]+\s*(.{20,})", text)
            if pit:
                items.append(make_item("lesson", pit[2], doc.src(n), 0.8, subject=subject))
            elif head_room:
                items.append(make_item("open_question", head_room[2], doc.src(n), 0.5,
                                       subject=subject))
    return items


HEADINGS = [  # first match wins
    (re.compile(r"(?i)contradiction"), "lesson", 0.75),
    (re.compile(r"(?i)\bdecisions?\b"), "decision", 0.85),
    (re.compile(r"(?i)publish.day|before posting|open question"), "open_question", 0.7),
    (re.compile(r"(?i)still open|^open\b|blocker|what (still )?blocks"), "blocker", 0.75),
]


def from_notes(doc, per_file=10):
    items, subject = [], doc.subject
    for head, start, body in sections(doc.text):
        for pattern, kind, conf in HEADINGS:
            if not pattern.search(head):
                continue
            rows = bullets(body) or ([(start, first_sentences(body))] if first_sentences(body) else [])
            for n, text in rows[:5]:
                items.append(make_item(kind, text, doc.src(n, explicit_date(doc, head)), conf,
                                       subject=subject))
            break
    for n, line in enumerate(doc.text.splitlines(), 1):
        m = re.match(r"\*\*(Decision[^*]*)\*\*:?\s*(.*)", line)
        if m:
            items.append(make_item("decision", f"{m[1]} {m[2]}", doc.src(n, explicit_date(doc, m[1])),
                                   0.85, subject=subject))
    if "DELEGATE-NOTICE" in doc.path:
        for _, _, body in sections(doc.text):
            items += [make_item("decision", t, doc.src(n), 0.85) for n, t in bullets(body)]
        per_file = 20
    return items[:per_file]


def parse_scores(text):
    """First markdown table with an Axis column -> {axis: float}."""
    rows, col = {}, None
    for line in text.splitlines():
        cells = [c.strip().strip("*") for c in line.strip().strip("|").split("|")]
        if not line.lstrip().startswith("|"):
            if rows:
                break
            col = None
            continue
        if col is None:
            if cells and cells[0].lower() == "axis":
                named = [i for i, c in enumerate(cells) if c.lower().startswith("score")]
                rounds = [i for i, c in enumerate(cells) if c.lower().startswith("round")]
                col = named[0] if named else (rounds[-1] if rounds else 1)
            continue
        axis = next((v for k, v in AXES.items() if cells[0].lower().startswith(k)), None)
        value = re.search(r"\d+(?:\.\d+)?", cells[col]) if axis and col < len(cells) else None
        if value and axis not in rows and float(value[0]) <= 10:
            rows[axis] = float(value[0])
    return rows


def from_scorecard(doc):
    scores = parse_scores(doc.text)
    if not scores or not doc.subject:
        return []
    low = {a: v for a, v in scores.items() if v < 8}
    text = f"{doc.subject}: " + ", ".join(f"{a} {v:g}" for a, v in scores.items())
    text += " | below 8: " + (", ".join(low) if low else "none")
    return [make_item("score", text, doc.src(), 0.85, subject=doc.subject, topic="scores",
                      key=f"score|{doc.path}|{doc.branch or ''}", scores=scores)]


def extract(docs):
    """Working-tree documents come first; a branch copy only adds what they lack."""
    items, on_base = [], set()
    for doc in sorted(docs, key=lambda d: not d.on_base):
        name = doc.path.rsplit("/", 1)[-1]
        if name == "CLAUDE.md":
            found = from_claude_md(doc)
        elif name.startswith("scorecard"):
            found = from_scorecard(doc) + from_notes(doc, 6)
        elif doc.path.startswith("docs/"):
            found = []  # reference material: scanned for contradictions only
        else:
            found = from_notes(doc)
        for it in found:
            if doc.on_base:
                on_base.add(it["id"])
            elif it["id"] in on_base and it["type"] != "score":
                continue
            else:
                it["unmerged"] = True
            items.append(it)
    return items


def from_inbox(root, today, include_local):
    """Tracked notes in memory/inbox/*.jsonl, plus the gitignored hook spool."""
    paths = sorted((root / "memory/inbox").glob("*.jsonl"))
    if include_local:
        paths += sorted((root / "memory/inbox/local").glob("*.jsonl"))
    items = []
    for path in paths:
        for rec in read_jsonl(path):
            text = rec.get("text", "")
            if not text or PRIVATE_TOPICS.search(text):
                continue
            src = rec.get("source") or source("inbox", path.name, rec.get("date", today))
            src.setdefault("date", rec.get("date", today))
            extra = {k: rec[k] for k in ("pinned", "unmerged") if k in rec}
            items.append(make_item(rec.get("type", "lesson"), text, src,
                                   float(rec.get("confidence", 0.5)), subject=rec.get("subject"),
                                   topic=rec.get("topic") or topic_of(text), **extra))
    return items, paths


def facet_evidence(docs, facets, today):
    """For each configured facet, find which positions the documents assert."""
    found = []
    for facet in facets:
        positions = []
        for pos in facet["positions"]:
            pattern, hits = re.compile(pos["pattern"], re.I), []
            for doc in docs:
                if facet.get("paths") and not re.search(facet["paths"], doc.path):
                    continue
                head = ""
                for n, line in enumerate(doc.text.splitlines(), 1):
                    if line.startswith("#"):
                        head = line
                    if pattern.search(line):
                        hits.append(doc.src(n, explicit_date(doc, line, head)))
                        break
            if hits:
                uniq = {}
                for h in sorted(hits, key=lambda h: (bool(h.get("branch")), h["ref"])):
                    uniq.setdefault(h["ref"], h)
                best = sorted(uniq.values(), key=lambda h: (h["date"], h["ref"]), reverse=True)
                positions.append({"label": pos["label"], "last_date": best[0]["date"],
                                  "evidence_count": len(uniq), "sources": best[:3]})
        found.append({"id": facet["id"], "question": facet["question"], "positions": positions})
    return found


def fix_commit_themes(root, base_ref, use_branches):
    """Count fix-type commits per topic and branch: a recurring-failure signal."""
    args = ["log", "--no-merges", "--format=%H%x09%S%x09%s", "--source"]
    args += ["--remotes=origin", "HEAD"] if use_branches else ["HEAD"]
    themes, seen = {}, set()
    for row in git(root, *args).splitlines():
        sha, ref, subject = (row.split("\t", 2) + ["", ""])[:3]
        if subject in seen or not re.search(r"(?i)\b(fix\w*|re-?render\w*|re-?built|broken|overlap\w*)\b", subject):
            continue
        seen.add(subject)
        topic = topic_of(subject)
        if topic != "general":
            t = themes.setdefault(topic, {"commits": 0, "branches": set()})
            t["commits"] += 1
            t["branches"].add(ref.split("/")[-1])
    return {k: {"commits": v["commits"], "branches": len(v["branches"])} for k, v in themes.items()}
