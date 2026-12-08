"""Bring the hand-made pages in line with common.py (the home page): menu, footer, booking section and Calendly link,
and the free review box under each seat card (from reviews_data.py).
usage: python3 -I patch_hand_pages.py <site_root>"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import header, footer, cta, head  # noqa: E402
from reviews_data import REVIEWS  # noqa: E402

CHECK = '<svg class="ck" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.6 6.3l2.2 2.2 4.6-4.9"/></svg>'


def review_box(r, rel):
    """Home page, under a seat card: the review's question, "What we look at" (closed until tapped) and a button
    that opens the review's booking tab on the Free Reviews page."""
    look = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in r['look'])
    return f'''<!-- free review: {r['key']} (written by patch_hand_pages.py from reviews_data.py) -->
            <div class="tile-review">
              <p class="tile-review-tag">Free review</p>
              <h3 class="tile-review-name">{r['name']}</h3>
              <p class="tile-review-q">&ldquo;{r['q']}&rdquo;</p>
              <details class="tile-review-more">
                <summary>What we look at<span class="tile-review-chev" aria-hidden="true"></span></summary>
                <ul class="rv-list">{look}</ul>
              </details>
              <a class="btn tile-review-btn" href="{rel}free-reviews/?review={r['key']}#book" data-book>Book this review<span class="sr-only">: {r['name']}</span> <span class="arrow" aria-hidden="true">&rarr;</span></a>
            </div>
            <!-- /free review -->'''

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
        by_key = {r['key']: r for r in REVIEWS}
        s, n = re.subn(r'<!-- free review: (\w+)\b.*?<!-- /free review -->',
                       lambda m: review_box(by_key[m.group(1)], rel), s, flags=re.S)
        assert n == len(REVIEWS), (path, 'free review boxes', n)
    open(p, 'w').write(s)
    print('patched', path)
