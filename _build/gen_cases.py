"""Write the three case story pages (Cadet, First Officer, Captain) from Trevor's drafts.

usage: python3 -I gen_cases.py <site_root>

The stories are Trevor's words. Two small edits keep each draft consistent with its own profile (see CASES):
Megan's job is at Breeze (the draft said "a regional airline"), and she has already bought her home (the draft
listed "how to save for a home"). The one-page plan and projections come later: each page holds a marked spot.
"""
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402
from copilot import SCRIBBLE  # noqa: E402
import pricing as P  # noqa: E402

ROOT = sys.argv[1]
REL = '../../'
ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'
FIT = (f'<a class="btn btn-light btn-lg btn-scribble" href="{REL}#book" data-book><span class="scribble">'
       f'See if you\'re a fit. {ARROW}{SCRIBBLE}</span></a>')
TIER = {t['key']: t for t in P.TIERS}

from cases_data import CASES  # noqa: E402

for c in CASES:
    assert c['key'] in TIER


def picture(name, alt, w, h, style=''):
    st = f' style="object-position: {style}"' if style else ''
    return (f'<picture><source srcset="{REL}assets/img/{name}.webp" type="image/webp">'
            f'<img src="{REL}assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"{st}></picture>')


def profile(c):
    t = TIER[c['key']]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in c['facts'])
    return f'''
    <section class="sp-seat cs-profile" aria-labelledby="cs-profile-title">
      <div class="wrap">
        <article class="sp-pass reveal">
          <div class="sp-pass-main">
            <div class="sp-pass-name">{P.tier_wing(t['bars'])}<h2 id="cs-profile-title">{c['name']}</h2></div>
            <p class="sp-pass-for">{c['career']}</p>
            <dl class="sp-pass-facts cs-facts">{dl}</dl>
          </div>
          <div class="sp-pass-stub">
            <p class="sp-pass-label">Plan</p>
            <p class="cs-stub-plan">{t['name']}</p>
            <p class="sp-pass-annual">From ${t['monthly']}/mo</p>
            <a class="btn btn-light btn-small" href="{REL}{c['seat_path']}">See the {t['name']} plan {ARROW}</a>
          </div>
        </article>
      </div>
    </section>
'''


def story(c):
    paras = ''.join(f'<p>{p}</p>' for p in c['story'])
    return f'''
    <section class="sp-where cs-story" aria-labelledby="cs-story-title">
      <div class="wrap sp-where-grid">
        <figure class="sp-photo reveal">{picture(c['photo'], c['photo_alt'], 1400, 930, c['pos'])}</figure>
        <div class="sp-where-copy reveal" style="--d:0.1s">
          {WING}
          <p class="eyebrow">{c['first']}&rsquo;s story</p>
          <h2 id="cs-story-title">{c['story_h']}</h2>
          {paras}
          <div class="sp-asks cs-wants">
            <p class="sp-asks-head">What {c['first']} wants</p>
            <p class="cs-wants-p">{c['wants']}</p>
          </div>
        </div>
      </div>
    </section>
'''


def plan(c):
    t = TIER[c['key']]
    return f'''
    <section class="cs-plan" aria-labelledby="cs-plan-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">The plan</p>
          <h2 id="cs-plan-title">{c['first']}&rsquo;s One-Page Financial Flight Plan.</h2>
        </header>
        <!-- NEEDS TREVOR: {c['first']}'s sample one-page plan and projections. Compliance to review before they go up:
             projections for a hypothetical client need the right disclosures. -->
        <div class="cs-plan-card reveal">
          <p class="cs-plan-soon">Coming soon</p>
          <p class="cs-plan-text">A sample one-page plan for {c['first']}, with projections, is on the way.</p>
          <a class="cs-plan-link" href="{REL}{c['seat_path']}">In the meantime, see what the {t['name']} plan covers {ARROW}</a>
        </div>
        <!-- NEEDS TREVOR: compliance to approve this note. -->
        <p class="cs-note reveal">{c['first']} is a hypothetical client, created to show the questions we plan for at
          this stage of a pilot&rsquo;s career. {c['first']} is not a real client, and this is not a testimonial or a
          promise of results. Your situation and your plan will be your own.</p>
      </div>
    </section>
'''


def more(c):
    cards = []
    for k, o in enumerate(x for x in CASES if x is not c):
        cards.append(f'''
          <article class="case-card reveal" style="--d:{k * 0.1:.1f}s">
            {picture(o['photo'], '', 1400, 930, o['pos'])}
            <div class="case-body">
              <p class="case-label">Illustrative example</p>
              <h3>{o['first']}&rsquo;s Story: <span class="case-seat">{o['seat']}</span></h3>
              <p class="cs-more-p">Meet {o['first']}. {o['intro']}</p>
              <a class="btn btn-light btn-small" href="{REL}{o['path']}">Read {o['first']}&rsquo;s story {ARROW}</a>
            </div>
          </article>''')
    return f'''
    <section class="sp-next cs-more-sec" aria-labelledby="cs-more-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Case stories</p>
          <h2 id="cs-more-title">More pilots, more stages.</h2>
        </header>
        <div class="case-grid cs-more">{''.join(cards)}
        </div>
      </div>
    </section>
'''


def page(c):
    t = TIER[c['key']]
    title = f'{c["first"]}’s Story: {c["seat"]} | Blue Skies'
    desc = f'Meet {c["first"]}. {c["intro"]} An illustrative example from Blue Skies Financial Network.'
    return (
        head(REL, title, desc.replace('&rsquo;', '’'))
        + header(REL, current='about', page=c['path'])
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero sp-hero cs-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">{c['first']}&#39;s Story: {c['seat'].replace(' ', '&nbsp;')}</p>
        <h1 id="page-title">Meet {c['first']}.</h1>
        <p class="svc-intro">{c['intro']}</p>
        <div class="cs-tag"><span class="case-label">Illustrative example</span></div>
        <div class="hero-cta cm-hero-cta">
          {FIT}
          <a class="cm-hero-link" href="{REL}{c['seat_path']}">See the {t['name']} plan</a>
        </div>
      </div>
    </section>

    <!-- 2. Profile -->
{profile(c)}
    <!-- 3. Story -->
{story(c)}
    <!-- 4. The plan (coming) -->
{plan(c)}
    <!-- 5. Other case stories -->
{more(c)}
{cta(REL)}  </main>
'''
        + footer(REL))


for _c in CASES:
    os.makedirs(os.path.join(ROOT, _c['path']), exist_ok=True)
    with open(os.path.join(ROOT, _c['path'], 'index.html'), 'w') as f:
        f.write(page(_c))
    print('wrote', _c['path'])

import site_meta  # noqa: E402

site_meta.apply(ROOT)
