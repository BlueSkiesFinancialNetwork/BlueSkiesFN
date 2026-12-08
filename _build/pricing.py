"""The Pricing page: service selector, planning tiers, tier comparison, investment fees and the fee calculator."""
import json
import math
from html import escape

from common import WING, head, header, footer, cta

# ---------------------------------------------------------------- Prices
# Planning tiers: yearly base (the starting price), yearly ceiling, one-time initial planning fee.
# `bars`: how many of the four wing bars the tier's mark shows (like the stripes on a pilot's epaulettes).
TIERS = [
    dict(key='cadet', name='Cadet', bars=2, base=1800, cap=2800, init=450,
         blurb='Training costs, savings on a starting salary, and the road to the right seat.'),
    dict(key='fo', name='First Officer', bars=3, base=3500, cap=5000, init=875,
         blurb='Fast-rising pay, bigger tax bills and commuting costs, turned into a plan.'),
    dict(key='captain', name='Captain', bars=4, base=5000, cap=9000, init=1250,
         blurb='Tax strategy, retirement timing and protecting your income at peak earnings.'),
]
for t in TIERS:
    t['monthly'] = round(t['base'] / 12)

# Investment management (AUM) bands: band size, rate on its own, rate with a planning tier.
# Investment Management Only is twice the rate with a planning tier.
BANDS = [
    (500_000, 0.0080, 0.0040),
    (500_000, 0.0072, 0.0036),
    (1_000_000, 0.0064, 0.0032),
    (3_000_000, 0.0054, 0.0027),
    (5_000_000, 0.0040, 0.0020),
]
AUM_MAX = sum(b[0] for b in BANDS)  # $10M; above that, "Let's talk"

# What each tier covers, group by group. A row is (label, cells) or (label, cells, link). The cells are Cadet,
# First Officer and Captain: 'y' is a check, 'n' a dash, anything else is shown as text. Inside each group the
# rows run in tier order (every tier, then First Officer and up, then Captain only), so each step up reads like a
# staircase. Labels stay short (2-4 words, under 25 characters) so each fits on one line on a phone.
# A group with `slug` takes its title and icon from the matching checkpoint on the Services page.
YYY, NYY, NNY = 'yyy', 'nyy', 'nny'
COPILOT_PAGE = 'copilot/'
GROUPS = [
    dict(key='together', title='Working together', icon='chat', rows=[
        ('Blue Skies Approach', ('Weekly email',) * 3),
        ('Your financial purpose', YYY),
        ('Money mindset assessment', YYY),
        ('Life & money goals', YYY),
        ('Financial Flight Plan', YYY),
        ('All-in-one dashboard', YYY),
        ('Proactive plan updates', ('4 a year', '6 a year', '8 a year')),
        ('Strategy meetings', ('1 a year', '2 a year', '2 a year')),
        ('Advisor access', ('Standard', 'As needed', 'Priority')),
    ]),
    dict(slug='cash-flow', rows=[
        ('Copilot Money (on us)', YYY, COPILOT_PAGE, 'Copilot Money'),
        ('Spending & saving plan', YYY),
        ('Furlough emergency fund', YYY),
        ('Commuting & crash pads', YYY),
        ('Flight training costs', YYY),
        ('Hour building strategy', YYY),
        ('Financial aid', YYY),
        ('Government assistance', YYY),
        ('Scholarships & grants', YYY),
        ('Pay raise planning', NYY),
        ('Profit-sharing checks', NYY),
        ('Credit card rewards', NYY),
    ]),
    dict(slug='debt-protection', rows=[
        ('Flight training loans', YYY),
        ('Debt payoff plan', YYY),
        ('Loss-of-license coverage', YYY),
        ('Disability insurance', YYY),
        ('Life insurance', YYY),
        ('Credit score improvement', NYY),
        ('Home & car buying', NYY),
        ('Mortgage & refinancing', NYY),
        ('Medical grounding plan', NYY),
        ('Long-term care insurance', NNY),
        ('Home & auto insurance', ('n', 'Gap check', 'Full review')),
        ('Umbrella insurance', ('n', 'Gap check', 'Full review')),
        ('Aircraft purchase', NNY),
    ]),
    dict(slug='investment', rows=[
        ('Asset allocation', YYY),
        ('Asset location', YYY),
        ('Investment audit', YYY),
        ('Rebalancing guidance', YYY),
        ('Company stock strategy', NYY),
        ('529 college savings', NYY),
        ('Trump account setup', NYY),
        ('Other accounts for kids', NYY),
    ]),
    # Set apart to draw the eye; the asterisk points to the risk note under the table.
    dict(key='alternatives', title='Alternative Investments', icon='gem', feature=True, note='alt', rows=[
        ('Real estate & REITs', NNY),
        ('Private equity', NNY),
        ('Private credit', NNY),
        ('Venture capital', NNY),
        ('Oil & gas', NNY),
        ('Opportunity zones', NNY),
    ]),
    dict(slug='tax', rows=[
        ('Pre-tax vs. Roth', YYY),
        ('Gain & loss harvesting', YYY),
        ('Multi-state taxes', NYY),
        ('Commuter taxes', NYY),
        ('Charitable giving', NYY),
        ('Roth conversions', NNY),
        ('Tax return analysis', NNY),
        ('Tax projections', ('n', 'n', 'Twice a year')),
    ]),
    dict(key='retirement', title='Retirement Planning', icon='horizon', rows=[
        ('401(k) contributions', YYY),
        ('IRAs & Solo 401(k)s', YYY),
        ('Mega backdoor Roth', NYY),
        ('Pension & cash balance', NYY),
        ('Profit-sharing plans', NYY),
        ('When can I retire?', NYY),
        ('Early retirement', NNY),
        ('Retirement income plan', NNY),
        ('Social Security timing', NNY),
        ('Medicare planning', NNY),
        ('RMD planning', NNY),
    ]),
    dict(key='benefits', title='Benefits Planning', icon='medal', rows=[
        ('Military & VA benefits', YYY),
        ('Open enrollment', NYY),
        ('Health plans & HSAs', NYY),
        ('Employee stock plans', NYY),
        ('Career & airline moves', NYY),
    ]),
    dict(slug='estate', rows=[
        ('Beneficiary review', YYY),
        ('Account titling', NYY),
        ('Gifts to family', NYY),
        ('Wills & guardians', NYY),
        ('Inheritance planning', NYY),
        ('Trust setup & funding', NNY),
        ('Powers of attorney', NNY),
        ('Healthcare directives', NNY),
        ('Legacy planning', NNY),
    ]),
]
# Shown only with Planning + Investment Management.
INVEST_ROWS = ['Managed portfolio', 'Rebalancing done for you', '401(k) rollovers', 'Performance reports',
               'Independent custodian', 'Discounted rate']

