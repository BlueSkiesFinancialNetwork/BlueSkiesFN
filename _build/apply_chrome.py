"""Put the shared header and footer on the hand-built pages. Usage: python3 -I apply_chrome.py <site_root>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import header, footer  # noqa: E402
ROOT = sys.argv[1]
PAGES = {  # path: (rel, menu group, page key)
    'index.html': ('', None, None),
    'cadet/index.html': ('../', 'wws', 'cadet/'),
    'first-officer/index.html': ('../', 'wws', 'first-officer/'),
    'captain/index.html': ('../', 'wws', 'captain/'),
    'why-blue-skies/index.html': ('../', 'about', None),
    'case-stories/cadet/index.html': ('../../', 'about', None),
    'case-stories/first-officer/index.html': ('../../', 'about', None),
    'case-stories/captain/index.html': ('../../', 'about', None),
}
def swap(text, new, start, end):
    i = text.index(start); j = text.index(end, i) + len(end)
    k = new.index(start); m = new.index(end, k) + len(end)
    return text[:i] + new[k:m] + text[j:]
for f, (rel, group, page) in PAGES.items():
    p = os.path.join(ROOT, f); t = open(p).read()
    t = swap(t, header(rel, current=group, page=page), '<header class="site-header"', '</header>')
    t = swap(t, footer(rel), '<footer class="site-footer">', '</footer>')
    open(p, 'w').write(t)
print('applied to', len(PAGES), 'pages')
