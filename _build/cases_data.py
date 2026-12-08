"""Trevor's model clients for the case stories (gen_cases.py) and the seat pages' case cards (gen_seats.py).

Two small edits keep Megan's draft consistent with her own profile: her job is at Breeze (the draft said
"a regional airline") and she has already bought her home (the draft listed "how to save for a home").
"""

CASES = [
    dict(
        n=1, key='cadet', seat='Cadet', seat_path='cadet/', path='case-stories/cadet/', photo='case-cadet', pos='38% 50%',
        first='Alex', name='Alex Martinez',
        intro='A 23-year-old flight instructor building hours toward the airlines.',
        career='Building hours and licenses through ATP.',
        facts=[('Age', '23'), ('Annual income', '$42,000'), ('Net worth', '&minus;$78,000'),
               ('Debt', '$92,000 in flight school loans'), ('Living situation', 'Rents an apartment with two roommates'),
               ('Relationship status', 'Single')],
        story_h='Every paycheck is already spoken for.',
        story=['Alex recently completed commercial and CFI training and is instructing four days a week to build the '
               '1,500 flight hours needed for an airline. Every paycheck goes toward rent, groceries, and minimum loan '
               'payments. Alex knows income will increase dramatically in a few years but isn&rsquo;t sure how to manage '
               'money until then.'],
        wants='Alex wants someone who understands the pilot career path and can provide confidence that today&rsquo;s '
              'financial decisions won&rsquo;t limit tomorrow&rsquo;s opportunities.',
        photo_alt='A flight bag, headset and logbook on a desk by a sunny window.',
    ),
    dict(
        n=2, key='fo', seat='First Officer', seat_path='first-officer/', path='case-stories/first-officer/', photo='case-fo',
        pos='50% 50%', first='Megan', name='Megan Johnson',
        intro='A 30-year-old first officer at Breeze Airways, with a new home and a bigger paycheck.',
        career='Breeze Airways First Officer.',
        facts=[('Age', '30'), ('Annual income', '$108,000'), ('Net worth', '$63,000'),
               ('Debt', '$58,000 remaining in student and flight school loans'), ('Living situation', 'Purchased first home'),
               ('Relationship status', 'Married')],
        story_h='More income, more decisions.',
        # Edited from the draft: "a regional airline position" (Breeze isn't a regional) and "how to save for a home"
        # (her profile says she has bought one). Trevor to confirm.
        story=['After years of instructing, Megan has finally landed a first officer position at Breeze Airways. She is '
               'enrolled in a 401(k), receives company benefits, and is earning more than ever before.',
               'With increased income comes more decisions: how much to invest, whether to aggressively pay off debt, '
               'how to handle the costs of a new home, and how to avoid lifestyle inflation.'],
        wants='Megan wants a financial partner who understands airline benefits, seniority, and the financial realities '
              'of a pilot&rsquo;s career.',
        photo_alt='A first officer in uniform walking through an airport terminal with a rolling bag.',
    ),
    dict(
        n=3, key='captain', seat='Captain', seat_path='captain/', path='case-stories/captain/', photo='case-captain',
        pos='62% 50%', first='David', name='David Reynolds',
        intro='A 47-year-old Delta captain planning for taxes, college and retirement.',
        career='Delta Air Lines Captain.',
        facts=[('Age', '47'), ('Annual income', '$385,000'), ('Household net worth', '$1.6 million'),
               ('Debt', 'Mortgage only'), ('Living situation', 'Married with three children')],
        story_h='From building wealth to protecting it.',
        story=['David has achieved the career he spent decades pursuing. His income is substantial, retirement accounts '
               'have grown significantly, and his family depends on thoughtful financial planning.',
               'His priorities have shifted from simply accumulating wealth to minimizing taxes, protecting assets, '
               'preparing for retirement, funding his children&rsquo;s education, and ensuring his family is financially '
               'secure if he loses his medical certificate or decides to retire earlier than expected.'],
        wants='David values proactive planning from someone who understands the aviation profession and helps '
              'coordinate every aspect of his financial life.',
        photo_alt='A captain&rsquo;s hat and a coffee mug on a porch railing at sunset.',
    ),
]
