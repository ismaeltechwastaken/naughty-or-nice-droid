#!/usr/bin/env python3
"""Collect the raw evidence Santa's elves need: TODO-style markers and branch health.

Deterministic on purpose: Droid judges, this script only gathers facts.
Writes facts.json to the current directory.
"""
import json
import os
import re
import subprocess
import time

MARKERS = r"\b(TODO|FIXME|HACK|XXX)\b"
EXCLUDE = [":(exclude).github", ":(exclude)scripts", ":(exclude)README.md"]
DEFAULT_BRANCH = os.environ.get("DEFAULT_BRANCH", "main")
STALE_DAYS = int(os.environ.get("STALE_DAYS", "14"))
MAX_TODOS = 150
NOW = time.time()


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


def days_ago(ts):
    return round((NOW - int(ts)) / 86400, 1)


def todos():
    found = []
    out = git("grep", "-n", "-I", "-w", "-E", "TODO|FIXME|HACK|XXX", "--", ".", *EXCLUDE)
    for line in out.splitlines()[:MAX_TODOS]:
        path, lineno, text = line.split(":", 2)
        blame = git("blame", "-L", f"{lineno},{lineno}", "--porcelain", "--", path)
        author = re.search(r"^author (.+)$", blame, re.M)
        when = re.search(r"^author-time (\d+)$", blame, re.M)
        found.append({
            "file": path,
            "line": int(lineno),
            "marker": re.search(MARKERS, text).group(1),
            "text": text.strip()[:240],
            "author": author.group(1) if author else "unknown",
            "age_days": days_ago(when.group(1)) if when else None,
        })
    return found


def branches():
    base = f"origin/{DEFAULT_BRANCH}"
    merged = {b.strip() for b in git("branch", "-r", "--merged", base).splitlines()}
    refs = git("for-each-ref", "--format=%(refname:short)|%(committerdate:unix)|%(authorname)",
               "refs/remotes/origin")
    result = []
    for row in refs.splitlines():
        name, ts, author = row.split("|", 2)
        if name in (base, "origin/HEAD", "origin"):
            continue
        result.append({
            "branch": name.removeprefix("origin/"),
            "last_commit_author": author,
            "age_days": days_ago(ts),
            "merged": name in merged,
            "commits_ahead": int(git("rev-list", "--count", f"{base}..{name}").strip() or 0),
        })
    return result


facts = {
    "repository": os.environ.get("GITHUB_REPOSITORY", os.path.basename(os.getcwd())),
    "default_branch": DEFAULT_BRANCH,
    "stale_days": STALE_DAYS,
    "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW)),
    "todos": todos(),
    "branches": branches(),
}
with open("facts.json", "w") as fh:
    json.dump(facts, fh, indent=2)
print(f"Gathered {len(facts['todos'])} markers and {len(facts['branches'])} branches")
