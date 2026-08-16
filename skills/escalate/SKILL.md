---
name: escalate
description: Decide whether the current chat session should delegate work to a child thread, a multi-agent workflow, or a scheduled automation — and drive that escalation with bb. Use when work is long-running, parallelizable into independent pieces, risky, multi-phase, or needs an isolated environment; when session context is getting heavy; or on words like escalate, spawn, delegate, subagent, child thread, background thread, workflow, "another thread", "run in parallel", or "hand off".
---

# Escalate

Default routing for escalated work: **pi + `bulk-primary` (deepseek 4 flash)** —
see `DEFAULT-HARNESS.md`. Leadsurface work stays on `claude-code`; explicitly-cheap
mechanical passes may use the free lane (`openrouter/openrouter/free`).

## Inline vs escalate — decide, don't reflex

| Stay inline | Escalate |
|---|---|
| One logical unit, quick to retry | Long-running: builds, migrations, big refactors |
| Needs the current conversation context | Parallelizable independent pieces |
| Cheap to redo in place | Risky: git history, security, money, irreversible |
| Early exploration / shaping | Multi-phase with distinct providers/models |
| | Context pressure, deep research, huge files |

Escalation buys context and isolation — not ritual; one clear owner per task,
independent tasks spawn separately.

## Targets

1. **Child thread** — one scope of work; the parent coordinates and receives
   lifecycle notifications. Use `--parent-self` inside a thread.
2. **Fork** — clone the current session for a parallel branch of the same work.
3. **Workflow** — deterministic multi-agent orchestration with per-phase
   provider/model. Prefer a catalog workflow over hand-writing a runner.
4. **Automation** — scheduled or one-shot future runs (recurring, watchdogs).

## To a child thread

```sh
bb thread spawn --project "$BB_PROJECT_ID" \
  --environment "$BB_ENVIRONMENT_ID" \   # reuse the current files
  --parent-self \
  --provider pi --model bulk-primary \   # omit to inherit project defaults
  --prompt "<template below>"
```

- Long or risky work → `--new-environment worktree` instead of sharing the
  source checkout.
- Background workers that should stay out of the sidebar → `--visibility hidden`
  (`bb thread list` excludes them by default).
- Forks: `bb thread fork <id> --prompt "..."`.
- Only pass explicit `--provider/--model` when the lane differs (leadsurface →
  claude-code; cheap mechanics → free lane). Inspect options before guessing:
  `bb provider list --environment "$BB_ENVIRONMENT_ID" --json`, then `bb provider
  models <id> --environment ... --json`. Never guess ACP model IDs.

## To a workflow

- **Global catalog first**: `bb global-workflows list`; run with
  `bb global-workflows run <name>` (e.g. `plan-build-verify`, `review-gate`).
  Catalog workflows carry their own per-phase provider/model choices.
- **Project-local**: the builtin `bb_workflow_run --name` / `--scriptPath`
  resolves only inside the current project's `.bb/workflows/`; a scriptPath
  outside the origin workspace fails outright. Don't improvise a same-named
  hand-written script.
- Author/validate/run: `bb workflows validate (--script|--file|--name)`,
  `bb workflows run ... [--args <json>]`, resume with `--resume <run-id>`.
- Etiquette: after a successful `bb_workflow_run`, emit its `previewDirective`
  exactly once, on its own line, unwrapped. Poll with `bb workflows status
  <run-id>`; for detail, redirect bounded JSONL pages from `bb workflows history
  <run-id>` into `$BB_THREAD_STORAGE` and inspect there — never dump raw history
  into the transcript; continue from the last page's `nextCursor`.

## To an automation

- Output fully determined by code (watchdogs, health checks, pollers) → script
  automation: stdout IS the alert (print nothing when quiet), exit code = run
  status.
- Needs reasoning (summarize, triage, draft for a human) → agent automation with
  provider/model per DEFAULT-HARNESS.md.
- Always pass `--project` explicitly. `bb automation create --project
  "$BB_PROJECT_ID" --name ... --cron ... --timezone ... --prompt ...`.

## Escalation prompt template

```
Objective:   what, and why now
Constraints: files/dirs touched, no-go areas, permission level
Deliverable: artifacts or changes expected
Validation:  how to check it worked
Report back: outcome, changed files, validation run, blockers
```

## Stewarding

- Don't poll. `bb thread wait <id>` blocks until idle; urgent direction changes →
  `bb thread tell <id> "..." --mode steer`; non-urgent → `--mode queue`.
- Inspect results: `bb thread show <id> --git-diff`, `bb thread output <id>`,
  `bb thread log <id>`.
- Permission: a child inherits the parent's mode, and the parent's mode is a hard
  ceiling — a child can lower but never exceed it.
- For review/fix pipelines, reuse the environment
  (`--environment "$BB_ENVIRONMENT_ID"`) so the follow-up sees the same files.

References: `bb-cli` skill for full bb syntax; `DEFAULT-HARNESS.md` for routing.