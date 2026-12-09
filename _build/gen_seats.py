"""Rough drafts of the three seat pages (cadet/, first-officer/, captain/) and Why Blue Skies (why-blue-skies/).

usage: python3 -I gen_seats.py <site_root>

Copy uses only what the site already says (home page, Services, Pricing). Prices and what each seat includes come
straight from pricing.py, so these pages can't drift from the Pricing page. Nothing here claims a credential.
"""
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402
from copilot import SVG, ICONS as CM_ICONS, SCRIBBLE  # noqa: E402
import pricing as P  # noqa: E402

ROOT = sys.argv[1]
REL = '../'

ICONS = dict(CM_ICONS)
ICONS.update({
    'cap': '<path d="M2.8 9.2L12 5l9.2 4.2L12 13.4z"/><path d="M6.6 11v4.6c0 1.6 2.4 3 5.4 3s5.4-1.4 5.4-3V11"/><path d="M21.2 9.2v5"/>',
    'loan': '<path d="M6 3.5h12v17l-2.2-1.4-2 1.4-1.8-1.4-1.8 1.4-2-1.4L6 20.5z"/><path d="M14.2 8.6h-3a1.5 1.5 0 0 0 0 3h1.6a1.5 1.5 0 0 1 0 3h-3"/><path d="M12 7v1.6M12 14.6v1.6"/>',
    'clock': '<circle cx="12" cy="12" r="8.2"/><path d="M12 7.4V12l3.2 2"/>',
    'medical': '<path d="M12 19.6s-7.4-4.4-7.4-9.6A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.4 2.4c0 5.2-7.4 9.6-7.4 9.6z"/><path d="M7.4 12.4h2.4l1.4-2.4 1.8 4 1.2-1.6h2.4"/>',
    'plane': '<path d="M2.5 13.5l7.2-2.1 4.6-7.6c.4-.7 1.5-.5 1.5.3l-.8 6.2 4.9-1.4c1-.3 1.8.8 1.2 1.6l-1.1 1.4-16.5 4.7z"/><path d="M5 18.5h14"/>',
    'coins': '<ellipse cx="12" cy="6.5" rx="6.5" ry="2.6"/><path d="M5.5 6.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/><path d="M5.5 11.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/>',
    'tree': '<path d="M12 20.5v-7"/><path d="M12 13.5c-3.6 0-6-2.2-6-5a6 6 0 0 1 12 0c0 2.8-2.4 5-6 5z"/><path d="M8.5 20.5h7"/>',
    'wallet': '<path d="M4.5 8V6.8A2.3 2.3 0 0 1 6.8 4.5H16v3.5"/><rect x="4.5" y="8" width="15" height="11.5" rx="2.4"/><path d="M19.5 11.5h-3.2a2.2 2.2 0 0 0 0 4.4h3.2"/>',
    'tax': '<path d="M14 3.6H7.6a2 2 0 0 0-2 2v12.8a2 2 0 0 0 2 2h8.8a2 2 0 0 0 2-2V8z"/><path d="M14 3.6V8h4.4"/><path d="M9.6 16.4l4.8-4.8"/><circle cx="10" cy="12" r="0.6"/><circle cx="14" cy="16" r="0.6"/>',
    'horizon': '<path d="M3.5 17h17"/><path d="M7 17a5 5 0 0 1 10 0"/><path d="M12 6.4v2.3M5.4 9.4l1.6 1.6M18.6 9.4L17 11"/><path d="M7.5 20.2h9"/>',
    'gem': '<path d="M7.4 4.8h9.2l3.4 4.7L12 19.6 4 9.5z"/><path d="M4 9.5h16"/><path d="M10 4.8L8.7 9.5 12 19.6l3.3-10.1L14 4.8"/>',
})


def ic(name):
    return SVG.format(ICONS[name])


CHECK = '<svg class="ck" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.6 6.3l2.2 2.2 4.6-4.9"/></svg>'
DASH = '<svg class="dash" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M3 6h6"/></svg>'
ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'
FIT = (f'<a class="btn btn-light btn-lg btn-scribble" href="#book" data-book><span class="scribble">'
       f'See if you\'re a fit. {ARROW}{SCRIBBLE}</span></a>')

# What the table says each seat includes, by row label (checked below, so the pages can't promise what the seat
# doesn't include).
LABELS = {row[0]: P.cells_of(row) for g in P.GROUPS for row in g['rows']}
TIER = {t['key']: t for t in P.TIERS}
IDX = {'cadet': 0, 'fo': 1, 'captain': 2}
from cases_data import CASES  # noqa: E402
from reviews_data import REVIEWS  # noqa: E402
CASE = {c['key']: c for c in CASES}


