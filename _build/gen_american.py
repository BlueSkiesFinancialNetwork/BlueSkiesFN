"""Write the American Airlines pilots page (airlines/american/) with the shared layout in airline.py.

usage: python3 -I gen_american.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - 360 Aviation Advisors (American page, read in a browser): 401(k) at Fidelity with pre-tax, Roth, after-tax
    contributions and Roth conversions; target date funds, index funds and a self-directed brokerage window; 18%
    non-elective contribution; profit sharing; a Market Based Cash Balance Plan with a target allocation "similar to
    American 401k plan options"; $750,000 company-provided life insurance and $10,000 AD&D; long-term disability of
    50% of average monthly compensation, no maximum, no income offsets, tax-free option; retiree health reimbursement
    arrangement; Allied Pilots Association; voluntary Pilot Mutual Aid (short-term) and Pilot Occupational Disability
    (long-term) supplements; contract amendable 2027.
  - Pilot Money Guy (American page): a large company contribution makes the IRS 415(c) total-additions limit the one
    that binds; after-tax money and in-plan Roth conversions where the plan allows; mandatory age 65.
  - Allworth (American page): the 401(k) at Fidelity with BrokerageLink; the A Fund frozen as of 2012; the B Fund
    now in the pilot's control in an IRA or the 401(k); APA benefits; whether an HSA is right for you.
  - American's own pilot pages (my.aa.com: the 401(k) plan and tax-advantaged accounts) refused automated access
    and could not be read.
No logo, livery or American branding: Blue Skies isn't affiliated with American, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('18%', 'of your eligible pay goes into your 401(k) from American, whether or not you save a dollar yourself.'),
          ('$750K', 'of life insurance comes with the job, paid for by American.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('2027', 'is when American&rsquo;s pilot contract becomes amendable, and your benefits can change with it.')]

ASKS = ['Should my own 401(k) savings be Roth or pre-tax?',
        'Is $750,000 of life insurance enough for my family?',
        'What should I do with my profit sharing check?',
        'Am I on track to retire at 65?']

# What we plan: each card names the American benefit, then what we do with it.
FOCUS = [('coins', 'Your 401(k)',
          'American puts 18% of your eligible pay into your 401(k) at Fidelity. We decide what you add on top (Roth, '
          'pre-tax, or after-tax savings converted to Roth) and how all of it is invested.'),
         ('climb', 'The cash balance plan',
          'The IRS caps what can go into your 401(k) each year, and an 18% contribution gets senior pilots there '
          'fast. American&rsquo;s cash balance plan can take more. A manager invests it, and you get back at least '
          'what went in. You choose in or out every three years, and we help you decide.'),
         ('medical', 'Your health accounts',
          'American funds a retiree health account for medical costs after you stop flying. If your medical plan '
          'allows a health savings account (HSA), it&rsquo;s one of the best tax breaks there is. We plan how to use '
          'both.'),
         ('paycheck', 'Profit sharing',
          'In a good year, American shares its profits with you in one check. We decide where it goes before it '
          'arrives, and plan for the taxes so April holds no surprises.'),
         ('shield', 'Losing your medical',
          'American&rsquo;s long-term disability pays 50% of your pay after a 60-day wait, with no cap, no offsets '
          'for other income and a tax-free option. We check that it covers your bills, and whether extras like Pilot '
          'Mutual Aid make sense.'),
         ('couple', 'Life insurance',
          'American gives you $750,000 of life insurance at no cost, but it ends when you retire. APA&rsquo;s group '
          'coverage can keep going. We work out whether your family needs more, now and after you stop flying.'),
         ('pie', 'Too much American',
          'Your paycheck, your profit sharing and any American stock you own all rise and fall with one airline. We '
          'keep the rest of your money spread out, so a bad year for American isn&rsquo;t a bad year for everything.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: Roth conversions, Social Security and which account to '
          'draw from first. Have money in the frozen A Fund pension or the B Fund? We help you decide how to take it.'),
         ('bell', 'A new contract',
          'American&rsquo;s pilot contract becomes amendable in 2027. A new one can change your pay, your retirement '
          'contributions and more. When it does, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('American already puts 18% of my pay into my 401(k). Should I still save on my own?',
        'Usually, yes. American&rsquo;s contribution is a strong start, but whether it&rsquo;s enough depends on when '
        'you joined American, when you want to stop flying and what you&rsquo;ll need. Saving on your own also gives '
        'you a say in when you pay tax, through Roth or pre-tax. We work out how much to save, and where, as part of '
        'your plan.'),
       ('Should I add after-tax money to my 401(k) and convert it to Roth?',
        'Often, if you have room. The IRS caps the total that can go into your 401(k) in a year, from you and American '
        'together. If there&rsquo;s room left under that cap, the plan lets you add after-tax money and convert it to '
        'Roth, so it can grow tax-free. Your room changes with your pay, so we work it out each year in your plan.'),
       ('What should I do with my A Fund and B Fund?',
        'The A Fund is American&rsquo;s pilot pension, frozen in 2012: you keep what you earned before then, but it '
        'stopped growing with your service. The B Fund is now money you control, in your 401(k) or an IRA. We work '
        'out when and how to take the A Fund, and invest the B Fund as part of everything else in your plan.'),
       ('Is $750,000 of life insurance enough?',
        'For some pilots, yes. For a young family with a mortgage, often not. We add up what your family would need, '
        'subtract what your savings and American&rsquo;s coverage already provide, and tell you if there&rsquo;s a '
        'gap. We don&rsquo;t sell insurance, so we have no reason to push more than you need.'),
       ('I live in Utah but fly for American. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah pilots '
        'in person, wherever their American base is, and pilots everywhere else by video.'),
       ('Are you part of American?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by American '
        'Airlines. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['American&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your 401(k), the cash balance plan, your health accounts and profit sharing all affect each other. And the right moves change as you go from new-hire first officer to senior captain.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and American&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='american', short='American', legal='American Airlines',
    desc='Fee-only financial planning for American pilots: your 401(k), the cash balance plan, health accounts, '
         'profit sharing and retirement at 65, planned together.',
    intro='American&rsquo;s pilot benefits are generous, and they come in a lot of pieces. We plan them all together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): 18% (from May 2, 2026); $750,000 company-paid life insurance that ends'
          ' at retirement, with APA group term life continuing; disability of 50% of pre-disability earnings, no '
          'cap, no offsets, 60-day wait (2023 contract; one advisor site says an $8,000 cap, APA documents say '
          'none); the cash balance plan is opt-in every three years (the current choice covers 2026-2028), invested'
          ' by a manager the plan picks, with a guarantee of at least what went in. The 2027 contract date is from '
          '360 Aviation Advisors; the A Fund freeze (2012) and the B Fund from Allworth.',
    glance=GLANCE, photo='walkaround',
    alt='A pilot in a safety vest checking an airliner&rsquo;s nose gear on a wet ramp at dawn.',
    where_h2='Strong benefits.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
