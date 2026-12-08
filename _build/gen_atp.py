"""Write the ATP Flight School page (airlines/atp/) with the shared layout in airline.py.

usage: python3 -I gen_atp.py <site_root>

ATP isn't an employer with pilot benefits, so this page is for ATP students and graduates: the training loan,
instructor years, airline tuition help and the first airline job. Copy is Blue Skies' own. Facts come from ATP's
own pages, read in December 2026:
  - Commercial pilot landing page (the link Trevor sent): Sallie Mae financing up to 100%, no origination fee or
    prepayment penalty; first-year regional pay around $85,000 and senior major captain about $450,000 (ATP's
    illustration); no degree required; 38 airline-backed Career Tracks; formal agreements with American, Delta and
    United; more than 30,000 graduates since 1984.
  - Airline Career Pilot Program cost: fixed tuition of $123,995 from zero time, $100,995 with credit for solo,
    $90,995 with a private pilot certificate (financing FAQ); paid on a graduated schedule, never all up front;
    plus about $10,500-$12,000 in FAA examiner and knowledge test fees, iPad apps and a training center premium of
    up to $5,000; a tuition increase coming in 2027.
  - Loan repayment (Sallie Mae): pay nothing, $25 a month (for a rate discount) or interest-only while training;
    interest accrues as funds go to ATP; a 12-month grace period after training; then 12 months of interest-only
    graduated repayment; then principal and interest. Eight partner airlines give $11,000 in loan payment help,
    with an early commitment, while instructing (from 500 hours) and in the first airline year.
  - Financing FAQ: federal aid (Stafford Loans, Pell Grants via FAFSA) can't be used at ATP; cosigner release after
    12 qualifying principal-and-interest payments (the $25 and interest-only payments don't count) plus income and
    credit requirements; the American Airlines Federal Credit Union education line of credit up to $40,000; Sallie
    Mae death and permanent disability discharge.
  - CFI employment: about 18-24 months to build 1,500 hours; about $3,200-$4,000 a month for a CFI (about 70 flight
    hours, 20 simulator hours and 2-3 checkride passes); Delta Propel; A320/B737 direct programs with Frontier,
    Avelo and Sun Country.
  - Airline assistance: Career Tracks pay tuition reimbursement (as a student, a CFI or a first officer) and
    bonuses, in different amounts at different times.
No logo or ATP branding: Blue Skies isn't affiliated with ATP, and the page says so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import airline  # noqa: E402

ROOT = sys.argv[1]

# At a glance: big number, then what it means.
GLANCE = [('$100K', 'and up is what ATP&rsquo;s training costs: $123,995 in tuition from zero time as of 2026, plus about '
                     '$12,000 in exam fees. ATP offers loans for all of it.'),
          ('12', 'months of grace come after training before loan payments start, if you choose it. Interest keeps '
                 'adding up the whole time.'),
          ('1,500', 'hours is what the airlines require. As an ATP instructor, building them takes about 18 to 24 '
                    'months.'),
          ('$11K', 'toward your loan can come from a partner airline if you commit early, paid while you instruct and '
                   'in your first airline year.')]

ASKS = ['How much should I borrow for flight training?',
        'Can I afford my loan on instructor pay?',
        'Which airline&rsquo;s offer is best for me?',
        'What do I do with my first airline paycheck?']

# What we plan: each card names a step of the ATP path, then what we do with it.
FOCUS = [('key', 'Before you borrow',
          'ATP&rsquo;s tuition is fixed, but your living costs, exam fees and housing aren&rsquo;t. We work out what '
          'you really need to borrow, what the payments will be later, and how to keep the loan small.'),
         ('couple', 'Your cosigner',
          'Many students need a parent or another cosigner to get a loan. We plan how to protect them, and how to '
          'qualify for cosigner release, which starts with 12 full payments after training.'),
         ('coins', 'Your training loan',
          'Interest builds on each payment to ATP, even while your loan payments are paused. We decide when to start '
          'paying and how much, and whether refinancing makes sense once airline pay arrives.'),
         ('clock', 'Living on instructor pay',
          'ATP instructors earn about $3,200 to $4,000 a month while building hours. We build a budget that covers '
          'your bills and your loan, and starts an emergency fund.'),
         ('tag', 'Airline tuition help',
          'Partner airlines can help pay your loan while you instruct, and some pay bonuses when you join. We compare '
          'the offers, plan for the tax, and make sure the commitment fits where you want to fly.'),
         ('climb', 'A Roth IRA, early',
          'Your instructor years may be the lowest-tax years of your whole career. Money put in a Roth IRA now can '
          'grow tax-free for decades. We decide how much fits alongside your loan.'),
         ('shield', 'Protecting your medical',
          'Your career rests on a medical certificate, and your loan still has to be paid if you lose it. We check '
          'what coverage you have now, and what to add when you reach an airline.'),
         ('eye', 'Choosing your airline',
          'ATP&rsquo;s Career Tracks lead to dozens of airlines, and each one pays you differently once you&rsquo;re '
          'there. We compare the 401(k), profit sharing and pay, so your choice fits your plan. '
          '<a href="../../who-we-serve/#airlines">See the airlines we cover</a>.'),
         ('paycheck', 'Your first airline paycheck',
          'Your pay can roughly double when you reach an airline. We set up your 401(k), pay down the loan and keep '
          'your spending from jumping along with it.')]

# Questions say "plan", like every FAQ on the site.
FAQ = [('Should I pay on my loan while I&rsquo;m still training?',
        'If you can, paying at least the interest keeps your balance from growing, and Sallie Mae offers a lower rate '
        'if you commit to a small monthly payment while you train. We look at your savings and your budget, and set a '
        'payment you can keep up.'),
       ('How do I pay my loan on a flight instructor&rsquo;s pay?',
        'With a plan. Sallie Mae offers a 12-month grace period after training, then 12 months of interest-only '
        'payments, before full payments start. We build a budget for your instructor years, line up any airline loan '
        'help, and decide what to pay when.'),
       ('Is airline tuition reimbursement worth the commitment?',
        'Often, yes. Thousands of dollars toward your loan is real money. But you&rsquo;re also choosing where your '
        'airline career starts. We compare the airlines&rsquo; offers, and their pay and benefits once you&rsquo;re '
        'there, so the commitment fits your plan.'),
       ('Can I use federal student aid at ATP?',
        'No. ATP says federal aid such as Stafford Loans and Pell Grants can&rsquo;t be used for its training, so most '
        'students use a private loan, often through Sallie Mae. Private loans have fewer safety nets than federal '
        'ones, which makes a repayment plan even more important.'),
       ('Can we meet in person?',
        'If you&rsquo;re in Utah, yes. We&rsquo;re in Springville, about an hour south of the Salt Lake City airport. '
        'We meet ATP students and instructors everywhere else by video, wherever you&rsquo;re training.'),
       ('Are you part of ATP?',
        'No. Blue Skies Financial Network is independent, and isn&rsquo;t affiliated with or endorsed by ATP Flight '
        'School. We don&rsquo;t arrange loans or earn anything from your school or your lender. We&rsquo;re fee-only, '
        'so the only one who pays us is you.')]

WHERE = ['ATP is built to get you to the airlines fast, but nobody hands you a manual for the money. Your loan, your cosigner, instructor pay and airline tuition help all affect each other, and each step arrives quickly.',
         'We know how the pieces connect. We&rsquo;ll show you how they work for you, then keep your plan current from your first lesson to your first airline paycheck, and beyond.']

airline.build(ROOT, dict(
    slug='atp', short='ATP', legal='ATP Flight School',
    title='Planning for ATP Flight School Students | Blue Skies',
    desc='Fee-only financial planning for ATP Flight School students and graduates: your training loan, instructor '
         'pay, airline tuition help and first airline paycheck.',
    eyebrow='For ATP students and graduates',
    h1='From flight school to the flight deck, with a plan.',
    intro='ATP gets you to the airlines fast, and the money moves just as fast: a six-figure loan, a year or two on instructor pay, then your first airline paycheck. We plan every step, so your training pays off.',
    needs_what='ATP&rsquo;s current published tuition, financing and Career Track terms',
    needs='The exact tuition ($123,995 from zero time, as of 2026) appears in one place, the first at-a-glance '
          'fact: update it when ATP raises tuition in 2027. Exam fees, the Sallie Mae grace and interest-only '
          'periods, cosigner release, the $11,000 airline loan help, CFI pay ($3,200-$4,000 a month) and 18-24 '
          'months to 1,500 hours are all from atpflightschool.com. Trevor: naming Sallie Mae is fine; if Blue Skies'
          ' ever has a tie to Sallie Mae, disclose it where Sallie Mae is named. Prices stay on the Cadet page '
          'only.',
    glance=GLANCE, glance_label='ATP at a glance', photo='case-cadet',
    alt='A flight bag, headset and logbook on a desk by a sunny window.',
    where_h2='A big loan.<br> A&nbsp;lot of moving&nbsp;parts.', where=WHERE,
    asks=ASKS,
    plan_eyebrow='Your ATP plan', plan_h2='Every step of your training, in one plan.',
    plan_lede='These are the pieces we put together for ATP students and graduates, on top of everything in your '
              'financial plan.',
    focus=FOCUS,
    note='Tuition, loan and Career Track details are a general summary of ATP&rsquo;s published information as of '
         'December 2026 and can change. Your loan and enrollment documents are the final word. Blue Skies Financial '
         'Network isn&rsquo;t affiliated with or endorsed by ATP Flight School, and doesn&rsquo;t arrange loans.',
    seats=['cadet', 'fo'], seats_h2='From first lesson to first officer.',
    faq=FAQ, faq_h2='Questions ATP students ask.'))
