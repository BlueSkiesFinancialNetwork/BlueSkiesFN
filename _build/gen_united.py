"""Write the United Airlines pilots page (airlines/united/) with the shared layout in airline.py.

usage: python3 -I gen_united.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - 360 Aviation Advisors (United page, read in a browser; the same table Trevor sent as a screenshot): 401(k) at
    Charles Schwab with pre-tax, Roth, after-tax contributions and Roth conversions; target date funds, index funds and
    a self-directed brokerage window; 18% non-elective contribution; profit sharing; a cash balance plan targeting 30%
    stocks (20-40%), which 360 noted was waiting on IRS approval as written; company life insurance of 2,052 x the
    pilot's hourly rate; long-term disability of 50% of 1,026 annual hours x the blended pay rate, tax-free, maximum
    indexed to raises; ALPA disability plus-up options; retiree and active health reimbursement accounts; contract
    amendable 2027.
  - Pilot Money Guy (United page): the PRAP is built on a large direct company contribution, so the IRS 415(c)
    total-additions limit is the one that binds; after-tax money and in-plan Roth conversions; mandatory age 65.
  - Johnson Financial Group (United page, written with 2022 limits): PRAP held in trust, 100% vested; Schwab PCRA
    (single stocks, 2,000+ mutual funds, up to 100% of the balance); active and retiree health accounts, tax-free for
    medical costs for you, your spouse and dependents; legacy United A Plan terminated 12/30/2004 and paid by the
    PBGC as annuities only (no lump sum); Continental CPRP frozen in 2005 with lump sum, single life or joint and
    survivor options, the lump sum smaller when interest rates are higher. (Its 16% company contribution predates
    the current contract.)
  - Allworth (United page): PRAP at Schwab with the PCRA; legacy United pensions paid by the PBGC; Continental
    A Fund frozen in 2005; United's Retiree Health Account.
  - United's own benefits page (corporateimpact.united.com) sits behind a bot check and could not be read.
No logo, livery or United branding: Blue Skies isn't affiliated with United, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('18%', 'of your eligible pay goes into your PRAP from United, whether or not you save a dollar yourself.'),
          ('2,052&times;', 'your hourly rate is what United&rsquo;s company life insurance pays your family.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('2027', 'is when United&rsquo;s pilot contract becomes amendable, and your benefits can change with it.')]

ASKS = ['Should my own PRAP savings be Roth or pre-tax?',
        'Should I add after-tax money and convert it to Roth?',
        'What should I do with my profit sharing check?',
        'Am I on track to retire at 65?']

# What we plan: each card names the United benefit, then what we do with it.
FOCUS = [('coins', 'Your PRAP',
          'United puts 18% of your eligible pay into your Pilot Retirement Account Plan at Schwab. We decide what you '
          'add on top (Roth, pre-tax, or after-tax savings converted to Roth) and how all of it is invested.'),
         ('climb', 'The cash balance plan',
          'The IRS caps the total that can go into your PRAP each year, and an 18% contribution gets senior pilots '
          'there fast. United&rsquo;s contract adds a cash balance plan for money over the cap, though it '
          'isn&rsquo;t running yet. You choose how that money splits between it and your health accounts, and we '
          'help you choose.'),
         ('medical', 'Your health accounts',
          'United funds health reimbursement accounts for you, one while you fly and one for after you retire. The '
          'money is tax-free for medical costs. We plan how to use it alongside Medicare and your other savings.'),
         ('paycheck', 'Profit sharing',
          'In a good year, United shares its profits with you in one check. We decide where it goes before it '
          'arrives, and plan for the taxes so April holds no surprises.'),
         ('shield', 'Losing your medical',
          'United&rsquo;s long-term disability replaces about half your pay, tax-free, after a 60-day wait. '
          'It&rsquo;s capped at about $15,975 a month, so senior widebody captains get less than half. We check '
          'that it covers your bills, and whether ALPA&rsquo;s extra coverage makes sense.'),
         ('couple', 'Life insurance',
          'United&rsquo;s company life insurance pays 2,052 times your hourly rate. We work out whether your family '
          'needs more, or whether that&rsquo;s plenty.'),
         ('pie', 'Too much United',
          'Your paycheck, your profit sharing and any United stock you own all rise and fall with one airline. We '
          'keep the rest of your money spread out, so a bad year for United isn&rsquo;t a bad year for everything.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: Roth conversions, Social Security and which account to '
          'draw from first. Have an old United pension from the PBGC, or a Continental plan? We help you choose how '
          'to take it.'),
         ('bell', 'A new contract',
          'United&rsquo;s pilot contract becomes amendable in 2027. A new one can change your pay, your retirement '
          'contributions and more. When it does, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('United already puts 18% of my pay into my PRAP. Should I still save on my own?',
        'Usually, yes. United&rsquo;s contribution is a strong start, but whether it&rsquo;s enough depends on when you '
        'joined United, when you want to stop flying and what you&rsquo;ll need. Saving on your own also gives you a '
        'say in when you pay tax, through Roth or pre-tax. We work out how much to save, and where, as part of your '
        'plan.'),
       ('Should I add after-tax money to my PRAP and convert it to Roth?',
        'Often, if you have room. The IRS caps the total that can go into your PRAP in a year, from you and United '
        'together. If there&rsquo;s room left under that cap, the PRAP lets you add after-tax money and convert it to '
        'Roth, so it can grow tax-free. Your room changes with your pay, so we work it out each year in your plan.'),
       ('What is the PCRA, and should I use it?',
        'It&rsquo;s a brokerage window inside your PRAP, run by Schwab. It lets you invest beyond the plan&rsquo;s '
        'target date and index funds, in thousands of mutual funds or single stocks. More choice isn&rsquo;t always '
        'better. We help you decide whether you need it, and how it fits with everything else in your plan.'),
       ('I have a Continental pension. Should I take the lump sum?',
        'It depends. The lump sum is today&rsquo;s value of the monthly payments you&rsquo;d get for life, and it '
        'shrinks when interest rates rise. Monthly payments, for you alone or for you and your spouse, give you '
        'income you can&rsquo;t outlive. We compare the choices against your savings, your health and your family '
        'before you decide.'),
       ('I live in Utah but fly for United. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah pilots '
        'in person, wherever their United base is, and pilots everywhere else by video.'),
       ('Are you part of United?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by United '
        'Airlines. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['United&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your PRAP, the cash balance plan, your health accounts and profit sharing all affect each other. And the right moves change as you go from new-hire first officer to senior captain.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and United&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='united', short='United', legal='United Airlines',
    desc='Fee-only financial planning for United pilots: your PRAP, the cash balance plan, health accounts, '
         'profit sharing and retirement at 65, planned together.',
    intro='United puts more into its pilots&rsquo; retirement than most employers ever will, spread across more pieces than most pilots have time to sort out. We plan every piece of it together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): 18% of eligible pay in 2026, up to the IRS pay limit (17% from 2024, '
          '16% before; Johnson Financial&rsquo;s page is out of date); life insurance at 2,052 x the pay rate; '
          'disability of about 50% after 60 days, capped at about $15,975.14 a month. The cash balance plan is not '
          'running yet: pilots chose by December 31, 2026 how spill splits between the HRA/RHA and the plan '
          '(default 50/50); it may start in 2027, not confirmed, and no IRS approval was found. Update the cash '
          'balance card when it starts. The 2027 contract date is from 360 Aviation Advisors.',
    glance=GLANCE, photo='gate-dawn',
    alt='A pilot in uniform waiting at an airport gate at sunrise with a coffee and a rolling bag, an airliner outside the window.',
    where_h2='A generous plan.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
