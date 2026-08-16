#!/bin/bash
# Apply + verify the default harness/model decision (claude-code-config#9):
#   default harness  = pi
#   default provider = litellm (LiteLLM proxy on :4000)
#   default model    = bulk-primary (openai/deepseek-v4-flash via OpenCode Zen Go = "deepseek 4 flash")
#
# Canonical source: models.yaml -> pi.default_model. Idempotent — safe to re-run.
# Usage: scripts/set-pi-defaults.sh [--check]   (--check only reports, never writes)
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SETTINGS="$HOME/.pi/agent/settings.json"
MODELS_SRC="$REPO/models.json"
MODELS_DST="$HOME/.pi/agent/models.json"

if ! command -v jq >/dev/null 2>&1; then
  echo "ERROR: jq is required" >&2
  exit 1
fi
if ! python3 -c 'import yaml' >/dev/null 2>&1; then
  echo "ERROR: PyYAML is required (python3 -m pip install --user pyyaml)" >&2
  exit 1
fi

CHECK_ONLY=0
[[ "${1:-}" == "--check" ]] && CHECK_ONLY=1

# Canonical default model id from models.yaml (fallback: bulk-primary).
DEFAULT_MODEL="$(python3 -c "
import yaml, sys
with open('$REPO/models.yaml') as fh:
    data = yaml.safe_load(fh)
print(data.get('pi', {}).get('default_model') or 'bulk-primary')
")"
DEFAULT_PROVIDER="litellm"

if [[ $CHECK_ONLY -eq 1 ]]; then
  if [[ -f "$SETTINGS" ]]; then
    echo "defaultProvider: $(jq -r '.defaultProvider // "MISSING"' "$SETTINGS")"
    echo "defaultModel:    $(jq -r '.defaultModel // "MISSING"' "$SETTINGS")"
  else
    echo "defaultProvider: MISSING (no $SETTINGS)"
    echo "defaultModel:    MISSING (no $SETTINGS)"
  fi
  echo "catalog:         $([ -s "$MODELS_DST" ] && echo present || echo missing)"
  exit 0
fi

# 1. Merge defaults into pi global settings (additive; preserves all other keys).
if [[ ! -f "$SETTINGS" ]]; then
  jq -n --arg p "$DEFAULT_PROVIDER" --arg m "$DEFAULT_MODEL" \
    '{defaultProvider: $p, defaultModel: $m}' > "$SETTINGS"
else
  jq --arg p "$DEFAULT_PROVIDER" --arg m "$DEFAULT_MODEL" \
    '.defaultProvider = $p | .defaultModel = $m' "$SETTINGS" > "$SETTINGS.tmp"
  mv "$SETTINGS.tmp" "$SETTINGS"
fi
echo "[OK] $SETTINGS -> defaultProvider=$DEFAULT_PROVIDER defaultModel=$DEFAULT_MODEL"

# 2. Refresh the pi model catalog from the repo's generated models.json.
mkdir -p "$(dirname "$MODELS_DST")"
cp "$MODELS_SRC" "$MODELS_DST"
echo "[OK] $MODELS_DST <- $(basename "$MODELS_SRC") ($(wc -l < "$MODELS_DST" | tr -d ' ') lines)"

# 3. Assert the result in the same invocation.
actual_p="$(jq -r '.defaultProvider // "MISSING"' "$SETTINGS")"
actual_m="$(jq -r '.defaultModel // "MISSING"' "$SETTINGS")"
test "$actual_p" = "$DEFAULT_PROVIDER" || { echo "ERROR: provider did not take ($actual_p)" >&2; exit 1; }
test "$actual_m" = "$DEFAULT_MODEL" || { echo "ERROR: model did not take ($actual_m)" >&2; exit 1; }
test -s "$MODELS_DST" || { echo "ERROR: catalog not synced" >&2; exit 1; }
echo "[OK] verified: $DEFAULT_PROVIDER/$DEFAULT_MODEL (deepseek 4 flash)"