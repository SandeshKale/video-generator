"""Shared helpers for the dream pass: schema, redaction, text normalisation, IO.

Stdlib only (hooks must start fast and work on a fresh container).
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

TYPES = ("rule", "preference", "decision", "lesson", "failure", "win",
         "blocker", "open_question", "score")
STATUSES = ("active", "contested", "superseded", "archived")
SOURCE_KINDS = ("file", "session", "inbox", "commit")
REQUIRED = ("id", "type", "text", "topic", "status", "confidence",
            "first_seen", "last_seen", "sources")

# (regex, replacement). The repo is PUBLIC: nothing matching these may be stored.
REDACTIONS = [
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[email]"),
    (r"\b(ghp|gho|ghs|ghu|github_pat|sk|rk|hf|xox[abp])[-_][A-Za-z0-9_\-]{16,}", "[token]"),
    (r"\bAKIA[0-9A-Z]{16}\b", "[token]"),
    (r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}", "[token]"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token)\s*[:=]\s*\S+", r"\1=[redacted]"),
    (r"(?<![\w.])\+\d{1,3}[ -]?\d{5}[ -]?\d{5}\b", "[phone]"),
]
# Lines about these never enter memory from transcripts or session harvests.
PRIVATE_TOPICS = re.compile(
    r"(?i)\b(bank|insurance|policy ?bazaar|passport|aadhaar|pan card|salary|pregnan\w*|"
    r"medical|otp code|kite|zerodha|nifty|forex|loan account|address proof)\b")

TOPICS = {
    "voice": r"voice|vo\b|tts|omnivoice|pronunc|whisper|narrat|accent|hinglish|devanagari",
    "audio-mix": r"\bmix\b|music|sfx|lufs|dbtp|\bdb\b|earshot|audio|score\b bed|ducking",
    "motion-visual": r"motion|animat|camera|blender|render(?!\.mjs)|visual|3d\b|footage|realism|clip",
    "text-layout": r"caption|overlap|safe zone|typograph|headline|layout|font|label|legib",
    "story-script": r"script|story|hook|\bcta\b|narrative|retention",
    "rights-facts": r"licen[cs]e|credit|copyright|likeness|trademark|fact|source|verif",
    "pipeline-infra": r"pipeline|script\.mjs|render\.mjs|ffmpeg|disk|container|session|worker|branch|git|hook",
    "publishing": r"publish|post\b|posting|instagram|youtube|linkedin|hashtag|cover|brand|handle",
}


def topic_of(text):
    low = text.lower()
    scores = {t: len(re.findall(p, low)) for t, p in TOPICS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "general"


def redact(text):
    for pat, rep in REDACTIONS:
        text = re.sub(pat, rep, text)
    return text


def has_secret(text):
    return any(re.search(p, text) for p, _ in REDACTIONS)


def clean(text, limit=280):
    """Strip markdown noise, redact, collapse whitespace, truncate on a word."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("*(", "(")
    text = re.sub(r"\s+", " ", redact(text)).strip(" -|>")
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + " …"
    return text


def norm(text):
    return re.sub(r"[^\w\u0900-\u097f]+", " ", text.lower()).strip()


def item_id(kind, text, subject=None, key=None):
    """Stable id. `key` pins identity for records that update in place (scores)."""
    basis = key or f"{kind}|{subject or ''}|{norm(text)}"
    return hashlib.sha1(basis.encode("utf-8")).hexdigest()[:12]


def source(kind, ref, date, branch=None, line=None):
    s = {"kind": kind, "ref": ref, "date": date}
    if branch:
        s["branch"] = branch
    if line:
        s["line"] = line
    return s


def make_item(kind, text, src, confidence, subject=None, topic=None, key=None, **extra):
    text = clean(text)
    item = {
        "id": item_id(kind, text, subject, key),
        "type": kind, "text": text,
        "topic": topic or topic_of(f"{text} {subject or ''}"),
        "subject": subject, "status": "active",
        "confidence": round(confidence, 2),
        "first_seen": src["date"], "last_seen": src["date"],
        "sources": [src],
    }
    item.update(extra)
    return item


def read_jsonl(path):
    path = Path(path)
    out = []
    if not path.exists():
        return out
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("//"):
            continue
        try:
            out.append(json.loads(line))
        except ValueError as exc:
            raise ValueError(f"{path}:{n}: invalid JSON ({exc})") from exc
    return out


def jsonl(records):
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in records)


def git(root, *args, check=False):
    res = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                         text=True, encoding="utf-8", errors="replace")
    if check and res.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {res.stderr.strip()}")
    return res.stdout if res.returncode == 0 else ""


def validate_item(it):
    errors = [f"missing {k}" for k in REQUIRED if k not in it]
    if errors:
        return errors
    if it["type"] not in TYPES:
        errors.append(f"bad type {it['type']}")
    if it["status"] not in STATUSES:
        errors.append(f"bad status {it['status']}")
    if not 0 <= it["confidence"] <= 1:
        errors.append("confidence out of range")
    if not it["text"]:
        errors.append("empty text")
    for key in ("first_seen", "last_seen"):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(it[key])):
            errors.append(f"bad date {key}={it[key]}")
    if not it["sources"]:
        errors.append("no provenance")
    for s in it["sources"]:
        if s.get("kind") not in SOURCE_KINDS or not s.get("ref") or not s.get("date"):
            errors.append(f"bad source {s}")
    if has_secret(json.dumps(it, ensure_ascii=False)):
        errors.append("secret or email present")
    return errors
