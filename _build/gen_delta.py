"""Write the Delta Air Lines pilots page (airlines/delta/) with the shared layout in airline.py.

usage: python3 -I gen_delta.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - Delta's 2024 Delta Difference report: profit sharing formula (10% of adjusted profits up to $2.5B, 20% above)
    and February 14 Profit Sharing Day.
  - Pilot Money Guy (Delta page): the Delta Pilots Savings Plan (DPSP) and its 18% company contribution; deferred comp.
  - Wealthtender (Delta, updated Nov 2026): the Market Based Cash Balance Plan for contributions over the IRS limit,
    the new nonqualified deferred comp plan, the stock purchase plan, retirement at 65, Salt Lake City hub.
  - Allworth (Delta page): legacy pensions paid by the PBGC or the pre-merger Northwest plan.
  - 360 Aviation Advisors (Delta page, read in a browser): 401(k) at Fidelity with Roth, after-tax contributions and
    Roth conversions; 18% non-elective contribution (a second source); cash balance plan targeting 30% stocks (20-40%);
    company life insurance of 2,500 x the 12-year captain rate on the highest-paying aircraft (about $1.14M); long-term
    disability of 50% of average monthly earnings, no maximum, offsets, tax-free option; DPMA supplement; contract
    amendable 12/2026. (The screenshot Trevor sent was 360's United page; its facts are United's, not used here.)
No logo, livery or Delta branding: Blue Skies isn't affiliated with Delta, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('18%', 'of your eligible pay goes into your 401(k) from Delta, whether or not you save a dollar yourself.'),
          ('Feb&nbsp;14', 'is Delta&rsquo;s Profit Sharing Day, when the year&rsquo;s profit sharing is paid.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('1&nbsp;hr', 'from Springville, Utah, where we&rsquo;re based, to Delta&rsquo;s Salt Lake City hub.')]

ASKS = ['Should my own 401(k) savings be Roth or pre-tax?',
        'What should I do with my profit sharing check?',
        'Is the deferred comp plan worth the risk?',
        'Am I on track to retire at 65?']

# What we plan: each card names the Delta benefit, then what we do with it.
FOCUS = [('coins', 'Your DPSP',
          'Delta puts 18% of your eligible pay into the Delta Pilots Savings Plan at Fidelity. We decide what you add '
          'on top (Roth, pre-tax, or after-tax savings converted to Roth) and how all of it is invested.'),
         ('climb', 'The cash balance plan',
          'Once Delta&rsquo;s contributions reach the IRS limit for your 401(k), the rest goes to a cash balance plan. '
          'It aims for about 30% stocks, so we count it when we set the mix for everything else.'),
         ('paycheck', 'Profit sharing',
          'Delta shares 10% of its adjusted profits up to $2.5 billion, and 20% above that. We decide where each '
          'check goes before it arrives, and plan for the taxes so April holds no surprises.'),
         ('lock', 'Deferred comp',
          'Delta&rsquo;s deferred compensation plan can move taxes on more of your pay into retirement. But until '
          'it&rsquo;s paid, it&rsquo;s a promise from Delta, not money in your name. We weigh the savings against '
          'that risk.'),
         ('medical', 'Losing your medical',
          'Delta&rsquo;s long-term disability pays 50% of your average monthly earnings, with no cap but some offsets, '
          'and has a tax-free option. We check that it covers your bills, and whether extras like DPMA make sense.'),
         ('couple', 'Life insurance',
          'Delta covers your life for about $1.16&nbsp;million: 2,500 times the 12-year captain rate on its top-paying '
          'aircraft. We work out whether your family needs more, or whether that&rsquo;s plenty.'),
         ('pie', 'Too much Delta',
          'Your paycheck, your profit sharing and any company stock all rise and fall with one airline. We keep the '
          'rest of your money spread out, including shares from the stock purchase plan.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: Roth conversions, Social Security and which account to '
          'draw from first. Have an old PBGC or Northwest pension? We help you choose how to take it.'),
         ('bell', 'A new contract',
          'Delta&rsquo;s pilot contract is amendable as of December 31, 2026. Negotiations are ongoing, and the '
          'current contract stays in force until a new one is ratified. When it is, we update your plan and show '
          'you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Delta already puts 18% of my pay into my 401(k). Should I still save on my own?',
        'Usually, yes. Delta&rsquo;s contribution is a strong start, but whether it&rsquo;s enough depends on when you '
        'joined Delta, when you want to stop flying and what you&rsquo;ll need. Saving on your own also gives you a say '
        'in when you pay tax, through Roth or pre-tax. We work out how much to save, and where, as part of your plan.'),
       ('What is Delta&rsquo;s cash balance plan?',
        'It&rsquo;s where Delta&rsquo;s retirement contributions go once they reach the IRS limit on what can go into '
        'your 401(k) in a year, and senior pilots are the most likely to reach it. You may see it called the Market '
        'Based Cash Balance Plan. It&rsquo;s invested cautiously, aiming for about 30% stocks, so we plan '
        'it together with your 401(k), from how you invest to how you&rsquo;ll draw from both.'),
       ('Should I join Delta&rsquo;s deferred compensation plan?',
        'Maybe. Putting off pay can lower your taxes now if you expect a lower tax bracket later. But the money stays a '
        'promise from Delta until it&rsquo;s paid, so if the company ever ran into serious trouble, you could lose it. '
        'We look at your taxes, your savings and how much of your future already rides on Delta before you decide.'),
       ('How should I use my profit sharing?',
        'Decide before it arrives. Good uses include topping up your savings, building your cash cushion, paying off '
        'debt or funding a goal like a home. Profit sharing is taxed as income, and the tax taken out of a bonus check '
        'can be less than what you&rsquo;ll owe, especially at captain pay. We plan for that in your plan&rsquo;s '
        'tax picture.'),
       ('I&rsquo;m based in Salt Lake City. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet local pilots '
        'in person and pilots at every other base by video.'),
       ('Are you part of Delta?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by Delta Air Lines. '
        'We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['Delta&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your 401(k), the cash balance plan, profit sharing and deferred comp all affect each other. And the right moves change as you go from new-hire first officer to senior captain.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and Delta&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='delta', short='Delta', legal='Delta Air Lines',
    desc='Fee-only financial planning for Delta pilots: your DPSP, the cash balance plan, profit sharing, '
         'deferred comp and retirement at 65, planned together.',
    intro='Delta gives its pilots one of the richest benefit packages in the industry, and one of the most complicated. We plan every piece of it together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): the 18% contribution (raised to 18% in 2026); life insurance of 2,500 '
          'x the 12-year captain rate, $1,159,000 in 2026; no tentative agreement yet (ALPA&rsquo;s November 25 '
          'letter: 13 sections open, 4 agreed in principle, economics not yet worked, sessions booked through '
          'December; traditional Section 6 bargaining since August). Update the contract card when a tentative '
          'agreement is reached.',
    glance=GLANCE, photo='crew-walk',
    alt='A captain and a first officer walking through an airport terminal with their rolling bags, a jet parked outside.',
    where_h2='Great benefits.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