def picture(name, alt, w, h, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<picture><source srcset="{REL}assets/img/{name}.webp" type="image/webp">'
            f'<img{c} src="{REL}assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>')


def faq_block(items, title, extra=''):
    faq = ''.join(f'''
          <details class="faq-item" name="faq">
            <summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{a.format(rel=REL)}</p></div>
          </details>''' for q, a in items)
    return f'''
    <section class="faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">FAQ</p>
          <h2 id="faq-title">{title}</h2>
        </header>
        <div class="reveal">
          <div class="faq-list" data-faq>{faq}
          </div>{extra}
        </div>
      </div>
    </section>
'''


# ---------------------------------------------------------------- Seats
# FAQ questions say "plan", not "seat": that's how pilots ask (Trevor's call).
WHICH_SEAT = ('Which plan is right for me?',
              'It&rsquo;s your choice. A good place to start is the one that matches where you are in your career: '
              'Cadet, First Officer or Captain. They differ in what&rsquo;s covered, how often we update your plan and '
              'how often we meet, and we&rsquo;ll help you choose on your mutual fit call. '
              '<a href="{rel}pricing/#plans">Compare the plans</a>.')

SEATS = [
    dict(
        key='cadet', path='cadet/', name='Cadet', plural='Cadets', photo='tile-cadet', case='case-cadet', n=1,
        check='We gather your training loans, income, savings, spending and insurance, then show you where you '
              'stand: what you owe and at what rates, where your money goes each month and how big your cushion is.',
        photo_alt='A student pilot at the controls of a small training airplane.',
        title='Financial Planning for Cadets',
        h1='Training debt and building hours.',
        intro='You&rsquo;re investing in a career before it pays. We help you manage training costs, build savings, '
              'and map the road to the right seat.',
        where_h='The most expensive part of the climb comes first.',
        where=['Flight school, ratings and hour building all cost money before the airline paychecks start. The '
               'choices you make now, about how you borrow, what you save and how you build hours, follow you into '
               'every seat after this one.',
               'We help you make those choices with a plan, not a guess.'],
        asks=['Should I pay off my training loans fast or start saving?',
              'How do I pay for the hours between me and the airlines?',
              'Am I using every scholarship and grant I could?',
              'What happens if I lose my medical?'],
        focus=[
            ('loan', 'Flight training loans.', 'Flight training loans',
             'We look at your interest rates, your starting pay and when you expect to upgrade, among other things, then set a payoff '
             'pace that still lets you save.'),
            ('cap', 'Aid, scholarships and grants.', 'Scholarships & grants',
             'We help you weigh financial aid, scholarships, grants and government assistance, so you can borrow '
             'what is best for your situation.'),
            ('clock', 'Hour building.', 'Hour building strategy',
             'Instructing or paying for time? We plan how to fund the hours between you and your first airline '
             'job.'),
            ('pie', 'A plan for a starting salary.', 'Spending & saving plan',
             'Your Spending &amp; Saving Plan makes room for rent, loans and savings. <a href="{rel}copilot/">'
             'Copilot Money</a>, on us, keeps track of it.'),
            ('shield', 'A cash cushion.', 'Furlough emergency fund',
             'An emergency fund sized to you, so a surprise bill or a slow stretch doesn&rsquo;t land on a credit '
             'card.'),
            ('medical', 'Protecting your medical.', 'Loss-of-license coverage',
             'Your medical certificate is your career. We check your loss-of-license and disability coverage, so an '
             'illness or injury doesn&rsquo;t ground your finances too.'),
        ],
        also=['401(k) contributions', 'Pre-tax vs. Roth', 'IRAs & Solo 401(k)s', 'Military & VA benefits',
              'Debt payoff plan', 'Life insurance', 'Asset allocation', 'Beneficiary review'],
        faq=[
            ('I have big training loans. Should I pay them off fast or start saving?',
             'Usually some of both. We look at your interest rates, your starting pay, and when you expect to '
             'upgrade, then set a payoff pace that still builds an emergency fund and captures any 401(k) match.'),
            ('I barely earn anything yet. Is it too early for a planner?',
             'No. The habits you set on a first-year salary carry into every raise that follows. Starting now means '
             'your first big raise goes into a plan, not into lifestyle creep.'),
            ('Is Copilot Money included in the Cadet plan?',
             'Yes. Copilot Money is included in every plan, and Blue Skies pays for your subscription. '
             '<a href="{rel}copilot/">See how we use it together</a>.'),
            WHICH_SEAT,
        ],
    ),
    dict(
        key='fo', path='first-officer/', name='First Officer', plural='First Officers', photo='tile-fo',
        check='We gather your pay and profit sharing, debt, savings, 401(k), benefits and insurance, then show you '
              'where you stand: where your money goes, what your benefits are worth and where the gaps are.',
        case='case-fo', n=2,
        photo_alt='A first officer at the controls of an airliner above the clouds.',
        title='Financial Planning for First Officers',
        h1='Your pay just jumped. Now what?',
        # the page heading keeps "Your pay just jumped." on one line wherever it fits (site.css .h1-keep)
        h1_html='<span class="h1-keep">Your pay just jumped.</span> Now what?',
        intro='Income climbs fast, and so do taxes, commuting costs, and lifestyle creep. We help you turn every raise '
              'and profit-sharing check into a plan.',
        where_h='More money, more moving parts.',
        where=['As a first officer, a lot changes at once: bigger paychecks, profit-sharing checks, a new base, a '
               'commute, new benefits and a retirement plan worth understanding.',
               'Every raise from here is a choice. We help you give each one a purpose before it disappears into a '
               'bigger lifestyle.'],
        asks=['My pay just jumped. What should I do first?',
              'Where should my profit-sharing check go?',
              'Should I move to a new airline, or stay for seniority?',
              'What happens to my money if I&rsquo;m grounded?'],
        focus=[
            ('climb', 'Pay raise planning.', 'Pay raise planning',
             'Give the raise a purpose before you spend it. We set your savings rate and fix your tax withholding for '
             'the new income.'),
            ('wallet', 'Profit-sharing checks.', 'Profit-sharing checks',
             'Profit-sharing checks can be big, and they don&rsquo;t come every month. We decide where each one '
             'goes before it lands.'),
            ('tax', 'Commuting and taxes.', 'Commuter taxes',
             'Where you live, where you&rsquo;re based and how you get there all touch your taxes. We plan around '
             'all three.'),
            ('plane', 'Career and airline moves.', 'Career & airline moves',
             'Thinking about a new airline? We compare pay, benefits and retirement plans, and what starting over on '
             'a new seniority list means for you.'),
            ('medical', 'A medical grounding plan.', 'Medical grounding plan',
             'A plan for the months you can&rsquo;t fly: what your coverage pays, how long your cushion lasts and '
             'what to do first.'),
            ('coins', 'Mega backdoor Roth.', 'Mega backdoor Roth',
             'If your airline&rsquo;s 401(k) allows after-tax contributions, a mega backdoor Roth can move far more '
             'into Roth savings each year.'),
        ],
        also=['Home & car buying', 'Mortgage & refinancing', 'Credit card rewards', 'Multi-state taxes',
              '529 college savings', 'Health plans & HSAs', 'Open enrollment', 'Wills & guardians'],
        faq=[
            ('My pay just jumped. What should I do first?',
             'Give the raise a purpose before you spend it. We set your savings rate, fix your tax withholding for the '
             'new income, and plan for commuting costs, so the raise turns into progress.'),
            ('What if I get furloughed or my airline hits hard times?',
             'Airline careers run in cycles. We size a cash cushion to your situation, check your disability and '
             'loss-of-medical coverage, and keep your plan flexible, so a downturn is a setback and not a crisis.'),
            ('I commute to my base. Does that change my taxes?',
             'It can. Where you live, where you&rsquo;re based and how you commute all touch your taxes. We look at '
             'all three and plan around them.'),
            WHICH_SEAT,
        ],
    ),
    dict(
        key='captain', path='captain/', name='Captain', plural='Captains', photo='tile-captain', case='case-captain',
        check='We gather your pay, tax returns, retirement plans, investments, insurance and estate documents, then '
              'show you where you stand: what you own, what it costs, what you pay in tax and where the gaps are.',
        n=3,
        photo_alt='A captain at the controls of an airliner, flying toward a sunrise.',
        title='Financial Planning for Captains',
        h1='Peak earnings, bigger decisions.',
        intro='Tax strategy, retirement timing, and protecting your income all matter more than ever now. We build a plan for '
              'the years ahead.',
        where_h='The left seat changes the math.',
        where=['As a captain, you may be earning more than ever, and every decision carries more weight: how much '
               'tax you pay, where savings go once your 401(k) is full, and what retirement looks like when the date '
               'is already set.',
               'We bring it all into one plan, so the top of your career sets up the years after it.'],
        asks=['I&rsquo;m maxing my 401(k). Where does the rest go?',
              'Am I paying more tax than I need to?',
              'How do I leave the most to my family?',
              'Am I paying too much in fees?'],
        focus=[
            ('tax', 'Taxes at peak pay.', 'Tax return analysis',
             'We review your tax return and project your taxes twice a year, looking at Roth conversions, '
             'charitable giving and more, to help you keep more of your hard-earned pay.'),
            ('climb', 'Past the 401(k) limit.', 'Mega backdoor Roth',
             'Many captains hit the federal limit on retirement contributions. We look at your airline&rsquo;s '
             'plans, Roth options and taxable investing, and build a plan around all of it.'),
            ('horizon', 'Retiring at 65.', 'Retirement income plan',
             'You know when the paychecks stop. We plan the years after: Social Security, Medicare, which accounts '
             'to draw from first and how to keep taxes low.'),
            ('gem', 'Alternative investments.<a class="sp-fn" href="#fn-alt" aria-label="See the note on alternative investments">*</a>',
             'Real estate & REITs',
             'Real estate, private equity, private credit and venture capital can add more ways for your money to '
             'grow, beyond stocks and bonds. We look at them when they fit your plan and you qualify.'),
            ('tree', 'Trusts and legacy.', 'Trust setup & funding',
             'Trusts, powers of attorney and healthcare directives, planned with your estate attorney, who prepares '
             'the documents, so your money goes where you want it to go.'),
            ('plane', 'Your own airplane.', 'Aircraft purchase',
             'Thinking about buying an aircraft? We fit it into your plan, from what you can afford to how you pay '
             'for it, so you can fly on your own terms.'),
        ],
        also=['Early retirement', 'Social Security timing', 'Medicare planning', 'RMD planning',
              'Long-term care insurance', 'Umbrella insurance', 'Powers of attorney', 'Healthcare directives'],
        note=f'<p class="sp-note" id="fn-alt"><span aria-hidden="true">*</span> {P.NOTE_ALT}</p>',
        faq=[
            ('I&rsquo;m maxing my 401(k). Where does the rest go?',
             'Many captains hit the federal limit on retirement contributions, and the extra often arrives as '
             'taxable pay. We look at your airline&rsquo;s plans, Roth options, and taxable investing, and build a '
             'tax plan around all of it.'),
            ('I have to retire at 65. How do I plan for that?',
             'A mandatory retirement date is a gift for planning, because you know exactly when the paychecks stop. '
             'We plan the years after: when to start Social Security, which accounts to draw from first, and how to '
             'keep your taxes low.'),
            ('Do you prepare tax returns?',
             'No, but we plan around them. In the Captain plan, we analyze your return each year and hold two '
             'strategy meetings to help you save as much on taxes as you can.'),
            WHICH_SEAT,
        ],
    ),
]

