"""Writes services/index.html (Our Services), pricing/index.html, business-owners/index.html and copilot/index.html.

Usage: python3 -I gen_services.py <site_root>
"""
import math
import os
import random
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402
from pricing import NOTE_ALT  # noqa: E402

ROOT = sys.argv[1]
REL = '../'

SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{}</svg>'
ICONS = {
    'wallet': '<path d="M4.5 8V6.8A2.3 2.3 0 0 1 6.8 4.5H16v3.5"/><rect x="4.5" y="8" width="15" height="11.5" rx="2.4"/><path d="M19.5 11.5h-3.2a2.2 2.2 0 0 0 0 4.4h3.2"/>',
    'shield': '<path d="M12 3.6l7 2.6v5.1c0 4.4-3 7.9-7 9.2-4-1.3-7-4.8-7-9.2V6.2z"/><path d="M8.9 12.1l2.2 2.2 4.1-4.2"/>',
    'tax': '<path d="M14 3.6H7.6a2 2 0 0 0-2 2v12.8a2 2 0 0 0 2 2h8.8a2 2 0 0 0 2-2V8z"/><path d="M14 3.6V8h4.4"/><path d="M9.6 16.4l4.8-4.8"/><circle cx="10" cy="12" r="0.6"/><circle cx="14" cy="16" r="0.6"/>',
    'horizon': '<path d="M3.5 17h17"/><path d="M7 17a5 5 0 0 1 10 0"/><path d="M12 6.4v2.3M5.4 9.4l1.6 1.6M18.6 9.4L17 11"/><path d="M7.5 20.2h9"/>',
    'medal': '<circle cx="12" cy="9.2" r="5.3"/><circle cx="12" cy="9.2" r="2.1"/><path d="M9 13.6l-1.2 6.8 4.2-2.3 4.2 2.3-1.2-6.8"/>',
    'home': '<path d="M4 10.6L12 4.2l8 6.4"/><path d="M6.2 9v10.6h11.6V9"/><path d="M12 17.2s-2.9-1.7-2.9-3.6a1.5 1.5 0 0 1 2.9-.7 1.5 1.5 0 0 1 2.9.7c0 1.9-2.9 3.6-2.9 3.6z"/>',
    'climb': '<path d="M4 17.5l5-5 3.5 3L20 8"/><path d="M15.5 8H20v4.5"/>',
    'grid': '<rect x="4.5" y="4.5" width="6" height="6" rx="1.4"/><rect x="13.5" y="4.5" width="6" height="6" rx="1.4"/><rect x="4.5" y="13.5" width="6" height="6" rx="1.4"/><rect x="13.5" y="13.5" width="6" height="6" rx="1.4"/>',
    'tag': '<path d="M3.8 12.6V5.3a1.5 1.5 0 0 1 1.5-1.5h7.3l7.6 7.6a1.5 1.5 0 0 1 0 2.1l-5.2 5.2a1.5 1.5 0 0 1-2.1 0z"/><circle cx="8.3" cy="8.3" r="1.3"/>',
    'chat': '<path d="M4.5 7a2.5 2.5 0 0 1 2.5-2.5h10A2.5 2.5 0 0 1 19.5 7v6a2.5 2.5 0 0 1-2.5 2.5h-5.6L7 19v-3.5A2.5 2.5 0 0 1 4.5 13z"/><path d="M8.5 9h7"/><path d="M8.5 12h4.5"/>',
    'pie': '<path d="M11 4.6A7.5 7.5 0 1 0 19.4 13H11z"/><path d="M14 3.6v6.4h6.4A6.4 6.4 0 0 0 14 3.6z"/>',
    'gem': '<path d="M7.4 4.8h9.2l3.4 4.7L12 19.6 4 9.5z"/><path d="M4 9.5h16"/><path d="M10 4.8L8.7 9.5 12 19.6l3.3-10.1L14 4.8"/>',
}


def icon(name):
    return SVG.format(ICONS[name])


# Sky to navy, like the wing mark, one step per checkpoint.
STEPS = ['#82CAFF', '#68B1E8', '#4E97D1', '#347EBB', '#1A64A4', '#004B8D']

