"""The Blue Skies Copilot Money Program page (copilot/index.html). Called from gen_services.py.

Copilot Money's name is used in text only: no Copilot logo or app screenshots (no permission yet), and none of
Copilot's App Store ratings or reviews (third-party ratings and testimonials need disclosures on an adviser's site).
Facts about the app come from copilot.money (homepage, FAQ, Households release notes), December 2026.
"""
from common import WING, head, header, footer, cta, client_login_href, COPILOT_LOGIN, COPILOT_DOWNLOAD, EXT

COPILOT_PRIVACY = 'https://www.copilot.money/privacy-and-security'

SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{}</svg>'
ICONS = {
    'paycheck': '<rect x="4" y="5.5" width="16" height="14" rx="2.2"/><path d="M4 9.5h16M8.5 3.5v4M15.5 3.5v4"/><path d="M8 13.5h2.5M13.5 13.5H16M8 16.5h2.5"/>',
    'meal': '<path d="M6.2 3.5v5a2.6 2.6 0 0 0 5.2 0v-5"/><path d="M8.8 3.5v17"/><path d="M17.6 20.5V3.5c-2.1 1.2-3.2 3.7-3.2 6.5 0 1.7 1 2.8 3.2 3"/>',
    'bed': '<path d="M3.5 18.5V7"/><path d="M3.5 14h17v4.5"/><path d="M20.5 14v-2.2a2.8 2.8 0 0 0-2.8-2.8H11v5"/><circle cx="7.2" cy="11" r="1.8"/>',
    'shield': '<path d="M12 3.6l7 2.6v5.1c0 4.4-3 7.9-7 9.2-4-1.3-7-4.8-7-9.2V6.2z"/><path d="M8.9 12.1l2.2 2.2 4.1-4.2"/>',
    'couple': '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="16.6" cy="9.6" r="2.4"/><path d="M16 14.2c2.4-.2 4.2 1.3 4.6 4.3"/>',
    'tag': '<path d="M3.8 12.6V5.3a1.5 1.5 0 0 1 1.5-1.5h7.3l7.6 7.6a1.5 1.5 0 0 1 0 2.1l-5.2 5.2a1.5 1.5 0 0 1-2.1 0z"/><circle cx="8.3" cy="8.3" r="1.3"/>',
    'pie': '<path d="M11 4.6A7.5 7.5 0 1 0 19.4 13H11z"/><path d="M14 3.6v6.4h6.4A6.4 6.4 0 0 0 14 3.6z"/>',
    'repeat': '<path d="M16.6 3.8l2.6 2.6-2.6 2.6"/><path d="M4.8 11.4V10a3.6 3.6 0 0 1 3.6-3.6h10.8"/><path d="M7.4 20.2l-2.6-2.6 2.6-2.6"/><path d="M19.2 12.6V14a3.6 3.6 0 0 1-3.6 3.6H4.8"/>',
    'climb': '<path d="M4 17.5l5-5 3.5 3L20 8"/><path d="M15.5 8H20v4.5"/>',
    'bell': '<path d="M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 1.8H5z"/><path d="M10 20.4a2.1 2.1 0 0 0 4 0"/>',
    'chat': '<path d="M4.5 7a2.5 2.5 0 0 1 2.5-2.5h10A2.5 2.5 0 0 1 19.5 7v6a2.5 2.5 0 0 1-2.5 2.5h-5.6L7 19v-3.5A2.5 2.5 0 0 1 4.5 13z"/><path d="M8.5 9h7"/><path d="M8.5 12h4.5"/>',
    'eye': '<path d="M2.8 12s3.4-6 9.2-6 9.2 6 9.2 6-3.4 6-9.2 6-9.2-6-9.2-6z"/><circle cx="12" cy="12" r="2.6"/>',
    'key': '<circle cx="8" cy="15" r="3.6"/><path d="M10.6 12.4L18.4 4.6M15.6 7.4l2.2 2.2M13.4 9.6l1.7 1.7"/>',
    'lock': '<rect x="5" y="10.5" width="14" height="9.5" rx="2.2"/><path d="M8.2 10.5V8a3.8 3.8 0 0 1 7.6 0v2.5"/><path d="M12 14.2v2.2"/>',
    'user': '<circle cx="12" cy="8.4" r="3.6"/><path d="M4.8 20c.9-3.9 3.7-6 7.2-6s6.3 2.1 7.2 6"/>',
    'devices': '<rect x="2.8" y="5" width="13.4" height="9.6" rx="1.6"/><path d="M1.8 17.6h15.4"/><rect x="17.4" y="8.4" width="4.8" height="10" rx="1.2"/>',
}


