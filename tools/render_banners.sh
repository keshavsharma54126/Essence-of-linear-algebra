#!/bin/sh
# Render the share banners and app icons from design/*.html with headless Chrome. Usage: sh tools/render_banners.sh
set -e
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
TMP=.smoke/render; rm -rf "$TMP"; mkdir -p "$TMP"
shot() { # file size out [query]   (headless Chrome sometimes stays alive after the screenshot, so wait for the file and stop it)
  rm -f "$3"; "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --default-background-color=00000000 \
    --no-first-run --no-default-browser-check --user-data-dir="$TMP/profile-$(basename "$3")" --virtual-time-budget=3000 \
    --window-size="$2" --screenshot="$3" "file://$PWD/design/$1$4" >/dev/null 2>&1 &
  pid=$!; i=0; while [ ! -s "$3" ] && [ $i -lt 60 ]; do sleep 0.5; i=$((i+1)); done; sleep 0.5
  kill $pid 2>/dev/null || true; pkill -f "profile-$(basename "$3")" 2>/dev/null || true
  [ -s "$3" ] || { echo "could not render $1"; exit 1; }
}
shot banner-math-for-ml.html 1200,630 "$TMP/home.png"
shot banner-linear-algebra.html 1200,630 "$TMP/la.png"
sips -s format jpeg -s formatOptions 90 "$TMP/home.png" --out og-math-for-ml.jpg >/dev/null
sips -s format jpeg -s formatOptions 90 "$TMP/la.png" --out og-image.jpg >/dev/null
shot icon.html 512,512 "$TMP/icon.png"
shot icon.html 512,512 "$TMP/mask.png" "?mask=1"
sips -z 512 512 "$TMP/icon.png" --out icons/icon-512.png >/dev/null
sips -z 192 192 "$TMP/icon.png" --out icons/icon-192.png >/dev/null
sips -z 512 512 "$TMP/mask.png" --out icons/maskable-512.png >/dev/null
sips -z 192 192 "$TMP/mask.png" --out icons/maskable-192.png >/dev/null
sips -z 180 180 "$TMP/mask.png" --out icons/apple-touch-icon.png >/dev/null
echo "rendered banners and icons"