CHECKPOINTS = [
    dict(slug='cash-flow', title='Cash Flow &amp; Income', icon='wallet',
         line='Make every pay bump count.',
         head='Know where every paycheck goes.',
         body=('Pilot pay is anything but steady: reserve and line months, seniority raises, upgrade pay, and profit '
               'sharing that lands once a year. We build a cash-flow plan that works with that rhythm, so each raise '
               'turns into savings instead of a bigger lifestyle.'),
         items=['A spending and savings plan built on your actual pay, not a generic budget',
                'An emergency fund sized for furloughs and medical groundings',
                'A plan for profit-sharing checks, upgrade raises and other jumps in pay',
                'Commuting, crash pad and training costs, planned for ahead of time']),
    dict(slug='debt-protection', title='Debt &amp; Protection', icon='shield',
         line='Pay down debt and protect your income.',
         head='Your license is your income. Protect it.',
         body=('Training loans, a first mortgage and car payments can pile up early in a flying career. We map out '
               'which debts to pay first and which can wait. We make sure you and your family are covered if you '
               'lose your medical, get hurt or worse. We don’t sell insurance, so our only job is to help you '
               'work out what you actually need, then connect you with an insurance professional if needed.'),
         items=['A payoff order for training loans and other debt',
                'Loss-of-license and long-term disability coverage, checked against what your airline already provides',
                'Life insurance needs for you and your family',
                'Gaps in home, auto and umbrella coverage']),
    dict(slug='investment', title='Investment Planning', icon='pie',
         line='Get every account working toward your goals.',
         head='Every account, flying the same heading.',
         body=('Most pilots end up with money in several places: an airline 401(k), plans left behind at past '
               'airlines, IRAs, brokerage accounts and savings for the kids. We look at all of it together, set an '
               'investment mix that fits your goals and timeline, and decide which investments belong in which '
               'accounts. That includes the accounts you manage yourself, like your 401(k) at work.'),
         items=['An investment mix for your goals and comfort with risk, rebalanced to stay on target',
                'Which investments belong in which accounts, so more stays with you after taxes',
                'A review of everything you own today, including 401(k)s left at past airlines',
                'Fund choices inside your airline 401(k)',
                'Planning for your kids: 529 plans, Trump accounts and other savings',
                ('Alternative investments, such as oil and gas, real estate, private equity and private credit', 'alt')]),
    dict(slug='tax', title='Tax Planning', icon='tax',
         line='Keep more of what you earn.',
         head='Taxes planned around how pilots really work.',
         body=('Few Americans have taxes as complicated as a pilot’s. You might live in one state and fly out of a '
               'base in another, and your income can jump with every year of seniority. We plan ahead through the '
               'year, so the moves that save you tax '
               'happen before December 31st, not at filing time.'),
         items=['Multi-state and commuting questions',
                'Pre-tax, Roth and after-tax contribution choices',
                'Timing for profit sharing, bonuses and large purchases',
                'Charitable giving, like donor-advised funds and bunching gifts/donations for a bigger deduction',
                'Working alongside your tax preparer, so nothing falls through the cracks']),
    dict(slug='retirement-benefits', title='Retirement &amp; Benefits', icon='horizon',
         line='Plan your last trip with confidence.',
         head='Your retirement date is already on the calendar.',
         body=('Airline flying comes with a mandatory retirement age, and many pilots want the option to step away '
               'sooner. We plan back from your date and make the most of your airline’s benefits along the '
               'way: company contributions, profit sharing, stock plans and health accounts. Then we help you turn '
               'your savings into a paycheck that lasts.'),
         items=['401(k) contributions, including what your airline puts in for you',
                'Pension and cash balance plans, where your airline offers one',
                'Open enrollment, health savings accounts and employee stock plans',
                'What changes when you upgrade, change bases or switch airlines',
                'Early retirement and income to bridge the gap until other income starts',
                'When to start Social Security and how to draw down your savings']),
    dict(slug='estate', title='Estate &amp; Legacy', icon='home',
         line='Take care of the people who count on you.',
         head='Leave things in order for the people you love.',
         body=('A will, the right beneficiaries and a few key documents keep your family from guessing at a hard '
               'time. We help you get them in place, work alongside your estate attorney, and plan how you want to '
               'give to family and the causes you care about.'),
         items=['Beneficiaries on every account and policy',
                'Giving to family and charities, during your life and after',
                'Wills, powers of attorney, healthcare directives and guardians for your children',
                'Trust planning to reduce taxes and reach your goals']),
]