# Notes under the table (NEEDS TREVOR: compliance to approve the wording).
NOTE_ALT = ('Alternative investments carry higher risk, can be hard to sell, and are generally open only to '
            'accredited investors.')
TABLE_NOTES = [
    'Strategy meetings are in person or by video. Priority access means faster replies and more frequent check-ins.',
    'We guide estate planning alongside your attorney, who prepares the documents. We review tax returns but '
    'don&rsquo;t prepare them.',
]

# Each tier card highlights the top struggles at that stage (Trevor's picks); the table has the full list.
# Cards after the first list only what's new at that tier.
CARD_FEATS = {
    'cadet': ['4 proactive plan updates a year', 'Copilot Money (on us)', 'In-depth Financial Flight Plan',
              'Flight training loan analysis', 'Financial aid & scholarships', 'Hour building strategy'],
    'fo': ['6 proactive plan updates a year', 'Pay raise planning', 'Career & airline moves', 'Commuter taxes',
           'Medical grounding plan', 'Mega backdoor Roth'],
    'captain': ['8 proactive plan updates a year', 'Priority advisor access', 'Alternative investments',
                'Tax return analysis', 'Retirement income plan', 'Trusts & legacy planning'],
}


def cells_of(row):
    c = row[1]
    return list(c) if isinstance(c, str) else list(c)


def has(cell):
    return cell != 'n'


# Checks: short labels, staircase order, and card highlights that match the table.
# Long-term care insurance sits with the other insurance rows (Trevor's call), outside the staircase order.
STAIR_EXEMPT = {'Long-term care insurance'}
_labels = {}
for _g in GROUPS:
    _last = 0
    for _row in _g['rows']:
        _l, _c = _row[0], cells_of(_row)
        assert len(_c) == 3 and 2 <= len(_l.replace('&', 'and').split()) <= 4 and len(_l) < 25, _l
        _first = min(i for i, c in enumerate(_c) if has(c))
        assert all(has(c) for c in _c[_first:]), _l  # once included, every higher tier has it too
        if _l not in STAIR_EXEMPT:
            assert _first >= _last, ('out of tier order', _l)
            _last = _first
        _labels[_l] = _c
