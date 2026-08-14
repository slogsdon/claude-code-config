#!/usr/bin/env bash
# Push a notification to Shane's phone via ntfy.sh.
#
# Exists because bb has no notification system of any kind — verified against
# 0.37.0: no notification settings, no push/vapid/apns code in the server bundle,
# no notification tables, nothing in the plugin catalog. A bb automation can only
# leave its output in a run record you have to go and read, which is fine for an
# artifact-producing ritual and useless for an alarm.
#
# Usage:  notify.sh "message"  [title]  [priority]
#   priority: min | low | default | high | urgent   (ntfy's scale)
#
# The topic IS the security model — anyone who knows it can read these and post
# to them — so it lives in ~/.bb/env.json next to the API keys, never in a
# prompt, an automation config, or this file.
set -euo pipefail

MESSAGE="${1:?usage: notify.sh <message> [title] [priority]}"
TITLE="${2:-bb}"
PRIORITY="${3:-default}"

TOPIC=$(python3 -c "
import json, os, sys
try:
    env = json.load(open(os.path.expanduser('~/.bb/env.json'))).get('env', {})
except OSError:
    env = {}
sys.stdout.write(env.get('NTFY_TOPIC', ''))
")

if [ -z "$TOPIC" ]; then
  echo "notify: NTFY_TOPIC missing from ~/.bb/env.json — not sent" >&2
  exit 1
fi

# --fail so an HTTP error is a non-zero exit rather than a silent success, and
# -sS to stay quiet on success but still print real errors.
curl -sS --fail -m 20 \
  -H "Title: $TITLE" \
  -H "Priority: $PRIORITY" \
  -d "$MESSAGE" \
  "https://ntfy.sh/$TOPIC" > /dev/null

echo "notify: sent (${#MESSAGE} chars, priority=$PRIORITY)"
