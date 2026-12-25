"""Merge, dedupe, contradiction, supersede, decay and rank. Pure functions of their inputs."""
import datetime as dt
import difflib
import math
import re

from common import norm

# days until a once-seen item loses half its weight; None = never decays
HALF_LIFE = {"rule": None, "preference": None, "decision": 180, "lesson": 150,
             "failure": 120, "win": 120, "score": 90, "blocker": 30, "open_question": 45}
TYPE_WEIGHT = {"rule": 1.0, "preference": 0.95, "decision": 0.85, "failure": 0.8,
               "blocker": 0.8, "lesson": 0.7, "win": 0.6, "score": 0.5, "open_question": 0.45}
STOP = set("the a an and or of to in on for is are was be it this that with as at by not no "
           "from its his her their but so if than then has have".split())
NEGATION = re.compile(r"\b(no|not|never|don t|without|removed|banned)\b")


def age_days(date, today):
    return max(0, (dt.date.fromisoformat(today) - dt.date.fromisoformat(date)).days)


def origins(item):
    """Independent confirmations: the same file on several branches counts once."""
    return len({(s["kind"], s["ref"]) for s in item["sources"]})


def merge_into(keep, other):
    seen = {(s["kind"], s["ref"], s.get("branch")): s for s in keep["sources"]}
    for s in other["sources"]:
        key = (s["kind"], s["ref"], s.get("branch"))
        if key not in seen or s["date"] > seen[key]["date"]:
            seen[key] = s
    keep["sources"] = sorted(seen.values(), key=lambda s: (s["date"], s["ref"]), reverse=True)[:8]
    keep["first_seen"] = min(keep["first_seen"], other["first_seen"])
    keep["last_seen"] = max(keep["last_seen"], other["last_seen"])
    keep["confidence"] = max(keep["confidence"], other["confidence"])
    if other.get("pinned"):
        keep["pinned"] = True
    if not other.get("unmerged"):
        keep.pop("unmerged", None)
    if norm(other["text"]) != norm(keep["text"]):
        variants = keep.setdefault("variants", [])
        if other["text"] not in variants:
            variants.append(other["text"])
            del variants[3:]
    return keep


def tokens(text):
    return {t for t in norm(text).split() if t not in STOP and len(t) > 1}


def near_duplicate(a, b, ta, tb):
    """Lexical near-duplicate. Different numbers or polarity never merge."""
    if a["type"] != b["type"] or a.get("subject") != b.get("subject"):
        return False
    if not ta or not tb:
        return False
    jac = len(ta & tb) / len(ta | tb)
    if jac < 0.55:
        return False
    if re.findall(r"\d+(?:\.\d+)?", a["text"]) != re.findall(r"\d+(?:\.\d+)?", b["text"]):
        return False
    if bool(NEGATION.search(norm(a["text"]))) != bool(NEGATION.search(norm(b["text"]))):
        return False
    return jac >= 0.72 or difflib.SequenceMatcher(None, norm(a["text"]), norm(b["text"])).ratio() >= 0.88


