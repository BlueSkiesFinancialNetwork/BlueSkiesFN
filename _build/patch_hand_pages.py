"""Bring the hand-made pages in line with common.py (the home page): menu, footer, booking section and Calendly link.
usage: python3 -I patch_hand_pages.py <site_root>"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import header, footer, cta, head  # noqa: E402
from reviews_data import REVIEWS  # noqa: E402


ROOT = sys.argv[1]
PAGES = [('index.html', '', None)]  # the case stories are written by gen_cases.py now
for path, rel, current in PAGES:
    p = os.path.join(ROOT, path)
    s = open(p).read()
    for pat, new in [(r'<nav class="site-nav".*?</nav>', header(rel, current=current)),
                     (r'<nav class="footer-nav".*?</nav>', footer(rel)),
                     (r'<section class="cta" id="book".*?</section>', cta(rel)),
                     (r'<div id="config"[^>]*></div>', head(rel, '', ''))]:
        part = re.search(pat, new, re.S).group(0)
        s, n = re.subn(pat, lambda m: part, s, count=1, flags=re.S)
        assert n == 1, (path, pat)
    if path == 'index.html':  # the seat cards name each free review (by hand): catch a review renamed in reviews_data.py
        for r in REVIEWS:
            assert s.count(r['name']) >= 2 and r['short'] in s, ('home seat cards out of date', r['name'])
    open(p, 'w').write(s)
    print('patched', path)
