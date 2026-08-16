#!/bin/bash
# Build the Safari MCP Bridge web-extension app bundle without Xcode.
#
# The upstream install path requires full Xcode (xcodebuild), but a Safari
# web-extension app is a standard bundle: a stub app + an appex containing
# the web assets (manifest.json, background.js, content.js, images, popup)
# that ship inside the npm package. We replicate the Xcode project's output
# with swiftc + codesign.
#
# Output: ~/Code/safari-mcp/dist/Safari MCP.app — open it once so Safari
# registers the extension, then in Safari: Develop → Allow Unsigned
# Extensions, and Settings → Extensions → enable "Safari MCP Bridge".
set -euo pipefail

PKG_DIR="${1:-$HOME/.local/lib/node_modules/safari-mcp}"
EXT_SRC="$PKG_DIR/extension"
APP_ID="com.achiya-automation.safari-mcp"
EXT_ID="$APP_ID.Extension"
VERSION="$(node -p "require('$PKG_DIR/package.json').version" 2>/dev/null || echo 2.16.0)"

DIST="$HOME/Code/safari-mcp/dist"
APP="$DIST/Safari MCP.app"
APP_CONTENTS="$APP/Contents"
APPEX="$APP_CONTENTS/PlugIns/Safari MCP Extension.appex"
APPEX_CONTENTS="$APPEX/Contents"

if [[ ! -d "$EXT_SRC" ]]; then
  echo "ERROR: web extension assets not found at $EXT_SRC"
  exit 1
fi

echo "Building Safari MCP Bridge v$VERSION -> $APP"
rm -rf "$DIST"
mkdir -p "$APP_CONTENTS/MacOS" "$APPEX_CONTENTS/MacOS" "$APPEX_CONTENTS/Resources"

# --- 1. Compile the extension handler (appex executable) ---
# Source lives in the repo clone; fall back to an inline minimal handler.
HANDLER_SRC="$HOME/Code/safari-mcp/xcode/Safari MCP/Shared (Extension)/SafariWebExtensionHandler.swift"
if [[ ! -f "$HANDLER_SRC" ]]; then
  echo "WARN: SafariWebExtensionHandler.swift not found — using inline minimal handler"
  HANDLER_SRC="/tmp/safari-mcp-handler.swift"
  cat > "$HANDLER_SRC" <<'SWIFT'
import SafariServices
class SafariWebExtensionHandler: NSObject, NSExtensionRequestHandling {
    func beginRequest(with context: NSExtensionContext) {
        let request = context.inputItems.first as? NSExtensionItem
        let message: Any? = request?.userInfo?[SFExtensionMessageKey]
        let response = NSExtensionItem()
        response.userInfo = [ SFExtensionMessageKey: [ "echo": message ?? NSNull() ] ]
        context.completeRequest(returningItems: [ response ], completionHandler: nil)
    }
}
SWIFT
fi
xcrun swiftc "$HANDLER_SRC" -o "$APPEX_CONTENTS/MacOS/Safari MCP Extension"

# --- 2. Compile the stub app executable ---
cat > "$APP_CONTENTS/MacOS/../src-main.swift" <<'SWIFT'
import Cocoa
import SafariServices

let app = NSApplication.shared
app.setActivationPolicy(.regular)
app.activate(ignoringOtherApps: true)
SFSafariApplication.showPreferencesForExtension(
  withIdentifier: "com.achiya-automation.safari-mcp.Extension"
) { _ in }
app.run()
SWIFT
xcrun swiftc "$APP_CONTENTS/MacOS/../src-main.swift" -o "$APP_CONTENTS/MacOS/Safari MCP"
rm -f "$APP_CONTENTS/MacOS/../src-main.swift"

# --- 3. Info.plists ---
cat > "$APP_CONTENTS/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleDevelopmentRegion</key><string>en</string>
  <key>CFBundleDisplayName</key><string>Safari MCP</string>
  <key>CFBundleExecutable</key><string>Safari MCP</string>
  <key>CFBundleIdentifier</key><string>$APP_ID</string>
  <key>CFBundleInfoDictionaryVersion</key><string>6.0</string>
  <key>CFBundleName</key><string>Safari MCP</string>
  <key>CFBundlePackageType</key><string>APPL</string>
  <key>CFBundleShortVersionString</key><string>$VERSION</string>
  <key>CFBundleVersion</key><string>$VERSION</string>
  <key>LSMinimumSystemVersion</key><string>13.0</string>
  <key>NSHighResolutionCapable</key><true/>
  <key>NSPrincipalClass</key><string>NSApplication</string>
  <key>SFSafariWebExtensionConverterVersion</key><string>26.3</string>
</dict>
</plist>
PLIST

cat > "$APPEX_CONTENTS/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleDevelopmentRegion</key><string>en</string>
  <key>CFBundleDisplayName</key><string>Safari MCP Bridge</string>
  <key>CFBundleExecutable</key><string>Safari MCP Extension</string>
  <key>CFBundleIdentifier</key><string>$EXT_ID</string>
  <key>CFBundleInfoDictionaryVersion</key><string>6.0</string>
  <key>CFBundleName</key><string>Safari MCP Extension</string>
  <key>CFBundlePackageType</key><string>XPC!</string>
  <key>CFBundleShortVersionString</key><string>$VERSION</string>
  <key>CFBundleVersion</key><string>$VERSION</string>
  <key>LSMinimumSystemVersion</key><string>13.0</string>
  <key>NSExtension</key>
  <dict>
    <key>NSExtensionPointIdentifier</key><string>com.apple.Safari.web-extension</string>
    <key>NSExtensionPrincipalClass</key><string>Safari_MCP_Extension.SafariWebExtensionHandler</string>
  </dict>
</dict>
</plist>
PLIST

# --- 4. Copy web extension assets into the appex ---
cp -R "$EXT_SRC/." "$APPEX_CONTENTS/Resources/"

# --- 5. Ad-hoc sign with App Sandbox entitlement (Safari rejects unsandboxed
# web extensions: "Extension is not entitled to run in the App Sandbox")
SANDBOX="$DIST/sandbox.entitlements"
cat > "$SANDBOX" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>com.apple.security.app-sandbox</key><true/>
</dict>
</plist>
PLIST

# Sign the appex first (own entitlements), then the app WITHOUT --deep so the
# appex keeps its own signature.
codesign --force --sign - --entitlements "$SANDBOX" "$APPEX"
codesign --force --sign - --entitlements "$SANDBOX" "$APP"
rm -f "$SANDBOX"

# --- 6. Verify structure ---
plutil -lint "$APP_CONTENTS/Info.plist" "$APPEX_CONTENTS/Info.plist" >/dev/null
test -x "$APP_CONTENTS/MacOS/Safari MCP" && test -x "$APPEX_CONTENTS/MacOS/Safari MCP Extension" \
  && test -f "$APPEX_CONTENTS/Resources/manifest.json" \
  && echo "[OK] Built $APP"
