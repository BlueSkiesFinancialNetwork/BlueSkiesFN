"""Bring the hand-made pages in line with common.py (the home page): menu, footer, booking section and Calendly link,
and the seat cards (seat_cards.py).
usage: python3 -I patch_hand_pages.py <site_root>"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import header, footer, cta, head  # noqa: E402
from seat_cards import seat_cards  # noqa: E402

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
    if path == 'index.html':
        s, n = re.subn(r'<!-- seat cards \(seat_cards\.py\) -->.*?<!-- /seat cards -->', lambda m: seat_cards(rel), s,
                       flags=re.S)
        assert n == 1, (path, 'seat cards')
    open(p, 'w').write(s)
    print('patched', path)
