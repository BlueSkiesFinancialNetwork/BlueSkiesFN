"""Write the Southwest Airlines pilots page (airlines/southwest/) with the shared layout in airline.py.

usage: python3 -I gen_southwest.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - Southwest's SWA Total Rewards site (rendered in a browser; written for all employees):
      401(k): pilots are covered by a separate retirement savings plan administered by SWAPA, with Schwab
      Participant Services. Profit sharing: paid as a contribution to a retirement account, subject to Board
      approval, for employees credited with 1,000 vesting hours (190 hours for each month with at least one trip,
      so trips in at least six months). ESPP: Southwest stock through payroll deductions at a 10% discount,
      dividends reinvested, administered by Fidelity; consider the taxes.
  - 360 Aviation Advisors (Southwest page, read in a browser): 401(k) at Charles Schwab with pre-tax, Roth,
    after-tax contributions and Roth conversions; target date funds, index funds and a self-directed brokerage
    window; 18% non-elective contribution; profit sharing administered by Empower; ESPP at Fidelity; a Market Based
    Cash Balance Plan with a 2% automatic contribution and a 40% stock target; three nonqualified plans; $800k
    company life insurance and $800k AD&D; long-term disability of 50% of monthly base earnings (figured
    differently before and after two years of seniority, or after a long leave); SWAPA plus-up disability through
    MetLife; contract amendable 2028.
  - Pilot Money Guy (Southwest page): the 415(c) total-additions limit binds first; after-tax money and in-plan Roth
    conversions if the plan allows; mandatory age 65.
  - Allworth (Southwest page): the 401(k), Profit Sharing, 401(a), Excess Benefit and Top Hat plans; Schwab PCRA.
No logo, livery or Southwest branding: Blue Skies isn't affiliated with Southwest, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('18%', 'of your eligible pay goes into your 401(k) from Southwest, whether or not you save a dollar yourself.'),
          ('$800K', 'of life insurance comes with the job, paid for by Southwest.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('2028', 'is when Southwest&rsquo;s pilot contract becomes amendable, and your benefits can change with it.')]

ASKS = ['Should my own 401(k) savings be Roth or pre-tax?',
        'Should I buy Southwest stock through the ESPP?',
        'How do all my Southwest retirement accounts fit together?',
        'Am I on track to retire at 65?']

# What we plan: each card names the Southwest benefit, then what we do with it.
FOCUS = [('coins', 'Your 401(k)',
          'Southwest puts 18% of your eligible pay into your pilot 401(k) at Schwab. We decide what you add on top '
          '(Roth, pre-tax, or after-tax savings converted to Roth) and how all of it is invested.'),
         ('climb', 'The cash balance plan',
          'Southwest also adds 2% of your pay to a cash balance plan, automatically. It aims for about 40% stocks, so '
          'we count it when we set the mix for everything else.'),
         ('paycheck', 'Profit sharing',
          'Southwest pays profit sharing into your Retirement Savings Plan at Empower, not your paycheck, in years '
          'the board approves it. You get one chance, in a yearly window, to move it into your 401(k) at Schwab. '
          'We help you decide, and invest it to match your plan.'),
         ('lock', 'Nonqualified plans',
          'Southwest has plans beyond the 401(k), like its Excess Benefit and Top Hat plans. Until that money is '
          'paid, it&rsquo;s a promise from Southwest, not money in your name. We plan around that risk.'),
         ('pie', 'The stock purchase plan',
          'After six months on the job, the ESPP lets you buy Southwest stock at 10% off through payroll. But your paycheck already rides on '
          'Southwest. We decide how much to buy, when to sell, and plan for the taxes.'),
         ('shield', 'Losing your medical',
          'Southwest&rsquo;s long-term disability pays 50% of your monthly base earnings. We check that it covers '
          'your bills, and whether SWAPA&rsquo;s extra coverage through MetLife makes sense.'),
         ('couple', 'Life insurance',
          'Southwest gives you $800,000 of life insurance, plus $800,000 of accident coverage. The accident coverage '
          'doesn&rsquo;t pay for an accident while you&rsquo;re flying a non-airline plane. We work out whether '
          'your family needs more.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: Roth conversions, Social Security and which account to '
          'draw from first, from the 401(k) to profit sharing and the cash balance plan.'),
         ('bell', 'A new contract',
          'Southwest&rsquo;s pilot contract becomes amendable in 2028. A new one can change your pay, your retirement '
          'contributions and more. When it does, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Southwest already puts 18% of my pay into my 401(k). Should I still save on my own?',
        'Usually, yes. Southwest&rsquo;s contribution is a strong start, but whether it&rsquo;s enough depends on when '
        'you joined Southwest, when you want to stop flying and what you&rsquo;ll need. Saving on your own also gives '
        'you a say in when you pay tax, through Roth or pre-tax. We work out how much to save, and where, as part of '
        'your plan.'),
       ('Why does my profit sharing go into a retirement account?',
        'That&rsquo;s how Southwest pays it: into your Retirement Savings Plan at Empower, in years the board '
        'approves one. To qualify, you need trips in at least six months of the year. The money grows '
        'tax-deferred, and you get one chance, in a yearly window, to move it into your 401(k) at Schwab. We help '
        'you decide whether and when, and invest it to match the rest of your plan.'),
       ('Should I buy Southwest stock through the ESPP?',
        'Maybe. Buying at 10% off is a head start. But your job, your pay and your profit sharing already depend on '
        'Southwest, so holding a lot of its stock doubles down on the same bet. We help you decide how much to buy, '
        'when to sell and how the taxes work in your plan.'),
       ('What are Southwest&rsquo;s nonqualified plans?',
        'They&rsquo;re retirement plans outside the 401(k), such as the Excess Benefit and Top Hat plans, that can hold '
        'more for you than the IRS limits allow. The catch: until it&rsquo;s paid, the money is a promise from '
        'Southwest, so if the company ever ran into serious trouble, you could lose it. We weigh that risk in your '
        'plan.'),
       ('I live in Utah but fly for Southwest. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah pilots '
        'in person, wherever their Southwest base is, and pilots everywhere else by video.'),
       ('Are you part of Southwest?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by Southwest '
        'Airlines. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['Southwest&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your 401(k), the cash balance plan, profit sharing and the stock purchase plan all affect each other. And the right moves change as you go from new-hire first officer to senior captain.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and Southwest&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='southwest', short='Southwest', legal='Southwest Airlines',
    desc='Fee-only financial planning for Southwest pilots: your 401(k), cash balance plan, profit sharing, '
         'stock purchase plan and retirement at 65, planned together.',
    intro='Southwest pilots get retirement money from several plans at once, held in more than one place. We plan every piece of it together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): profit sharing goes to the Retirement Savings Plan at Empower, with a '
          'one-time move to the SWAPA 401(k) at Schwab in a yearly window (2026: August 3-24; one advisor site says'
          ' part can be taken as cash, others disagree, so the page leaves cash out); the ESPP at 10% off after six'
          ' months; the cash balance plan at 2% from January 1, 2026 (1% from 2024); $800,000 life and $800,000 '
          'AD&amp;D, which excludes non-airline flying. The 18% contribution, the disability terms, SWAPA&rsquo;s '
          'MetLife plus-up and the 2028 date are from 360 Aviation Advisors; the Excess Benefit and Top Hat plans '
          'from Allworth.',
    glance=GLANCE, photo='case-fo',
    alt='A first officer in uniform walking through an airport terminal with a rolling bag.',
    where_h2='More than a 401(k).<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
