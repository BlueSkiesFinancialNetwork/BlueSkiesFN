"""The Free Reviews page (free-reviews/): one free 30-minute review for each seat, and a box to book them.

usage: python3 -I gen_reviews.py <site_root>

The page people reach from the one shared QR code (crew rooms, business cards, events): they pick their seat here.
Each review answers one question on one page; the plan covers the rest. Booking links are REVIEW_CALENDLY in
common.py. Copy stays inside what the seat pages and Pricing already say, and asks only for ballpark figures.
"""
import os
import sys
from html import escape
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, EMAIL, REVIEW_CALENDLY, BOOK_CLOCK, BOOK_TAG  # noqa: E402
from copilot import SVG, ICONS  # noqa: E402
import pricing as P  # noqa: E402

ROOT = sys.argv[1]
REL = '../'
PATH = 'free-reviews/'

CHECK = '<svg class="ck" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.6 6.3l2.2 2.2 4.6-4.9"/></svg>'
ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'
PAGE_IC = SVG.format('<path d="M14 3.6H7.6a2 2 0 0 0-2 2v12.8a2 2 0 0 0 2 2h8.8a2 2 0 0 0 2-2V8z"/><path d="M14 3.6V8h4.4"/>'
                     '<path d="M9 12.4h6M9 15.6h4"/>')
BARS = {t['key']: t['bars'] for t in P.TIERS}

# Seat order: Cadet, First Officer, Captain, the way a career climbs (Trevor's call). The first is the open tab.
REVIEWS = [
    dict(key='cadet', anchor='cadet', seat='Cadet', plural='Cadets', path='cadet/', photo='tile-cadet',
         name='Flight Training Loan Review', q='How do I pay off my training loans and still save?',
         look=['Every loan: what you owe, the interest rate and when payments start',
               'What payments look like on instructor pay, then at the regionals',
               'Whether refinancing could lower your rate, and when it makes sense',
               'How to split each extra dollar between your loans and savings'],
         get='A one-page payoff plan, with a target date for every loan.',
         desc='I&rsquo;ll look at every loan and the pay ahead of you, build a payoff plan on one page and walk you '
              'through it.'),
    dict(key='fo', anchor='first-officer', seat='First Officer', plural='First Officers', path='first-officer/',
         photo='tile-fo', name='Benefits Review', q='Am I using everything my airline gives me?',
         look=['Your 401(k): how much to put in, and Roth or pre-tax',
               'What your airline adds, and where profit-sharing checks should go',
               'Disability and loss-of-license coverage, in case you lose your medical',
               'Your health plan, HSA and life insurance choices'],
         get='A one-page summary of your benefits: what to keep, what to change and what&rsquo;s missing.',
         desc='I&rsquo;ll look at your 401(k), your coverage and the rest of your benefits, put it on one page and '
              'walk you through it.'),
    dict(key='captain', anchor='captain', seat='Captain', plural='Captains', path='captain/', photo='tile-captain',
         name='Retirement at 65 Check', q='Am I on track to retire at 65?',
         look=['Your 401(k), your airline&rsquo;s other retirement plans and your savings outside them',
               'What you&rsquo;re on track to have at 65, next to what you&rsquo;ll need',
               'How your investments are spread out, and what they cost you in fees',
               'Taxes now, and which accounts to draw from first after 65'],
         get='A one-page check of where you stand for 65, and the gaps to close.',
         desc='I&rsquo;ll look at your savings, investments and taxes against your retirement date, put it on one '
              'page and walk you through it.'),
]
assert set(REVIEW_CALENDLY) == {r['key'] for r in REVIEWS}


def ic(name):
    return SVG.format(ICONS[name])


def picture(name, w, h, cls):
    return (f'<picture><source srcset="{REL}assets/img/{name}.webp" type="image/webp">'
            f'<img class="{cls}" src="{REL}assets/img/{name}.jpg" alt="" width="{w}" height="{h}" loading="lazy"></picture>')


