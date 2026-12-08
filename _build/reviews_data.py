"""The three free reviews, one per seat: shared by the Free Reviews page (gen_reviews.py) and the seat pages
(gen_seats.py, the box under "Where you are").

Seat order: Cadet, First Officer, Captain, the way a career climbs (Trevor's call). The first is the Free Reviews
page's open tab. Each review answers one question on one page; the plan covers the rest.
  name   the review's name everywhere (headings, booking tabs, the email subject)
  short  one line for the seat page's box and the back of the home page's seat card
  btn    the seat page's button
The home page's seat cards (index.html, by hand) show each review's name and short line; patch_hand_pages.py
checks they still match.
The captain's review is an Investment Analysis, not a retirement check (Trevor's call: what you own, what it costs
and how it's set up).
"""

REVIEWS = [
    dict(key='cadet', anchor='cadet', seat='Cadet', plural='Cadets', path='cadet/', photo='tile-cadet',
         name='Flight Training Loan Review', q='How do I pay off my training loans and still save?',
         look=['Every loan: what you owe, the interest rate and when payments start',
               'What payments look like on instructor pay, then at the regionals',
               'Whether refinancing could lower your rate, and when it makes sense',
               'How to split each extra dollar between your loans and savings'],
         get='A one-page payoff plan, with a target date for every loan.',
         desc='I&rsquo;ll look at every loan and the pay ahead of you, build a payoff plan on one page and walk you '
              'through it.',
         short='A free 30-minute look at your training loans, with a payoff plan on one page you keep.',
         btn='Book your free loan review'),
    dict(key='fo', anchor='first-officer', seat='First Officer', plural='First Officers', path='first-officer/',
         photo='tile-fo', name='Benefits Review', q='Am I using everything my airline gives me?',
         look=['Your 401(k): how much to put in, and Roth or pre-tax',
               'What your airline adds, and where profit-sharing checks should go',
               'Disability and loss-of-license coverage, in case you lose your medical',
               'Your health plan, HSA and life insurance choices'],
         get='A one-page summary of your benefits: what to keep, what to change and what&rsquo;s missing.',
         desc='I&rsquo;ll look at your 401(k), your coverage and the rest of your benefits, put it on one page and '
              'walk you through it.',
         short='A free 30-minute look at your 401(k), your coverage and the rest of your benefits, on one page you '
               'keep.',
         btn='Book your free benefits review'),
    dict(key='captain', anchor='captain', seat='Captain', plural='Captains', path='captain/', photo='tile-captain',
         name='Investment Analysis', q='Are my investments set up the right way for me?',
         look=['What you own across every account, and how it&rsquo;s spread out',
               'What you pay in fund fees and other costs, in dollars',
               'How much risk you&rsquo;re taking, next to your timeline and goals',
               'Which accounts hold what, and what that means for your taxes'],
         get='A one-page summary of your investments: what&rsquo;s working, what it costs and what to change.',
         desc='I&rsquo;ll look at what you own, what it costs and how it&rsquo;s set up, put it on one page and walk '
              'you through it.',
         short='A free 30-minute look at what you own, what it costs and how it&rsquo;s set up, on one page you keep.',
         btn='Book your free investment analysis'),
]
