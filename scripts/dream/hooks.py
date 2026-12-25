#!/usr/bin/env python3
"""Claude Code hooks. Fast, silent on failure, never block a session.

  hooks.py session-start   print the memory digest (becomes session context)
  hooks.py capture         Stop / PreCompact / SessionEnd: spool session notes

Notes go to memory/inbox/local/ (gitignored): raw transcript lines are never
committed by a hook, because this repository is public.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

TAIL_BYTES = 400_000
MARKERS = [
    ("blocker", re.compile(r"(?i)\b(blocked|blocker|cannot proceed|owed|not shippable)\b")),
    ("failure", re.compile(r"(?i)\b(root cause|failed because|broke because|regression)\b")),
    ("lesson", re.compile(r"(?i)\b(lesson|pitfall|gotcha|learned|turns out|next time)\b")),
    ("decision", re.compile(r"(?i)\b(decided|decision|chose to|going with)\b")),
    ("open_question", re.compile(r"(?i)\b(open question|unverified|not verified|needs your)\b")),
]
# standing wishes only; "do not ..." inside a one-off task brief is not a preference
USER_MARKER = re.compile(r"(?i)\b(from now on|going forward|henceforth|always|never again|i prefer|"
                         r"(all|every) (my )?(next|new|future))\b")
# only lines that are about this repo's work are kept
RELEVANT = re.compile(r"(?i)\b(reel|gif|video|render|voice|mix|music|caption|clip|blender|script|"
                      r"hook|scorecard|audio|cover|frame|ffmpeg|pipeline|memory|dream|branch)\b")


def project_dir(payload):
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or
                Path(__file__).resolve().parents[2])


def session_start(root):
    digest = root / "memory/DIGEST.md"
    if digest.is_file():
        print("<subconscious-memory>")
        print(digest.read_text(encoding="utf-8")[:10_000])
        print("</subconscious-memory>")


def texts(entry):
    message = entry.get("message") or {}
    content = message.get("content")
    if isinstance(content, str):
        return [content]
    return [b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text"]


def capture(root, payload):
    from common import PRIVATE_TOPICS, clean, jsonl, source

    transcript = Path(payload.get("transcript_path") or "")
    if not transcript.is_file():
        return
    with open(transcript, "rb") as fh:
        fh.seek(max(0, transcript.stat().st_size - TAIL_BYTES))
        raw = fh.read().decode("utf-8", errors="replace").splitlines()
    session = payload.get("session_id") or transcript.stem
    notes = {}
    for row in raw:
        try:
            entry = json.loads(row)
        except ValueError:
            continue  # first line of a tail read is usually partial
        role = entry.get("type")
        if role not in ("user", "assistant") or entry.get("isMeta") or entry.get("isSidechain"):
            continue
        date = str(entry.get("timestamp", ""))[:10]
        for text in texts(entry):
            if role == "user" and text.lstrip().startswith("<"):
                continue  # injected wrappers, not the person's words
            text = re.sub(r"(?s)```.*?```|<([\w-]+)[^>]*>.*?</\1>", " ", text)
            for line in text.splitlines():
                line = line.strip()
                if not 40 <= len(line) <= 400 or line.startswith(("|", "#", "$", "{")):
                    continue
                if not RELEVANT.search(line) or PRIVATE_TOPICS.search(line):
                    continue
                if role == "user":
                    kind = "preference" if USER_MARKER.search(line) else None
                else:
                    kind = next((k for k, p in MARKERS if p.search(line)), None)
                if kind and date:
                    body = clean(re.sub(r"^(?:[-*]|\d+\.) ", "", line))
                    notes[body] = {"type": kind, "text": body, "date": date,
                                   "confidence": 0.5 if role == "user" else 0.4,
                                   "source": source("session", session, date)}
    if not notes:
        return
    out = root / "memory/inbox/local" / f"{re.sub(r'[^A-Za-z0-9_-]', '', session)}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    known = {}
    if out.exists():
        known = {r["text"]: r for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}
    known.update(notes)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(jsonl(list(known.values())[-60:]), encoding="utf-8")
    os.replace(tmp, out)


def main():
    try:
        mode = sys.argv[1] if len(sys.argv) > 1 else ""
        payload = {}
        if not sys.stdin.isatty():
            try:
                payload = json.loads(sys.stdin.read() or "{}")
            except ValueError:
                payload = {}
        root = project_dir(payload)
        if mode == "session-start":
            session_start(root)
        elif mode == "capture":
            capture(root, payload)
    except Exception as exc:  # fail open: a memory problem must never stop work
        print(f"dream hook skipped: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
