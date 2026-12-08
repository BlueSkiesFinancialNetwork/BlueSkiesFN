"""The shared layout of a full airline page (airlines/<slug>/): gen_delta.py, gen_united.py, ... supply the words.

Sections: hero, at a glance (4 facts), where you are (photo + asks), the airline plan (9 cards), your seat
(First Officer and Captain cards), FAQ, the shared call to action. The other airlines are placeholders (gen_wws.py).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402
from copilot import SVG, ICONS as CM_ICONS, SCRIBBLE  # noqa: E402
import pricing as P  # noqa: E402

REL = '../../'
AS_OF = 'December 2026'
ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'
FIT = (f'<a class="btn btn-light btn-lg btn-scribble" href="#book" data-book><span class="scribble">'
       f'See if you\'re a fit. {ARROW}{SCRIBBLE}</span></a>')

ICONS = dict(CM_ICONS)
ICONS.update({  # the same drawings as the seat pages (gen_seats.py)
    'coins': '<ellipse cx="12" cy="6.5" rx="6.5" ry="2.6"/><path d="M5.5 6.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/><path d="M5.5 11.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/>',
    'horizon': '<path d="M3.5 17h17"/><path d="M7 17a5 5 0 0 1 10 0"/><path d="M12 6.4v2.3M5.4 9.4l1.6 1.6M18.6 9.4L17 11"/><path d="M7.5 20.2h9"/>',
    'clock': '<circle cx="12" cy="12" r="8.2"/><path d="M12 7.4V12l3.2 2"/>',
    'medical': '<path d="M12 19.6s-7.4-4.4-7.4-9.6A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.4 2.4c0 5.2-7.4 9.6-7.4 9.6z"/><path d="M7.4 12.4h2.4l1.4-2.4 1.8 4 1.2-1.6h2.4"/>',
})

# Photos the "where you are" block can use, with their real sizes (the slot crops them to 4:5).
PHOTOS = {'case-fo': (1400, 930), 'case-captain': (1400, 930), 'case-cadet': (1400, 930),
          'tile-cadet': (900, 1206), 'tile-fo': (900, 1206), 'tile-captain': (900, 1206),
          # one photo per airline page, cropped to 4:5 for this slot
          'crew-walk': (1120, 1400), 'gate-dawn': (1120, 1400), 'walkaround': (1120, 1400),
          'cockpit-night': (1120, 1400), 'takeoff-roll': (1120, 1400), 'approach-mountains': (1120, 1400)}

# The seats a pilot moves through; text from the seat pages (gen_seats.py). Airline pages show fo and captain.
SEATS = {'cadet': ('cadet/', 'tile-cadet', 'cadet', 'Cadets', 'Training debt and building hours.', 'Cadet'),
         'fo': ('first-officer/', 'tile-fo', 'fo', 'First Officers', 'Your pay just jumped. Now what?', 'First Officer'),
         'captain': ('captain/', 'tile-captain', 'captain', 'Captains', 'Peak earnings, bigger decisions.', 'Captain')}
TIER = {t['key']: t for t in P.TIERS}


def ic(name):
    return SVG.format(ICONS[name])


def picture(name, alt, w, h):
    return (f'<picture><source srcset="{REL}assets/img/{name}.webp" type="image/webp">'
            f'<img src="{REL}assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>')


def seat_card(path, photo, key, plural, h, name, i):
    return f'''
          <a class="sp-seatcard reveal" style="--d:{i * 0.1:.1f}s" href="{REL}{path}">
            {picture(photo, '', 900, 1206)}
            <span class="sp-seatcard-body">
              <span class="sp-seatcard-tag">{P.tier_wing(TIER[key]['bars'])}{plural}</span>
              <span class="sp-seatcard-h">{h}</span>
              <span class="sp-seatcard-link">{name} planning {ARROW}</span>
            </span>
          </a>'''


def page(a):
    """a: dict with slug, short (Delta), legal (Delta Air Lines), desc, intro, needs, glance, photo, alt,
    where_h2, where (paragraphs), asks, focus, faq; optional changes (how benefits change, after "can change").
    A page that isn't for an airline's pilots (ATP) can also replace: title, eyebrow, h1, needs_what, glance_label,
    plan_eyebrow, plan_h2, plan_lede, note, seats (keys of SEATS), seats_h2, faq_h2."""
    assert len(a['glance']) == 4 and len(a['focus']) % 3 == 0  # a full row of facts, a full 3-column grid
    s, short, legal = a['slug'], a['short'], a['legal']
    glance = ''.join(f'<li class="reveal" style="--d:{k * 0.08:.2f}s"><span class="al-num">{n}</span><p>{t}</p></li>'
                     for k, (n, t) in enumerate(a['glance']))
    asks = ''.join(f'<li>&ldquo;{q}&rdquo;</li>' for q in a['asks'])
    focus = ''.join(f'<li class="sp-fcard reveal" style="--d:{(k % 3) * 0.1:.1f}s"><span class="cm-ic">{ic(i)}</span>'
                    f'<h3>{t}</h3><p>{d}</p></li>' for k, (i, t, d) in enumerate(a['focus']))
    seats = ''.join(seat_card(*SEATS[x], k) for k, x in enumerate(a.get('seats', ['fo', 'captain'])))
    note = a.get('note', f'Benefit details are a general summary as of {AS_OF} and can change '
                         f"{a.get('changes', 'with each pilot contract')}. Your plan documents are the final word. "
                         f'Blue Skies Financial Network isn&rsquo;t affiliated with or endorsed by {legal}.')
    faq = ''.join(f'''
          <details class="faq-item" name="faq">
            <summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{ans}</p></div>
          </details>''' for q, ans in a['faq'])
    where = '\n          '.join(f'<p>{p}</p>' for p in a['where'])
    w, h = PHOTOS[a['photo']]
    return (
        head(REL, a.get('title', f'Planning for {legal} Pilots | Blue Skies'), a['desc'])
        + header(REL, current='wws')
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero sp-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">{a.get('eyebrow', f'For {short} pilots')}</p>
        <h1 id="page-title">{a.get('h1', f'Your {short} benefits, working as one plan.')}</h1>
        <p class="svc-intro">{a['intro']}</p>
        <div class="hero-cta cm-hero-cta">
          {FIT}
          <a class="cm-hero-link" href="#{s}-plan">See how we help</a>
        </div>
      </div>
    </section>

    <!-- 2. At a glance -->
    <!-- NEEDS TREVOR: confirm the {short} facts on this page against {a.get('needs_what', 'the current pilot contract and plan documents')}
         ({AS_OF}). {a['needs']} -->
    <section class="al-glance" aria-label="{a.get('glance_label', f'{short} at a glance')}">
      <div class="wrap">
        <ul class="al-facts">{glance}</ul>
      </div>
    </section>

    <!-- 3. Where you are -->
    <section class="sp-where" aria-labelledby="sp-where-title">
      <div class="wrap sp-where-grid">
        <figure class="sp-photo reveal">{picture(a['photo'], a['alt'], w, h)}</figure>
        <div class="sp-where-copy reveal" style="--d:0.1s">
          {WING}
          <p class="eyebrow">Where you are</p>
          <h2 id="sp-where-title">{a['where_h2']}</h2>
          {where}
          <div class="sp-asks">
            <p class="sp-asks-head">Sound familiar?</p>
            <ul>{asks}</ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. What we plan for {short} pilots -->
    <section class="sp-focus" id="{s}-plan" aria-labelledby="sp-focus-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">{a.get('plan_eyebrow', f'Your {short} plan')}</p>
          <h2 id="sp-focus-title">{a.get('plan_h2', f'Every {short} benefit, in one plan.')}</h2>
          <p class="cm-lede">{a.get('plan_lede', f'These are the pieces we put together for {short} pilots, on top of everything in your financial plan.')}</p>
        </header>
        <ul class="sp-fgrid">{focus}</ul>
        <p class="sp-note al-note">{note}</p>
      </div>
    </section>

    <!-- 5. Your seat -->
    <section class="sp-next" aria-labelledby="sp-next-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Your seat</p>
          <h2 id="sp-next-title">{a.get('seats_h2', 'From new hire to senior captain.')}</h2>
        </header>
        <div class="sp-seatcards sp-seatcards-2">{seats}
        </div>
        <p class="sp-more reveal"><a href="{REL}who-we-serve/">See everyone we serve {ARROW}</a></p>
      </div>
    </section>

    <!-- 6. FAQ -->
    <section class="faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">FAQ</p>
          <h2 id="faq-title">{a.get('faq_h2', f'Questions {short} pilots ask.')}</h2>
        </header>
        <div class="reveal">
          <div class="faq-list" data-faq>{faq}
          </div>
        </div>
      </div>
    </section>
{cta(REL)}  </main>
'''
        + footer(REL))


def build(root, a):
    path = f"airlines/{a['slug']}/"
    os.makedirs(os.path.join(root, path), exist_ok=True)
    with open(os.path.join(root, path, 'index.html'), 'w') as f:
        f.write(page(a))
    print('wrote', path)
    import site_meta
    site_meta.apply(root)
