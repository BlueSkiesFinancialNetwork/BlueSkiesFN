"""Write the FedEx Express pilots page (airlines/fedex/) with the shared layout in airline.py.

usage: python3 -I gen_fedex.py <site_root>

Copy is Blue Skies' own. Facts come from public sources read in December 2026:
  - Flightplan Financial ("FedEx Pilots, Your Retirement Just Changed", April 2026, from the 2026 tentative
    agreement): a one-time, permanent election for pilots hired before June 29, 2026 among (1) staying in the
    pension (the default): final average earnings x 2% x years of service up to 25, earnings cap raised to
    $340,000, PRSP 9%; (2) the Market-Based Cash Balance Plan from January 1, 2028: compensation credits of 9% of
    pay through 2028 and 10% after, interest credits from a diversified portfolio (target 6.5%+, about 55/45
    volatility), a floor of total credits, pension frozen with a $290,000 cap, PRSP 9%, lump sum or annuity;
    (3) the Enhanced PRSP: pension frozen, PRSP 18% in 2028 and 19% from 2029; amounts over IRS limits paid as
    taxable cash. Account-based plans can pass to heirs; a pension stops. Timeline: kits April 1-15, 2027, a
    45-day window April 15 to May 30, 2027, changes allowed until it closes; plans start January 1, 2028.
  - ILS Financial (FedEx guide, citing the 2026 tentative agreement's Section 28 summary): the same three tracks;
    pension service frozen December 31, 2027 for tracks 2 and 3; pilots hired on or after the date of signing
    start in the cash balance plan plus PRSP; the PRSP's 9% is non-elective; no true-up, so front-loading can
    miss part of the 9% (ALPA's warning); after-tax contributions with automated in-plan Roth conversion; no
    deferred comp for pilots, cash over the cap instead; no recurring profit sharing; disability around 60% for
    two years then about 50% (community-sourced), an MEC supplement and ALPA loss of license; contract ratified
    June 9, 2026, effective June 29, 2026, amendable December 2030. ILS says the election window was left "to be
    determined" in the tentative agreement text.
  - 360 Aviation Advisors (FedEx page, read in a browser): 9% non-elective contribution; pension; Roth, after-tax
    and Roth conversions; long-term disability of 60% of basic monthly compensation, subject to a monthly
    maximum; ALPA plus-up disability through MetLife. Its table also lists profit sharing, an ESPP, $800k life
    insurance and "currently amendable"; ILS contradicts the profit sharing and the contract status, so none of
    those are used.
  - Pilot Money Guy (FedEx page): plan the pension and contribution side as one system; pension elections tend to
    be irreversible; 415(c) binds; mandatory age 65.
  - Allworth (FedEx page): FedEx Express and ALPA benefits; no plan details.
  - FedEx's RSP II overview and retirement quick reference guide (retirement.fedex.com) describe the plans for
    FedEx employees generally (RSP II at Vanguard, the employees' pension), not the pilot plans, so their
    numbers aren't used.
No logo, livery or FedEx branding: Blue Skies isn't affiliated with FedEx, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('2027', 'is the year you choose your retirement track. Once the window closes, the choice is permanent.'),
          ('9%', 'of your eligible pay goes into your PRSP from FedEx today, whether or not you save a dollar yourself.'),
          ('25', 'years is the most service the pension formula counts, which matters when you choose your track.'),
          ('65', 'is the age the FAA says your airline flying ends. Your whole plan counts back from it.')]

ASKS = ['Should I keep the pension or switch in 2027?',
        'Is the cash balance plan or an 18% PRSP better for me?',
        'Should my own PRSP savings be Roth or pre-tax?',
        'Am I on track to retire at 65?']

# What we plan: each card names the FedEx benefit, then what we do with it.
FOCUS = [('key', 'The 2027 election',
          'If you were hired before the 2026 contract, you&rsquo;ll choose once: stay in the pension, move to the '
          'new cash balance plan, or take a bigger PRSP contribution. It can&rsquo;t be undone. We run your numbers '
          'on all three before the window opens.'),
         ('shield', 'Your pension',
          'It pays 2% of your final average earnings for each year of service, up to 25 years. Stay in it and the '
          'earnings cap rises to $340,000. Leave and it&rsquo;s frozen at the end of 2027 with a $290,000 cap, '
          'and you keep what you&rsquo;ve earned.'),
         ('climb', 'The cash balance plan',
          'Choose it and FedEx credits 9% of your pay in 2028 and 10% after, on top of the 9% in your PRSP. It&rsquo;s '
          'invested in a moderate mix, and you&rsquo;ll get back at least what FedEx put in. We count it when we set '
          'the mix for everything else.'),
         ('coins', 'Your PRSP',
          'FedEx puts 9% of your pay into your PRSP, or 18% in 2028 and 19% after if you choose the enhanced PRSP. '
          'We decide what you add on top (Roth, pre-tax, or after-tax savings converted to Roth) and how all of it '
          'is invested.'),
         ('clock', 'Front-loading',
          'Save too much too early in the year and you can hit the IRS limit before all of FedEx&rsquo;s 9% goes '
          'in. There&rsquo;s no true-up to fix it later. We time your contributions so you get every dollar.'),
         ('paycheck', 'Cash over the cap',
          'Pay above the IRS limits can&rsquo;t go into your retirement plans, so FedEx pays you that share as '
          'taxable cash instead. We decide where that money goes, and plan for the tax it brings.'),
         ('medical', 'Losing your medical',
          'FedEx&rsquo;s disability pays 60% of your pay for two years, then 50% until you recover or turn 65, up '
          'to $18,000 and then $15,000 a month. We check that it covers your bills, and that FedEx&rsquo;s '
          '$800,000 of life insurance covers your family.'),
         ('horizon', 'Retirement at 65',
          'Your last trip has a date. We plan back from it: when to start your pension and which payout to take, Roth '
          'conversions, Social Security and which account to draw from first.'),
         ('bell', 'A new contract',
          'The 2026 contract changed your retirement more than any in years, and it becomes amendable in December '
          '2030. When the next one comes, we update your plan and show you what changed.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Should I stay in the FedEx pension or switch in 2027?',
        'It depends on your age, your years of service, your health and how you feel about market ups and downs. '
        'Staying gives you a monthly income for life that markets can&rsquo;t touch. Switching freezes the pension '
        'you&rsquo;ve earned and sends new money to an account that can grow more, and that your family can inherit. '
        'We model all three tracks with your real numbers, well before the window opens.'),
       ('When is the 2027 election, and what if I do nothing?',
        'The window runs from April 15 to May 30, 2027. Until it closes, you can change your choice as often as you '
        'like. If you do nothing, you stay in the pension. Your choice is permanent once the window closes, and the '
        'new plans start January 1, 2028, so we build it into your plan early.'),
       ('I was hired after the 2026 contract. Do I get a pension?',
        'No. The pension is closed to pilots hired after the 2026 contract. You start in the new cash balance plan, '
        'with FedEx&rsquo;s 9% going into your PRSP as well. That gives you two retirement accounts with different '
        'rules, and we plan them together.'),
       ('Can I do a mega-backdoor Roth in my PRSP?',
        'Yes. The PRSP lets you add after-tax money and convert it to Roth inside the plan, so it can grow tax-free. '
        'Because FedEx&rsquo;s 9% leaves more room under the IRS cap than an 18% contribution would, there&rsquo;s '
        'often plenty of room to use. We work out how much each year in your plan.'),
       ('I live in Utah but fly for FedEx. Can we meet in person?',
        'Yes. We&rsquo;re in Springville, Utah, about an hour south of the Salt Lake City airport. We meet Utah pilots '
        'in person, wherever their FedEx base is, and pilots everywhere else by video.'),
       ('Are you part of FedEx?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by FedEx. '
        'We&rsquo;re fee-only, so the only one who pays us is you.')]

WHERE = ['FedEx&rsquo;s package was built for pilots, but nobody hands you a manual for fitting it together. Your pension, your PRSP and the new cash balance plan all affect each other, and in 2027 you&rsquo;ll choose how they fit for the rest of your career.',
         'We know how the pieces connect. We&rsquo;ll show you how each track works for you, then keep your plan current as your pay, your seat and FedEx&rsquo;s contract change.']

airline.build(ROOT, dict(
    slug='fedex', short='FedEx', legal='FedEx Express',
    desc='Fee-only financial planning for FedEx pilots: the 2027 pension election, your PRSP, the cash balance '
         'plan and retirement at 65, planned together.',
    intro='FedEx pilots have a once-in-a-career choice coming in 2027: keep the pension, or move to a new plan. We help you make it with your real numbers, then plan every other piece around your seat, your seniority and your last trip at 65.',
    needs='Trevor confirmed (December 2026): the window April 15 to May 30, 2027, changes allowed until it closes, '
          'new plans from January 1, 2028, default is the pension; ratified June 9, 2026 (83% yes), effective June '
          '29, amendable December 2030; disability 60% for 24 months then 50% to recovery or 65, on pay up to the '
          'IRS limit ($18,000 then $15,000 a month at most); $800,000 company-paid life insurance (can be lowered '
          'to $300,000); no profit sharing; an ESPP with no discount (not on the page). The three tracks, the caps '
          'and the 9%/10% and 18%/19% figures are from Flightplan Financial and ILS Financial.',
    glance=GLANCE, photo='cockpit-night',
    alt='A captain at the controls in a dark cockpit, flying over the ocean at night.',
    where_h2='A big choice ahead.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS, focus=FOCUS, faq=FAQ))
