#!/bin/sh
# Real-browser smoke test: serves the site locally, starts headless Chrome, and runs the PWA and Python checks.
# Needs Google Chrome and Node 22+. Usage: sh tools/smoke.sh
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
PORT=8765; DT=9333; SMOKE="$ROOT/.smoke"
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
mkdir -p "$SMOKE"
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >"$SMOKE/server.log" 2>&1 &
SERVER=$!
STATUS=0
run_chrome_test() {
  rm -rf "$SMOKE/chrome-profile"
  "$CHROME" --headless=new --disable-gpu --no-first-run --no-default-browser-check \
    --user-data-dir="$SMOKE/chrome-profile" --remote-debugging-port="$DT" about:blank >"$SMOKE/chrome.log" 2>&1 &
  CH=$!
  node "$ROOT/tools/$1" "$DT" "http://127.0.0.1:$PORT/" || STATUS=1
  kill "$CH" 2>/dev/null; wait "$CH" 2>/dev/null
}
sleep 1
run_chrome_test smoke_pwa.mjs
run_chrome_test smoke_python.mjs
run_chrome_test smoke_game.mjs
kill "$SERVER" 2>/dev/null
exit $STATUS
