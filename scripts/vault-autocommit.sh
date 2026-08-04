#!/bin/bash
# PostToolUse hook: commit the vault after an `obsidian create|append` write.
#
# Why this exists: CLAUDE.md mandates a commit after every vault write, but
# nothing enforced it. A 2026-08-04 audit of 539 sessions found three sessions
# whose entire purpose was `git add` on one vault note — two of them after
# clearing a stale .git/index.lock. This ends that family.
#
# Reads the PostToolUse JSON payload on stdin. Commits only; never pushes.
# Always exits 0 — a hook failure must never break the tool call that fired it.

set -uo pipefail

VAULT="$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Personal"

payload=$(cat 2>/dev/null || true)

# Only act on obsidian writes. Reads (search/read/files) must not commit.
command=$(printf '%s' "$payload" | python3 -c '
import json,sys
try:
    d = json.load(sys.stdin)
    print(d.get("tool_input", {}).get("command", ""))
except Exception:
    print("")
' 2>/dev/null || true)

case "$command" in
  *"obsidian create"*|*"obsidian append"*|*"obsidian prepend"*|*"obsidian daily:append"*|*"obsidian daily:prepend"*) ;;
  *) exit 0 ;;
esac

# Not `[ -d .git ]`: this vault's .git is a FILE containing a gitdir: pointer,
# so a directory test silently skips every commit. Ask git instead.
git -C "$VAULT" rev-parse --git-dir >/dev/null 2>&1 || exit 0

cd "$VAULT" || exit 0

# A stale lock is the specific failure that turned these into their own sessions.
lock="$(git rev-parse --git-path index.lock 2>/dev/null)"
if [ -n "$lock" ] && [ -f "$lock" ] && ! pgrep -qf '[g]it .*Personal' 2>/dev/null; then
  rm -f "$lock"
fi
[ -n "$(git status --porcelain 2>/dev/null)" ] || exit 0

# `add -A` is correct here and only here: the vault is a single-writer notes
# repo, and CLAUDE.md prescribes this exact form for it.
git add -A >/dev/null 2>&1 || exit 0

files=$(git diff --cached --name-only | head -3 | sed 's|.*/||;s|\.md$||' | paste -sd ', ' -)
count=$(git diff --cached --name-only | wc -l | tr -d ' ')
[ "$count" -gt 3 ] && files="$files, +$((count - 3)) more"

git commit -q -m "docs: vault update — ${files:-notes}" >/dev/null 2>&1 || exit 0
exit 0