for _i, _t in enumerate(('cadet', 'fo', 'captain')):
    for _f in CARD_FEATS[_t]:
        if _f in _labels:
            assert has(_labels[_f][_i]) and (_i == 0 or not has(_labels[_f][_i - 1])), _f
    assert CARD_FEATS[_t][0].startswith(_labels['Proactive plan updates'][_i].split()[0] + ' '), _t
assert all(_labels[r[0]] == list(NNY) for g in GROUPS if g['key' if 'key' in g else 'slug'] == 'alternatives' for r in g['rows'])

# Calculator: compares an advisor charging a percentage of assets over 30 years, with 5% yearly growth and fees
# not taken out of the balance. Blue Skies uses each tier's starting price.
CALC_RATES, CALC_RATE, CALC_YEARS, CALC_GROWTH, CALC_TIER = [0.0080, 0.0100, 0.0120], 0.0120, 30, 0.05, 'captain'
# Blue Skies comes out cheaper everywhere except one case Trevor accepted: the Captain tier against an advisor
# charging 0.80%, below this balance, where the page says "you'd pay more". The check below holds the rest.
CALC_MORE_OK = dict(tier='captain', rate=0.0080, below=530_000)
# The slider steps through round amounts: $10K steps to $1M, $50K steps to $5M, $100K steps to $10M.
CALC_STEPS = [(500_000, 1_000_000, 10_000), (1_000_000, 5_000_000, 50_000), (5_000_000, 10_000_000 + 1, 100_000)]
CALC_VALUES = [v for lo, hi, st in CALC_STEPS for v in range(lo, hi, st)]
CALC_MIN, CALC_MAX = CALC_VALUES[0], CALC_VALUES[-1]
CALC_POS = CALC_VALUES.index(1_000_000)

YES = '<span class="pr-yes"><svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.6 6.3l2.2 2.2 4.6-4.9"/></svg><span class="sr-only">Included</span></span>'
NO = '<span class="pr-no"><svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M3 6h6"/></svg><span class="sr-only">Not included</span></span>'


def money(n):
    return f'${round(n):,}'


def pct(r, places=2):
    return f'{r * 100:.{places}f}%'


def aum_fee(v, disc):
    fee, left = 0.0, v
    for size, solo, d in BANDS:
        part = min(left, size)
        fee += part * (d if disc else solo)
        left -= part
        if left <= 0:
            break
    if left > 0:  # above $10M (priced case by case): the calculator uses the lowest rate
        fee += left * (BANDS[-1][2] if disc else BANDS[-1][1])
    return fee


def slider_value(pos):
    return CALC_VALUES[pos]


def tier_wing(n):
    """The wing mark with the first n bars lit and the rest faint."""
    return WING.replace('class="wingmark"', 'class="wingmark tier-wing"').replace(
        '<path ', '<path class="on" ', n).replace('<path d', '<path class="off" d')


# ---------------------------------------------------------------- Sections
def switch():
    # Desktop shows the full name on two lines (lg), tablets a short name (md), phones a shorter one (sm).
    opts = [
        ('both', ('Financial Planning', '+ Investment Management'), 'Planning + Investing', 'Plan + Invest'),
        ('planning', ('Financial Planning', 'Only'), 'Planning Only', 'Planning'),
        ('investing', ('Investment Management', 'Only'), 'Investing Only', 'Investing'),
    ]
    btns = ''.join(
        f'<button class="svc-link pr-opt{" is-active" if k == "both" else ""}" type="button" role="radio" '
        f'aria-checked="{"true" if k == "both" else "false"}" tabindex="{0 if k == "both" else -1}" data-plan-btn="{k}" aria-label="{l1} {l2}">'
        f'<span class="lg"><span>{l1}</span> <span>{l2}</span></span><span class="md">{md}</span><span class="sm">{sm}</span></button>'
        for k, (l1, l2), md, sm in opts)
    return f'''
    <!-- 2. Service selector -->
    <div class="svc-bar pr-switch" data-pr-switch>
      <div class="svc-bar-inner" role="radiogroup" aria-label="Choose a service">{btns}</div>
    </div>
'''


def feat_text(x, rel=''):
    if x == 'Copilot Money (on us)':  # same "Learn more" link as the table row
        return (f'{escape(x)} <a class="pr-more" href="{rel}{COPILOT_PAGE}">Learn more'
                '<span class="sr-only"> about Copilot Money</span></a>')
    if x == 'Alternative investments':  # the asterisk points to the risk note under the cards
        return (f'{escape(x)}<a class="pr-fn" href="#fn-alt-plans" aria-label="See the note on alternative investments">'
                '*</a>')
    return escape(x)


