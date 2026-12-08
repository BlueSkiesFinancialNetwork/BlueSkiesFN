"""Write the SkyWest Airlines pilots page (airlines/skywest/) with the shared layout in airline.py.

usage: python3 -I gen_skywest.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - SkyWest's careers pages (skywest.com, the link Trevor sent) sit behind a bot check and could not be read; per
    search results they describe an "industry-leading 401(k) program", 401(k) match, profit sharing bonuses,
    Part 121 experience credit up to 10 years and guaranteed interviews with Delta and Alaska.
  - AirlinePilotCentral (SkyWest page, updated March 2026): headquarters in St. George, Utah; the largest U.S.
    regional and the only one with an independent labor group; flies for Delta, United, American and Alaska; about
    5,000 pilots; 19 domiciles including SLC; pay package ratified and in effect September 16, 2022 through 2026;
    401(k) 4% match in years 1-4, 6% match in years 5-9, 12% non-elective contribution at 10+ years, no A/B fund;
    upgrade in about 1.5 years; year-for-year pay credit for Part 121 experience up to the 10-year rate and a
    $7,500 bonus; guaranteed interviews with Delta and Alaska for captains after 24 months; the United Pilot
    Program (a conditional job offer at 400 hours, move to United after 1,600 hours as PIC).
  - Harvey Watt (SAPA loss-of-medical pages): SkyWest's long-term disability pays a taxed benefit of 60% of base
    earnings up to $5,000 a month for 24 months; SAPA's supplemental plan pays 67% of earnings up to $10,000 a
    month tax-free, starting after 6 months and running to 65; new hires have 60 days to enroll with no health
    questions.
  - Vectors to Hired (SkyWest pay guide, July 2026): the same 4%/6%/12% structure, "paid whether or not you
    contribute"; 100% vested after 3 years; SAPA is an in-house association, so there is no Railway Labor Act
    agreement and no amendable date; no successor pay deal announced as of July 2026.
  - Pilot Advisor Match (financial-advisors-for-pilots.com, SkyWest guide): vesting immediate for pilots hired before
    October 1, 2022 and after three years for later hires; profit sharing of 6% of SkyWest Airlines' net income,
    paid in February on credit hours (captain multiplier 1.15, first officer 0.85), taxed as wages.
No logo, livery or SkyWest branding: Blue Skies isn't affiliated with SkyWest, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('12%', 'of your pay goes into your 401(k) from SkyWest once you pass 10 years, whether or not you save. '
                  'Before that, it&rsquo;s a match.'),
          ('3', 'years is how long newer pilots wait for SkyWest&rsquo;s 401(k) money to be fully theirs. Leave '
                'sooner and you can lose it.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('Utah', 'is SkyWest&rsquo;s home: its headquarters in St. George and a Salt Lake City crew base, about an '
                   'hour from our office.')]

ASKS = ['Should I stay for the 12%, or move to a major?',
        'Am I getting all of SkyWest&rsquo;s 401(k) match?',
        'What should I do with my profit sharing check?',
        'Am I on track to retire at 65?']

# What we plan: each card names the SkyWest benefit, then what we do with it.
FOCUS = [('coins', 'Your 401(k)',
          'SkyWest matches up to 4% of your pay for your first four years, and up to 6% from year five. We make sure '
          'you get every matched dollar, then decide how much more to save and how all of it is invested.'),
         ('lock', 'Vesting',
          'Hired after October 1, 2022? SkyWest&rsquo;s 401(k) money becomes yours after three years. Leave before then '
          'and you can lose it. We time a move so you don&rsquo;t walk away from money.'),
         ('clock', 'The 10-year mark',
          'At 10 years, SkyWest stops matching and puts 12% of your pay into your 401(k), whether or not you save. '
          'If you&rsquo;re close, that can change when it makes sense to leave. We run the numbers both ways.'),
         ('paycheck', 'Profit sharing',
          'SkyWest shares its profits with pilots in a check each February. We decide where it goes before it '
          'arrives, and plan for the taxes so April holds no surprises.'),
         ('shield', 'Losing your medical',
          'SkyWest&rsquo;s disability pays 60% of base pay, up to $5,000 a month, and only for 24 months. We check '
          'whether you need SAPA&rsquo;s extra coverage, which can pay until 65. New hires get 60 days to join it '
          'with no health questions.'),
         ('user', 'Your captain upgrade',
          'SkyWest first officers often upgrade in about a year and a half. A captain&rsquo;s raise is the time to '
          'lift your savings, before the bigger paycheck becomes the new normal.'),
         ('climb', 'Your next airline',
          'SkyWest captains can get guaranteed interviews with <a href="../delta/">Delta</a> and '
          '<a href="../alaska/">Alaska</a> after two years, and <a href="../united/">United</a> has its own program. '
          'If you move on, we plan the jump: your 401(k), vesting and the change in pay.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it, wherever you fly by then: Roth conversions, Social '
          'Security and which account to draw from first.'),
         ('bell', 'A new pay deal',
          'SkyWest&rsquo;s pilot pay package, agreed with SAPA in 2022, has steps running through 2026. When a new '
          'one comes, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Should I stay at SkyWest for the 12%, or leave for a major?',
        'It depends on how close you are to 10 years, what a major would pay you, and where you want to live and '
        'fly. The 12% is real money, but so is a mainline paycheck and a bigger company contribution. We compare '
        'both paths with your numbers, all the way to 65.'),
       ('What happens to my 401(k) if I leave SkyWest?',
        'Your own savings are always yours. SkyWest&rsquo;s money is yours once you&rsquo;re vested. After that, you '
        'can usually leave it where it is, move it to your new airline&rsquo;s plan or roll it to an IRA. Each '
        'choice has tax and investment trade-offs, so we plan the move with you.'),
       ('Do I need more disability coverage than SkyWest gives me?',
        'Often, yes. SkyWest&rsquo;s plan pays 60% of base pay, up to $5,000 a month, and stops after 24 months. '
        'SAPA&rsquo;s supplemental plan can pay up to $10,000 a month, tax-free, until 65. We check what your bills '
        'need and what fits your budget. We don&rsquo;t sell insurance, so we have no reason to push more than you '
        'need.'),
       ('SkyWest only matches 4% at first. How much should I save?',
        'Usually more than 4%. The match is a good start, but early in your career your own savings carry more of '
        'the load, and time does the most work on money saved early. We work out how much to save, and where, as '
        'part of your plan.'),
       ('I fly for SkyWest out of Salt Lake City. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah '
        'pilots in person, and SkyWest pilots at every other base by video.'),
       ('Are you part of SkyWest?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by SkyWest '
        'Airlines. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['SkyWest&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your 401(k) match, the 12% at 10 years, vesting and profit sharing all affect each other. And the right moves change as you go from new-hire first officer to captain, and maybe to another airline.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and your plans change.']

airline.build(ROOT, dict(
    slug='skywest', short='SkyWest', legal='SkyWest Airlines',
    desc='Fee-only financial planning for SkyWest pilots: your 401(k) match, the 12% at 10 years, vesting, profit '
         'sharing and retirement at 65, planned together.',
    intro='SkyWest pilots fly for four major airlines and face a choice most pilots don&rsquo;t: stay for the long run, or move on. We plan every piece together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): everyone is vested right away except SAPA pilots hired after October '
          '1, 2022, who vest fully after three years; no new SAPA pay deal announced. Profit sharing: the '
          '6%-of-net-income formula is from one advisor site only, so the page gives no formula; SkyWest&rsquo;s '
          '401(k) filing calls the company&rsquo;s 401(k) contributions for pilots &ldquo;profit sharing&rdquo; (0%'
          ' to 20%), separate from the cash payout. The 4%/6%/12% structure, the 2022 pay package, the upgrade '
          'time, the guaranteed interviews and the United Pilot Program are from AirlinePilotCentral (March 2026); '
          'disability and SAPA&rsquo;s supplemental plan from Harvey Watt.',
    glance=GLANCE, photo='case-captain',
    alt='A captain&rsquo;s hat and a coffee mug on a porch railing at sunset.',
    where_h2='Stay or go?<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ, changes='with each new SAPA pay deal'))