# The pages promise only what each seat includes in the Pricing table.
for _s in SEATS:
    _i = IDX[_s['key']]
    for _label in [f[2] for f in _s['focus']] + _s['also']:
        assert _label in LABELS, (_s['key'], _label)
        assert P.has(LABELS[_label][_i]), ('not in this seat', _s['key'], _label)
    for _q, _a in _s['faq']:
        assert 'seat' not in _q.lower(), ('FAQ questions say plan, not seat', _q)


def seat_card(s, i=0):
    """A small link card to a seat page (used for "other seats" and on Why Blue Skies)."""
    return f'''
          <a class="sp-seatcard reveal" style="--d:{i * 0.1:.1f}s" href="{REL}{s['path']}">
            {picture(s['photo'], '', 900, 1206)}
            <span class="sp-seatcard-body">
              <span class="sp-seatcard-tag">{P.tier_wing(TIER[s['key']]['bars'])}{s['plural']}</span>
              <span class="sp-seatcard-h">{s['h1']}</span>
              <span class="sp-seatcard-link">{s['name']} planning {ARROW}</span>
            </span>
          </a>'''


def boarding_pass(s):
    t, i = TIER[s['key']], IDX[s['key']]
    facts = [('Plan updates', LABELS['Proactive plan updates'][i]), ('Strategy meetings', LABELS['Strategy meetings'][i]),
             ('Advisor access', LABELS['Advisor access'][i]), ('Copilot Money', 'On us')]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    return f'''
    <section class="sp-seat" aria-labelledby="sp-seat-title">
      <div class="wrap">
        <article class="sp-pass reveal">
          <div class="sp-pass-main">
            <p class="sp-pass-label">Your seat</p>
            <div class="sp-pass-name">{P.tier_wing(t['bars'])}<h2 id="sp-seat-title">{t['name']}</h2></div>
            <p class="sp-pass-for">{escape(t['blurb'])}</p>
            <dl class="sp-pass-facts">{dl}</dl>
            <p class="sp-pass-small">Strategy meetings are in person or by video.</p>
          </div>
          <div class="sp-pass-stub">
            <p class="sp-pass-label">Planning from</p>
            <p class="sp-pass-price"><span class="sp-pass-amt">${t['monthly']}</span><span class="sp-pass-per">/mo</span></p>
            <p class="sp-pass-annual">{P.money(t['base'])}&ndash;{P.money(t['cap'])} a year</p>
            <p class="sp-pass-init">+ {P.money(t['init'])} one-time initial planning fee</p>
            <a class="btn btn-light btn-small" href="{REL}pricing/#plans">See pricing {ARROW}</a>
          </div>
        </article>
      </div>
    </section>
'''


