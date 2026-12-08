"""List broken internal links on every page of the site, and the external links in use.

usage: python3 -I linkcheck.py <site_root>
"""
import glob
import os
import re
import sys

root = sys.argv[1]
os.chdir(root)
bad = []
ext = set()
for f in sorted(glob.glob('**/index.html', recursive=True)):
    if f.startswith('_'):
        continue
    base = os.path.dirname(f)
    s = open(f).read()
    for href in re.findall(r'href="([^"]+)"', s):
        if href.startswith(('http://', 'https://')):
            ext.add(href)
            continue
        if href.startswith(('mailto:', '#', 'data:')):
            continue
        path = href.split('#')[0].split('?')[0]  # a query (?review=) is read by site.js, not the server
        if not path:
            continue
        t = os.path.normpath(os.path.join(base, path))
        if os.path.isdir(t):
            t = os.path.join(t, 'index.html')
        if not os.path.exists(t):
            bad.append((f, href))
print('broken internal links:', bad or 'none')
print('external links used:')
for e in sorted(ext):
    print('  ', e)
