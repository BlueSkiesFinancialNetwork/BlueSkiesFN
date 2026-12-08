"""The three seat cards that turn over, on the home page and on Who We Serve (Trevor's design):
  front  the seat, its one-line problem, its free review's name and "Click (Tap) to learn more"
  back   the planning in a few lines, the free review, and the way to the seat's page (the whole back is that link)
From the seat's page, the review's own button books it on the Free Reviews page.

The home page gets them from patch_hand_pages.py (between the "seat cards" comments in index.html), Who We Serve from
gen_wws.py. The reviews come from reviews_data.py.
"""
from reviews_data import REVIEWS

R = {r['key']: r for r in REVIEWS}

SEATS = [
    # review key, page, seat, photo, one-line problem, planning text
    ('cadet', 'cadet/', 'Cadet', 'tile-cadet', 'Training debt and building hours.',
     "You're investing in a career before it pays. We help you manage training costs, build savings, and map the road "
     "to the right seat."),
    ('fo', 'first-officer/', 'First Officer', 'tile-fo', 'Your pay just jumped. Now what?',
     'Income climbs fast, and so do taxes, commuting costs, and lifestyle creep. We help you turn every raise and '
     'profit-sharing check into a plan.'),
    ('captain', 'captain/', 'Captain', 'tile-captain', 'Peak earnings, bigger decisions.',
     'Tax strategy, retirement timing, and protecting your income all matter more than ever now. We build a plan for '
     'the years ahead.'),
]
assert [s[0] for s in SEATS] == [r['key'] for r in REVIEWS]

FLIP = ('<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M13 5.6A5.4 5.4 0 0 0 3.3 4.3M3.1 1.9v2.6h2.6'
        'M3 10.4a5.4 5.4 0 0 0 9.7 1.3M12.9 14.1v-2.6h-2.6" fill="none" stroke="currentColor" stroke-width="1.4" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>')


def seat_cards(rel, above_fold=False):
    """The <div class="tiles"> with the three cards. above_fold: the photos load at once, the first one first."""
    out = []
    for i, (key, path, seat, photo, problem, plan) in enumerate(SEATS):
        r = R[key]
        d = f' style="--d:{i * 0.1:.1f}s"' if i else ''
        load = (' fetchpriority="high"' if i == 0 else '') if above_fold else ' loading="lazy"'
        out.append(f'''
          <article class="tile reveal"{d} data-tile>
            <div class="tile-inner">
              <button class="tile-face tile-front" type="button" aria-expanded="false" aria-controls="back-{key}">
                <picture>
                  <source srcset="{rel}assets/img/{photo}.webp" type="image/webp">
                  <img src="{rel}assets/img/{photo}.jpg" alt="" width="900" height="1205"{load}>
                </picture>
                <span class="tile-shade"></span>
                <span class="tile-text">
                  <span class="tile-num">0{i + 1}</span>
                  <span class="tile-name">{seat}</span>
                  <span class="tile-problem">{problem}</span>
                  <span class="tile-free"><span class="tile-free-badge">Free</span><span class="tile-free-name">{r['name']}</span></span>
                  <span class="tile-hint">{FLIP}<span><span class="hint-click">Click</span><span class="hint-tap">Tap</span> to learn more</span></span>
                </span>
              </button>
              <div class="tile-face tile-back" id="back-{key}" inert>
                <button class="tile-close" type="button" data-tile-close><span aria-hidden="true">&larr;</span> Photo</button>
                <span class="tile-name">{seat}</span>
                <p class="tile-back-text">{plan}</p>
                <p class="tile-back-free"><span class="tile-free-tag">Free review</span><span class="tile-back-free-name">{r['name']}</span><span class="tile-back-free-text">{r['short']}</span></p>
                <a class="tile-link" href="{rel}{path}">{seat} planning <span aria-hidden="true">&rarr;</span></a>
              </div>
            </div>
          </article>''')
    return '<!-- seat cards (seat_cards.py) -->\n        <div class="tiles">' + '\n'.join(out) + '\n        </div>\n        <!-- /seat cards -->'
