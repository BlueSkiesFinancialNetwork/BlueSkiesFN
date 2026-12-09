#!/usr/bin/env bash
# Check the whole site after a change. Run it from anywhere: _build/check.sh
#   1. every page has the same menu and footer
#   2. no broken links between pages
#   3. each page at phone and desktop width: nothing wider than the screen, one h1, headings in order,
#      images described, tap targets big enough, no tiny text, no script errors
#   4. colour contrast on every page (prints nothing when everything passes)
# Steps 3 and 4 need Node with Playwright and its Chromium. Step 4 installs its one package (axe-core) by itself.
# There is deliberately no package.json in _build/checks: the host would offer that folder as the site.
set -uo pipefail
cd "$(dirname "$0")/.."
python3 -I _build/checks/hf_consistency.py .
python3 -I _build/checks/linkcheck.py . | grep -i broken
pages=$(find . -name index.html -not -path './_*' -not -path './node_modules/*' | sed 's#^\./##; s#index\.html$##; s#^$#./#' | sort)  # the home page is ./
python3 -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 &
server=$!
trap 'kill $server' EXIT
sleep 1
echo '--- layout (width, page, results)'
node _build/checks/audit.js $pages
echo '--- contrast'
[ -f _build/checks/node_modules/axe-core/axe.min.js ] || npm install --no-save --no-package-lock --no-audit --no-fund \
  --prefix _build/checks axe-core@4.14.1 >/dev/null
node _build/checks/contrast.js $pages
