#!/usr/bin/env bash
# ritual.sh — Lightweight morning + EOD ritual orchestrator
#
# Usage:
#   ritual.sh morning    — Write Today's Focus to today's daily note
#   ritual.sh eod        — Write EOD Audit to today's daily note
#   ritual.sh run-all    — Run morning (if needed) + EOD (if needed)
#
# State is tracked in ~/.pi/agent/ritual-state.json so it never runs twice
# on the same day.
#
# No Qwen needed. Analysis is done by diffing focus vs session log in bash.

set -euo pipefail

VAULT="$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/Personal"
STATE_DIR="$HOME/.pi/agent"
STATE_FILE="$STATE_DIR/ritual-state.json"

# ── Helpers ──────────────────────────────────────────────────────────

today()     { date +%Y-%m-%d; }
yesterday() { date -v-1d +%Y-%m-%d; }

vault_read() {
  obsidian read file="$1" 2>/dev/null || echo ""
}

vault_append() {
  obsidian append file="$1" content="$2" 2>/dev/null
}

vault_create() {
  obsidian create name="$1" content="$2" 2>/dev/null
}

vault_commit() {
  git -C "$VAULT" add -A 2>/dev/null && \
  git -C "$VAULT" commit -m "$1" 2>/dev/null || true
}

# ── State management ─────────────────────────────────────────────────

init_state() {
  if [[ ! -f "$STATE_FILE" ]]; then
    echo '{"last_morning":"","last_eod":""}' > "$STATE_FILE"
  fi
}

ritual_done() {
  local ritual="$1"
  init_state
  local today_date
  today_date=$(today)
  local last
  last=$(python3 -c "import json; d=json.load(open('$STATE_FILE')); print(d.get('$ritual',''))")
  [[ "$last" == "$today_date" ]]
}

mark_done() {
  local ritual="$1"
  init_state
  local today_date
  today_date=$(today)
  python3 -c "
import json
d = json.load(open('$STATE_FILE'))
d['$ritual'] = '$today_date'
json.dump(d, open('$STATE_FILE', 'w'))
"
}

# ── Morning Ritual ───────────────────────────────────────────────────

do_morning() {
  local today_date yesterday_date
  today_date=$(today)
  yesterday_date=$(yesterday)

  # Skip if already run today
  if ritual_done morning; then
    echo "Morning already run today ($today_date). Skipping."
    return 0
  fi

  echo "Running morning ritual for $today_date..."

  # Read sources
  local yesterday_note patterns accountability
  yesterday_note=$(vault_read "Daily Notes/$yesterday_date")
  patterns=$(vault_read "Context/patterns")
  accountability=$(vault_read "Context/accountability")

  # Extract meaningful session entries from yesterday (last 5)
  local carryovers=""
  if [[ -n "$yesterday_note" ]]; then
    carryovers=$(echo "$yesterday_note" | \
      grep -E '^\*\*[0-9]{2}:[0-9]{2}\*\*' | \
      tail -5 | \
      sed 's/^\*\*[0-9:]*\*\* //' | \
      sed 's/^[[:space:]]*//' | \
      head -5 || true)
  fi

  # Determine primary focus from carry-overs
  local primary secondary1 secondary2
  if [[ -n "$carryovers" ]]; then
    primary=$(echo "$carryovers" | head -1)
    secondary1=$(echo "$carryovers" | sed -n '2p')
    secondary2=$(echo "$carryovers" | sed -n '3p')
  fi

  # Fallback: if no carryovers, look for active OKRs
  if [[ -z "${primary:-}" ]] && [[ -n "$accountability" ]]; then
    primary=$(echo "$accountability" | \
      grep -v "~~" | grep -v "COMPLETED\|completed" | \
      grep -v "^$" | sed 's/^[[:space:]]*//' | head -1 || true)
    secondary1=$(echo "$accountability" | \
      grep -v "~~" | grep -v "COMPLETED\|completed" | \
      grep -v "^$" | sed 's/^[[:space:]]*//' | sed -n '2p' || true)
  fi

  primary="${primary:-Review today's note and set focus}"
  secondary1="${secondary1:--- (none — add manually)}"
  secondary2="${secondary2:--- (none — add manually)}"

  # Check if today's daily note exists
  local today_file="$VAULT/Daily Notes/${today_date}.md"
  if [[ -f "$today_file" ]]; then
    if grep -q "## Today's Focus" "$today_file" 2>/dev/null; then
      echo "Today's Focus already exists. Skipping."
      mark_done morning
      echo "=== Done ==="
      return 0
    fi
    # Append focus block
    local focus_text
    focus_text="
## Today's Focus

**Primary:** $primary

**Secondary:**
- $secondary1
- $secondary2
"
    vault_append "Daily Notes/$today_date" "$focus_text"
  else
    # Create new daily note
    local note_text
    note_text="# ${today_date}

## Today's Focus

**Primary:** $primary

**Secondary:**
- $secondary1
- $secondary2
"
    vault_create "Daily Notes/$today_date" "$note_text"
  fi

  # Commit
  vault_commit "docs: write today's focus to ${today_date}"

  # Update state
  mark_done morning

  # Present summary
  echo ""
  echo "=== Today's Focus ($today_date) ==="
  echo "Primary:   $primary"
  echo "Secondary: $secondary1"
  echo "Secondary: $secondary2"
  echo "=== Done ==="
}

