"""Rebuild the airline logo strip on the home page (its own order, set by Trevor; Who We Serve has another).

Each of the two scrolling copies holds the logos twice, so one copy stays wider than big desktop screens
(no gap at the end of the loop) and the scroll speed matches the old 16-logo strip. Screen readers hear each
airline once: the repeats are aria-hidden, and with reduced motion the strip shows only the first set.
Usage: python3 -I patch_marquee.py <site root>
"""
import os, re, sys

ROOT = sys.argv[1]
# slug, name, --h (px), width and height attributes at that height
LOGOS = [  # the top row, left to right, starting with Delta
    ('delta', 'Delta Air Lines', 28, 182, 28),
    ('united', 'United Airlines', 30, 165, 30),
    ('breeze', 'Breeze Airways', 46, 167, 46),
    ('skywest', 'SkyWest Airlines', 35, 149, 35),
    ('atp', 'ATP Flight School', 30, 162, 30),
    ('alaska', 'Alaska Airlines', 38, 124, 38),
    ('fedex', 'FedEx Express', 42, 92, 42),
    ('american', 'American Airlines', 35, 227, 35),
    ('southwest', 'Southwest Airlines', 24, 163, 24),
]
IND = ' ' * 12


def li(slug, name, h, w, ih, spoken, dup=False):
    alt = name if spoken else ''
    attr = ' class="marquee-dup" aria-hidden="true"' if dup else ''
    return f'{IND}<li{attr}><img src="assets/logos/{slug}.png" alt="{alt}" style="--h:{h}px" width="{w}" height="{ih}" decoding="async"></li>'


# Row 2 sits just below row 1: the same logos in reverse order, moving the other way at the same speed. site.js
# spaces and lines the two rows up so an airline is never on screen in both at once. All decoration: aria-hidden,
# and hidden with reduced motion.
ROW2 = LOGOS[::-1]

first = [li(*l, spoken=True) for l in LOGOS] + [li(*l, spoken=False, dup=True) for l in LOGOS]
second = [li(*l, spoken=False) for l in LOGOS] * 2
row2 = [li(*l, spoken=False) for l in ROW2] * 2
block = ('<div class="marquee reveal">\n        <div class="marquee-track">\n'
         '          <ul class="marquee-list">\n' + '\n'.join(first) + '\n          </ul>\n'
         '          <ul class="marquee-list" aria-hidden="true">\n' + '\n'.join(second) + '\n          </ul>\n'
         '        </div>\n      </div>\n'
         '      <div class="marquee marquee-2 reveal" aria-hidden="true" style="--d:0.1s">\n        <div class="marquee-track">\n'
         '          <ul class="marquee-list">\n' + '\n'.join(row2) + '\n          </ul>\n'
         '          <ul class="marquee-list">\n' + '\n'.join(row2) + '\n          </ul>\n'
         '        </div>\n      </div>')
p = os.path.join(ROOT, 'index.html')
s = open(p).read()
s2, n = re.subn(r'<div class="marquee reveal">.*?</div>\s*</div>(\s*<div class="marquee marquee-2[^>]*>.*?</div>\s*</div>)?',
                lambda m: block, s, count=1, flags=re.S)
assert n == 1, n
open(p, 'w').write(s2)
print('home logo strip:', len(LOGOS), 'airlines, two rows')
