"""Writes who-we-serve/index.html and the airline placeholder pages.

Usage: python3 gen_wws.py <silhouette.json> <site_root>
"""
import json
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402

sil = json.load(open(sys.argv[1]))
ROOT = sys.argv[2]

AIRLINES = [
    # slug, name, --h, logo w, logo h, kind. Trevor's nine, in his order for this grid (the home logo strip has its own order).
    ('delta', 'Delta Air Lines', 28, 552, 85, 'Major'),
    ('united', 'United Airlines', 30, 496, 90, 'Major'),
    ('american', 'American Airlines', 35, 675, 104, 'Major'),
    ('southwest', 'Southwest Airlines', 24, 489, 72, 'Major'),
    ('alaska', 'Alaska Airlines', 38, 373, 114, 'Major'),
    ('fedex', 'FedEx Express', 42, 279, 127, 'Cargo'),
    ('breeze', 'Breeze Airways', 46, 546, 150, 'Low-cost'),
    ('skywest', 'SkyWest Airlines', 35, 502, 118, 'Regional'),
    ('atp', 'ATP Flight School', 30, 485, 90, 'Flight school'),
]

TILES = [
    ('cadet', 'Cadet', 'tile-cadet', 'Training debt and building hours.',
     "You're investing in a career before it pays. We help you manage training costs, build savings on a starting salary, and map the road to the right seat."),
    ('first-officer', 'First Officer', 'tile-fo', 'Your pay just jumped. Now what?',
     'Income climbs fast, and so do taxes, commuting costs, and lifestyle creep. We help you turn every raise and profit-sharing check into a plan.'),
    ('captain', 'Captain', 'tile-captain', 'Peak earnings, bigger decisions.',
     'Tax strategy, retirement timing, and protecting your income all matter more than ever now. We build a plan for the years ahead.'),
]


def map_block():
    W, H = sil['W'], sil['H']
    ports = []
    for ap in sil['airports']:
        px, py = ap['x'] / W * 100, ap['y'] / H * 100
        cls = ['map-port']
        if py < 20:
            cls.append('tip-below')
        if px < 14:
            cls.append('tip-left')
        if px > 86:
            cls.append('tip-right')
        if 14 <= px < 30:
            cls.append('tip-l-sm')  # phones: open the name toward the middle
        if 70 < px <= 86:
            cls.append('tip-r-sm')
        if px > 90:
            cls.append('code-l-sm')  # phones: Boston's code sits left of its dot, inside the map
        ports.append(
            f'<li style="--x:{px:.2f}%;--y:{py:.2f}%">'
            f'<button class="{" ".join(cls)}" type="button" data-code="{ap["code"]}">'
            '<span class="map-dot" aria-hidden="true"></span>'
            f'<span class="map-code" aria-hidden="true">{ap["code"]}</span>'
            f'<span class="map-tip"><span class="map-city">{escape(ap["city"])}</span>'
            f'<span class="map-name">{escape(ap["name"])} ({ap["code"]})</span></span>'
            '</button></li>')
    data = {'W': W, 'H': H, 'ports': {ap['code']: [ap['x'], ap['y']] for ap in sil['airports']}}
    return f'''
    <!-- 2. Airport route map -->
    <section class="map-sec" id="nationwide" aria-labelledby="map-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Nationwide</p>
          <h2 id="map-title">Wherever you're based.</h2>
        </header>
      </div>
      <div class="map-wrap">
        <figure class="route-map reveal" data-map>
          <div class="map-stage">
            <svg class="map-svg" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">
              <defs>
                <linearGradient id="map-land-fill" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#EEF7FF"/><stop offset="1" stop-color="#D3E8F9"/></linearGradient>
                <filter id="map-shadow" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#0B2A4A" flood-opacity="0.10"/></filter>
              </defs>
              <path class="map-land" filter="url(#map-shadow)" d="{sil['land']}"/>
              <path class="map-states" d="{sil['states']}"/>
              <g data-map-routes></g>
            </svg>
            <ul class="map-ports" aria-label="Airports">
              {"".join(ports)}
            </ul>
          </div>
          <script type="application/json" data-map-data>{json.dumps(data, separators=(',', ':'))}</script>
        </figure>
      </div>
    </section>
'''


def tiles_block():
    out = []
    for i, (slug, name, img, problem, blurb) in enumerate(TILES):
        d = f' style="--d:{i * 0.1:.1f}s"' if i else ''
        out.append(f'''
          <a class="hub-tile reveal" href="../{slug}/"{d}>
            <picture>
              <source srcset="../assets/img/{img}.webp" type="image/webp">
              <img src="../assets/img/{img}.jpg" alt="" width="900" height="1205"{' fetchpriority="high"' if i == 0 else ''}>
            </picture>
            <span class="tile-shade" aria-hidden="true"></span>
            <span class="hub-text">
              <span class="tile-num" aria-hidden="true">0{i + 1}</span>
              <h2 class="tile-name">{name}</h2>
              <span class="tile-problem">{escape(problem)}</span>
              <span class="hub-blurb">{escape(blurb)}</span>
              <span class="hub-go">{name} planning <span aria-hidden="true">&rarr;</span></span>
            </span>
          </a>''')
    return ''.join(out)