def consolidate(old, fresh, curation, today):
    """old: stored items (active + archived). fresh: newly extracted. Returns (items, events)."""
    events = {"added": [], "merged": [], "superseded": [], "archived": [], "revived": []}
    store = {it["id"]: dict(it) for it in old}
    aliases = {a: it["id"] for it in store.values() for a in it.get("aliases", [])}

    for it in fresh:
        key = aliases.get(it["id"], it["id"])
        if key in store:
            cur = store[key]
            if it["type"] == "score" or (it.get("pinned") and it["last_seen"] > cur["last_seen"]):
                # in-place records: the newest wording wins, provenance accumulates
                if it["last_seen"] >= cur["last_seen"]:
                    cur.update({k: it[k] for k in ("text", "scores") if k in it})
            was_archived = cur["status"] == "archived"
            newer = it["last_seen"] > cur["last_seen"]
            merge_into(cur, it)
            if was_archived and newer:
                cur["status"] = "active"
                cur.pop("reason", None)
                events["revived"].append(cur["id"])
        else:
            store[it["id"]] = it
            events["added"].append(it["id"])

    def fold(keep, drop, why):
        merge_into(keep, drop)
        keep.setdefault("aliases", [])
        keep["aliases"] = sorted(set(keep["aliases"] + [drop["id"]] + drop.get("aliases", [])))
        del store[drop["id"]]
        if drop["id"] in events["added"]:
            events["added"].remove(drop["id"])
        events["merged"].append((drop["id"], keep["id"], why))

    ordered = sorted((i for i in store.values() if i["type"] != "score"),
                     key=lambda i: (-i["confidence"], i["id"]))
    buckets = {}
    for it in ordered:
        bucket = buckets.setdefault((it["type"], it.get("subject")), [])
        words = tokens(it["text"])
        match = next((k for k, kw in bucket if near_duplicate(k, it, kw, words)), None)
        if match:
            fold(match, it, "near-duplicate")
        else:
            bucket.append((it, words))

    def find(ref):
        return store.get(ref) or next((i for i in store.values() if ref in i.get("aliases", [])), None)

    for op in curation:
        kind = op.get("op")
        if kind == "merge":
            found = [x for x in (find(i) for i in op["ids"]) if x]
            for other in found[1:]:
                if other["id"] != found[0]["id"] and other["id"] in store:
                    fold(found[0], other, op.get("reason", "curated"))
        elif kind in ("supersede", "archive", "pin"):
            it = find(op["id"])
            if not it:
                continue
            if kind == "pin":
                it["pinned"] = True
                continue
            status = "superseded" if kind == "supersede" else "archived"
            if it["status"] != status:
                it["status"] = status
                it["reason"] = op.get("reason", "curated")
                events["superseded" if kind == "supersede" else "archived"].append((it["id"], it["reason"]))

    # only the newest scorecard of each reel is current
    by_reel = {}
    for it in store.values():
        if it["type"] == "score":
            by_reel.setdefault(it["subject"], []).append(it)
    for group in by_reel.values():
        group.sort(key=lambda i: (i["last_seen"], not i.get("unmerged"), i["id"]), reverse=True)
        for i, it in enumerate(group):
            if i == 0 and it["status"] == "superseded":
                it["status"] = "active"
                it.pop("reason", None)
            elif i and it["status"] == "active":
                it["status"], it["reason"] = "superseded", f"newer scorecard {group[0]['id']}"
                events["superseded"].append((it["id"], it["reason"]))

    for it in store.values():
        half = HALF_LIFE[it["type"]]
        if it["status"] in ("archived",) or it.get("pinned") or half is None:
            continue
        age = age_days(it["last_seen"], today)
        limit = 30 if it["status"] == "superseded" else half * 2
        if age > limit and origins(it) < 3:
            it["status"], it["reason"] = "archived", f"stale: {age} days since last seen"
            events["archived"].append((it["id"], it["reason"]))

    for it in store.values():
        half = HALF_LIFE[it["type"]]
        recency = 1.0 if half is None or it.get("pinned") else 0.5 ** (age_days(it["last_seen"], today) / half)
        rank = TYPE_WEIGHT[it["type"]] * it["confidence"] * (1 + math.log2(origins(it))) * recency
        it["rank"] = round(rank, 2)
        it["durable"] = bool(it.get("pinned")) or origins(it) >= 3
    return sorted(store.values(), key=lambda i: i["id"]), events


def resolve_contradictions(evidence, curation, previous):
    """A facet with two or more asserted positions is a contradiction. Keep every side."""
    prior = {c["id"]: c for c in previous}
    resolutions = {op["contradiction"]: op for op in curation if op.get("op") == "resolve"}
    out = []
    for facet in evidence:
        sides = {p["label"]: p for p in prior.get(facet["id"], {}).get("positions", [])}
        sides.update({p["label"]: p for p in facet["positions"]})  # never drop an old side
        if len(sides) < 2:
            continue
        positions = sorted(sides.values(), key=lambda p: (p["last_date"], p["label"]), reverse=True)
        record = {"id": facet["id"], "question": facet["question"], "positions": positions,
                  "status": "open", "newest_position": positions[0]["label"]}
        fix = resolutions.get(facet["id"])
        if fix:
            record.update(status=fix.get("status", "resolved"), resolution=fix["resolution"],
                          resolved_by=fix.get("by", "unknown"), resolved_on=fix.get("date"))
            # Reopen when a NEW file asserts a losing side. Dates cannot be trusted for this:
            # merges rewrite blame dates on old lines.
            losing = sorted({s["ref"] for p in positions if fix.get("winner") not in (None, p["label"])
                             for s in p["sources"]})
            before = prior.get(facet["id"], {})
            known = before.get("known") if before.get("resolution") == fix["resolution"] else None
            record["known"] = losing if known is None else known
            if record["status"] == "resolved" and set(losing) - set(record["known"]):
                record["status"] = "reopened"
        out.append(record)
    return out


def patterns(items, commit_themes):
    """Themes that recur across independent reels or branches."""
    out = []
    current = [i for i in items if i["type"] == "score" and i["status"] == "active"]
    axes = {}
    for it in current:
        for axis, value in it["scores"].items():
            axes.setdefault(axis, []).append((value, it["subject"]))
    for axis, values in axes.items():
        low = sorted(s for v, s in values if v < 8)
        out.append({"kind": "score", "key": axis, "n": len(values), "below": len(low),
                    "mean": round(sum(v for v, _ in values) / len(values), 1), "reels": low[:6]})
    themes = {}
    for it in items:
        if it["status"] == "active" and it["type"] in ("blocker", "lesson", "failure") and it.get("subject"):
            themes.setdefault(it["topic"], set()).add(it["subject"])
    for topic, subjects in themes.items():
        if len(subjects) >= 3 and topic != "general":
            out.append({"kind": "theme", "key": topic, "n": len(subjects),
                        "reels": sorted(subjects)[:6]})
    for topic, c in commit_themes.items():
        if c["commits"] >= 3:
            out.append({"kind": "fix-commits", "key": topic, "n": c["commits"],
                        "branches": c["branches"]})
    return sorted(out, key=lambda p: (p["kind"], -p.get("below", p["n"]), p["key"]))