def ic(name):
    return SVG.format(ICONS[name])


SCRIBBLE = ('<svg class="scribble-line" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            '<path d="M3 9.55 C 50 7.92, 150 6.88, 197 7.05 C 198.8 7.26, 198.6 8.06, 196.6 8.25 C 150 9.48, 50 10.92, 3.4 10.75 '
            'C 1.6 10.44, 1.7 9.74, 3 9.55 Z"/></svg>')


def ext_link(href, text, cls=''):
    """A link to another company's site: opens in a new tab and says so to screen readers."""
    c = f' class="{cls}"' if cls else ''
    if 'btn' in cls:  # buttons never wrap
        return (f'<a{c} href="{href}" target="_blank" rel="noopener">{text}'
                f'<span class="sr-only"> (opens in a new tab)</span>{EXT}</a>')
    lead, _, last = text.rpartition(' ')  # in running text, keep the last word and the arrow on one line
    lead = lead + ' ' if lead else ''
    return (f'<a{c} href="{href}" target="_blank" rel="noopener">{lead}<span class="ext-tail">{last}'
            f'<span class="sr-only"> (opens in a new tab)</span>{EXT}</span></a>')


def demo_card():
    """An example month, drawn in Blue Skies' own style. Not a picture of the Copilot app."""
    cats = [('Crash pad', 350, 350, ''), ('Trip meals', 280, 310, 'of $310 per diem'),
            ('Commuting &amp; parking', 185, 240, ''), ('Groceries', 520, 650, '')]
    rows = ''.join(
        f'<li><span class="cm-cat">{name}</span><span class="cm-amt">${spent:,}{f" <small>{note}</small>" if note else ""}</span>'
        f'<span class="cm-bar"><span style="--w:{round(spent / budget * 100)}%"></span></span></li>'
        for name, spent, budget, note in cats)
    spent, budget = 3140, 4200
    r, c = 52, 2 * 3.14159265 * 52
    dash = round(c * spent / budget, 1)
    return f'''
    <div class="wrap cm-demo-wrap">
      <div class="cm-demo" aria-hidden="true">
        <div class="cm-demo-pane cm-demo-ring">
          <p class="cm-demo-label">Example month</p>
          <div class="cm-ring">
            <svg viewBox="0 0 128 128"><circle class="track" cx="64" cy="64" r="{r}"/><circle class="arc" cx="64" cy="64" r="{r}" stroke-dasharray="{dash} {round(c, 1)}"/></svg>
            <p><strong>${spent:,}</strong><span>of ${budget:,} budget</span></p>
          </div>
        </div>
        <div class="cm-demo-pane">
          <p class="cm-demo-label">Where it went</p>
          <ul class="cm-cats">{rows}</ul>
        </div>
        <div class="cm-demo-pane cm-demo-goal">
          <p class="cm-demo-label">Cash cushion</p>
          <p class="cm-goal-num"><strong>$18,400</strong><span>of $24,000 goal</span></p>
          <span class="cm-bar cm-bar-lg"><span style="--w:77%"></span></span>
          <p class="cm-demo-label cm-nw-label">Net worth</p>
          <svg class="cm-spark" viewBox="0 0 220 56" preserveAspectRatio="none"><path class="fill" d="M0 48 L22 46 L44 47 L66 40 L88 41 L110 34 L132 30 L154 31 L176 22 L198 17 L220 10 L220 56 L0 56 Z"/><path class="line" d="M0 48 L22 46 L44 47 L66 40 L88 41 L110 34 L132 30 L154 31 L176 22 L198 17 L220 10"/></svg>
        </div>
      </div>
    </div>
'''


