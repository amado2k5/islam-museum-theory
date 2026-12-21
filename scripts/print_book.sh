#!/bin/sh
# Print site/book.html to a PDF, by default build/a-theory-of-islam.pdf (not kept in git).
set -e
cd "$(dirname "$0")/.."
mkdir -p build
OUT=${1:-build/a-theory-of-islam.pdf}
PROFILE=$(mktemp -d)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir="$PROFILE" --no-pdf-header-footer \
  --print-to-pdf="$OUT" "file://$PWD/site/book.html" 2>/dev/null
rm -rf "$PROFILE"
echo "$OUT"