def tiers_block(checkpoints, rel):
    cards = []
    prev = None
    for i, t in enumerate(TIERS):
        feat_head = 'Includes:' if i == 0 else f'Everything in {prev["name"]}, plus:'
        prev = t
        lis = ''.join(f'<li>{YES}<span>{feat_text(x, rel)}</span></li>' for x in CARD_FEATS[t['key']])
        cards.append(f'''
          <article class="pr-card reveal" style="--d:{i * 0.08:.2f}s" aria-labelledby="tier-{t['key']}">
            {tier_wing(t['bars'])}
            <h3 id="tier-{t['key']}">{t['name']}</h3>
            <p class="pr-for">{escape(t['blurb'])}</p>
            <p class="pr-price"><span class="pr-from">from</span><span class="pr-amt">${t['monthly']}</span><span class="pr-per">/mo</span></p>
            <p class="pr-annual">{money(t['base'])}&ndash;{money(t['cap'])} a year</p>
            <p class="pr-init">+ {money(t['init'])} one-time initial planning fee</p>
            <p class="pr-plus" data-plans="both">+ Investment management at 0.40% or less</p>
            <a class="btn btn-scribble" href="{rel}#book" data-book><span class="scribble">See if you're a fit. <span class="arrow" aria-hidden="true">&rarr;</span><svg class="scribble-line" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M3 9.55 C 50 7.92, 150 6.88, 197 7.05 C 198.8 7.26, 198.6 8.06, 196.6 8.25 C 150 9.48, 50 10.92, 3.4 10.75 C 1.6 10.44, 1.7 9.74, 3 9.55 Z"/></svg></span></a>
            <p class="pr-feat-head">{feat_head}</p>
            <ul class="pr-feat">{lis}</ul>
            <a class="pr-all" href="#compare">See everything in {t['name']} <span aria-hidden="true">&darr;</span></a>
          </article>''')
    return f'''
    <!-- 3. Financial planning tiers -->
    <section class="pr-sec pr-tiers" id="plans" data-plans="both planning" aria-labelledby="tiers-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Financial planning</p>
          <h2 id="tiers-title"><span class="pr-h-line">Three seats. Your&nbsp;choice.</span> <span class="pr-h-line">All built around your career.</span></h2>
          <p class="pr-lede">Each seat has a starting price and a top price. Where you land depends on how much you need covered.</p>
        </header>
        <div class="pr-cards">{"".join(cards)}
        </div>
        <div class="pr-fine">
          <p>Billed monthly or quarterly. Monthly prices are the starting yearly fee divided by 12, rounded to the nearest dollar. The initial planning fee is charged once, on top of your first year.</p>
          <p class="pr-fn-note" id="fn-alt-plans"><span aria-hidden="true">*</span> {NOTE_ALT}</p>
        </div>
      </div>
    </section>
'''


def ramp(a, b, n):
    """n colors from hex a to hex b."""
    ca, cb = [int(a[k:k + 2], 16) for k in (1, 3, 5)], [int(b[k:k + 2], 16) for k in (1, 3, 5)]
    return ['#' + ''.join(f'{round(x + (y - x) * i / max(n - 1, 1)):02X}' for x, y in zip(ca, cb)) for i in range(n)]


