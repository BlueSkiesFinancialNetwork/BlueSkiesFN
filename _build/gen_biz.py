"""Write the Business Owners & Retirement Plans page (business-owners/).

usage: python3 -I gen_biz.py <site_root>

Retirement plans for any business owner come first; pilots with a business on the side second (planned as part of
their own financial plan, so they're sent to the planning fees). Built from the seat pages' parts (gen_seats.py) and the
pricing page's fee table.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import WING, head, header, footer, cta  # noqa: E402
from copilot import SVG, ICONS as CM_ICONS, SCRIBBLE  # noqa: E402

ROOT = sys.argv[1]
REL = '../'
PATH = 'business-owners/'
ARROW = '<span class="arrow" aria-hidden="true">&rarr;</span>'
FIT = (f'<a class="btn btn-light btn-lg btn-scribble" href="#book" data-book><span class="scribble">'
       f'See if you\'re a fit. {ARROW}{SCRIBBLE}</span></a>')

ICONS = dict(CM_ICONS)
ICONS.update({  # the same drawings as the seat pages (gen_seats.py)
    'wallet': '<path d="M4.5 8V6.8A2.3 2.3 0 0 1 6.8 4.5H16v3.5"/><rect x="4.5" y="8" width="15" height="11.5" rx="2.4"/><path d="M19.5 11.5h-3.2a2.2 2.2 0 0 0 0 4.4h3.2"/>',
    'tax': '<path d="M14 3.6H7.6a2 2 0 0 0-2 2v12.8a2 2 0 0 0 2 2h8.8a2 2 0 0 0 2-2V8z"/><path d="M14 3.6V8h4.4"/><path d="M9.6 16.4l4.8-4.8"/><circle cx="10" cy="12" r="0.6"/><circle cx="14" cy="16" r="0.6"/>',
    'horizon': '<path d="M3.5 17h17"/><path d="M7 17a5 5 0 0 1 10 0"/><path d="M12 6.4v2.3M5.4 9.4l1.6 1.6M18.6 9.4L17 11"/><path d="M7.5 20.2h9"/>',
    'coins': '<ellipse cx="12" cy="6.5" rx="6.5" ry="2.6"/><path d="M5.5 6.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/><path d="M5.5 11.5v5c0 1.4 2.9 2.6 6.5 2.6s6.5-1.2 6.5-2.6v-5"/>',
    'plane': '<path d="M2.5 13.5l7.2-2.1 4.6-7.6c.4-.7 1.5-.5 1.5.3l-.8 6.2 4.9-1.4c1-.3 1.8.8 1.2 1.6l-1.1 1.4-16.5 4.7z"/><path d="M5 18.5h14"/>',
})


def ic(name):
    return SVG.format(ICONS[name])


ASKS = ['Should we offer a 401(k), and which kind?',
        'Is our plan costing us and our employees too much?',
        'Are the investments in our plan any good?',
        'How do we get more of our team saving?']

TEAM = [('Choosing a plan', '401(k), safe harbor, profit sharing, SIMPLE IRA or SEP IRA, matched to your team and your budget.'),
        ('Costs, compared', 'A clear look at what your plan costs you and your employees, and how it stacks up.'),
        ('Investment lineup', 'A low-cost lineup of investments for the plan, monitored and updated over time.'),
        ('Help for your team', 'Enrollment meetings and plain-English answers, so your employees understand and use the plan.'),
        ('Yearly reviews', 'A yearly look at the plan&rsquo;s design, costs and investments, working with your plan provider.'),
        ('Room for you to save', 'Plan features, like profit sharing, that can help you save more for yourself as the owner.')]

# Trevor's retirement plan fee: tiered like the personal investment fee (each rate on the assets in its band only).
# Bands widen steadily; the rate starts at 0.50% and each step down is 0.01 smaller than the last (0.09, 0.08 ... 0.05).
PLAN_BANDS = [(1_000_000, 0.0050), (2_500_000, 0.0041), (5_000_000, 0.0033), (10_000_000, 0.0026),
              (25_000_000, 0.0020), (50_000_000, 0.0015)]  # (top of band, yearly rate)
PLAN_TOP = 50_000_000  # over this: let's talk
SETUP_FEE = 300  # one-time, paid up front
EXAMPLE = 3_000_000  # the worked example under the table


def plan_fee(assets):
    fee, low = 0.0, 0
    for top, rate in PLAN_BANDS:
        if assets > low:
            fee += (min(assets, top) - low) * rate
        low = top
    return fee


assert round(plan_fee(EXAMPLE)) == 12800 and round(plan_fee(50_000_000)) == 99_900

# Pilots with a business on the side: planned as part of their own financial plan (planning fees).
FOCUS = [('wallet', 'Paying yourself', 'Salary, distributions and draws, set so you&rsquo;re paid well and the business stays healthy.'),
         ('tax', 'Taxes, together', 'Planning that looks at your business and your household as one, coordinated with your CPA.'),
         ('horizon', 'Your own retirement plan', 'A Solo 401(k) or SEP IRA when it&rsquo;s just you, chosen to fit your income and your goals.'),
         ('coins', 'Cash flow &amp; reserves', 'A cushion for slow months, and a clear line between business money and family money.'),
         ('shield', 'Protecting what you&rsquo;ve built', 'Disability, life and key-person coverage, and a buy-sell agreement if you have partners, reviewed for gaps.'),
         ('plane', 'Your exit', 'A plan for the day you sell, hand it down or step away, made years before it comes.')]

FIN_PLANNING = f'{REL}services/#planning'  # Trevor: one-person plans go to Financial Planning

# Questions say "plan", like every FAQ on the site.
FAQ = [('Which retirement plan is right for my business?',
        'It depends on how many people you employ, how much the business can put in and how much you want to save for '
        'yourself. We lay out the options side by side, from a SIMPLE IRA to a 401(k) with profit sharing, and help you '
        'choose.'),
       ('We already have a 401(k) plan. Can you still help?',
        'Yes. We start by reviewing the plan you have today: its design, its costs and its investments. Then we show you '
        'what we&rsquo;d change and why.'),
       ('How are you paid for a company retirement plan?',
        'We&rsquo;re fee-only. You pay us directly, and we never earn commissions on anything we recommend. Our fee is a '
        'yearly percentage of the plan&rsquo;s assets that drops as the plan grows, taken from the plan&rsquo;s account '
        f'each quarter, plus a one-time setup fee of ${SETUP_FEE}, paid up front. Your plan&rsquo;s recordkeeper, administrator and funds charge their own fees, separate from ours. '
        '<a href="#pricing">See plan pricing</a>.'),
       ('It&rsquo;s just me, with no employees. Can you help with my retirement plan?',
        'Yes. A Solo 401(k) or SEP IRA is part of your personal financial plan, so it&rsquo;s covered by our planning '
        f'fees rather than plan pricing. <a href="{FIN_PLANNING}">See financial planning</a>.'),
       ('Will you work with my CPA and attorney on my plan?',
        'Yes. We coordinate with your CPA, your attorney and your plan provider, so tax, legal and planning decisions line '
        'up. We don&rsquo;t prepare tax returns or draft legal documents.')]


def picture(name, alt, w, h):
    return (f'<picture><source srcset="{REL}assets/img/{name}.webp" type="image/webp">'
            f'<img src="{REL}assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></picture>')


def money(n):
    return f'${n:,.0f}'


def fee_table():
    rows, low = [], 0
    for k, (top, rate) in enumerate(PLAN_BANDS):
        band = ('First ' if k == 0 else 'Next ') + money(top - low)
        rng = f'{money(low + 1 if low else 0)}&ndash;{money(top)}'
        rows.append(f'<tr><th scope="row"><span class="aum-band">{band}</span><span class="aum-range">{rng}</span></th>'
                    f'<td>{rate * 100:.2f}%</td></tr>')
        low = top
    rows.append(f'<tr><th scope="row"><span class="aum-band">Over {money(PLAN_TOP)}</span></th><td>Let&rsquo;s talk</td></tr>')
    return ''.join(rows)


def example():
    a = EXAMPLE
    parts, low = [], 0
    for top, rate in PLAN_BANDS:
        if a <= low:
            break
        amt = min(a, top) - low
        where = 'the first' if low == 0 else ('the last' if a <= top else 'the next')
        parts.append(f'{rate * 100:.2f}% on {where} {money(amt)}')
        low = top
    fee = plan_fee(a)
    return (f'For example, a {money(a)} plan pays {", ".join(parts[:-1])} and {parts[-1]}: '
            f'{money(fee)} a year, or {fee / a * 100:.2f}% overall.')


def page():
    asks = ''.join(f'<li>&ldquo;{q}&rdquo;</li>' for q in ASKS)
    team = ''.join(f'<li><strong>{t}</strong><span>{d}</span></li>' for t, d in TEAM)
    focus = ''.join(f'<li class="sp-fcard reveal" style="--d:{(k % 3) * 0.1:.1f}s"><span class="cm-ic">{ic(i)}</span>'
                    f'<h3>{t}</h3><p>{d}</p></li>' for k, (i, t, d) in enumerate(FOCUS))
    faq = ''.join(f'''
          <details class="faq-item" name="faq">
            <summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{a}</p></div>
          </details>''' for q, a in FAQ)
    return (
        head(REL, 'Retirement Plans for Business Owners | Blue Skies',
             'Help starting, running and improving your company’s retirement plan, for any business owner, plus '
             'planning for pilots with a business on the side. Fee-only.')
        + header(REL, current='services', page=PATH)
        + f'''
  <main id="main">
    <!-- 1. Landing: retirement plans for any business owner first, pilots with a business second -->
    <section class="page-hero svc-hero sp-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">For business owners</p>
        <h1 id="page-title">A retirement plan your team can count on.</h1>
        <p class="svc-intro">For any business owner who wants to start a retirement plan or get more from the one they have. And for pilots with a business on the side.</p>
        <div class="hero-cta cm-hero-cta">
          {FIT}
          <a class="cm-hero-link" href="#retirement-plans">See how we help</a>
        </div>
      </div>
    </section>

    <!-- 2. Where you are -->
    <section class="sp-where" aria-labelledby="sp-where-title">
      <div class="wrap sp-where-grid">
        <figure class="sp-photo reveal">{picture('biz-owner', 'A business owner reviewing paperwork at a desk in a hangar, with a small airplane outside.', 900, 1206)}</figure>
        <div class="sp-where-copy reveal" style="--d:0.1s">
          {WING}
          <p class="eyebrow">Where you are</p>
          <h2 id="sp-where-title">A good plan helps you hire and keep good people.</h2>
          <p>Maybe you&rsquo;re ready to offer your first retirement plan. Maybe you already have one, but you&rsquo;re not sure what it costs or whether its investments are any good.</p>
          <p>Either way, the plan is a promise to your team, and running it well is part of your job as the owner. We help you get it right.</p>
          <div class="sp-asks">
            <p class="sp-asks-head">Sound familiar?</p>
            <ul>{asks}</ul>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. Retirement plans for your company -->
    <!-- NEEDS TREVOR: confirm the plan services you'll offer and your role with company plans (for example, an ERISA
         3(21) or 3(38) fiduciary), plus any limits on plan size. Compliance to review this section. -->
    <section class="biz-sec bz-team" id="retirement-plans" aria-labelledby="bz-team-title">
      <div class="wrap">
        <div class="biz reveal">
          <div class="biz-text">
            <p class="eyebrow">Retirement plans</p>
            <h2 id="bz-team-title"><span class="biz-line">Starting a plan,</span> <span class="biz-line">or already have one?</span></h2>
            <p>We help you choose the right plan, run it well and keep its costs in check, working alongside your plan provider.</p>
            <a class="btn" href="#book" data-book>Talk to us {ARROW}</a>
          </div>
          <ul class="biz-list">{team}</ul>
        </div>
      </div>
    </section>

    <!-- 4. Retirement plan pricing (Trevor's tiers; no discounts either way with personal services) -->
    <section class="aum-sec bz-price" id="pricing" aria-labelledby="bz-price-title">
      <div class="wrap aum-grid">
        <div class="aum-text reveal">
          {WING}
          <p class="eyebrow">Pricing</p>
          <h2 id="bz-price-title">Retirement plan pricing for business owners.</h2>
          <p class="aum-lede">A yearly percentage of your plan&rsquo;s assets that drops as the plan grows, plus a one-time setup fee. We&rsquo;re fee-only, so we never earn commissions.</p>
          <div class="aum-callout">
            <p class="aum-callout-tag">One-time setup fee</p>
            <p class="aum-callout-num"><span class="scribble">${SETUP_FEE}{SCRIBBLE}</span></p>
            <p class="aum-callout-note">Paid once, up front, when we start working on your plan.</p>
          </div>
          <div class="aum-upsell">
            <p>Just you, with no employees? A Solo 401(k) or SEP IRA is part of your financial plan, covered by our planning fees.</p>
            <a class="btn btn-small btn-outline" href="{FIN_PLANNING}">See financial planning</a>
          </div>
        </div>
        <div class="aum-card reveal" style="--d:0.1s">
          <table class="aum-table">
            <caption class="sr-only">Yearly retirement plan fee by plan assets</caption>
            <thead><tr><th scope="col">Your plan&rsquo;s assets</th><th scope="col" class="aum-solo">Yearly fee</th></tr></thead>
            <tbody>{fee_table()}</tbody>
          </table>
          <div class="aum-notes">
            <p>Each rate applies only to the part of your plan&rsquo;s assets in its band.</p>
            <p>{example()}</p>
            <p>The yearly fee is taken from the plan&rsquo;s account each quarter. Your plan&rsquo;s recordkeeper, administrator and funds charge their own fees, separate from ours.</p>
            <p>Your plan&rsquo;s fee stands on its own. It isn&rsquo;t discounted by, and doesn&rsquo;t discount, any personal planning or investment management.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 5. Pilots with a business on the side: planned as part of their financial plan -->
    <section class="sp-focus" id="pilots" aria-labelledby="sp-focus-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">For pilots with a business</p>
          <h2 id="sp-focus-title">Flying for an airline and running a business?</h2>
          <p class="cm-lede">Maybe it&rsquo;s a flight school, a charter, rental properties or 1099 work. We plan your business and your household together, as part of your financial plan.</p>
        </header>
        <ul class="sp-fgrid">{focus}</ul>
        <p class="sp-more reveal"><a href="{FIN_PLANNING}">See financial planning {ARROW}</a></p>
      </div>
    </section>

    <!-- 6. FAQ -->
    <section class="faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">FAQ</p>
          <h2 id="faq-title">Questions owners ask.</h2>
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


os.makedirs(os.path.join(ROOT, PATH), exist_ok=True)
with open(os.path.join(ROOT, PATH, 'index.html'), 'w') as f:
    f.write(page())
print('wrote', PATH)

import site_meta  # noqa: E402

site_meta.apply(ROOT)
