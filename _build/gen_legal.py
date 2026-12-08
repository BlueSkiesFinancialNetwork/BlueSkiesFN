"""Write the privacy policy placeholder page (privacy/). The footer links to it from every page.

usage: python3 -I gen_legal.py <site_root>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import EMAIL, head, header, footer  # noqa: E402

ROOT = sys.argv[1]
REL = '../'
PATH = 'privacy/'

page = (
    head(REL, 'Privacy Policy | Blue Skies',
         'How Blue Skies Financial Network collects, uses and protects your information.')
    + header(REL)
    + f'''
  <main id="main">
    <!-- NEEDS TREVOR: the privacy policy text, from compliance. It should cover the website, its visitor stats
         (Plausible: no cookies, no personal data) and newsletter signup, as well as the privacy notice the firm gives
         clients. Replace this placeholder with the full page. -->
    <section class="page-hero" aria-labelledby="page-title">
      <div class="wrap">
        <h1 id="page-title" class="hero-static">Privacy policy</h1>
        <p class="hero-cta">Our privacy policy is on the way. Questions in the meantime? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        <a class="back hero-cta" href="{REL}">Back to home</a>
      </div>
    </section>
  </main>
'''
    + footer(REL)
)
os.makedirs(os.path.join(ROOT, PATH), exist_ok=True)
with open(os.path.join(ROOT, PATH, 'index.html'), 'w') as f:
    f.write(page)
print('wrote', PATH)

import site_meta  # noqa: E402  icons, link previews and search tags (a placeholder this short stays out of search)

site_meta.apply(ROOT)