def card(r, i):
    look = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in r['look'])
    return f'''
          <article class="rv-card reveal" style="--d:{i * 0.1:.1f}s" id="{r['anchor']}" aria-labelledby="rv-h-{r['key']}">
            {picture(r['photo'], 900, 1206, 'rv-photo')}
            <div class="rv-body">
              <p class="rv-tag">{P.tier_wing(BARS[r['key']])}{r['plural']}</p>
              <h3 id="rv-h-{r['key']}">{r['name']}</h3>
              <p class="rv-q">&ldquo;{r['q']}&rdquo;</p>
              <p class="rv-label">What we look at</p>
              <ul class="rv-list">{look}</ul>
              <p class="rv-get"><span class="rv-get-ic">{PAGE_IC}</span><span><strong>You get:</strong> {r['get']}</span></p>
              <ul class="book-meta rv-meta"><li>{BOOK_CLOCK}30 minutes</li><li>{BOOK_TAG}Free</li></ul>
              <a class="btn rv-btn" href="#book" data-book data-review="{r['key']}">Book this review<span class="sr-only">: {r['name']}</span> {ARROW}</a>
              <a class="rv-more" href="{REL}{r['path']}">{r['seat']} planning {ARROW}</a>
            </div>
          </article>'''


def booking():
    """Like the booking box at the bottom of every page (common.cta), with a tab for each review."""
    tabs = ''.join(
        f'<button class="rv-tab" type="button" role="tab" id="rv-tab-{r["key"]}" aria-controls="rv-panel-{r["key"]}" '
        f'aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=\"-1\""} data-rv-tab="{r["key"]}">'
        f'<span class="rv-tab-seat">{r["seat"]}</span><span class="rv-tab-name">{r["name"]}</span></button>'
        for i, r in enumerate(REVIEWS))
    panels = ''.join(f'''
          <div class="rv-panel" role="tabpanel" id="rv-panel-{r['key']}" aria-labelledby="rv-tab-{r['key']}" data-rv-panel="{r['key']}">
            <div class="book">
              <div class="book-info">
                <picture><source srcset="{REL}assets/img/trevor-avatar.webp" type="image/webp"><img class="book-avatar" src="{REL}assets/img/trevor-avatar.jpg" alt="" width="72" height="72" loading="lazy"></picture>
                <p class="book-host">Trevor &middot; Blue Skies Financial Network</p>
                <h3 class="book-title">Free {r['name']}</h3>
                <ul class="book-meta">
                  <li>{BOOK_CLOCK}30 minutes</li>
                  <li>{BOOK_TAG}Free, no obligation</li>
                </ul>
                <p class="book-desc"><strong class="rv-desc-q">{r['q']}</strong> {r['desc']}</p>
              </div>
              <div class="book-slot" data-book-slot data-calendly="{escape(REVIEW_CALENDLY[r['key']])}" data-book-title="Book your free {r['name']}" data-book-goal="Free review booked" data-book-review="{r['seat']}">
                <div class="book-cal" aria-hidden="true"></div>
                <div class="book-soon">
                  <p class="book-soon-h">Online booking opens soon</p>
                  <p>Until then, <a href="mailto:{EMAIL}?subject={quote('Free ' + r['name'])}">email {EMAIL}</a> and we&rsquo;ll set up your {r['name']}.</p>
                </div>
              </div>
            </div>
          </div>''' for r in REVIEWS)
    return f'''
    <!-- 5. Book a review -->
    <section class="cta rv-book" id="book" aria-labelledby="cta-title">
      <div class="cta-clouds" aria-hidden="true"><span></span><span></span></div>
      <div class="wrap">
        <div class="reveal">
          <img class="cta-logo" src="{REL}assets/brand/logo-white.svg" alt="Blue Skies Financial Network" width="260" height="60" loading="lazy">
          <h2 id="cta-title">Book your free review.</h2>
          <p>Pick your review, then pick a time.</p>
        </div>
        <div class="rv-booking reveal" style="--d:0.1s">
          <div class="rv-tabs" role="tablist" aria-label="Pick your review" data-rv-tabs>{tabs}</div>{panels}
        </div>
        <p class="rv-alt">Just want to talk first? <a href="{REL}#book" data-book>Book a free 30-minute mutual fit call</a>.</p>
      </div>
    </section>
'''