# ── EOD Ritual ───────────────────────────────────────────────────────

do_eod() {
  local today_date
  today_date=$(today)

  # Skip if already run today
  if ritual_done eod; then
    echo "EOD already run today ($today_date). Skipping."
    return 0
  fi

  echo "Running EOD ritual for $today_date..."

  # Read sources
  local today_note patterns
  today_note=$(vault_read "Daily Notes/$today_date")
  patterns=$(vault_read "Context/patterns")

  # Extract Today's Focus items (between ## Today's Focus and next section or EOF)
  local focus_items=""
  if [[ -n "$today_note" ]]; then
    focus_items=$(echo "$today_note" | \
      awk '/## Today'\''s Focus/{found=1; next} /^## /{if(found) exit} found' | \
      grep -E '^\*\*|^- ' | \
      sed 's/^\*\*//' | sed 's/\*\*$//' | \
      sed 's/^- //' | sed 's/^[[:space:]]*//' | \
      grep -v '^$' | head -10 || true)
  fi

  # Extract Session Log entries
  local session_entries=""
  if [[ -n "$today_note" ]]; then
    session_entries=$(echo "$today_note" | \
      awk '/## Session Log/{found=1; next} /^## /{if(found) exit} found' | \
      grep -E '^\*\*[0-9]{2}:[0-9]{2}\*\*' | \
      sed 's/^\*\*[0-9:]*\*\* //' | \
      sed 's/^[[:space:]]*//' || true)
  fi

  # Diff: classify focus items as completed or deferred
  local completed_list=""
  local deferred_list=""
  local empty_log=false

  if [[ -z "${session_entries:-}" ]] && [[ -n "${focus_items:-}" ]]; then
    empty_log=true
  fi

  if [[ -n "${focus_items:-}" ]]; then
    while IFS= read -r item; do
      [[ -z "$item" ]] && continue
      [[ "$item" == "Primary:"* ]] || [[ "$item" == "Secondary:"* ]] && continue

      local is_completed=false
      if [[ -n "${session_entries:-}" ]]; then
        # Check if any session entry mentions this item (first 30 chars)
        local keyword
        keyword=$(echo "$item" | cut -c1-30)
        if echo "$session_entries" | grep -qi "$(echo "$keyword" | sed 's/[.[\*^$()+?{|\\]/\\&/g')" 2>/dev/null; then
          is_completed=true
        fi
      fi

      if [[ "$is_completed" == true ]]; then
        completed_list="${completed_list}  - ${item} (done)
"
      else
        completed_list="${completed_list}  - ${item} (deferred)
"
        deferred_list="${deferred_list}  - ${item}
"
      fi
    done <<< "$focus_items"
  fi

  # Build EOD Audit block
  local eod_audit
  eod_audit="
## EOD Audit

**Completed:**
$(echo "$completed_list" | sed '/(done)/d' | sed '/^$/d' | sed '/^(  - )/d' || echo "  (none)")

**Deferred:**
$(echo "$deferred_list" | sed '/^$/d' || echo "  (none)")

**Logging gaps:** $(if $empty_log; then echo "Session log empty but focus items set"; else echo "none"; fi)
"

  # Write audit to daily note
  local today_file="$VAULT/Daily Notes/${today_date}.md"
  if [[ -f "$today_file" ]]; then
    if grep -q "## EOD Audit" "$today_file" 2>/dev/null; then
      echo "EOD Audit already exists. Skipping."
      mark_done eod
      echo "=== Done ==="
      return 0
    fi
    vault_append "Daily Notes/$today_date" "$eod_audit"
  else
    local note_text
    note_text="# ${today_date}

## EOD Audit
$(echo "$eod_audit")
"
    vault_create "Daily Notes/$today_date" "$note_text"
  fi

  # Commit
  vault_commit "docs: append EOD audit to ${today_date}"

  # Update state
  mark_done eod

  # Present summary
  echo ""
  echo "=== EOD Audit ($today_date) ==="
  echo -n "$eod_audit"
  echo "=== Done ==="
}

# ── Run All (smart: only run what's needed) ──────────────────────────

do_run_all() {
  local hour
  hour=$(date +%H)
  # Remove leading zero for comparison
  hour=$((10#$hour))

  # Morning: auto-run if before noon and not yet done
  if ! ritual_done morning; then
    if [[ "$hour" -lt 12 ]]; then
      do_morning
    else
      echo "Morning skipped (it's $(date +%H:%M) — set focus manually or run ritual.sh morning)"
    fi
  fi

  # EOD: auto-run if after 7pm and not yet done
  if ! ritual_done eod; then
    if [[ "$hour" -ge 19 ]]; then
      do_eod
    else
      echo "EOD skipped (it's $(date +%H:%M) — run ritual.sh eod when done for the day)"
    fi
  fi
}

# ── Main ─────────────────────────────────────────────────────────────

case "${1:-}" in
  morning)   do_morning ;;
  eod)       do_eod ;;
  run-all)   do_run_all ;;
  *)
    echo "Usage: ritual.sh {morning|eod|run-all}"
    echo ""
    echo "  morning   — Write Today's Focus to today's daily note"
    echo "  eod       — Write EOD Audit to today's daily note"
    echo "  run-all   — Run what's needed (smart: morning before noon, EOD after 7pm)"
    exit 1
    ;;
esac