def airline_cards():
    out = []
    for i, (slug, name, h, w, ih, kind) in enumerate(AIRLINES):
        out.append(f'''
          <li class="air-card reveal" style="--d:{(i % 3) * 0.06:.2f}s">
            <div class="air-logo"><img src="../assets/logos/{slug}.png" alt="{escape(name)}" width="{w}" height="{ih}" style="--h:{h}px" loading="lazy"></div>
            <a class="btn btn-outline btn-small" href="../airlines/{slug}/" aria-label="Learn more: planning for {escape(name)} pilots">Learn more <span class="arrow" aria-hidden="true">&rarr;</span></a>
          </li>''')
    return ''.join(out)


page = (
    head('../', 'Who We Serve | Blue Skies',
         'Fee-only financial planning for cadets, first officers, and captains, wherever you are based and whichever airline you fly for.')
    + header('../', current='wws', page='who-we-serve/')
    + f'''
  <main id="main">
    <!-- Page title -->
    <section class="page-hero hub-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Who we serve</p>
        <h1 id="page-title">Financial planning for every stage of your aviation career.</h1>
      </div>
    </section>

    <!-- 1. Landing tiles -->
    <section class="hub" aria-label="Career stages">
      <div class="wrap hub-wrap">
        <div class="hub-panel">
          <div class="hub-tiles">{tiles_block()}
          </div>
          <svg class="hub-wing" viewBox="158 265 342 130" aria-hidden="true" focusable="false"><path d="M158 265 H407 Q429 265 437 292 H202 Q166 292 158 265 Z" fill="#82CAFF"/><path d="M226 299 H430 Q452 299 460 326 H268 Q234 326 226 299 Z" fill="#57A0D9"/><path d="M293 333 H448 Q470 333 478 360 H335 Q301 360 293 333 Z" fill="#2B75B3"/><path d="M360 367 H470 Q492 367 500 395 H402 Q368 395 360 367 Z" fill="#004B8D"/></svg>
        </div>
      </div>
    </section>
{map_block()}
    <!-- 3. Airline grid -->
    <section class="air-sec" id="airlines" aria-labelledby="air-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Airlines &amp; flight schools</p>
          <h2 id="air-title">Pilots we serve fly for.</h2>
        </header>
        <ul class="air-grid">{airline_cards()}
        </ul>
      </div>
      <p class="disclaimer">Blue Skies Financial Network is not affiliated with or endorsed by any airline or flight school.</p>
    </section>
{cta('../')}  </main>
'''
    + footer('../')
)

os.makedirs(os.path.join(ROOT, 'who-we-serve'), exist_ok=True)
with open(os.path.join(ROOT, 'who-we-serve', 'index.html'), 'w') as f:
    f.write(page)

FULL_PAGES = {'delta', 'united', 'american', 'southwest', 'fedex', 'alaska', 'breeze', 'skywest', 'atp'}  # airlines with a full page of their own (airline.py); the rest are placeholders
for slug, name, *_ in AIRLINES:
    if slug in FULL_PAGES:
        continue
    rel = '../../'
    title = f'Planning for {name} pilots'
    body = (
        head(rel, f'Planning for {name} Pilots | Blue Skies',
             f'{title}. Fee-only financial planning built for pilots at Blue Skies Financial Network.')
        + header(rel, current='wws')
        + f'''
  <main id="main">
    <section class="page-hero" aria-labelledby="page-title">
      <div class="wrap">
        <h1 id="page-title" class="hero-static">{escape(title)}</h1>
        <p class="hero-cta">The full page is on the way.</p>
        <div class="hero-cta">
          <a class="btn btn-light btn-lg btn-scribble" href="{rel}#book" data-book><span class="scribble">See if you're a fit. <span class="arrow" aria-hidden="true">&rarr;</span><svg class="scribble-line" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M3 9.55 C 50 7.92, 150 6.88, 197 7.05 C 198.8 7.26, 198.6 8.06, 196.6 8.25 C 150 9.48, 50 10.92, 3.4 10.75 C 1.6 10.44, 1.7 9.74, 3 9.55 Z"/></svg></span></a>
        </div>
        <a class="back hero-cta" href="{rel}who-we-serve/#airlines">Back to Who We Serve</a>
      </div>
    </section>
  </main>
'''
        + footer(rel)
    )
    os.makedirs(os.path.join(ROOT, 'airlines', slug), exist_ok=True)
    with open(os.path.join(ROOT, 'airlines', slug, 'index.html'), 'w') as f:
        f.write(body)

import site_meta  # noqa: E402  icons, link previews and search tags on every page

site_meta.apply(ROOT)
print('wrote who-we-serve and', len(AIRLINES), 'airline pages, and updated every page\'s head tags')