STEPS = [('Book a time.', 'Pick a time that fits your schedule, then answer a few quick questions. Ballpark numbers are fine.'),
         ('We put it on one page.', 'Before the call, Trevor puts your numbers on one page, built around your review.'),
         ('We walk you through it.', '30 minutes, by video or in person near Springville, Utah. You keep the page, '
          'whatever you decide.')]

FAQ = [
    ('Is it really free?',
     'Yes. There&rsquo;s no cost and no obligation. If a plan looks like a good fit, we&rsquo;ll tell you what it '
     'would cost, and the choice is yours.'),
    ('Is a review the same as a financial plan?',
     'No. Each review looks at one part of your money. A plan brings it all together, from taxes and insurance to '
     'investing and retirement, and keeps it up to date as your career moves. '
     '<a href="{rel}pricing/">See plans and pricing</a>.'),
    ('What do I need to share?',
     'Only ballpark numbers, in a few questions when you book. Please don&rsquo;t email account numbers or '
     'statements. If we need more detail, we&rsquo;ll ask on the call.'),
    ('Where do we meet?',
     'By video from anywhere in the U.S., or in person if you&rsquo;re near Springville, Utah.'),
    ('What if none of these fit me?',
     'Book a <a href="{rel}#book" data-book>free 30-minute mutual fit call</a> instead, and tell us what&rsquo;s on your '
     'mind.'),
]


def page():
    cards = ''.join(card(r, i) for i, r in enumerate(REVIEWS))
    jump = ''.join(f'<a class="rv-jump-link" href="#{r["anchor"]}">{r["seat"]}</a>' for r in REVIEWS)
    steps = ''.join(f'<li class="sp-step reveal" style="--d:{k * 0.1:.1f}s"><span class="cm-num">0{k + 1}</span>'
                    f'<h3>{a}</h3><p>{b}</p></li>' for k, (a, b) in enumerate(STEPS))
    faq = ''.join(f'''
          <details class="faq-item" name="faq">
            <summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{a.format(rel=REL)}</p></div>
          </details>''' for q, a in FAQ)
    return (
        head(REL, 'Free Reviews for Pilots | Blue Skies',
             'A free 30-minute review for every seat: a retirement check for captains, a benefits review for first '
             'officers and a flight training loan review for cadets.')
        + header(REL, page=PATH)
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero rv-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Free reviews</p>
        <h1 id="page-title">A free review for every seat.</h1>
        <p class="svc-intro">Pick your seat. We&rsquo;ll look at the money question that matters most to you right now, put your numbers on one page and walk you through it in 30 minutes. Free, with no obligation.</p>
        <nav class="rv-jump" aria-label="Pick your seat">{jump}</nav>
      </div>
    </section>

    <!-- 2. The three reviews -->
    <section class="rv-reviews" aria-labelledby="rv-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Pick your seat</p>
          <h2 id="rv-title"><span class="rv-nw">One question.</span> <span class="rv-nw">One page.</span> <span class="rv-nw">30 minutes.</span></h2>
          <p class="cm-lede">Each review answers the question that matters most at your stage of the climb.</p>
        </header>
        <div class="rv-cards">{cards}
        </div>
      </div>
    </section>

    <!-- 3. How it works -->
    <section class="sp-approach rv-how" aria-labelledby="rv-how-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">How it works</p>
          <h2 id="rv-how-title">Three steps to your one page.</h2>
        </header>
        <ol class="sp-steps rv-steps">{steps}</ol>
      </div>
    </section>

    <!-- 4. FAQ -->
    <section class="faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">FAQ</p>
          <h2 id="faq-title">Questions about the free reviews.</h2>
        </header>
        <div class="reveal">
          <div class="faq-list" data-faq>{faq}
          </div>
        </div>
      </div>
    </section>
{booking()}  </main>
'''
        + footer(REL))


os.makedirs(os.path.join(ROOT, PATH), exist_ok=True)
with open(os.path.join(ROOT, PATH, 'index.html'), 'w') as f:
    f.write(page())
print('wrote', PATH)
