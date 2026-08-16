#!/usr/bin/env python3
"""Budget/limit watchdog for the non-subscription-tracked lanes.

Runs as a bb `script` automation: server-side, on cron, zero tokens. Prints
NOTHING when everything is healthy — bb treats empty stdout as a silent tick, so
quiet hours stay quiet and only a real threshold crossing surfaces.

Why this exists: bb tracks Claude and Codex subscription windows natively, but
knows nothing about OpenCode Zen Go or OpenRouter.

The two are not the same kind of risk:
  - Zen Go is a $10/mo plan with rolling/weekly/monthly caps. Hitting one means
    WAITING for resetsAt, exactly like Claude and Codex. Informational.
  - OpenRouter is true metered billing with NO auto-reload. It does not throttle,
    it runs DRY and stops. This is the one that needs a real alarm.

Thresholds are env-overridable so the alert paths can be exercised without
waiting for a real depletion.

Exit code is the run status in bb, so this exits 0 whenever the check itself
ran — including when it is reporting an alert. A non-zero exit means the
watchdog is broken, not that the budget is low.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

BB_ENV = os.path.expanduser("~/.bb/env.json")
NOTIFY = os.path.expanduser("~/Code/claude-code-config/bin/notify.sh")
TIMEOUT = 20

# OpenRouter: dollars remaining before the account simply stops working.
OR_WARN = float(os.environ.get("WATCHDOG_OR_WARN", "5"))
OR_CRIT = float(os.environ.get("WATCHDOG_OR_CRIT", "2"))
# Zen: percent of a plan window consumed. Informational — worst case is waiting.
ZEN_WARN = float(os.environ.get("WATCHDOG_ZEN_WARN", "85"))


def load_keys() -> dict[str, str]:
    """Read credentials from bb's own secret store rather than duplicating them
    into the automation config, where they would sit in the bb database."""
    try:
        with open(BB_ENV) as fh:
            return json.load(fh).get("env", {}) or {}
    except (OSError, json.JSONDecodeError):
        return {}


def get_json(url: str, headers: dict[str, str]) -> tuple[dict | None, str | None]:
    # Zen sits behind a filter that 403s urllib's default "Python-urllib/3.x"
    # User-Agent while accepting any ordinary one. Verified 2026-08-14: identical
    # key, 403 with the default and 200 with this. Not spoofing — the block is on
    # the default string specifically, so an honest identifier is enough.
    req = urllib.request.Request(url, headers={**headers, "User-Agent": "lane-watchdog/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode()), None
    except urllib.error.HTTPError as exc:
        return None, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return None, str(exc)[:80]


def check_openrouter(key: str, alerts: list[str]) -> None:
    if not key:
        alerts.append("OpenRouter: no OPENROUTER_API_KEY in ~/.bb/env.json — lane unmonitored")
        return
    data, err = get_json(
        "https://openrouter.ai/api/v1/credits", {"Authorization": f"Bearer {key}"}
    )
    if err:
        alerts.append(f"OpenRouter: balance check failed ({err})")
        return
    d = (data or {}).get("data", {})
    total, used = d.get("total_credits"), d.get("total_usage")
    if total is None or used is None:
        alerts.append("OpenRouter: unexpected credits payload")
        return
    left = total - used
    if left <= OR_CRIT:
        alerts.append(
            f"CRITICAL OpenRouter ${left:.2f} left of ${total:.2f}. No auto-reload — "
            f"the lane STOPS at zero. Top up at openrouter.ai/credits."
        )
    elif left <= OR_WARN:
        alerts.append(f"WARNING OpenRouter ${left:.2f} left of ${total:.2f} (no auto-reload).")


def check_zen(key: str, alerts: list[str]) -> None:
    if not key:
        return  # Zen is informational; a missing key is not worth waking anyone.
    data, err = get_json(
        "https://opencode.ai/zen/go/v1/usage", {"Authorization": f"Bearer {key}"}
    )
    if err:
        alerts.append(f"OpenCode Zen: usage check failed ({err})")
        return
    for window, info in ((data or {}).get("usage", {}) or {}).items():
        pct = info.get("percent")
        if isinstance(pct, (int, float)) and pct >= ZEN_WARN:
            resets = info.get("resetsAt", "?")
            alerts.append(
                f"NOTE OpenCode Go {window} window at {pct:.0f}% — resets {resets}. "
                f"Plan cap, so this means waiting, not overspend."
            )


def push(alerts: list[str]) -> bool:
    """Send the alerts to Shane's phone. Printing alone is not enough: bb has no
    notification system, so stdout only lands in a run record nobody is watching.

    Priority tracks the worst line — a depleting OpenRouter balance is the only
    thing here that stops a lane working, so it outranks a plan window filling up."""
    joined = "\n".join(alerts)
    if any(a.startswith("CRITICAL") for a in alerts):
        priority = "urgent"
    elif any(a.startswith("WARNING") for a in alerts):
        priority = "high"
    else:
        priority = "default"
    # Tapping an OpenRouter alert should land on the page that fixes it. Zen
    # windows get no link: nothing there is actionable, you just wait.
    click = (
        "https://openrouter.ai/credits"
        if any("OpenRouter" in a for a in alerts)
        else ""
    )
    try:
        subprocess.run(
            [NOTIFY, joined, "Lane watchdog", priority, click],
            check=True, capture_output=True, text=True, timeout=30,
        )
        return True
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        detail = getattr(exc, "stderr", "") or str(exc)
        print(f"notify FAILED: {str(detail).strip()[:120]}")
        return False


def main() -> int:
    keys = load_keys()
    alerts: list[str] = []
    check_openrouter(keys.get("OPENROUTER_API_KEY", ""), alerts)
    check_zen(keys.get("OPENCODE_API_KEY", ""), alerts)
    for line in alerts:
        print(line)
    if not alerts:
        return 0
    # A watchdog that detects correctly but cannot deliver is not working. Exit
    # non-zero so the run shows failed in bb rather than looking like a clean
    # alert — a red run is the only signal left when the notifier itself is down.
    return 0 if push(alerts) else 1


if __name__ == "__main__":
    sys.exit(main())