def compare_block(checkpoints, icon, rel):
    by_slug = {cp['slug']: cp for cp in checkpoints}
    heads = ''.join(
        f'<th scope="col"><span class="pr-th-name">{t["name"]}</span><span class="pr-th-price">from ${t["monthly"]}/mo</span></th>'
        for t in TIERS)

    def cell(c):
        return YES if c == 'y' else NO if c == 'n' else f'<span class="pr-txt">{escape(c)}</span>'

    def row_html(row):
        label = escape(row[0])
        if len(row) > 2:
            label += (f' <a class="pr-more" href="{rel}{row[2]}">Learn more'
                      f'<span class="sr-only"> about {escape(row[3] if len(row) > 3 else "the " + row[0])}</span></a>')
        return f'<tr><th scope="row">{label}</th>' + ''.join(f'<td>{cell(c)}</td>' for c in cells_of(row)) + '</tr>'

    def group(title, ic, color, rows, plans=None, feature=False, note=None):
        attr = (f' data-plans="{plans}"' if plans else '') + (' data-feature' if feature else '')
        mark = (f'<a class="pr-fn" href="#fn-{note}" aria-label="See the note on {title.lower()}">*</a>'
                if note else '')
        trs = ''.join(row_html(r) for r in rows)
        return (f'''
            <tbody class="pr-group{' is-feature' if feature else ''}"{attr}>
              <tr class="pr-group-head"><th scope="colgroup" colspan="4"><span class="pr-g-icon" style="--c:{color}">{ic}</span>{title}{mark}</th></tr>
              {trs}
            </tbody>''')

    groups = []
    colors = iter(ramp('#82CAFF', '#004B8D', sum(1 for g in GROUPS if not g.get('feature'))))
    for g in GROUPS:
        cp = by_slug.get(g.get('slug'))
        title, ic = (cp['title'], cp['icon']) if cp else (g['title'], g['icon'])
        color = '#004B8D' if g.get('feature') else next(colors)
        groups.append(group(title, icon(ic), color, g['rows'], feature=g.get('feature'), note=g.get('note')))
    groups.append(group('Investment Management', icon('climb'), '#2B75B3', [(r, YYY) for r in INVEST_ROWS], plans='both'))
    notes = ''.join(f'\n          <p>{n}</p>' for n in TABLE_NOTES)
    return f'''
    <!-- 4. What each tier covers -->
    <section class="pr-sec pr-compare" id="compare" data-plans="both planning" aria-labelledby="compare-title">
      <div class="wrap">
        <header class="section-head reveal">
          <p class="eyebrow">Compare seats</p>
          <h2 id="compare-title">What each seat covers.</h2>
          <p class="pr-lede">Every seat covers the essentials of your plan. First Officer and Captain go deeper as your finances grow more complex.</p>
        </header>
        <table class="pr-table">
          <caption class="sr-only">What each financial planning seat includes</caption>
          <colgroup><col class="pr-col-label"><col><col><col></colgroup>
          <thead><tr><td class="pr-corner"></td>{heads}</tr></thead>{"".join(groups)}
        </table>
        <!-- NEEDS TREVOR: compliance to approve these notes. -->
        <div class="pr-table-notes">
          <p id="fn-alt"><span aria-hidden="true">*</span> {NOTE_ALT}</p>{notes}
        </div>
      </div>
    </section>
'''


def aum_block():
    rows, lo = [], 0
    for k, (size, solo, disc) in enumerate(BANDS):
        hi = lo + size
        band = f'First {money(size)}' if k == 0 else f'Next {money(size)}'
        span = f'{money(lo if k == 0 else lo + 1)}&ndash;{money(hi)}'
        rows.append(f'<tr><th scope="row"><span class="aum-band">{band}</span><span class="aum-range">{span}</span></th>'
                    f'<td class="aum-solo">{pct(solo)}</td><td class="aum-disc">{pct(disc)}</td></tr>')
        lo = hi
    rows.append(f'<tr class="aum-talk"><th scope="row"><span class="aum-band">Over {money(AUM_MAX)}</span></th>'
                f'<td colspan="2">Let&rsquo;s talk</td></tr>')
    ex = 750_000
    solo_ex, disc_ex = aum_fee(ex, False), aum_fee(ex, True)
    return f'''
    <!-- 5. Investment management fees -->
    <section class="pr-sec aum-sec" id="investment-fees" data-plans="both investing" aria-labelledby="aum-title">
      <div class="wrap aum-grid">
        <div class="aum-text reveal">
          {WING}
          <p class="eyebrow">Investment management</p>
          <h2 id="aum-title"><span data-plans="both">Add planning, and your investment fee is cut in half.</span><span data-plans="investing">A lower rate as your balance grows.</span></h2>
          <p class="aum-lede" data-plans="both">Pair investment management with financial planning and you get our discounted AUM fee. AUM, short for assets under management, is a yearly percentage of the investments we manage for you.</p>
          <p class="aum-lede" data-plans="investing">Investment management on its own is a yearly percentage of the investments we manage for you, also called an AUM (assets under management) fee. The rate drops as your balance grows.</p>
          <div class="aum-callout" data-plans="both">
            <p class="aum-callout-tag">Discounted AUM fee</p>
            <p class="aum-callout-num"><span class="scribble">0.40%<svg class="scribble-line" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M3 9.55 C 50 7.92, 150 6.88, 197 7.05 C 198.8 7.26, 198.6 8.06, 196.6 8.25 C 150 9.48, 50 10.92, 3.4 10.75 C 1.6 10.44, 1.7 9.74, 3 9.55 Z"/></svg></span><span> a year or less</span></p>
            <p class="aum-callout-note">Half our Investment Management Only rate</p>
            <!-- NEEDS TREVOR: compliance to approve the comparison. Its source is the note at the end of this section. -->
            <p class="aum-callout-note aum-callout-vs">At least 60% less than the typical 1.00% advisor fee<a class="pr-fn" href="#fn-typical-fee" aria-label="See the source for the typical advisor fee">*</a></p>
          </div>
          <div class="aum-upsell" data-plans="investing">
            <p>Add financial planning and every rate is cut in half.</p>
            <button class="btn btn-small btn-outline" type="button" data-plan-go="both">See Planning + Investment Management</button>
          </div>
        </div>
        <div class="aum-card reveal" style="--d:0.1s">
          <table class="aum-table">
            <caption class="sr-only">Yearly investment management fee by balance</caption>
            <thead><tr>
              <th scope="col">Your investments</th>
              <th scope="col" class="aum-solo"><span class="lg">Investment Management Only</span><span class="sm">Investing only</span></th>
              <th scope="col" class="aum-disc"><span class="aum-badge" data-plans="both">Discounted</span><span class="lg">With Financial Planning</span><span class="sm">With planning</span></th>
            </tr></thead>
            <tbody>{"".join(rows)}</tbody>
          </table>
          <div class="aum-notes">
            <p>Each rate applies only to the part of your balance in its band.</p>
            <p data-plans="investing">For example, on {money(ex)} you&rsquo;d pay {pct(BANDS[0][1])} on the first $500,000 and {pct(BANDS[1][1])} on the next $250,000: {money(solo_ex)} a year, or {pct(solo_ex / ex)} overall.</p>
            <p data-plans="both">For example, on {money(ex)} you&rsquo;d pay {pct(BANDS[0][2])} on the first $500,000 and {pct(BANDS[1][2])} on the next $250,000: {money(disc_ex)} a year, or {pct(disc_ex / ex)} overall, plus your planning fee.</p>
            <p>Billed monthly or quarterly.</p>
          </div>
        </div>
      </div>
      <div class="wrap">
        <p class="pr-legal" id="fn-typical-fee" data-plans="both"><span aria-hidden="true">*</span> Typical advisor fee: Kitces Research found a median fee of 1% a year for an advisor who charges only on assets, working with a $1&nbsp;million client. Source: Sydney Squires, &ldquo;<a href="https://www.kitces.com/blog/financial-advisors-charge-services-fee-structure-advisory-firm-profession-aum-pricing-insight/" target="_blank" rel="noopener">Trends in Financial Advice Fees: What Financial Advisors Are Actually Charging for Their Services<span class="sr-only"> (opens in a new tab)</span></a>,&rdquo; Kitces.com, June&nbsp;16, 2025.</p>
      </div>
    </section>
'''