def steps(items, cls):
    lis = []
    for i, (title, text) in enumerate(items):
        lis.append(f'<li class="{cls} reveal" style="--d:{i * 0.1:.1f}s"><span class="cm-num">0{i + 1}</span>'
                   f'<h3>{title}</h3><p>{text}</p></li>')
    return ''.join(lis)


def cards(items, cls, icon_cls='cm-ic'):
    out = []
    for i, (icon_name, title, text) in enumerate(items):
        out.append(f'<li class="{cls} reveal" style="--d:{(i % 3) * 0.1:.1f}s"><span class="{icon_cls}">{ic(icon_name)}</span>'
                   f'<h3>{title}</h3><p>{text}</p></li>')
    return ''.join(out)


FAQ = [
    ('Is Copilot Money included in my plan?',
     'Yes. Copilot Money is included in every seat: Cadet, First Officer and Captain. Blue Skies pays for your '
     'Copilot subscription, which renews each year along with your planning agreement. You can compare the seats '
     'on our <a href="{rel}pricing/">pricing page</a>.'),
    ('I already use Copilot Money. Can I keep my account?',
     'Yes. We work with the account you already have, so your history and categories stay right where they are.'),
    ('Is there an Android app?',
     'No. Copilot Money has apps for iPhone, iPad and Mac. On an Android phone or a Windows computer, '
     'you can use the web version in any browser.'),
    ('Is this the same as Microsoft Copilot?',
     'No. Copilot Money is an independent budgeting app. It isn&rsquo;t related to Microsoft Copilot.'),
]
# NEEDS TREVOR: how a new client gets Copilot (invite link or code).