def approach_strip(s):
    updates = LABELS['Proactive plan updates'][IDX[s['key']]]
    steps = [('Preflight.', 'Understand where you want to go.', 'After the 30-minute mutual fit call, we start with you: your goals, your '
              'Financial Purpose Statement and the life you want around you.'),
             ('Flight Check.', 'Understand where you are.', s['check']),
             ('Flight Plan.', 'Determine how you&rsquo;ll get there.', 'Your Blue Skies One-Page Financial Flight Plan, with a reason behind every step.'),
             ('In Flight.', 'Stay on course along the way.', f'{updates.split()[0]} proactive plan updates a year in the {s["name"]} seat, adjusted as life changes.')]
    lis = ''.join(f'<li class="sp-step reveal" style="--d:{k * 0.1:.1f}s"><span class="cm-num">0{k + 1}</span>'
                  f'<h3>{a}</h3><p class="sp-step-sub">{b}</p><p>{c}</p></li>' for k, (a, b, c) in enumerate(steps))
    return f'''
    <section class="sp-approach" aria-labelledby="sp-approach-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">How it works</p>
          <h2 id="sp-approach-title">The Blue Skies Approach.</h2>
          <p class="approach-fit"><svg class="approach-fit-ic" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 5.8V10l2.8 1.8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span><strong>It starts with a free 30-minute mutual fit call.</strong> We get to know each other and see if we&rsquo;re a good match. If we are, here&rsquo;s how we build your plan.</span></p>
        </header>
        <ol class="sp-steps">{lis}</ol>
        <p class="sp-more reveal"><a href="{REL}#approach">More about our approach {ARROW}</a></p>
      </div>
    </section>
'''