def checkpoints_block():
    cards, details = [], []
    for i, cp in enumerate(CHECKPOINTS):
        n = f'{i + 1:02d}'
        cards.append(f'''
            <div class="cp-item reveal" style="--c:{STEPS[i]};--d:{i * 0.06:.2f}s">
              <button class="cp-card" type="button" id="cp-card-{i}" aria-expanded="false" aria-controls="cp-panel" data-cp="{i}">
                <span class="cp-top"><span class="cp-icon">{icon(cp['icon'])}</span><span class="cp-num" aria-hidden="true">{n}</span></span>
                <span class="cp-title">{cp['title']}</span>
                <span class="cp-line">{escape(cp['line'])}</span>
                <span class="cp-more" aria-hidden="true"><span class="when-closed">Learn more <span class="arrow">&rarr;</span></span><span class="when-open">Close <span class="arrow">&times;</span></span></span>
              </button>
            </div>''')
        nxt = CHECKPOINTS[(i + 1) % len(CHECKPOINTS)]
        items, note = '', ''
        for t in cp['items']:
            if isinstance(t, tuple):
                items += f'<li>{escape(t[0])}<span class="cp-fn" aria-hidden="true">*</span></li>'
                note = f'\n                <p class="cp-d-note"><span aria-hidden="true">*</span> {NOTE_ALT}</p>'
            else:
                items += f'<li>{escape(t)}</li>'
        details.append(f'''
              <div class="cp-detail" id="cp-{cp['slug']}" data-cp-detail="{i}">
                <p class="cp-d-num">{n} &middot; {cp['title']}</p>
                <h3 class="cp-d-head" id="cp-head-{i}" tabindex="-1">{escape(cp['head'])}</h3>
                <p class="cp-d-body">{escape(cp['body'])}</p>
                <h4 class="cp-d-sub">What we cover</h4>
                <ul class="cp-list">{items}</ul>{note}
                <div class="cp-d-foot">
                  <button class="btn btn-small cp-next" type="button" data-cp-go="{(i + 1) % len(CHECKPOINTS)}">Next: {nxt['title']} <span class="arrow" aria-hidden="true">&rarr;</span></button>
                </div>
              </div>''')
    return f'''
    <!-- 2. Financial planning checkpoints -->
    <section class="cp-sec" id="planning" aria-labelledby="cp-title">
      <div class="wrap cp-layout">
        <header class="cp-intro reveal">
          {WING}
          <p class="eyebrow">Financial planning</p>
          <h2 id="cp-title">Financial Planning Checkpoints</h2>
          <p class="cp-lede">Six areas we work through together, like a preflight checklist for your money. We cover each one when we build your plan, then come back to them as your career moves.</p>
          <figure class="cp-photo"><picture><source srcset="{REL}assets/img/planning-call.webp" type="image/webp"><img src="{REL}assets/img/planning-call.jpg" alt="A couple at their kitchen table on a video call with their financial planner, a pilot&rsquo;s jacket over the chair." width="1200" height="800" loading="lazy"></picture></figure>
          <p class="cp-hint">Choose a checkpoint to see what it covers.</p>
        </header>
        <div class="cp-main">
        <div class="cp-grid" data-checkpoints>{"".join(cards)}
            <div class="cp-panel" id="cp-panel" role="region" aria-label="Checkpoint details" data-cp-panel>
              <button class="cp-close" type="button" data-cp-close><span class="sr-only">Close details</span><span aria-hidden="true">&times;</span></button>{"".join(details)}
            </div>
        </div>
        <div class="cp-copilot reveal">
          <span class="cp-copilot-ic">{icon('pie')}</span>
          <div class="cp-copilot-body">
            <p class="cp-copilot-tag">Included in every plan</p>
            <h3 class="cp-copilot-head">Copilot Money, on us.</h3>
            <p class="cp-copilot-text">A budgeting app that tracks your spending day to day, so your plan runs on real numbers.</p>
          </div>
          <a class="btn btn-outline btn-small cp-copilot-btn" href="{REL}copilot/">Learn more<span class="sr-only"> about Copilot Money</span> <span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
        <div class="cp-foot reveal">
          <p>Wondering what it costs?</p>
          <a class="btn" href="{REL}pricing/">See pricing <span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
        </div>
      </div>
    </section>
'''


