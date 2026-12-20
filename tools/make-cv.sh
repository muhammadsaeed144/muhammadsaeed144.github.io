#!/bin/sh
# Prints tools/cv.html to assets/Muhammad-Saeed-CV.pdf with Google Chrome.
cd "$(dirname "$0")/.." || exit 1
P=$(mktemp -d)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir="$P" \
  --no-first-run --no-pdf-header-footer --print-to-pdf="$PWD/${1:-assets/Muhammad-Saeed-CV.pdf}" "file://$PWD/tools/cv.html"
rm -rf "$P"
