"""Write the Alaska Airlines pilots page (airlines/alaska/) with the shared layout in airline.py.

usage: python3 -I gen_alaska.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - Allworth (Alaska page): Alaska pilots have the PISP/401(k) and the A-Plan pension; the PISP offers Fidelity
    BrokerageLink; Alaska Airlines and ALPA benefits.
  - Smooth Landing / slretire.com (Alaska page, reviewed November 2026): the pilots' 401(k) plan (PISP) with Fidelity
    BrokerageLink; benefits changing with the Hawaiian combination; mandatory retirement at 65.
  - Alaska Air Group careers ("Why work for us", written for all work groups): a 401(k) program, an employee stock
    purchase plan, annual bonus plans; benefits vary by company and work group.
  - ILS Financial (Alaska pilot guide, mid-2026, citing SEC filings, ALPA MEC material and the Alaska newsroom): the
    A-Plan (Fixed Income Retirement Plan) closed to new pilots around January 1, 2010, about 94% funded, active and not
    with the PBGC; pilots hired before then chose full accrual or a soft freeze with a bigger PISP contribution; the
    PISP's non-elective contribution "commonly reported around 17%" (secondary sources); Roth, after-tax, in-plan
    conversion and true-up all unconfirmed; Performance-Based Pay is scorecard-based (safety, guests, cost,
    sustainability, profit), about 11.46% of pay for pilots for 2024; the IRS-limit "spill" into taxable pay with no
    pilot deferred comp and no cash balance plan; ALPA's voluntary Prudential disability plan and a contractual
    loss-of-license benefit administered by Harvey Watt; the 2022 contract, extended in 2024 for pay, amendable
    March 2, 2027; the joint Hawaiian contract still being negotiated as of mid-2026.
  - Alaska newsroom (2024 extension): pilots ratified a two-year extension with 97%; the October 2022 contract brought
    "greater retirement contributions"; about 3,400 Alaska pilots.
  - Aero Crew News (November 10, 2026, from the ALPA ALA-HAL TA Guide): the joint contract tentative agreement would
    raise company 401(k) contributions to 18% for all defined-contribution participants, with the company paying plan
    administrative costs; new pay rates from January 31, 2027; Performance-Based Pay targeting 5%; four years,
    amendable January 30, 2031. Web search: ratification vote December 1-22, 2026.
  - Pilot Money Guy has no Alaska-specific page; 360 Aviation Advisors has none (404). ALPA's own pages refused
    automated access (a bot check) and were not read.
No logo, livery or Alaska branding: Blue Skies isn't affiliated with Alaska, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('17%', 'of your eligible pay goes into your PISP from Alaska if you&rsquo;re not earning a pension. The '
                  'joint contract would make it 18%.'),
          ('2010', 'is about when the A-Plan pension closed to new pilots. Hired before then? The track you chose '
                   'still shapes your retirement.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('2027', 'is when the joint Alaska and Hawaiian pilot contract would start, if pilots ratify it. Your '
                   'benefits change with it.')]

ASKS = ['What does the joint contract change for me?',
        'What is my A-Plan pension worth?',
        'What should I do with my bonus check?',
        'Am I on track to retire at 65?']

# What we plan: each card names the Alaska benefit, then what we do with it.
FOCUS = [('coins', 'Your PISP',
          'Alaska puts a share of your pay into your Pilots&rsquo; Investment and Savings Plan at Fidelity, whether '
          'or not you save yourself. We decide what you add on top, pre-tax or Roth, and how all of it is '
          'invested, from the plan&rsquo;s funds to BrokerageLink.'),
         ('shield', 'The A-Plan pension',
          'Hired before about 2010? You may have a pension from Alaska&rsquo;s A-Plan: full, reduced or frozen, '
          'depending on the track you chose in 2009. We work out what it&rsquo;s worth, and when and how to take it.'),
         ('paycheck', 'Performance-Based Pay',
          'Alaska&rsquo;s bonus is scored on safety, guests, costs and profit, so it swings from year to year. We plan '
          'with a cautious number, decide where the check goes before it arrives, and plan for the tax.'),
         ('clock', 'Cash over the cap',
          'The IRS caps what can go into your PISP each year, from you and Alaska together. Past that, Alaska&rsquo;s '
          'share comes to you as taxable pay. Pilots call it the spill. We plan for when it starts and where it goes.'),
         ('pie', 'The stock purchase plan',
          'Alaska lets you buy its stock through payroll. But your paycheck and your bonus already ride on Alaska. We '
          'decide how much to buy, when to sell, and plan for the taxes.'),
         ('medical', 'Losing your medical',
          'Your contract includes loss-of-license coverage, and ALPA offers extra disability coverage you pay for '
          'yourself. We check how they fit together, and that they cover your bills.'),
         ('climb', 'One seniority list',
          'When Alaska and Hawaiian pilots join one list, your number can move, and with it your seat, your base and '
          'your pay. We update your plan as it settles.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: when to start your A-Plan pension, Roth conversions, '
          'Social Security and which account to draw from first.'),
         ('bell', 'A new contract',
          'The joint contract with Hawaiian pilots would raise Alaska&rsquo;s 401(k) contribution to 18% and bring new '
          'pay rates in 2027. Whatever the vote, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Alaska already puts 17% of my pay into my PISP. Should I still save on my own?',
        'Usually, yes. Alaska&rsquo;s contribution is a strong start, but whether it&rsquo;s enough depends on when '
        'you joined Alaska, when you want to stop flying and what you&rsquo;ll need. Saving on your own also gives '
        'you a say in when you pay tax. We work out how much to save, and where, as part of your plan.'),
       ('What happens when I hit the IRS limit?',
        'The IRS caps the total that can go into your PISP in a year, from you and Alaska together. Once you reach '
        'it, the rest of Alaska&rsquo;s contribution is paid to you as taxable pay, and there&rsquo;s no separate '
        'plan for pilots to catch it. We work out when that will happen, and send the money somewhere useful, like '
        'an IRA, an HSA or an investment account, instead of letting it sit in checking.'),
       ('I&rsquo;m in the A-Plan. What should I know?',
        'The A-Plan is Alaska&rsquo;s pilot pension. It closed to new pilots around 2010. In 2009, pilots already at '
        'Alaska chose one of three tracks: the full pension with a small PISP contribution, a smaller pension with '
        'a bigger one, or a frozen pension with the biggest. So two pilots with similar seniority can have very '
        'different plans. We find out which track you&rsquo;re on and build your '
        'plan around it.'),
       ('How does the joint contract with Hawaiian change my plan?',
        'If pilots ratify it, Alaska and Hawaiian pilots will share one contract. Alaska&rsquo;s 401(k) contribution '
        'rises to 18%, the company pays the plan&rsquo;s fees, new pay rates start in 2027, and the two seniority '
        'lists become one. We update your plan as soon as the result is in.'),
       ('I live in Utah but fly for Alaska. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah pilots '
        'in person, wherever their Alaska base is, and pilots everywhere else by video.'),
       ('Are you part of Alaska?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by Alaska '
        'Airlines. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['Alaska&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your PISP, the A-Plan pension, Performance-Based Pay and the IRS limits all affect each other. And with Hawaiian joining, the rules are changing too.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and Alaska&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='alaska', short='Alaska', legal='Alaska Airlines',
    desc='Fee-only financial planning for Alaska pilots: your PISP, the A-Plan pension, Performance-Based Pay, '
         'the Hawaiian merger and retirement at 65, planned together.',
    intro='Alaska pilots have a 401(k) built on company money, a pension for some, a bonus that moves with the scorecard and a merger with Hawaiian still settling. We plan every piece together, around your seat, your seniority and your last trip at 65.',
    needs='UPDATE AFTER THE VOTE: the joint Alaska-Hawaiian contract vote runs December 1-22, 2026; if it is '
          'ratified, change the 17% to 18% and the 2027 fact, FAQ and bell card to describe the contract in force '
          '(amendable January 30, 2031); if it fails, drop the 18%. Trevor confirmed (December 2026): 17% for '
          'pilots with no pension, since January 1, 2024. The 2009 tracks were the full pension plus 3%, a 1.0% '
          'pension plus 8% rising to 11%, or a pension frozen at 2009 service plus 13.5%; the plan&rsquo;s federal '
          'filing shows 4.5% to 17%; current rates for A-Plan pilots are unknown (Alaska ALPA&rsquo;s retirement '
          'committee would know). The filing data allows pre-tax, Roth and after-tax money, unconfirmed in plan '
          'documents, so the page mentions Roth but not the mega-backdoor Roth. The stock purchase plan exists '
          '(updated May 2026); its discount is unconfirmed. Performance-Based Pay, the spill, ALPA&rsquo;s '
          'Prudential plan and Harvey Watt are from ILS Financial.',
    glance=GLANCE, photo='takeoff-roll',
    alt='A captain&rsquo;s hand on the throttles as the airliner rolls down a runway toward snowy mountains.',
    where_h2='A merger in motion.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
