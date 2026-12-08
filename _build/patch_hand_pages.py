"""Bring the hand-made pages' menus in line with common.py: the home page.
usage: python3 -I patch_hand_pages.py <site_root>"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import header, footer  # noqa: E402

ROOT = sys.argv[1]
PAGES = [('index.html', '', None)]  # the case stories are written by gen_cases.py now
for path, rel, current in PAGES:
    p = os.path.join(ROOT, path)
    s = open(p).read()
    for pat, new in [(r'<nav class="site-nav".*?</nav>', header(rel, current=current)),
                     (r'<nav class="footer-nav".*?</nav>', footer(rel))]:
        part = re.search(pat, new, re.S).group(0)
        s, n = re.subn(pat, lambda m: part, s, count=1, flags=re.S)
        assert n == 1, (path, pat)
    open(p, 'w').write(s)
    print('patched', path)
