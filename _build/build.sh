#!/usr/bin/env bash
# Rebuild every generated page of the site from the scripts in this folder.
# Run it from anywhere: _build/build.sh
# The home page (index.html), assets/site.css and assets/site.js are edited by hand; this script only refreshes the
# home page's menu and logo strip.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=..
python3 -I gen_services.py "$ROOT"            # Services, Pricing, Copilot, 404
python3 -I gen_biz.py "$ROOT"                 # Business Owners
python3 -I gen_seats.py "$ROOT"               # Cadet, First Officer, Captain, Why Blue Skies
python3 -I gen_cases.py "$ROOT"               # the three case stories
python3 -I gen_reviews.py "$ROOT"             # Free Reviews
python3 -I gen_legal.py "$ROOT"               # Privacy
python3 -I gen_wws.py silhouette.json "$ROOT" # Who We Serve
for airline in delta united american southwest fedex alaska breeze skywest atp; do
  python3 -I "gen_$airline.py" "$ROOT"        # one page per airline
done
python3 -I apply_chrome.py "$ROOT"            # shared header and footer on the hand-made pages
python3 -I patch_hand_pages.py "$ROOT"        # the home page's menu
python3 -I patch_marquee.py "$ROOT"           # the home page's airline logo strip
python3 -I site_meta.py "$ROOT"               # icons, link previews, search tags, sitemap, visitor stats
python3 -I asset_versions.py "$ROOT"          # site.css?v=… and site.js?v=…, so browsers fetch them again after a change
python3 -I strip_notes.py "$ROOT"             # last: no NEEDS TREVOR notes in the pages that go live
