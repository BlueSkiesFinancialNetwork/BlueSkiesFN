"""Write the Breeze Airways pilots page (airlines/breeze/) with the shared layout in airline.py.

usage: python3 -I gen_breeze.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - Breeze's own job postings (job-boards.greenhouse.io/breezeairways, read through web search; the postings
    themselves have closed): "401K with Breeze Employee Match", "Health Savings Account with Breeze Employee Match",
    health, vision and dental, PTO, travel on Breeze and other airlines. A benefits-team posting lists life
    insurance, short- and long-term disability, HSAs, pet insurance and the 401(k). PVU crew base postings (2025).
  - AirlinePilotCentral (Breeze page): headquarters in Cottonwood Heights, Utah; service since May 2021; firm order
    for 90 Airbus A220s; the Breeze Training Academy in Salt Lake City; 13 domiciles including PVU; 401(k) with a
    6% match; "a Pilot Deferred Compensation Program with a 9% company contribution for Captains and 4% company
    contribution for First Officers" (undated; no other source found). breezepay.org (via search) also lists 6%.
  - Aviation Business News / AFM (2023, via search): Breeze raised captain pay and gave a Founder Pilot Stock Award
    of 200 restricted stock units to pilots with a class date on or before July 31, 2023, on becoming captain.
    No 2026 source says whether stock awards continue.
  - AirlineGeeks (September 16, 2026): pilots voted for ALPA in 2022; first-contract talks since early 2023; ALPA
    asked the National Mediation Board for a mediator; ALPA sued Breeze earlier in 2026; Breeze says it has made
    meaningful progress. Simple Flying and Aero Crew News (May 2026): five years without a contract; the lawsuit
    was filed in January 2026 in the U.S. District Court for Utah.
  - Provo: Breeze made Provo a Utah base in 2022 (Herald Extra, Business Wire, via search) and was expanding its
    PVU crew base in 2025 (Breeze posting).
  - builtin.com (the link Trevor sent) sits behind a bot check and could not be read; its benefits list repeats
    Breeze's own postings, per search results.
No logo, livery or Breeze branding: Blue Skies isn't affiliated with Breeze, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('6%', 'is Breeze&rsquo;s 401(k) match. It only comes when you save, so the first step is getting all of '
                 'it.'),
          ('2023', 'is when Breeze pilots started bargaining for a first contract. Until one is signed, company policy '
                   'sets your pay and benefits.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.'),
          ('Utah', 'is Breeze&rsquo;s home: its headquarters, its training academy and a Provo crew base, about 20 '
                   'minutes from our office.')]

ASKS = ['Am I getting all of Breeze&rsquo;s 401(k) match?',
        'How much should I save beyond the match?',
        'What happens to my benefits if I leave?',
        'Am I on track to retire at 65?']

# What we plan: each card names the Breeze benefit, then what we do with it.
FOCUS = [('coins', 'Your 401(k)',
          'Breeze matches what you save in your 401(k), up to 6% of your pay. We make sure you get every '
          'matched dollar, then decide how much more to save and how all of it is invested.'),
         ('key', 'Beyond the match',
          'With a 6% match, your own savings do more of the work than at airlines that put in 18%. We decide how '
          'much more to save, and where: your 401(k), a Roth IRA or an investment account.'),
         ('medical', 'Your HSA',
          'Breeze adds money to your health savings account (HSA) when you do. It&rsquo;s tax-free going in, while it '
          'grows and coming out for medical costs. We plan how much to put in, and how to invest it for later.'),
         ('shield', 'Losing your medical',
          'Breeze offers short- and long-term disability coverage. Your career rests on a medical certificate, so we '
          'check what the coverage pays, and whether you need loss-of-license coverage on top.'),
         ('couple', 'Life insurance',
          'Breeze offers life insurance. We check what it pays, and whether your family needs more, especially '
          'with a mortgage or young kids at home.'),
         ('paycheck', 'Your captain raise',
          'Breeze is still adding A220s, and growth can mean an earlier upgrade. A captain&rsquo;s raise is the time '
          'to lift your savings, before the bigger paycheck becomes the new normal.'),
         ('climb', 'If you move on',
          'Some Breeze pilots stay for a career, and some move on to other airlines. Either way, we plan for it: '
          'your 401(k) rollover, any match that isn&rsquo;t vested yet, and the change in pay.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: how much to save each year, Roth conversions, Social '
          'Security and which account to draw from first.'),
         ('bell', 'No contract yet',
          'Breeze pilots have been bargaining for a first contract since 2023. Until one is signed, your pay and '
          'benefits come from company policy. We plan with what you have now, and update your plan when a contract '
          'arrives.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Breeze matches up to 6%. How much should I save?',
        'Usually more than 6%. The match is a good start, but airlines with a pilot contract often put in much more, '
        'so at Breeze your own savings carry more of the load. We work out how much to save, and where, as part of '
        'your plan.'),
       ('What happens to my 401(k) if I leave Breeze?',
        'Your own savings are always yours. Breeze&rsquo;s match is yours once it&rsquo;s vested, so check your '
        'plan&rsquo;s schedule before you resign. After that, you can usually leave it where it is, move it to your '
        'new airline&rsquo;s plan or roll it to an IRA. We plan the move with you.'),
       ('Breeze pilots don&rsquo;t have a contract yet. How do you plan around that?',
        'We plan with the pay and benefits you have today, and keep room to adjust. Without a contract, a strong '
        'emergency fund and your own savings matter more. When a contract is signed, we update your plan and show '
        'you what changed.'),
       ('Should I use Breeze&rsquo;s health savings account?',
        'If your medical plan allows one, often yes. Breeze adds money when you do, and the account is tax-free going '
        'in, while it grows and coming out for medical costs. Invested and left alone, it can also help pay for '
        'health care in retirement. We decide how much to put in as part of your plan.'),
       ('I fly for Breeze out of Provo. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about 20 minutes from the Provo airport and an hour from Breeze&rsquo;s '
        'headquarters. We meet Utah pilots in person, and Breeze pilots at every other base by video.'),
       ('Are you part of Breeze?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by Breeze '
        'Airways. We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['Breeze is a young airline, and its pilot benefits are still taking shape. Your 401(k) match, your own savings, your health savings account and your insurance all affect each other. And with no contract yet, the rules can change.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current as your pay, your seat and Breeze change.']

airline.build(ROOT, dict(
    slug='breeze', short='Breeze', legal='Breeze Airways',
    desc='Fee-only financial planning for Breeze pilots: your 401(k) match, saving beyond it, your HSA, insurance '
         'and retirement at 65, planned together.',
    intro='Breeze pilots fly for a young, growing airline, with benefits that are still taking shape and no contract yet. We plan every piece together, around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): the 6% match, since January 1, 2024; the vesting schedule isn&rsquo;t '
          'public. The deferred compensation program and stock awards could not be confirmed and are left off. '
          'Pilots joined ALPA in 2022, have no first contract and asked for federal mediation in September 2026, so'
          ' every benefit is company policy. The HSA match, disability, life and pet insurance are from Breeze job '
          'postings for all team members. The Provo crew base is from Breeze postings (2025) and '
          'AirlinePilotCentral.',
    glance=GLANCE, photo='approach-mountains',
    alt='An airliner on approach with its landing gear down, above snow-capped mountains.',
    where_h2='A young airline.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ, changes='whenever Breeze updates them'))
