#!/usr/bin/env python3
"""Land a dream pass on main through a pull request that may only touch memory/.

  publish.py sync      bring the memory branch up to date with main (run before the pass)
  publish.py publish   commit memory/, re-run the pass on latest main, open and merge the PR

Exit codes: 0 merged or nothing to do; 2 merge conflict or git problem; 3 the diff
breaks the guard; 4 checks not green; 5 could not merge. Nothing is ever force-pushed.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
REPO = "SandeshKale/video-generator"
BRANCH = "claude/confident-carson-ex1akp"
BASE = "main"
# Contradictions only the owner may close. Changing this list needs a normal, reviewed PR.
HOLD_OPEN = ("opuscar-licence",)


class Stop(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def git(root, *args, check=True):
    res = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if check and res.returncode:
        raise Stop(2, f"git {' '.join(args)} failed: {res.stderr.strip() or res.stdout.strip()}")
    return res


def gh_api(method, path, body=None):
    cmd = ["gh", "api", "-X", method, path] + (["--input", "-"] if body is not None else [])
    res = subprocess.run(cmd, input=json.dumps(body) if body is not None else None,
                         capture_output=True, text=True)
    if res.returncode:
        raise Stop(5, f"gh api {method} {path} failed: {res.stderr.strip()[:300]}")
    return json.loads(res.stdout or "null")


def allowed(path):
    """True only for ordinary files under memory/ that are not licence files."""
    parts = path.split("/")
    return (parts[0] == "memory" and len(parts) > 1 and ".." not in parts
            and not re.search(r"licen[cs]e", path, re.I))


def with_trailers(message, trailers):
    return message + ("\n\n" + "\n".join(trailers) if trailers else "")


def sync(root, branch=BRANCH, base=BASE, trailers=()):
    """Check out the memory branch and merge the remote branch, then latest main."""
    git(root, "fetch", "origin", base)
    remote_branch = git(root, "fetch", "origin", branch, check=False).returncode == 0
    if git(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != branch:
        git(root, "checkout", branch)
    for ref in ([f"origin/{branch}"] if remote_branch else []) + [f"origin/{base}"]:
        res = git(root, "merge", "-m", with_trailers(f"Merge {ref} into {branch}", trailers), ref, check=False)
        if res.returncode:
            conflicts = git(root, "diff", "--name-only", "--diff-filter=U").stdout.split()
            git(root, "merge", "--abort", check=False)
            raise Stop(2, f"cannot merge {ref} cleanly (conflicts: {', '.join(conflicts) or res.stderr.strip()}); "
                          "nothing merged, resolve by hand")


def commit_memory(root, trailers):
    git(root, "add", "-A", "--", "memory")
    if git(root, "diff", "--cached", "--quiet", "--", "memory", check=False).returncode:
        git(root, "commit", "-m", with_trailers("Dream pass: update memory", trailers), "--", "memory")


def changed_paths(root, base):
    out = git(root, "diff", "--no-renames", "--name-only", "-z", f"origin/{base}...HEAD").stdout
    return [p for p in out.split("\0") if p]


def at(root, ref, path):
    res = git(root, "show", f"{ref}:{path}", check=False)
    return res.stdout if res.returncode == 0 else ""


def guard(root, base):
    """Refuse anything but plain memory/ files with the held contradictions still open."""
    paths = changed_paths(root, base)
    outside = [p for p in paths if not allowed(p)]
    if outside:
        raise Stop(3, "not merging, the diff touches paths outside memory/: " + ", ".join(outside))
    raw = git(root, "diff", "--no-renames", "--raw", f"origin/{base}...HEAD").stdout
    if re.search(r"^:\d{6} (120000|160000) ", raw, re.M):
        raise Stop(3, "not merging, the diff adds a symlink or submodule under memory/")
    if paths:
        status = {c["id"]: c.get("status")
                  for c in json.loads(at(root, "HEAD", "memory/store/contradictions.json") or "[]")}
        closed = [k for k in HOLD_OPEN if status.get(k) != "open"]
        if closed:
            raise Stop(3, "not merging, only the owner may close: " + ", ".join(closed))
    return paths


def summarise(root, base):
    """Counts of what this PR changes compared with main's memory."""
    def rows(ref, path):
        return {r["id"]: r for r in (json.loads(x) for x in at(root, ref, path).split("\n") if x.strip())}

    def facets(ref):
        return {c["id"]: c for c in json.loads(at(root, ref, "memory/store/contradictions.json") or "[]")}

    old, new = rows(f"origin/{base}", "memory/store/items.jsonl"), rows("HEAD", "memory/store/items.jsonl")
    old_arc = rows(f"origin/{base}", "memory/store/archive.jsonl")
    new_arc = rows("HEAD", "memory/store/archive.jsonl")
    before, after = facets(f"origin/{base}"), facets("HEAD")
    merged = [i for i in new if i in old and any(
        len(new[i].get(k, [])) > len(old[i].get(k, [])) for k in ("sources", "aliases"))]
    open_now = [k for k, c in after.items() if c.get("status") in ("open", "reopened")]
    return {"added": len(set(new) - set(old) - set(old_arc)), "merged": len(merged),
            "archived": len(set(new_arc) - set(old_arc)), "contradictions": len(after),
            "open": open_now,
            "newly_opened": [k for k in open_now if before.get(k, {}).get("status") not in ("open", "reopened")],
            "questions": {k: after[k].get("question", k) for k in open_now}}