def growth_paths():
    """Illustrative chart paths: a smooth climb (the plan) and a bumpy line around it (day-to-day moves)."""
    W, H, x0, x1 = 520, 250, 24, 496
    def trend(t):
        return 222 - 180 * (math.exp(1.25 * t) - 1) / (math.exp(1.25) - 1)
    rnd = random.Random(7)
    pts, dev = [], 0.0
    N = 64
    for k in range(N + 1):
        t = k / N
        dev = dev * 0.72 + rnd.gauss(0, 11)
        if k in (0, N):
            dev = 0.0
        pts.append((x0 + (x1 - x0) * t, trend(t) + dev * (0.35 + 0.65 * math.sin(math.pi * t) ** 0.5)))
    noise = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    smooth = 'M' + 'L'.join(f'{x0 + (x1 - x0) * k / 80:.1f} {trend(k / 80):.1f}' for k in range(81))
    grid = ''.join(f'M{x0} {y}H{x1}' for y in (60, 115, 170, 225))
    return W, H, noise, smooth, grid, (x1, trend(1))


def investing_block():
    W, H, noise, smooth, grid, end = growth_paths()
    points = [
        ('climb', '#82CAFF', 'Long-term.', 'We invest for decades, not days.'),
        ('grid', '#2B75B3', 'Diversified.', 'Thousands of companies across the U.S. and around the world, instead of a handful of bets.'),
        ('tag', '#004B8D', 'Low-cost.', 'We favor low-cost funds, because every dollar paid in fees is a dollar that isn’t working for you.'),
    ]
    pts = ''.join(f'<li><span class="inv-icon" style="--c:{c}">{icon(ic)}</span><p><strong>{t}</strong> {escape(d)}</p></li>'
                  for ic, c, t, d in points)
    return f'''
    <!-- 3. Investment management -->
    <section class="inv-sec" id="investing" aria-labelledby="inv-title">
      <div class="wrap inv-grid">
        <div class="inv-text reveal">
          {WING}
          <p class="eyebrow">Investment management</p>
          <h2 id="inv-title">Long-term investing, handled for you.</h2>
          <p class="inv-lede">We manage your investment accounts so you can focus on flying. Your accounts stay in your name at an independent custodian, and we take care of the rest: building the portfolio, rebalancing it, and keeping it in step with your plan.</p>
          <ul class="inv-points">{pts}</ul>
          <p class="inv-note">We are not day traders or stock pickers. We don&rsquo;t chase headlines or try to time the market. We build a portfolio around your goals and stay the course.</p>
          <a class="btn" href="{REL}pricing/#investment-fees">See pricing <span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
        <div class="inv-side">
        <figure class="inv-photo reveal" style="--d:0.12s"><picture><source srcset="{REL}assets/img/retired-fence.webp" type="image/webp"><img src="{REL}assets/img/retired-fence.jpg" alt="A retired pilot by the airport fence at sunset with a grandchild on their shoulders, watching a jet take off." width="1200" height="960" loading="lazy"></picture></figure>
        <figure class="inv-chart reveal" style="--d:0.2s">
          <p class="inv-chart-title" aria-hidden="true">Short-term bumps, long-term plan.</p>
          <svg class="inv-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Illustration: a bumpy line of day-to-day market moves around a smooth, steadily climbing line for a long-term plan.">
            <path class="inv-gridlines" d="{grid}"/>
            <path class="inv-noise" pathLength="1" d="{noise}"/>
            <path class="inv-plan" pathLength="1" d="{smooth}"/>
            <circle class="inv-dot" cx="{end[0]:.1f}" cy="{end[1]:.1f}" r="7"/>
          </svg>
          <figcaption>
            <span class="inv-legend"><span><i class="sw sw-noise" aria-hidden="true"></i>Day-to-day market moves</span><span><i class="sw" aria-hidden="true"></i>Your long-term plan</span></span>
            <span class="inv-caption">Illustration only, not actual or projected returns.</span>
          </figcaption>
        </figure>
        </div>
      </div>
    </section>
'''


