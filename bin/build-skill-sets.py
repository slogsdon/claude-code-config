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
import subprocess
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


ASSET_REF = re.compile(
    r"((?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.(?:md|py|sh|json|yaml|yml|txt))"
)


def link_skill(dest: Path, src: Path) -> int:
    """Materialise one skill as a real directory of symlinks, not a symlink to the
    skill directory.

    A bare directory symlink looks tidy and quietly breaks skills whose SKILL.md
    references a sibling asset. Those references resolve relative to the SKILL.md,
    but the assets live one or two levels up — `references/` and `templates/` at
    the plugin root, `_lib/` beside the skill inside `skills/`. Claude Code
    resolves them because it knows the plugin layout; a harness handed a lone
    skill directory does not, so the skill loads and its checklists silently do
    not.

    Every leaf is still a symlink to the plugin's own copy, so there is exactly
    one canonical version of each file and no drift. Returns the number of asset
    shims added.
    """
    dest.mkdir(parents=True)
    for entry in src.iterdir():
        (dest / entry.name).symlink_to(entry)

    skill_md = src / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8", errors="ignore")
    plugin_root = Path(str(src).split("/skills/")[0])
    skills_root = plugin_root / "skills"

    shims = 0
    for ref in sorted({m.group(1) for m in ASSET_REF.finditer(text)}):
        # A ../ reference escapes the skill directory. In the flat set layout its
        # parent is the set root, so a sibling skill in the same set already
        # satisfies it — but a shared file at the plugin root does not, and that
        # is how skills-design refers to design-principles.md et al. Shim those
        # into the set root.
        if ref.startswith("../"):
            tail = ref[3:]
            if tail.startswith("../"):
                continue  # deeper escapes are not a layout we produce
            if (dest.parent / tail).exists():
                continue
            head = tail.split("/")[0]
            for base in (plugin_root, skills_root):
                if (base / tail).exists():
                    link = dest.parent / head
                    if not link.exists():
                        link.symlink_to(base / head)
                        shims += 1
                    break
            continue

        if (dest / ref).exists():
            continue
        # Only the first path segment needs shimming — link that, and everything
        # underneath comes with it.
        head = ref.split("/")[0]
        if (dest / head).exists():
            continue
        for base in (plugin_root, skills_root):
            candidate = base / head
            # Require the full reference to resolve, so a coincidental directory
            # name does not satisfy a reference to something else.
            if candidate.exists() and (base / ref).exists():
                (dest / head).symlink_to(candidate)
                shims += 1
                break
    return shims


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


CODEX_SKILLS = HOME / ".codex" / "skills"
NOTIFY = HOME / "Code" / "claude-code-config" / "bin" / "notify.sh"


def broken_links() -> list[Path]:
    """Every set/codex symlink whose target no longer exists.

    This is not hypothetical. Plugins with no versionless marketplace copy
    (superpowers, the loop-and-gate kits) are only materialised under
    cache/<market>/<plugin>/<version>/, so their links carry a version in the
    path and a plugin upgrade moves the directory out from under them. Nothing
    errors — Codex and pi just quietly stop seeing those skills."""
    out: list[Path] = []
    for base in (OUT, CODEX_SKILLS):
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_symlink() and not path.exists():
                out.append(path)
    return out


def relink_codex() -> int:
    """Point ~/.codex/skills at the SET directories, not the plugin's skill dirs,
    so Codex inherits the asset shims. Leaves .system and any codex-only skill
    (no plugin source) untouched."""
    linked = 0
    for link in CODEX_SKILLS.iterdir():
        if link.is_symlink():
            link.unlink()
    for set_name in ("shared", "vault"):
        for src in sorted((OUT / set_name).iterdir()):
            dest = CODEX_SKILLS / src.name
            if dest.exists():
                continue
            dest.symlink_to(src)
            linked += 1
    return linked


def heal() -> int:
    """Silent when healthy; rebuild and report when links have rotted.

    Intended for an unattended run, so it says nothing on a good day."""
    broken = broken_links()
    if not broken:
        return 0
    names = sorted({p.name for p in broken})
    print(f"{len(broken)} broken skill links detected: {', '.join(names[:8])}")
    main()
    relink_codex()
    still = broken_links()
    if still:
        print(f"STILL BROKEN after rebuild: {len(still)}")
    msg = (
        f"Repaired {len(broken)} broken skill links after a plugin update "
        f"({', '.join(names[:5])}…). Codex and pi had stopped seeing them."
    )
    if NOTIFY.exists():
        subprocess.run([str(NOTIFY), msg, "Skill sets", "default"], check=False)
    return 1 if still else 0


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
        linked = shimmed = 0
        for skill in members:
            hit = find_skill(skill, roots)
            if hit is None:
                missing.append(f"{set_name}/{skill}")
                continue
            plugin, src = hit
            shimmed += link_skill(target / skill, src)
            provenance[f"{set_name}/{skill}"] = plugin
            linked += 1
        print(f"  {set_name:<8} {linked:>3} linked, {shimmed:>2} asset shims")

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
    sys.exit(heal() if "--heal" in sys.argv else main())
