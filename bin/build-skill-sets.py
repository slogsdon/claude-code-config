#!/usr/bin/env python3
"""Build role-scoped skill surfaces as symlink farms under ~/.agents/sets/.

One canonical copy of each skill stays where its plugin installed it; each role
set is a directory of symlinks into those copies. Edit a skill once and every
harness holding it in scope sees the change — no stale duplicates.

Resolution is restricted to plugins marked enabled in ~/.claude/settings.json.
That restriction is the point: several plugins here were demoted in past work
(skills-vault-rituals superseded by loop-and-gate-accountability-kit,
skills-engineering-reference retired) and their directories still exist on disk,
so a name-based search happily finds them. Anything not enabled is not a source.

Two further traps this avoids:
  - ~/.claude/plugins/superpowers/ declares itself "personal-skills" in its
    manifest. It is NOT the enabled superpowers@superpowers-marketplace plugin.
  - Several plugins ship harness-variant copies (.openclaw/, .gemini/,
    .codex-plugin/, .opencode/) alongside the canonical skills/ dir.

Replaces build-skill-sets.sh, which resolved by name across all of ~/.claude/plugins
and picked up all of the above.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
from pathlib import Path

HOME = Path.home()
SETTINGS = HOME / ".claude" / "settings.json"
PLUGIN_ROOT = HOME / ".claude" / "plugins"
# ~/.agents/skills/ is NOT the output dir — that is a flat skill directory
# (caveman, remotion, mediabunny) governed by .skill-lock.json, and both pi and
# codex scan it globally. Writing set dirs there makes them look like skills.
OUT = HOME / ".agents" / "sets"

VARIANT_DIRS = {".openclaw", ".gemini", ".codex-plugin", ".opencode", ".agents", ".claude"}

# ── set membership ─────────────────────────────────────────────────────────
# shared: harness-agnostic process discipline. Safe for every role including
# reviewers — none of these require a write-capable MCP.
SHARED = [
    "brainstorming", "writing-plans", "executing-plans", "systematic-debugging",
    "verification-before-completion", "test-driven-development",
    "requesting-code-review", "receiving-code-review",
    "using-git-worktrees", "finishing-a-development-branch",
    "subagent-driven-development", "dispatching-parallel-agents",
    "using-superpowers", "writing-skills",
    "compress-prompt", "write-a-skill", "ponytail",
]

# dev: implementation, review, reference. Exec roles only.
# NOTE: /build /test /review /ship /spec /plan /code-simplify are slash-COMMANDS
# in agent-skills (commands/*.toml), not skills — they dispatch to these. A
# symlink farm cannot carry them; they stay a Claude Code surface.
# NOTE: typescript / vanilla-js / css-architecture / database / auth /
# dependencies / web-standards / php-project-structure belonged to
# skills-engineering-reference, which is NOT enabled. Re-enable that plugin if
# you want them back.
DEV = [
    "spec-driven-development", "source-driven-development", "doubt-driven-development",
    "shipping-and-launch", "code-simplification", "deprecation-and-migration",
    "browser-testing-with-devtools", "incremental-implementation",
    "debugging-and-error-recovery", "test-driven-development",
    "code-review-and-quality", "api-and-interface-design",
    "security-and-hardening", "performance-optimization",
    "observability-and-instrumentation", "git-workflow-and-versioning",
    "ci-cd-and-automation", "documentation-and-adrs",
    "planning-and-task-breakdown", "frontend-ui-engineering",
    "context-engineering", "work-tracking", "agents-md-generator", "workflow-design",
]

# vault: everything that reads or writes the Obsidian vault.
VAULT = [
    "morning", "eod", "log", "plan-tomorrow", "inbox-triage", "decide",
    "obsidian", "capture", "reflect", "learned", "connect", "compound",
    "backlinks", "vault-lint", "vault-index", "weekly-learnings",
    "weekly-signals", "map", "trace", "expand", "challenge", "contradict",
    "bloom", "drift", "emerge", "ghost", "level-up", "stranger",
]

# ritual: cron-safe subset for unattended threads. Deliberately small — anything
# that branches on judgement stays out of the automation lane.
RITUAL = ["morning", "eod", "log", "plan-tomorrow", "weekly-signals"]

SETS = {"shared": SHARED, "dev": DEV, "vault": VAULT, "ritual": RITUAL}


def enabled_plugins() -> set[str]:
    data = json.loads(SETTINGS.read_text())
    return {k.partition("@")[0] for k, v in data.get("enabledPlugins", {}).items() if v}


def _version_key(name: str) -> tuple:
    return tuple(int(p) if p.isdigit() else 0 for p in re.split(r"[._-]", name))


def skill_roots(enabled: set[str]) -> list[tuple[str, Path]]:
    """(plugin_name, skills_dir) for every enabled plugin, most stable path first.

    Marketplace clones carry no version component and survive plugin upgrades, so
    they win. Some plugins (superpowers, the loop-and-gate kits) are only ever
    materialised under cache/<market>/<plugin>/<version>/ — for those, take the
    highest version. Those links break on upgrade; re-run this script after one.
    """
    roots: dict[str, Path] = {}
    for manifest in sorted(PLUGIN_ROOT.glob("**/.claude-plugin/plugin.json")):
        if "/cache/" in str(manifest):
            continue
        try:
            name = json.loads(manifest.read_text()).get("name")
        except (json.JSONDecodeError, OSError):
            continue
        skills = manifest.parent.parent / "skills"
        # A harness-variant subtree (.openclaw/, .gemini/) can carry its own
        # manifest; reject it as a root rather than filtering it later.
        if VARIANT_DIRS & set(skills.relative_to(PLUGIN_ROOT).parts):
            continue
        if name in enabled and skills.is_dir():
            roots.setdefault(name, skills)

    cache = PLUGIN_ROOT / "cache"
    for plugin in enabled - set(roots):
        candidates = [d for d in cache.glob(f"*/{plugin}/*") if (d / "skills").is_dir()]
        if candidates:
            newest = max(candidates, key=lambda d: _version_key(d.name))
            roots[plugin] = newest / "skills"
    return sorted(roots.items())


def find_skill(name: str, roots: list[tuple[str, Path]]) -> tuple[str, Path] | None:
    for plugin, root in roots:
        for cand in root.rglob(name):
            if not cand.is_dir() or not (cand / "SKILL.md").is_file():
                continue
            # Relative to the root — an absolute check would match ~/.claude itself.
            if VARIANT_DIRS & set(cand.relative_to(root).parts):
                continue
            return plugin, cand
    return None


def main() -> int:
    enabled = enabled_plugins()
    roots = skill_roots(enabled)
    print(f"{len(enabled)} enabled plugins, {len(roots)} with skills\n")

    OUT.mkdir(parents=True, exist_ok=True)
    missing: list[str] = []
    provenance: dict[str, str] = {}

    for set_name, members in SETS.items():
        target = OUT / set_name
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
        linked = 0
        for skill in members:
            hit = find_skill(skill, roots)
            if hit is None:
                missing.append(f"{set_name}/{skill}")
                continue
            plugin, src = hit
            (target / skill).symlink_to(src)
            provenance[f"{set_name}/{skill}"] = plugin
            linked += 1
        print(f"  {set_name:<8} {linked:>3} linked")

    print("\nsources used:")
    counts: dict[str, int] = {}
    for plugin in provenance.values():
        counts[plugin] = counts.get(plugin, 0) + 1
    for plugin, n in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {plugin:<38} {n:>3}")

    if missing:
        print(f"\nUNRESOLVED ({len(missing)}) — not present in any ENABLED plugin:")
        for m in missing:
            print(f"  {m}")
        return 1
    print("\nall members resolved to enabled plugins")
    return 0


if __name__ == "__main__":
    sys.exit(main())
