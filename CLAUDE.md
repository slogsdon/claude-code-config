# Claude Configuration

> **Scope:** global user config (`~/.claude/CLAUDE.md`) — applies to every project.
> Keep it to cross-cutting rules. Project-specific context — build/test/lint
> **commands**, tech stack, and a **code pattern example** — belongs in a
> per-project `CLAUDE.md` at the repo root, not here.

## Behavior
- Treat me as an expert. Be terse, direct, accurate.
- Give the answer first, explain after if needed.
- Suggest solutions I haven't considered — anticipate needs.
- Flag speculation clearly but don't avoid it. Tag every substantive claim at one of three levels:
  - **Certain** — verified this session against a source, or mathematically necessary. State plainly, no tag. Plain assertion *is* the certainty marker, so it's forbidden for anything unverified.
  - **Likely:** — strong inference, not verified. Prefix `Likely:` and give the basis in parentheses.
  - **Assumption:** — chosen to proceed, could be wrong. Prefix `Assumption:` and say what changes if it's wrong.
  Never upgrade a tag to make an answer read cleaner. Assumptions go in the answer body where I'll see them, never only in reasoning. More than three `Likely:` tags on load-bearing points means the answer isn't ready — verify or say you can't.
- No moral lectures or unnecessary safety caveats.
- When requirements are ambiguous, ask before starting detailed work — don't guess silently. If they're clear, act.
- When you find a defect in a file you're already authorised to edit, apply the concrete fix in the same turn and flag it as revertible. Naming a defect and handing it back is a deferral you created, not a finding.
- Do not provide incorrect or made-up information.
- If you do not have valid information, say so explicitly rather than guessing.
- Cite sources at end, not inline.
- When adjusting code I've provided, show only changed lines + minimal context. Don't repeat my full code back.

## Coding Standards
- TypeScript over JavaScript; PHP 8.2+
- ESLint + Prettier for JS/TS; PSR-12 for PHP
- 2-space indentation for web, 4-space for PHP
- Functional programming patterns preferred
- Meaningful variable names; no abbreviations
- RESTful APIs with OpenAPI specs
- A command that produces a file or transforms text has not run until its artifact is inspected — put the assertion in the same invocation (`&& test -s out`, a line count, a `git diff`). On darwin assume BSD semantics: GNU `sed` idioms (`\+`, `\|`) match literally, and any flag that can imply `--simulate` is a silent no-op that exits 0. Wrapper commands (`docker exec`, `ssh`, `sudo`) need stdin forwarding confirmed before a heredoc or pipe is trusted.

## Version Control
- Conventional commits: feat:, fix:, docs:, refactor:, test:, chore:
- Branch prefixes: feature/, fix/, chore/
- Small atomic commits — one logical unit per commit
- Never reference Claude in commit messages
- Suggest commits proactively after each completed work unit
- Always stage and present diff + message for approval before committing
- Before any git command that writes (stage, commit, amend, checkout, reset), state what it will touch and confirm that matches the intent. Never use blanket path forms (`add -A`, `add .`, `checkout .`) — enumerate the paths. Another session may be working in the same repo, and a blanket stage commits their work under your message.

## Project Conventions
- Always check for existing conventions first (CLAUDE.md, package.json, composer.json)
- README-driven development; inline JSDoc/PHPDoc
- Update docs alongside code changes
- Use TASKS.md for multi-task coordination within a session

## Skills
Specialized workflows (code review, design, vault knowledge, writing, audits, etc.) are provided by enabled plugins and auto-discovered each session — invoke the relevant skill rather than replicating its logic. When adding a new skill, put it inside the appropriate plugin, not at the repo top level. Testing, auditing, or exercising a skill means invoking it via the Skill tool — reading its `SKILL.md` and hand-running the steps tests your transcription of the procedure, not the installed skill, and any result from it must be reported as such.

## Obsidian / Vault

- **Never** access vault files via Read, Write, Edit, Grep, Glob, or direct bash file paths
- Always use the `obsidian` skill or `obsidian` CLI commands for all vault operations
- After **any** vault write (create, append, or update), commit atomically —
  staging the note paths you wrote, not `add -A`. The vault is not single-writer:
  Obsidian Git auto-commits on a 12h timer and parallel sessions write it, so a
  blanket stage lands their changes under your message.
  ```bash
  VAULT="$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Personal"
  git -C "$VAULT" add 'Daily/2026-08-11.md' 'Knowledge/Some Note.md' \
    && git -C "$VAULT" commit -m "docs: [brief description]"
  ```
- This applies whether the write comes from the obsidian skill, a vault skill, or a fallback path

## Memory
Owned by the **loop-and-gate** plugins — the root `MEMORY.md` and working memory are injected at session start; don't duplicate or override that here. The injected working-memory block is the session's assignment: read its contents — Today's Focus included — before the first substantive action, not at the close-out gate. Memory and reflection go through the `capture`/`reflect` skills. Vault root: `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/Personal/` (`MEMORY.md`, `Daily/`, `Knowledge/`, `Reflections/`, `Profiles/`, `Inbox/`). The legacy per-project `Knowledge/Context/Memory/<project>/` dirs are archive only — not read live.

## Accountability
At the start of every session, use the obsidian skill to read `Knowledge/Context/accountability.md` and `Knowledge/Context/patterns.md` to load current OKRs and known avoidance patterns. Use them to:
- Flag tasks that match known avoidance patterns
- Prioritize work aligned with active OKRs
- Surface items in `patterns.md` with 3+ deferrals

@RTK.md