def r100(n):
    return int(n / 100 + 0.5) * 100


def calc_numbers(v, tier, both, rate=CALC_RATE):
    """The calculator's figures, worked out the same way as site.js."""
    inv = adv = 0.0
    bal = v
    for _ in range(CALC_YEARS):
        inv += aum_fee(bal, both)
        adv += bal * rate
        bal *= 1 + CALC_GROWTH
    plan = tier['base'] * CALC_YEARS if both else 0
    init = tier['init'] if both else 0
    inv, adv = r100(inv), r100(adv)
    bs = plan + inv + init
    return dict(adv=adv, plan=plan, inv=inv, init=init, bs=bs, save=adv - bs)


# Check every slider stop, tier, advisor fee and service: only the accepted case may show Blue Skies costing more.
for _v in CALC_VALUES:
    for _t in TIERS:
        for _r in CALC_RATES:
            for _both in (True, False):
                if _both and _t['key'] == CALC_MORE_OK['tier'] and _r == CALC_MORE_OK['rate'] and _v < CALC_MORE_OK['below']:
                    continue
                assert calc_numbers(_v, _t, _both, _r)['save'] > 0, (_v, _t['name'], _r, _both)


def big_text(save):
    """The headline: how much less (or more) you'd pay with Blue Skies. Matches site.js."""
    save = r100(abs(save)) * (-1 if save < 0 else 1)
    if save == 0:
        return 'You&rsquo;d pay about the same'
    return f'You&rsquo;d pay about <strong>{money(abs(save))}</strong> {"less" if save > 0 else "more"}'


