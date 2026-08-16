---
name: safari-mcp
description: Drive the real Safari browser through safari-mcp (navigation, tabs, forms, clicks, screenshots, network). Use for browsing tasks that need live logins/sessions, page interaction, DOM reading/filling, or screenshot verification — anything that should run in the user's actual Safari instead of a headless browser.
---

# Safari MCP

`safari-mcp` drives the **real Safari app** — keeps the user's logins, sessions,
and cookies. Not Chrome, not Puppeteer. ~97 tools via the `safari` MCP server.

## Speeds (why some calls are fast, some are slow)

| Path | Latency | When |
|------|---------|------|
| Safari MCP Bridge extension | ~40ms–2s | extension connected (normal) |
| AppleScript fallback | ~10–15s | extension unavailable, or first call |

- **First call of a session is slow** (AppleScript profile-verification handshake).
  Expect one ~10–15s call, then fast ones. Not a fault.
- Server stderr shows `snapshot via extension (39ms)` vs `via AppleScript` — the
  `via extension` marker is how to confirm the fast path is live.

## Operational rules (hard-won, don't rediscover)

1. **Tab safety — always `safari_new_tab` or `safari_switch_tab` before DOM/native
   ops.** The server only tracks tabs it opened/switched to; acting on an unknown
   tab can target the wrong context and blocks cleanup.
2. **Never start a persistent `safari-mcp` daemon.** A stray instance squats port
   9224 and hijacks the extension from the live MCP session, which then silently
   falls back to slow AppleScript. Use the session's own server instance only.
3. **The server exits on stdin EOF.** Bare `safari-mcp` dies instantly. Agent MCP
   sessions keep stdin open. For manual testing:
   `tail -f /dev/null | /Users/shane/.local/bin/safari-mcp`
4. **Extension popup "connecting..." is normal** between agent sessions — no server
   is alive then. It connects when an agent session runs the server. If the UI
   shows "connecting" *during* a session, the fast path is down; check the server
   log for `Extension connected via HTTP polling`.
5. **After any Safari restart**, the extension silently stops running until
   **Develop → Allow Unsigned Extensions** is re-ticked (it resets every restart).
   Symptom: extension-first calls fall back to ~10s AppleScript with no error.
   Fix: re-tick the menu item (a user action).
6. **Native ops need permissions already granted** to `safari-helper` (Accessibility,
   Screen Recording, Automation→Safari). `safari_doctor` reports 6/6 when healthy —
   run it first when native clicks/keyboard fail.
7. **Logins persist** — the extension runs in-page in the real profile. Sites like
   LinkedIn work logged in; don't re-auth.

## Core workflow

- **Read a page**: `safari_new_tab {url: ...}` → `safari_wait_for` or poll
  `safari_snapshot` (DOM text/refs) until target appears → extract.
- **Interact**: snapshot gives element refs/selectors → `safari_click`,
  `safari_fill` (forms/inputs), `safari_type_text`, `safari_press_key`.
- **Verify visually**: `safari_screenshot` (real pixels) — use for layout checks.
- **Multiple tabs**: open with `safari_new_tab`, alternate `safari_switch_tab`,
  navigate with `safari_navigate`, list with `safari_list_tabs`.
- **In-page JS**: `safari_evaluate` / `safari_run_script` for custom extraction;
  `safari_network` for request capture; `safari_export_storage` for cookies/storage.

## Maintenance (this machine)

- `npm update -g safari-mcp` → re-run `scripts/build-safari-extension.sh` to refresh
  the extension bundle's assets (in `~/Code/safari-mcp/dist/Safari MCP.app`).
- The npm-shipped `safari-helper` is prebuilt for macOS 26 and **crashes on this
  machine (macOS 15.7.3)** with a dyld `Library not loaded:
  /usr/lib/swift/libswift_DarwinFoundation2.dylib` error. `install.sh` +
  `scripts/rebuild-safari-helper.sh` self-heal it. If Safari tools die with that
  dyld error, re-run the rebuild script (or reinstall via `install.sh`).