def business_strip():
    return f'''
    <!-- 4. Business owners: a pointer to their own page -->
    <section class="biz-strip-sec" aria-labelledby="biz-strip-title">
      <div class="wrap">
        <div class="biz-strip reveal">
          <div class="biz-strip-text">
            <p class="eyebrow">For business owners</p>
            <h2 id="biz-strip-title">Need a retirement plan for your business?</h2>
            <p>We help any business owner start and run a company retirement plan, and we plan for pilots with a business on the side.</p>
          </div>
          <a class="btn" href="{REL}business-owners/">See how we help <span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
      </div>
    </section>
'''


BAR = '''
    <nav class="svc-bar" aria-label="On this page" data-svc-bar>
      <div class="svc-bar-inner">
        <a class="svc-link" href="#planning" data-spy="planning"><span class="lg">Financial Planning</span><span class="sm">Planning</span></a>
        <a class="svc-link" href="#investing" data-spy="investing"><span class="lg">Investment Management</span><span class="sm">Investing</span></a>
      </div>
    </nav>
'''

page = (
    head(REL, 'Our Services | Blue Skies',
         'Fee-only financial planning and investment management, built around how pilots earn, fly and retire.')
    + header(REL, current='services', page='services/')
    + f'''
  <main id="main">
    <!-- 1. Landing and sticky bar -->
    <section class="page-hero svc-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Our services</p>
        <h1 id="page-title">From first paycheck to final flight.</h1>
        <p class="svc-intro">Fee-only financial planning and investment management, built around how pilots earn, fly and retire.</p>
      </div>
    </section>
    <div class="svc-body">
{BAR}{checkpoints_block()}{investing_block()}    </div>
{business_strip()}{cta(REL)}  </main>
'''
    + footer(REL)
)

os.makedirs(os.path.join(ROOT, 'services'), exist_ok=True)
with open(os.path.join(ROOT, 'services', 'index.html'), 'w') as f:
    f.write(page)

from pricing import pricing_page  # noqa: E402

os.makedirs(os.path.join(ROOT, 'pricing'), exist_ok=True)
with open(os.path.join(ROOT, 'pricing', 'index.html'), 'w') as f:
    f.write(pricing_page(REL, ICONS, STEPS, CHECKPOINTS, icon))
# business-owners/ is written by gen_biz.py.

# The Blue Skies Copilot Money Program (linked from the pricing table's "Learn more" and the Services menu).
from copilot import copilot_page  # noqa: E402
copilot_page = copilot_page(REL)
os.makedirs(os.path.join(ROOT, 'copilot'), exist_ok=True)
with open(os.path.join(ROOT, 'copilot', 'index.html'), 'w') as f:
    f.write(copilot_page)
# Page not found. Served for any missing address, so every link starts at the site root ('/').
nf = (
    head('/', 'Page Not Found | Blue Skies', 'This page is off the flight plan.')
    + header('/')
    + """
  <main id="main">
    <section class="page-hero svc-hero nf-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Error 404</p>
        <h1 id="page-title">This page is off the flight plan.</h1>
        <p class="svc-intro">The link may be old, or the page may have moved. Here are a few good places to pick up your route.</p>
        <div class="nf-links">
          <a class="btn btn-light" href="/">Back to home <span class="arrow" aria-hidden="true">&rarr;</span></a>
          <span class="nf-more">
            <a class="nf-link" href="/services/">Our services</a>
            <a class="nf-link" href="/pricing/">Pricing</a>
            <a class="nf-link" href="/who-we-serve/">Who we serve</a>
          </span>
        </div>
      </div>
    </section>
  </main>
"""
    + footer('/')
)
with open(os.path.join(ROOT, '404.html'), 'w') as f:
    f.write(nf)

import site_meta  # noqa: E402  icons, link previews and search tags on every page

site_meta.apply(ROOT)
print('wrote services, pricing, copilot and 404, and updated every page\'s head tags')
