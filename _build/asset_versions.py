"""Add a version tag to every page's link to site.css and site.js, like site.css?v=3f9a1c2e.

The host tells browsers to keep these two files for 7 days, while the pages themselves are always fetched fresh.
Without a tag, a returning visitor could get an updated page with last week's styles. The tag is the start of a
fingerprint of the file, so it changes exactly when the file changes, and browsers then fetch the new copy at once.
Safe to run again and again: it replaces any tag already there.

usage: python3 -I asset_versions.py <site_root>
"""
import glob
import hashlib
import os
import re
import sys

root = sys.argv[1]
tags = {}
for name in ('site.css', 'site.js'):
    with open(os.path.join(root, 'assets', name), 'rb') as f:
        tags[name] = hashlib.sha256(f.read()).hexdigest()[:8]
LINK = re.compile(r'((?:href|src)="[^"]*assets/(site\.(?:css|js)))(?:\?v=[0-9a-f]*)?"')
pages = [p for p in glob.glob(os.path.join(root, '**', '*.html'), recursive=True)
         if not os.path.relpath(p, root).startswith(('_', '.', 'node_modules'))]
changed = tagged = 0
for path in pages:
    s = open(path, encoding='utf-8').read()
    out, n = LINK.subn(lambda m: f'{m.group(1)}?v={tags[m.group(2)]}"', s)
    tagged += n
    if out != s:
        open(path, 'w', encoding='utf-8').write(out)
        changed += 1
print(f'asset versions: site.css?v={tags["site.css"]} site.js?v={tags["site.js"]}, '
      f'{tagged} links in {len(pages)} pages ({changed} updated)')
