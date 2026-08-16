#!/bin/bash
# Rebuild safari-helper for the local macOS version when the npm-shipped
# binary is incompatible.
#
# safari-mcp ships a prebuilt helper compiled for the maintainer's macOS
# (26.x). On older macOS (e.g. 15.x) it fails at load with:
#   dyld: Library not loaded: /usr/lib/swift/libswift_DarwinFoundation2.dylib
# The npm postinstall only re-signs the binary — it never recompiles — so
# every `npm update safari-mcp` reintroduces the broken binary and native
# clicks (safari_native_click/keyboard/hover) silently die.
#
# This script compiles safari-helper.swift with the local SDK and re-signs
# with the stable identifier (com.achiya-automation.safari-mcp) so existing
# Accessibility / Screen Recording grants keep working.
set -euo pipefail

PKG_DIR="${1:-$HOME/.local/lib/node_modules/safari-mcp}"
HELPER="$PKG_DIR/safari-helper"
SOURCE="$PKG_DIR/safari-helper.swift"
ENTITLEMENTS="$PKG_DIR/safari-helper.entitlements"
STABLE_ID="com.achiya-automation.safari-mcp"

if [[ ! -f "$HELPER" ]]; then
  echo "safari-helper not found at $HELPER (safari-mcp not installed globally?)"
  exit 1
fi

# Fast path: helper already runs on this macOS.
if printf '{"script":"return 1+1"}\n' | "$HELPER" 2>/dev/null | grep -q '"result"'; then
  echo "[OK] safari-helper runs on this macOS ($HELPER)"
  exit 0
fi

if ! command -v swiftc >/dev/null 2>&1; then
  echo "ERROR: safari-helper is broken on this macOS and swiftc is not available."
  echo "  Install Command Line Tools: xcode-select --install"
  exit 1
fi

if [[ ! -f "$SOURCE" ]]; then
  echo "ERROR: $SOURCE missing — cannot rebuild."
  exit 1
fi

echo "safari-helper is incompatible with this macOS — rebuilding from source..."
TMP="$HELPER.rebuild"
swiftc -O "$SOURCE" -o "$TMP"

CODESIGN=("codesign" "-s" "-" "-f" "--identifier" "$STABLE_ID")
[[ -f "$ENTITLEMENTS" ]] && CODESIGN+=("--entitlements" "$ENTITLEMENTS")
"${CODESIGN[@]}" "$TMP"

# Atomic swap, keeping the shipped binary as a backup.
if [[ ! -e "$HELPER.macos26.bak" ]]; then
  mv "$HELPER" "$HELPER.macos26.bak"
fi
mv "$TMP" "$HELPER"

if printf '{"script":"return 1+1"}\n' | "$HELPER" 2>/dev/null | grep -q '"result"'; then
  echo "[OK] safari-helper rebuilt for this macOS ($HELPER)"
else
  echo "ERROR: rebuilt helper still fails — manual investigation needed."
  exit 1
fi