def copilot_page(REL):
    faq = ''.join(
        f'''
          <details class="faq-item" name="faq">
            <summary>{q}<span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{a.format(rel=REL, privacy=ext_link(COPILOT_PRIVACY, 'privacy and security page'))}</p></div>
          </details>''' for q, a in FAQ)

    how = steps([
        ('Copilot tracks the real numbers.',
         'Copilot pulls in every transaction from your bank, card and investment accounts and sorts each one for you. You see where every penny goes without having to track it yourself.'),
        ('Your plan sets the targets.',
         'Your Spending &amp; Saving Plan sets what to spend, save and pay down each month. Those targets become your budgets in Copilot.'),
        ('We adjust together.',
         'When we meet, we go over Copilot with you and adjust the plan for upgrades, contract changes, a new base or a new baby.'),
    ], 'cm-step')

    pilot = cards([
        ('paycheck', 'Paychecks that change every month.',
         'Reserve months, line months, premium pay and profit-sharing checks. Copilot&rsquo;s cash flow charts show what really came in, so your plan works from real numbers you don&rsquo;t have to consciously track.'),
        ('meal', 'Per diem.',
         'Tag what you spend on trips, like meals and coffee, and see how it stacks up against the per diem on your paycheck.'),
        ('bed', 'Crash pads and commuting.',
         'Tag crash pad rent, airport parking and hotel nights to see what living away from your base really costs each year.'),
        ('shield', 'A cushion for rough patches.',
         'Airline careers run in cycles. Track the emergency fund we size for you as a savings goal, so you can see you&rsquo;re covered if a furlough comes.'),
        ('couple', 'Pilot couples and families.',
         'Add up to two people to your Copilot account at no extra cost. Each gets their own login, and personal and joint accounts sit side by side.'),
    ], 'cm-pcard')

    feats = cards([
        ('tag', 'Sorts your spending.', 'Every transaction is put in a category for you, and Copilot learns your habits over time.'),
        ('pie', 'Budgets from real spending.', 'Your first budget starts from what you actually spend. Money you don&rsquo;t spend can roll over to next month.'),
        ('repeat', 'Catches subscriptions.', 'Every subscription and recurring bill in one list, including the ones you forgot you had.'),
        ('climb', 'Investments and net worth.', 'Checking, savings, cards, loans and investments add up to your net worth, kept current every day.'),
        ('bell', 'Alerts that matter.', 'A heads-up for low balances, big charges and payday.'),
        ('chat', 'Answers about your money.', 'Copilot&rsquo;s AI assistant answers questions about your own numbers, like what you spent on dining last month. For advice, you have us.'),
    ], 'cm-feat')

    privacy = cards([
        ('eye', 'Read-only connections.', 'Copilot can see your balances and transactions. It can&rsquo;t move money.'),
        ('key', 'No stored bank passwords.', 'Copilot connects through secure data providers and doesn&rsquo;t keep your bank login.'),
        ('lock', 'Encrypted and kept private.', 'Your data is encrypted, and Copilot doesn&rsquo;t use it to train outside AI models.'),
        ('user', 'We don&rsquo;t log in to it.', 'Your Copilot account belongs to you. When we meet, you show us what you&rsquo;d like to go over.'),
    ], 'cm-pv')

    start = steps([
        ('Book an intro call.', 'A short call to talk through your career, your goals and whether Blue Skies is the right fit.'),
        ('Set up Copilot Money.', 'Once you&rsquo;re a client, we help you set up Copilot Money as part of your plan. The subscription is on us.'),
        ('Connect your accounts.', 'Link your bank, card and investment accounts. From then on, Copilot keeps your numbers current.'),
    ], 'cm-sstep')

    return (
        head(REL, 'Copilot Money Program | Blue Skies',
             'Every Blue Skies planning client gets Copilot Money, a budgeting app for iPhone, iPad, Mac and the web, '
             'and Blue Skies covers the cost. Copilot keeps track of where your money goes. We help you plan where it goes next.')
        + header(REL, current='services', page='copilot/')
        + f'''
  <main id="main">
    <!-- 1. Landing -->
    <section class="page-hero svc-hero cm-hero" aria-labelledby="page-title">
      <div class="wrap">
        <p class="eyebrow">Included in every seat</p>
        <h1 id="page-title">The Blue Skies<br> <span class="cm-h1-line">Copilot Money Program.</span></h1>
        <p class="svc-intro">Every Blue Skies planning client gets Copilot Money, a budgeting app for iPhone, iPad, Mac and the web, and Blue Skies covers the cost. Copilot keeps track of where your money goes. We help you plan where it goes next.</p>
        <div class="hero-cta cm-hero-cta">
          <a class="btn btn-light btn-lg btn-scribble" href="#book" data-book><span class="scribble">See if you're a fit. <span class="arrow" aria-hidden="true">&rarr;</span>{SCRIBBLE}</span></a>
          {ext_link(COPILOT_LOGIN, 'Already a client? Open Copilot Money', 'cm-hero-link')}
        </div>
      </div>
    </section>
{demo_card()}
    <!-- 2. How we use it together -->
    <section class="cm-how" aria-labelledby="cm-how-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">How we use it together</p>
          <h2 id="cm-how-title">You track. We plan.</h2>
          <p class="cm-lede">Copilot keeps an eye on your money every day. We use what it shows to keep your plan on course.</p>
        </header>
        <ol class="cm-steps">{how}</ol>
      </div>
    </section>

    <!-- 3. Built for pilot life -->
    <section class="cm-pilot" aria-labelledby="cm-pilot-title">
      <div class="wrap">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">Built for pilot life</p>
          <h2 id="cm-pilot-title"><span class="cm-h-line">Pilot money is different.</span> <span class="cm-h-line">Copilot Money keeps up.</span></h2>
        </header>
        <ul class="cm-pgrid">{pilot}</ul>
      </div>
    </section>

    <!-- 4. What it does -->
    <section class="cm-features" aria-labelledby="cm-feat-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">What it does</p>
          <h2 id="cm-feat-title">What Copilot Money does.</h2>
          <p class="cm-lede">Copilot connects to more than 16,000 US banks, card companies and brokerages, so every account lives in one app.</p>
        </header>
        <ul class="cm-fgrid">{feats}</ul>
        <p class="cm-platforms reveal"><span class="cm-ic">{ic('devices')}</span>Works on iPhone, iPad and Mac, and on the web in any browser.</p>
      </div>
    </section>

    <!-- 5. Privacy and security -->
    <section class="cm-privacy" aria-labelledby="cm-pv-title">
      <div class="wrap cm-pv-layout">
        <header class="section-head reveal">
          {WING}
          <p class="eyebrow">Privacy and security</p>
          <h2 id="cm-pv-title">Your data stays yours.</h2>
          <p class="cm-lede">Your spending is your business. Copilot never sells your data, and there are no ads.</p>
          <p class="cm-pv-more">{ext_link(COPILOT_PRIVACY, 'Read Copilot&rsquo;s privacy and security page')}</p>
        </header>
        <ul class="cm-pvgrid">{privacy}</ul>
      </div>
    </section>

    <!-- 6. Where your plan lives: Copilot and the RightCapital client portal -->
    <section class="cm-where" aria-labelledby="cm-where-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Your client apps</p>
          <h2 id="cm-where-title">Where your plan lives.</h2>
          <p class="cm-lede">Two apps, two jobs. Copilot Money tracks your spending from day to day. Your Blue Skies client portal holds the plan itself.</p>
        </header>
        <div class="cm-apps">
          <article class="cm-app reveal">
            <p class="cm-app-tag">Everyday spending</p>
            <h3>Copilot Money</h3>
            <p>Budgets, subscriptions and net worth in one place. It&rsquo;s where you check in between our meetings.</p>
            <p class="cm-app-links">{ext_link(COPILOT_LOGIN, 'Open Copilot Money', 'btn btn-small cm-btn')}{ext_link(COPILOT_DOWNLOAD, 'Get the app', 'cm-app-link')}</p>
          </article>
          <article class="cm-app cm-app-portal reveal" style="--d:0.1s">
            <p class="cm-app-tag">Your Financial Flight Plan</p>
            <h3>Blue Skies client portal</h3>
            <p>Your Financial Flight Plan, and a secure vault for the documents that go with it. Built on RightCapital, with an app for your phone too.</p>
            <!-- NEEDS TREVOR: his personalized RightCapital client login link (CLIENT_PORTAL in common.py). -->
            <p class="cm-app-links"><a class="btn btn-light btn-small cm-btn" {client_login_href()}>Client login <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
          </article>
        </div>
      </div>
    </section>

    <!-- 7. Getting started -->
    <section class="cm-start" aria-labelledby="cm-start-title">
      <div class="wrap">
        <header class="section-head center reveal">
          {WING}
          <p class="eyebrow">Getting started</p>
          <h2 id="cm-start-title">Three steps to get going.</h2>
        </header>
        <!-- NEEDS TREVOR: how a new client gets Copilot (invite link or code), to make step 2 specific. -->
        <ol class="cm-sgrid">{start}</ol>
      </div>
    </section>

    <!-- 8. FAQ -->
    <section class="faq cm-faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <header class="section-head reveal">
          {WING}
          <h2 id="faq-title">Questions about Copilot.</h2>
        </header>
        <div class="reveal">
          <div class="faq-list" data-faq>{faq}
          </div>
          <p class="cm-note">Copilot Money and RightCapital are independent companies. Their own terms and privacy policies apply to your use of their apps.</p>
        </div>
      </div>
    </section>
{cta(REL)}  </main>
'''
        + footer(REL)
    )