def seat_page(s):
    focus = ''.join(
        f'<li class="sp-fcard reveal" style="--d:{(k % 3) * 0.1:.1f}s"><span class="cm-ic">{ic(icon)}</span>'
        f'<h3>{title}</h3><p>{text.format(rel=REL)}</p></li>'
        for k, (icon, title, _label, text) in enumerate(s['focus']))
    also = ''.join(f'<li>{CHECK}{escape(x)}</li>' for x in s['also'])
    i = IDX[s['key']]
    plus = f'<p class="sp-also-plus">Plus everything in {P.TIERS[i - 1]["name"]}.</p>' if i else ''
    asks = ''.join(f'<li>&ldquo;{q}&rdquo;</li>' for q in s['asks'])
    # The seat's free review (reviews_data.py), offered right under the questions it answers. The button opens
    # that review's booking tab on the Free Reviews page (site.js reads ?review=).
    rv = next(r for r in REVIEWS if r['key'] == s['key'])
    others = ''.join(seat_card(o, k) for k, o in enumerate(x for x in SEATS if x is not s))
    return (
        head(REL, f'{s["title"]} | Blue Skies',
             f'{s["h1"]} {s["intro"].replace("&rsquo;", "’")}')
        + header(REL, current='wws', page=s['path'])
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero sp-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Who we serve &middot; {s['plural']}</p>
        <h1 id="page-title">{s.get('h1_html', s['h1'])}</h1>
        <p class="svc-intro">{s['intro']}</p>
        <div class="hero-cta cm-hero-cta">
          {FIT}
          <a class="cm-hero-link" href="{REL}pricing/#plans">See {s['name']} pricing</a>
        </div>
      </div>
    </section>

    <!-- 2. Where you are -->
    <section class="sp-where" aria-labelledby="sp-where-title">
      <div class="wrap sp-where-grid">
        <figure class="sp-photo reveal">{picture(s['photo'], s['photo_alt'], 900, 1206)}</figure>
        <div class="sp-where-copy reveal" style="--d:0.1s">
          {WING}
          <p class="eyebrow">Where you are</p>
          <h2 id="sp-where-title">{s['where_h']}</h2>
          {''.join(f'<p>{p}</p>' for p in s['where'])}
          <div class="sp-asks sp-review">
            <p class="sp-rv-tag">Free review</p>
            <h3 class="sp-rv-name">{rv['name']}</h3>
            <p class="sp-rv-desc">{rv['short']}</p>
            <p class="sp-asks-head">Sound familiar?</p>
            <ul>{asks}</ul>
            <a class="btn sp-rv-btn" href="{REL}free-reviews/?review={rv['key']}#book" data-book>{rv['btn']} {ARROW}</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. What we plan for -->
    <section class="sp-focus" aria-labelledby="sp-focus-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">What we plan for</p>
          <h2 id="sp-focus-title">Built for the {s['name']} seat.</h2>
          <p class="cm-lede">The questions that matter most at this stage of your career, built into your plan from day one.</p>
        </header>
        <ul class="sp-fgrid">{focus}</ul>
        <div class="sp-also reveal">
          <p class="sp-also-head">Also in your plan</p>
          <ul class="sp-chips">{also}</ul>
          {plus}
          <a class="sp-also-link" href="{REL}pricing/#compare">See everything in {s['name']} {ARROW}</a>
        </div>
        {s.get('note', '')}
      </div>
    </section>

    <!-- 4. Your seat: what's included and the price -->
{boarding_pass(s)}
    <!-- 5. How it works -->
{approach_strip(s)}
    <!-- 6. Case story -->
    <section class="sp-case" aria-label="Case story">
      <div class="wrap">
        <a class="sp-case-card reveal" href="{REL}case-stories/{s['path']}">
          {picture(s['case'], '', 1400, 930)}
          <span class="sp-case-body">
            <span class="sp-case-h">{CASE[s['key']]['first']}&rsquo;s Story: {s['name']}</span>
            <span class="sp-case-p">Meet {CASE[s['key']]['first']}. {CASE[s['key']]['intro']}</span>
            <span class="sp-case-link">Read {CASE[s['key']]['first']}&rsquo;s story {ARROW}</span>
          </span>
        </a>
      </div>
    </section>

    <!-- 7. FAQ -->
{faq_block(s['faq'], f"Questions {s['plural'].lower() if s['key'] != 'fo' else 'first officers'} ask.")}
    <!-- 8. Other seats -->
    <section class="sp-next" aria-labelledby="sp-next-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Other seats</p>
          <h2 id="sp-next-title">Planning for every seat.</h2>
        </header>
        <div class="sp-seatcards sp-seatcards-2">{others}
        </div>
        <p class="sp-more reveal"><a href="{REL}who-we-serve/">See everyone we serve {ARROW}</a></p>
      </div>
    </section>
{cta(REL)}  </main>
'''
        + footer(REL))


# ---------------------------------------------------------------- Why Blue Skies
PILLARS = [
    ('plane', 'Our Niche.', 'We work with pilots. We know the pay scales, schedules, and benefits, so you don&rsquo;t have to explain them.',
     'Pilot money comes with its own vocabulary, and it&rsquo;s built into every plan we make. We spend our time on '
     'your goals, not on learning your job.',
     ['Reserve &amp; line months', 'Per diem', 'Profit sharing', 'Seniority', 'Commuting &amp; crash pads',
      'Upgrades', 'Furloughs', 'Retirement at 65']),
    ('user', 'Our People.', 'You work directly with Trevor, not a call center or a rotating team.',
     'The person who builds your plan is the person who answers your questions and meets with you. Trevor is based '
     'in Springville, Utah, and meets with local clients in person and with pilots nationwide by video. When life '
     'changes, you don&rsquo;t start over with someone new.', None),
    ('shield', 'Fee Only.', 'No commissions and nothing to sell. Our only job is you.',
     'You pay Blue Skies a clear yearly fee, published on our <a href="{rel}pricing/">pricing page</a>. We don&rsquo;t '
     'sell insurance or investment products, so no one else pays us for what we recommend. And as a fiduciary, '
     'we&rsquo;re required to put your interests first.', None),
]

PAID = [('You', 'Your yearly planning fee', True),
        ('You, if you choose', 'Investment management', True),
        ('Insurance companies', 'Never', False),
        ('Fund companies', 'Never', False),
        ('Airlines', 'Never', False)]

CS = [('Clarity.', 'Crystal-clear guidance, so you understand your options, the reasoning behind every recommendation, and the path forward.'),
      ('Confidence.', 'Recommendations grounded in facts, experience, and sound financial planning principles, so you can make informed decisions with confidence.'),
      ('Control.', 'Proactive planning, informed choices, and a strategy built around your aviation career put you in control of your financial future.')]

DO = ['Act as your fiduciary and put your interests first.',
      'Build your Financial Flight Plan and keep it current.',
      'Manage your investments, if you&rsquo;d like, in accounts in your name at an independent custodian.',
      'Review your coverage and help you work out what you actually need.',
      'Review your tax return and plan around your taxes.',
      'Guide your estate plan alongside your attorney.',
      'Pay for your <a href="{rel}copilot/">Copilot Money</a> subscription.']
DONT = ['Earn commissions or sell products.',
        'Sell insurance. If you need it, we connect you with an insurance professional.',
        'Prepare tax returns.',
        'Draft wills or trusts. Your attorney prepares the documents.',
        'Day trade, pick stocks or try to time the market.',
        'Answer to any airline. We&rsquo;re not affiliated with or endorsed by any of them.']

# They and you: adapted from John Mason's seminar opener (Kitces, Financial Advisor Success podcast): "They are not
# talking to you, and you are very special." They = money shows, books and advice made for everyone.
THEY_YOU = [
    ('A steady paycheck, the same every month.',
     'Pay that changes month to month, with reserve and line months, per diem and profit sharing.'),
    ('Raises you can only hope for.',
     'A pay scale you can often see years ahead, set by seat, aircraft and year.'),
    ('One home and one commute.',
     'A home in one place, a base in another and maybe a crash pad in between.'),
    ('A job your health doesn&rsquo;t decide.',
     'A career that depends on a current medical certificate.'),
    ('A career that climbs in a straight line.',
     'An industry that runs in cycles, with upgrades, seniority and the risk of furlough.'),
    ('A retirement date you choose.',
     'A retirement date already set at 65, if you fly for an airline.'),
]


def why_page():
    pillars = ''.join(f'''
          <article class="wb-pillar reveal">
            <span class="wb-num">0{k + 1}</span>
            <div class="wb-pillar-head">
              <span class="cm-ic">{ic(icon)}</span>
              <h3>{title}</h3>
            </div>
            <div class="wb-pillar-body">
              <p class="wb-lead">{lead}</p>
              <p>{more.format(rel=REL)}</p>
              {f'<ul class="sp-chips wb-chips">{"".join(f"<li>{c}</li>" for c in chips)}</ul>' if chips else ''}
            </div>
          </article>''' for k, (icon, title, lead, more, chips) in enumerate(PILLARS))
    paid = ''.join(f'<li class="{"yes" if ok else "no"}"><span class="wb-led-who">{who}</span>'
                   f'<span class="wb-led-dots" aria-hidden="true"></span>'
                   f'<span class="wb-led-what">{CHECK if ok else DASH}{what}</span></li>' for who, what, ok in PAID)
    cs = ''.join(f'<li class="wb-c reveal" style="--d:{k * 0.1:.1f}s"><span class="wb-c-letter" aria-hidden="true">C</span>'
                 f'<h3>{a}</h3><p>{b}</p></li>' for k, (a, b) in enumerate(CS))
    do = ''.join(f'<li>{CHECK}<span>{x.format(rel=REL)}</span></li>' for x in DO)
    dont = ''.join(f'<li>{DASH}<span>{x}</span></li>' for x in DONT)
    seats = ''.join(seat_card(s, k) for k, s in enumerate(SEATS))
    they = ''.join(f'<tr class="reveal" style="--d:{k * 0.06:.2f}s"><td class="they">{DASH}<span>{a}</span></td>'
                   f'<td class="you">{CHECK}<span>{b}</span></td></tr>' for k, (a, b) in enumerate(THEY_YOU))
    return (
        head(REL, 'Why Pilots Choose Blue Skies',
             'Fee-only, fiduciary financial planning built for pilots. You work directly with Trevor, and the only way we&rsquo;re '
             'paid is by you.'.replace('&rsquo;', '’'))
        + header(REL, current='about', page='why-blue-skies/')
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero wb-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">About Blue Skies</p>
        <h1 id="page-title">Why Blue Skies.</h1>
        <p class="svc-intro">Financial planning built for pilots, from cadets to captains.</p>
        <div class="hero-cta cm-hero-cta">
          {FIT}
          <a class="cm-hero-link" href="#meet-trevor">Meet Trevor</a>
        </div>
      </div>
    </section>

    <!-- 2. They and you -->
    <section class="wb-they" aria-labelledby="wb-they-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">They and you</p>
          <h2 id="wb-they-title">They&rsquo;re not talking to&nbsp;you.</h2>
          <p class="cm-lede">The money shows, the bestselling books and the advice made for everyone are talking to most people. Most people aren&rsquo;t pilots.</p>
        </header>
        <div class="wb-ty-wrap reveal">
          <table class="wb-ty">
            <caption class="sr-only">What they assume, and what you live with</caption>
            <thead><tr>
              <th scope="col" class="they"><span class="wb-ty-word">They</span><span class="wb-ty-sub">assume</span></th>
              <th scope="col" class="you"><span class="wb-ty-word">You</span><span class="wb-ty-sub">live with</span></th>
            </tr></thead>
            <tbody>{they}</tbody>
          </table>
        </div>
        <div class="wb-ty-close reveal">
          <p>So the next time you hear money advice, ask yourself: <strong>are they really talking to me?</strong></p>
          <p class="wb-ty-we">At Blue Skies, <span class="scribble">we are.{SCRIBBLE}</span></p>
        </div>
      </div>
    </section>

    <!-- 3. Three things that set us apart -->
    <section class="wb-pillars" aria-labelledby="wb-pillars-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Why Blue Skies</p>
          <h2 id="wb-pillars-title">Three things set us apart.</h2>
        </header>{pillars}
      </div>
    </section>

    <!-- 4. Fee-only, explained -->
    <section class="wb-fee" aria-labelledby="wb-fee-title">
      <div class="wrap wb-fee-grid">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">Fee-only, explained</p>
          <h2 id="wb-fee-title">One client. You.</h2>
          <p class="cm-lede">Fee-only means the only money we earn comes from the people we advise. Here&rsquo;s the whole list of who pays us.</p>
          <p class="wb-fee-more"><a href="{REL}pricing/">See our pricing {ARROW}</a></p>
        </header>
        <div class="wb-ledger reveal" style="--d:0.1s">
          <p class="wb-ledger-head"><span>Who pays Blue Skies</span><span>For</span></p>
          <ul>{paid}</ul>
        </div>
      </div>
    </section>

    <!-- 5. What we don't do, and what we do -->
    <section class="wb-scope" aria-labelledby="wb-scope-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Straight answers</p>
          <h2 id="wb-scope-title">What we don&rsquo;t do, and what we do.</h2>
        </header>
        <div class="wb-scope-grid">
          <div class="wb-list wb-dont reveal">
            <h3>What we don&rsquo;t</h3>
            <ul>{dont}</ul>
          </div>
          <div class="wb-list wb-do reveal" style="--d:0.1s">
            <h3>What we do</h3>
            <ul>{do}</ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 6. The 3 C's -->
    <section class="wb-cs" aria-labelledby="wb-cs-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Our standard</p>
          <h2 id="wb-cs-title">The Blue Skies 3&nbsp;C&rsquo;s.</h2>
          <p class="cm-lede">They&rsquo;re more than a promise. They&rsquo;re the standard we hold every recommendation and every client experience to.</p>
        </header>
        <ol class="wb-cgrid">{cs}</ol>
      </div>
    </section>

    <!-- 7. Meet Trevor -->
    <!-- CFP: add once Trevor is certified. CFP Board limits how people who aren't certified yet can mention the marks. -->
    <section class="wb-trevor" id="meet-trevor" aria-labelledby="wb-trevor-title">
      <div class="wrap">
        <div class="trevor">
          <figure class="trevor-photo reveal">{picture('trevor-960', 'Trevor, founder of Blue Skies Financial Network', 960, 1189)}</figure>
          <div class="trevor-copy reveal" style="--d:0.1s">
            {WING}
            <p class="eyebrow">Your advisor</p>
            <h2 id="wb-trevor-title">Meet Trevor.</h2>
            <p>I started Blue Skies to give pilots the personalized financial advice their careers so desperately demand. It began with helping friends and family, from pilots early in their careers to retired captains navigating retirement. I graduated from Utah Valley University with a B.S. in Finance and an M.S. in Financial Planning &amp; Analytics, and I&rsquo;ve spent the past seven years in the financial services industry.</p>
            <p>I&rsquo;m a fee-only advisor and a fiduciary, so the only way I&rsquo;m paid is by you, and your interests always come first. That keeps my advice simple: what&rsquo;s best for you, your family, and the career you worked so hard to build.</p>
            <ul class="sp-chips wb-facts" aria-label="About Trevor"><li>{CHECK}Fee-only fiduciary</li><li>{CHECK}Springville, Utah</li><li>{CHECK}In person locally, by video nationwide</li></ul>
            <p class="trevor-welcome">Welcome to the Blue Skies Financial Network!</p>
            <a class="btn" href="#book" data-book>Book a call with Trevor {ARROW}</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 8. Start where you sit -->
    <section class="sp-next wb-seats" aria-labelledby="wb-seats-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Who we serve</p>
          <h2 id="wb-seats-title">Start where you sit.</h2>
        </header>
        <div class="sp-seatcards">{seats}
        </div>
      </div>
    </section>
{cta(REL)}  </main>
'''
        + footer(REL))


def write(path, html):
    os.makedirs(os.path.join(ROOT, path), exist_ok=True)
    with open(os.path.join(ROOT, path, 'index.html'), 'w') as f:
        f.write(html)
    print('wrote', path)


for _s in SEATS:
    write(_s['path'], seat_page(_s))
write('why-blue-skies/', why_page())

import site_meta  # noqa: E402
site_meta.apply(ROOT)