def pr_text(s, paths, footer):
    flag = f" ⚠ {len(s['newly_opened'])} newly opened contradiction(s)" if s["newly_opened"] else ""
    title = (f"Dream pass (automated) memory update: {s['added']} added, {s['merged']} merged, "
             f"{s['contradictions']} contradictions, {s['archived']} archived{flag}")
    lines = ["Automated memory update from the 6-hourly dream pass. Touches only `memory/`.", "",
             f"- Added: {s['added']}", f"- Merged: {s['merged']}", f"- Archived: {s['archived']}",
             f"- Contradictions tracked: {s['contradictions']} ({len(s['open'])} open)",
             f"- Files changed: {len(paths)}"]
    if s["newly_opened"]:
        lines += ["", "## ⚠ Newly opened contradictions"]
        lines += [f"- `{k}`: {s['questions'][k]}" for k in s["newly_opened"]]
    if s["open"]:
        lines += ["", "Still open, for the owner to decide: " + ", ".join(f"`{k}`" for k in s["open"])]
    if footer:
        lines += ["", footer]
    return title, "\n".join(lines)


def pr_files(api, repo, number):
    files = []
    for page in range(1, 31):
        batch = api("GET", f"repos/{repo}/pulls/{number}/files?per_page=100&page={page}")
        files += batch
        if len(batch) < 100:
            break
    return files


def checks_green(api, repo, sha):
    runs = api("GET", f"repos/{repo}/commits/{sha}/check-runs?per_page=100").get("check_runs", [])
    return all(r["status"] == "completed" and r["conclusion"] in ("success", "neutral", "skipped") for r in runs)


def run_pass(root):
    for cmd in (["run", "--fetch"], ["validate"]):
        res = subprocess.run([sys.executable, str(Path(__file__).with_name("dream.py")),
                              "--root", str(root), *cmd], capture_output=True, text=True)
        if res.returncode:
            raise Stop(2, f"dream.py {cmd[0]} failed: {(res.stdout + res.stderr)[-600:]}")


def publish(root, *, api=gh_api, pass_fn=run_pass, repo=REPO, branch=BRANCH, base=BASE,
            trailers=(), footer="", sleep=time.sleep):
    problem = "no attempt made"
    for _ in range(3):
        commit_memory(root, trailers)
        sync(root, branch, base, trailers)  # main may have moved: merge it, then pass again
        pass_fn(root)
        commit_memory(root, trailers)
        paths = guard(root, base)
        if not paths:
            print("nothing to publish: memory/ matches main")
            return 0
        head = git(root, "rev-parse", "HEAD").stdout.strip()
        base_sha = git(root, "rev-parse", f"origin/{base}").stdout.strip()
        if git(root, "push", "origin", f"HEAD:refs/heads/{branch}", check=False).returncode:
            problem = "push rejected"
            continue
        title, body = pr_text(summarise(root, base), paths, footer)
        owner = repo.split("/")[0]
        found = api("GET", f"repos/{repo}/pulls?state=open&head={owner}:{branch}&base={base}")
        if found:
            number = found[0]["number"]
            api("PATCH", f"repos/{repo}/pulls/{number}", {"title": title, "body": body})
        else:
            number = api("POST", f"repos/{repo}/pulls",
                         {"title": title, "body": body, "head": branch, "base": base})["number"]
        pr = api("GET", f"repos/{repo}/pulls/{number}")
        for _ in range(10):
            if pr.get("mergeable") is not None:
                break
            sleep(3)
            pr = api("GET", f"repos/{repo}/pulls/{number}")
        # The guard again, on what GitHub says the PR contains.
        files = pr_files(api, repo, number)
        outside = sorted({p for f in files for p in (f["filename"], f.get("previous_filename"))
                          if p and not allowed(p)})
        if outside:
            raise Stop(3, f"PR #{number} left open, it touches paths outside memory/: {', '.join(outside)}")
        git(root, "fetch", "origin", base)
        if (pr["head"]["sha"] != head or len(files) != pr.get("changed_files")
                or pr.get("mergeable") is not True
                or git(root, "rev-parse", f"origin/{base}").stdout.strip() != base_sha):
            problem = f"PR #{number}: head or main moved, file list incomplete, or not mergeable"
            continue
        if not checks_green(api, repo, head):
            raise Stop(4, f"PR #{number} left open, its checks are not green")
        try:
            merge = api("PUT", f"repos/{repo}/pulls/{number}/merge",
                        {"merge_method": "merge", "sha": head,
                         "commit_title": f"Merge PR #{number}: automated dream-pass memory update",
                         "commit_message": "\n".join(trailers)})
        except Stop as err:
            problem = str(err)
            continue
        git(root, "fetch", "origin", base)
        if git(root, "merge-base", "--is-ancestor", merge["sha"], f"origin/{base}", check=False).returncode:
            raise Stop(5, f"PR #{number} reports merged but {merge['sha']} is not on {base}")
        sync(root, branch, base, trailers)
        git(root, "push", "origin", f"HEAD:refs/heads/{branch}", check=False)
        print(f"merged PR #{number} https://github.com/{repo}/pull/{number} as {merge['sha']}\n{title}")
        return 0
    raise Stop(5, f"stopped after 3 attempts: {problem}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("cmd", choices=("sync", "publish"))
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument("--trailer", action="append", default=[], help="commit trailer line (repeatable)")
    parser.add_argument("--footer", default="", help="last lines of the PR body")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.cmd == "sync":
            sync(root, trailers=args.trailer)
            print(f"{BRANCH} is up to date with {BASE}")
            return 0
        return publish(root, trailers=args.trailer, footer=args.footer)
    except Stop as err:
        print(f"STOP: {err}")
        return err.code


if __name__ == "__main__":
    sys.exit(main())