def calc_block():
    tier = next(t for t in TIERS if t['key'] == CALC_TIER)
    v = slider_value(CALC_POS)
    n = calc_numbers(v, tier, True)
    top = max(n['adv'], n['bs'])
    data = escape(json.dumps({t['key']: dict(name=t['name'], base=t['base'], init=t['init']) for t in TIERS}))
    bands = escape(json.dumps([[s_, a, b] for s_, a, b in BANDS]))
    steps = escape(json.dumps([[lo, hi, st] for lo, hi, st in CALC_STEPS]))
    rates = ''.join(
        f'<button type="button" role="radio" aria-checked="{"true" if r == CALC_RATE else "false"}" '
        f'tabindex="{0 if r == CALC_RATE else -1}" data-v="{r}">{pct(r)}</button>'
        for r in CALC_RATES)
    tiers = ''.join(
        f'<button type="button" role="radio" aria-checked="{"true" if t["key"] == CALC_TIER else "false"}" '
        f'tabindex="{0 if t["key"] == CALC_TIER else -1}" data-v="{t["key"]}">{t["name"]}</button>'
        for t in TIERS)
    f1 = CALC_POS / (len(CALC_VALUES) - 1)
    rate_s, years_s, growth_s = pct(CALC_RATE), f'{CALC_YEARS} years', f'{CALC_GROWTH * 100:g}%'
    lo_all, hi_all = min(t['base'] for t in TIERS), max(t['cap'] for t in TIERS)
    chev = ('<svg class="calc-chev" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5" '
            'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return f"""
    <!-- 6. Fee calculator -->
    <section class="pr-sec calc-sec" id="calculator" data-plans="both investing" aria-labelledby="calc-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Compare</p>
          <h2 id="calc-title">A small percentage adds up.</h2>
          <p class="pr-lede">Slide to your balance and see what you&rsquo;d pay us over {years_s}, compared with an advisor who charges a percentage of everything you invest.</p>
        </header>
        <div class="calc reveal" data-calc data-tiers="{data}" data-bands="{bands}" data-steps="{steps}" data-years="{CALC_YEARS}" data-growth="{CALC_GROWTH}">
          <div class="calc-controls">
            <div class="calc-amount">
              <label class="calc-amount-label" for="calc-assets">Your investments today</label>
              <output class="calc-amount-val" for="calc-assets" data-out="assets">{money(v)}</output>
              <input class="calc-range" type="range" id="calc-assets" min="0" max="{len(CALC_VALUES) - 1}" step="1" value="{CALC_POS}" aria-valuetext="{money(v)}" style="--f:{f1:.4f}">
              <div class="calc-scale" aria-hidden="true"><span>${CALC_MIN // 1000}K</span><span style="left:calc(14px + (100% - 28px) * {f1:.4f})">$1M</span><span>${CALC_MAX // 1_000_000}M</span></div>
            </div>
            <div class="calc-opts">
              <div class="calc-opt">
                <span class="calc-label" id="calc-rate-label"><span class="cc-full">Other advisor charges</span><span class="cc-short">Other advisors</span></span>
                <div class="calc-chips" role="radiogroup" aria-labelledby="calc-rate-label" data-chips="rate">{rates}</div>
              </div>
              <div class="calc-opt" data-plans="both">
                <span class="calc-label" id="calc-tier-label">Your seat</span>
                <div class="calc-chips" role="radiogroup" aria-labelledby="calc-tier-label" data-chips="tier">{tiers}</div>
              </div>
            </div>
          </div>
          <div class="calc-out">
            <div class="calc-result">
              <p class="calc-kicker" data-out="kicker">Starting at {money(v)}, over {years_s}</p>
              <p class="calc-big" data-out="big">{big_text(n['save'])}</p>
              <p class="calc-sub">in total fees than with an advisor who charges <span data-out="rate">{rate_s}</span> a year, if your investments grow {growth_s} a year.</p>
            </div>
            <div class="calc-chart">
              <p class="calc-chart-title">Total fees over {years_s}</p>
              <div class="calc-row">
                <div class="calc-row-top"><span>Advisor charging <span data-out="rate2">{rate_s}</span></span><span class="calc-val" data-out="adv">{money(n['adv'])}</span></div>
                <div class="calc-track"><span class="calc-bar calc-bar-adv" data-bar="adv" style="width:{100 * n['adv'] / top:.2f}%"></span></div>
              </div>
              <div class="calc-row">
                <div class="calc-row-top"><span>Blue Skies</span><span class="calc-val" data-plans="investing" data-out="bs-solo">{money(n['bs'])}</span><button class="calc-val calc-total" type="button" data-plans="both" aria-expanded="false" aria-controls="calc-break" data-break-toggle><span class="sr-only">Blue Skies total </span><span data-out="bs">{money(n['bs'])}</span>{chev}<span class="sr-only">, show how it adds up</span></button></div>
                <div class="calc-track"><span class="calc-bar calc-bar-bs" data-bar="bs" style="width:{100 * n['bs'] / top:.2f}%"></span></div>
                <dl class="calc-break" id="calc-break" data-plans="both" hidden>
                  <div><dt>Financial planning (<span data-out="tier">{tier['name']}</span>, <span data-out="base">{money(tier['base'])}</span> a year)</dt><dd data-out="plan">{money(n['plan'])}</dd></div>
                  <div><dt>Investment management (discounted AUM fee)</dt><dd data-out="inv">{money(n['inv'])}</dd></div>
                  <div><dt>One-time initial planning fee</dt><dd data-out="init">{money(n['init'])}</dd></div>
                </dl>
              </div>
              <p class="calc-hint" data-plans="both">Select the Blue Skies total to see how it adds up.</p>
            </div>
          </div>
          <p class="sr-only" aria-live="polite" data-out="live"></p>
          <p class="calc-note">Hypothetical illustration. Assumes a <span data-out="n-start">{money(v)}</span> starting balance that grows {growth_s} a year for {years_s}, with no deposits or withdrawals, fees that are not taken out of the balance, and each year&rsquo;s fees figured on that year&rsquo;s starting balance at today&rsquo;s rates. Compares an advisor charging <span data-out="n-rate">{rate_s}</span> of assets a year with <span data-plans="both">Blue Skies&rsquo; <span data-out="n-tier">{tier['name']}</span> fee at its starting price of <span data-out="n-base">{money(tier['base'])}</span> a year, our tiered investment management fee and the one-time <span data-out="n-init">{money(tier['init'])}</span> initial planning fee. Planning fees range from {money(lo_all)} to {money(hi_all)} a year, depending on your seat and the complexity of your plan.</span><span data-plans="investing">our tiered Investment Management Only fee.</span> Balances above {money(AUM_MAX)} are figured at our lowest rate. The {growth_s} return is an assumption, not a prediction, and actual returns will vary. Past performance does not guarantee future results. See our Form ADV Part 2A for details.</p>
        </div>
      </div>
    </section>
"""


def notes_block():
    notes = [
        (None, 'Fee-only.', 'You pay us directly. We don’t earn commissions or sell products.'),
        (None, 'Billed monthly or quarterly.', 'For financial planning and investment management alike.'),
        ('both planning', 'One-time initial planning fee.', '$450, $875 or $1,250 depending on your seat, charged once on top of your first year.'),
        ('both investing', f'Over {money(AUM_MAX)}?', 'Let’s talk about investment management pricing for larger portfolios.'),
    ]
    lis = ''.join(
        f'<li class="reveal" style="--d:{i * 0.06:.2f}s"{f" data-plans=\"{p}\"" if p else ""}><strong>{escape(t)}</strong><span>{escape(d)}</span></li>'
        for i, (p, t, d) in enumerate(notes))
    return f'''
    <!-- 7. Good to know -->
    <section class="pr-sec pr-notes" aria-labelledby="notes-title">
      <div class="wrap">
        <h2 id="notes-title" class="pr-notes-title reveal">Good to know</h2>
        <ul class="pr-notes-list">{lis}</ul>
      </div>
    </section>
'''


def biz_strip(rel):
    # Shown with every service choice: business owners find their own plan pricing from here.
    return f'''
    <!-- 8. Business owners: their retirement plan pricing is on their own page -->
    <section class="biz-strip-sec pr-biz" aria-labelledby="pr-biz-title">
      <div class="wrap">
        <div class="biz-strip reveal">
          <div class="biz-strip-text">
            <p class="eyebrow">For business owners</p>
            <h2 id="pr-biz-title">Looking for retirement plan pricing?</h2>
            <p>Pricing for your company&rsquo;s retirement plan is on our page for business owners.</p>
          </div>
          <a class="btn" href="{rel}business-owners/#pricing">See retirement plan pricing <span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
      </div>
    </section>
'''


def pricing_page(rel, icons, steps, checkpoints, icon):
    return (
        head(rel, 'Pricing for Pilot Financial Planning | Blue Skies',
             'Fee-only pricing for pilots: financial planning from $150 a month, and investment management '
             'fees that drop as your balance grows.')
        + header(rel, current='pricing', page='pricing/')
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero pr-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Pricing</p>
        <h1 id="page-title">Choose your flight plan.</h1>
        <p class="svc-intro">Financial planning, investment management, or both. We&rsquo;re fee-only, so you pay us directly and we never earn commissions.</p>
      </div>
    </section>
    <div class="pr-body" data-pricing data-plan="both">
{switch()}{tiers_block(checkpoints, rel)}{compare_block(checkpoints, icon, rel)}{aum_block()}{calc_block()}{notes_block()}{biz_strip(rel)}    </div>
{cta(rel)}  </main>
'''
        + footer(rel)
    )
