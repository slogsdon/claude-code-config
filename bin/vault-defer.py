#!/usr/bin/env python3
"""Apply deterministic row math to the Deferred Tasks Log in patterns.md.

Called by the Evening Reckoning ritual. The agent supplies judgment — which
named items actually got done, which slipped, which are new — as a JSON verdict.
This script does the arithmetic, because arithmetic is exactly what an unattended
model should not be doing to an append-only accountability log: a regenerated
table drifts, drops rows, and rewrites history silently.

Split of labour:
    agent  -> decides completed / deferred / new  (reading comprehension)
    script -> increments counts, stamps dates, strikes closed rows  (bookkeeping)

Vault access goes through the `obsidian` CLI, never the filesystem. The vault is
live and Obsidian holds its own state; a direct write races it.

SAFETY: the rewrite is surgical. Every line the verdict does not name must come
back byte-identical, and every `match` must resolve to exactly one open row. If
either check fails the script writes nothing and exits non-zero, so the failure
mode is "declined, and here is why" rather than a mangled log.

Usage:
    vault-defer.py verdict.json          apply and write
    vault-defer.py verdict.json --dry-run   report what would change, write nothing

Verdict shape:
    {
      "date": "2026-08-15",
      "deferred":  [{"match": "substring of task cell", "note": "why it slipped"}],
      "completed": [{"match": "substring", "note": "COMPLETED 2026-08-15 - detail"}],
      "new":       [{"task": "full task text", "category": "LeadSurface (GTM)",
                     "note": "first time named"}]
    }

Prints a JSON report on stdout: rows touched, and any row now at 3+ deferrals so
the caller can raise a PATTERN ALERT.
"""
import json
import re
import subprocess
import sys

NOTE = "patterns"                      # obsidian resolves this by name
NOTE_PATH = "Knowledge/Context/patterns.md"
HEADING = "## Deferred Tasks Log"
ALERT_AT = 3


def obsidian(*args: str) -> str:
    r = subprocess.run(["obsidian", *args], capture_output=True, text=True)
    if r.returncode != 0:
        die(f"obsidian {args[0]} failed: {(r.stderr or r.stdout).strip()[:200]}")
    return r.stdout


def die(msg: str) -> None:
    print(json.dumps({"ok": False, "error": msg}), flush=True)
    sys.exit(1)


def is_row(line: str) -> bool:
    return line.startswith("|") and not re.match(r"^\|[\s\-|]+\|$", line)


def cells(line: str) -> list[str]:
    # A trailing empty cell is normal in this table; keep the split faithful so
    # the row can be rebuilt exactly.
    parts = line.split("|")
    return parts[1:-1] if parts[-1].strip() == "" else parts[1:]


def rebuild(parts: list[str]) -> str:
    return "|" + "|".join(parts) + "|"


def struck(cell: str) -> bool:
    return "~~" in cell


def strike(cell: str) -> str:
    body = cell.strip()
    return f" ~~{body}~~ " if body and not struck(cell) else cell


def find_row(lines: list[str], span: range, needle: str) -> int:
    """Exactly one OPEN (non-struck) row whose task cell contains `needle`."""
    hits = [
        i for i in span
        if is_row(lines[i]) and not struck(cells(lines[i])[0])
        and needle.lower() in cells(lines[i])[0].lower()
    ]
    if not hits:
        die(f"no open row matches {needle!r}")
    if len(hits) > 1:
        die(f"{len(hits)} open rows match {needle!r} — make the match more specific")
    return hits[0]


def main() -> None:
    argv = sys.argv[1:]
    dry = "--dry-run" in argv
    argv = [a for a in argv if a != "--dry-run"]
    if not argv:
        die("usage: vault-defer.py verdict.json [--dry-run]")

    verdict = json.load(open(argv[0]))
    date = verdict.get("date")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date or ""):
        die("verdict.date must be YYYY-MM-DD")

    original = obsidian("read", f"file={NOTE}")
    if HEADING not in original:
        die(f"{HEADING!r} not found — refusing to touch the note")
    lines = original.split("\n")

    start = next(i for i, l in enumerate(lines) if l.strip() == HEADING)
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    span = range(start, end)

    touched, alerts, appended = [], [], []

    for item in verdict.get("deferred", []):
        i = find_row(lines, span, item["match"])
        c = cells(lines[i])
        try:
            count = int(c[1].strip()) + 1
        except ValueError:
            die(f"row {c[0].strip()!r} has a non-numeric count {c[1].strip()!r}")
        c[1] = f" {count} "
        c[2] = f" {date} "
        if len(c) > 4 and item.get("note"):
            c[4] = f" {item['note']} "
        lines[i] = rebuild(c)
        touched.append({"task": c[0].strip(), "action": "deferred", "count": count})
        if count >= ALERT_AT:
            alerts.append({"task": c[0].strip(), "count": count})

    for item in verdict.get("completed", []):
        i = find_row(lines, span, item["match"])
        c = cells(lines[i])
        for k in range(4):
            if k < len(c):
                c[k] = strike(c[k])
        if len(c) > 4:
            c[4] = f" {item.get('note', '')} "
        lines[i] = rebuild(c)
        touched.append({"task": c[0].strip(), "action": "completed"})

    for item in verdict.get("new", []):
        row = rebuild([f" {item['task']} ", " 1 ", f" {date} ",
                       f" {item.get('category', '')} ", f" {item.get('note', '')} "])
        appended.append(row)
        touched.append({"task": item["task"], "action": "new", "count": 1})

    if appended:
        last = max(i for i in span if is_row(lines[i]))
        lines[last + 1:last + 1] = appended

    updated = "\n".join(lines)

    # Surgical check: nothing outside the rows we named may differ.
    changed = {
        l for l in original.split("\n") if l not in set(updated.split("\n"))
    }
    expected_removals = len(verdict.get("deferred", [])) + len(verdict.get("completed", []))
    if len(changed) > expected_removals:
        die(f"refusing to write: {len(changed)} original lines would change but only "
            f"{expected_removals} rows were named. Collateral: "
            f"{sorted(changed)[:2]}")

    report = {"ok": True, "touched": touched, "alerts": alerts,
              "dryRun": dry, "rowsAppended": len(appended)}

    if not dry:
        r = subprocess.run(
            ["obsidian", "create", f"path={NOTE_PATH}", f"content={updated}", "overwrite"],
            capture_output=True, text=True)
        if r.returncode != 0:
            die(f"write failed: {(r.stderr or r.stdout).strip()[:200]}")
        # Trust nothing: read it back and confirm the bytes landed.
        if obsidian("read", f"file={NOTE}").rstrip("\n") != updated.rstrip("\n"):
            die("write verification failed — note on disk does not match intended content")
        report["written"] = NOTE_PATH

    print(json.dumps(report, indent=1), flush=True)


if __name__ == "__main__":
    main()
