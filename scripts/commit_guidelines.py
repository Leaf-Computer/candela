#!/usr/bin/env python3
"""Checks commits against the commit guidelines in AGENTS.md.

The git hooks in `.githooks` call `commit_msg` and `pre_push`. CI runs
`python3 scripts/commit_guidelines.py BASE..HEAD` on a range of commits.
"""

import re
import subprocess
import sys

AI_IDENTITY = re.compile(r"claude|anthropic|openai|chatgpt|copilot|codex|gemini|\[bot\]", re.I)
FORBIDDEN = re.compile(
    r"^\s*(\W*generated (with|by) |(claude-)?session[- ]?(id|url|link)?:)"
    r"|https?://\S*(claude\.ai|chatgpt\.com)",
    re.I | re.M,
)
CO_AUTHORED = re.compile(r"^Co-Authored-By:[ \t]*(.+)$", re.I | re.M)
LLM_USE = re.compile(r"^LLM-Use:[ \t]*\S.{8,}$", re.I | re.M)
SIGNED_OFF = re.compile(r"^Signed-off-by:[ \t]*(.+<[^<>@\s]+@[^<>\s]+>)[ \t]*$", re.I | re.M)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout.strip()


def problems(message, author):
    """Returns what is wrong with a commit message and its author (empty if fine)."""
    message = "\n".join(l for l in message.splitlines() if not l.startswith("#"))
    signers = SIGNED_OFF.findall(message)
    found = []
    if FORBIDDEN.search(message):
        found.append("remove 'Generated with' and agent session lines or links")
    if not LLM_USE.search(message):
        found.append('add an "LLM-Use: ..." line saying how LLMs were used, or "No LLM was used."')
    if not signers:
        found.append("add a Signed-off-by line (git commit --signoff) for the responsible human")
    found += [
        f"{who!r} looks like an AI agent; use the responsible human's identity"
        for who in [author, *signers, *CO_AUTHORED.findall(message)]
        if AI_IDENTITY.search(who)
    ]
    return found


def commit_msg(path):
    with open(path, encoding="utf-8") as f:
        message = f.read()
    if message.startswith(("Merge ", "fixup! ", "squash! ")):
        return
    author = git("var", "GIT_AUTHOR_IDENT").rsplit(" ", 2)[0]
    if found := problems(message, author):
        sys.exit("Commit message rejected (see AGENTS.md):\n" + "".join(f"  - {p}\n" for p in found))


def pre_push(*_):
    for line in sys.stdin:  # <local ref> <local sha> <remote ref> <remote sha>
        if line.split()[2:3] == ["refs/heads/main"]:
            sys.exit("Direct pushes to main are not allowed: open a pull request instead.")


def check_range(rev):
    log = git("log", "--no-merges", "--format=%h %s%x1f%an <%ae>%x1f%B%x1e", rev)
    bad = False
    for record in filter(str.strip, log.split("\x1e")):
        title, author, message = record.strip().split("\x1f", 2)
        if found := problems(message, author):
            bad = True
            print(f"{title}\n" + "".join(f"  - {p}\n" for p in found), file=sys.stderr)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    check_range(sys.argv[1])
