#!/bin/sh
# Real-Chrome sweep of one module. Usage: sh tools/smoke_module.sh <slug> [http-port] [devtools-port]
# Use different ports when several sweeps run at the same time.
set -u
SLUG=$1; PORT=${2:-8765}; DT=${3:-9333}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
SMOKE="$ROOT/.smoke/$SLUG"; mkdir -p "$SMOKE"
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >"$SMOKE/server.log" 2>&1 &
SERVER=$!
rm -rf "$SMOKE/chrome-profile"
"$CHROME" --headless=new --disable-gpu --no-first-run --no-default-browser-check \
  --user-data-dir="$SMOKE/chrome-profile" --remote-debugging-port="$DT" about:blank >"$SMOKE/chrome.log" 2>&1 &
CH=$!
sleep 1
node "$ROOT/tools/smoke_module.mjs" "$DT" "http://127.0.0.1:$PORT/" "$SLUG"
STATUS=$?
kill "$CH" "$SERVER" 2>/dev/null; wait "$CH" 2>/dev/null
exit $STATUS
