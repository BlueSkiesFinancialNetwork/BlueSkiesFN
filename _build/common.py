"""Shared page parts for the Blue Skies site generators: head, header, footer, call to action."""
from html import escape

WING = ('<svg class="wingmark" viewBox="158 265 342 130" aria-hidden="true" focusable="false"><path d="M158 265 H407 Q429 265 437 292 H202 Q166 292 158 265 Z"/><path d="M226 299 H430 Q452 299 460 326 H268 Q234 326 226 299 Z"/><path d="M293 333 H448 Q470 333 478 360 H335 Q301 360 293 333 Z"/><path d="M360 367 H470 Q492 367 500 395 H402 Q368 395 360 367 Z"/></svg>')

# Client logins. NEEDS TREVOR: his personalized RightCapital client login link. While it's empty, every
# Client login link says the login is coming soon (site.js) instead of going anywhere.
CLIENT_PORTAL = ''


def client_login_href():
    return f'href="{CLIENT_PORTAL}"' if CLIENT_PORTAL else 'href="#client-login" data-client-login'


COPILOT_LOGIN = 'https://app.copilot.money/login'
EMAIL = 'hello@blueskiesfn.com'  # the business contact address (footer, privacy page)
# NEEDS TREVOR: the Calendly link for the free 15-minute intro call, e.g. 'https://calendly.com/your-name/intro-call'.
# Once it's set, the booking box at the bottom of every page shows Calendly's calendar instead of "opens soon".
CALENDLY = ''
# Step 1 of the booking box hands its answers to Calendly: name and email, plus seat, airline, phone and note in the
# first question of the Calendly event (Calendly's own "Please share anything that will help prepare for our meeting."
# works; keep a text question first).
BOOK_AIRLINES = ['Alaska Airlines', 'American Airlines', 'Breeze Airways', 'Delta Air Lines', 'FedEx Express',
                 'SkyWest Airlines', 'Southwest Airlines', 'United Airlines', 'Another airline']
BOOK_OTHER = ['In training (ATP or another school)', 'Corporate, charter or Part 135', 'Military', 'Something else']
BOOK_SEATS = ['Cadet', 'First Officer', 'Captain', 'Other']
AIRLINE_OPTIONS = ''.join(f'<option>{a}</option>' for a in BOOK_AIRLINES)
OTHER_OPTIONS = ''.join(f'<option>{a}</option>' for a in BOOK_OTHER)
SEAT_OPTIONS = ''.join(f'<label class="bk-seat"><input type="radio" name="bk-seat" value="{x}" required><span>{x}</span></label>'
                       for x in BOOK_SEATS)
COPILOT_DOWNLOAD = 'https://www.copilot.money/download'
# Small arrow after a link that opens another company's site in a new tab
EXT = ('<svg class="ext" viewBox="0 0 12 12" aria-hidden="true" focusable="false">'
       '<path d="M4.2 2.6h5.2v5.2M9.4 2.6L2.8 9.2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PERSON = ('<svg class="nav-person" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
          '<circle cx="12" cy="8.4" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/>'
          '<path d="M4.8 20c.9-3.9 3.7-6 7.2-6s6.3 2.1 7.2 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')


def head(rel, title, desc):
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <meta name="theme-color" content="#004B8D">
  <link rel="icon" href="{rel}assets/brand/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="{rel}assets/fonts/poppins-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{rel}assets/site.css">
  <script>document.documentElement.classList.replace('no-js', 'js');</script>
</head>
<body>
  <div id="config" data-calendly="{escape(CALENDLY)}" hidden></div>
  <a class="skip-link" href="#main">Skip to content</a>
'''


# The main menu. Each group: key, label, overview page (None: the label only opens the list), and its list.
# A group with an overview page has no "Overview" row: its label is the link there (header and footer), and the
# arrow next to it opens the list (Trevor's call: one place to click, not two).
NAV = [
    ('wws', 'Who We Serve', 'who-we-serve/', [
        ('captain/', 'Captains'),
        ('first-officer/', 'First Officers'),
        ('cadet/', 'Cadets'),
        ('who-we-serve/#airlines', 'Airlines &amp; Flight Schools'),
    ]),
    ('services', 'Services', 'services/', [
        ('services/#planning', 'Financial Planning'),
        ('services/#investing', 'Investment Management'),
        ('copilot/', 'Copilot Money Program'),
        ('business-owners/', 'Retirement Plans for Business Owners'),
    ]),
    ('pricing', 'Pricing', 'pricing/', None),
    ('about', 'About', None, [
        ('why-blue-skies/', 'Why Blue Skies'),
        ('#approach', 'Our Approach'),
        ('#case-stories', 'Case Stories'),
        ('#faq', 'FAQ'),
    ]),
]
CHEVRON = ('<svg class="nav-chev" viewBox="0 0 12 12" aria-hidden="true" focusable="false">'
           '<path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def header(rel, current=None, page=None):
    """current: the menu group this page belongs to; page: this page's path, e.g. 'cadet/'."""
    def here(path):
        return ' aria-current="page"' if page is not None and path == page else ''

    items = []
    for key, label, top, links in NAV:
        cur = ' is-current' if key == current else ''
        if links is None:
            items.append(f'          <li class="nav-item{cur}"><a class="nav-link" href="{rel}{top}"{here(top)}>{label}</a></li>')
            continue
        lis = ''.join(
            f'<li><a href="{rel}{path}"{here(path)}>{text}</a></li>'
            for path, text in links)
        menu = f'<div class="nav-menu" id="nav-menu-{key}"><ul>{lis}</ul></div>'
        if top:
            opener = (f'<a class="nav-link" href="{rel}{top}"{here(top)}>{label}</a>'
                      f'<button class="nav-caret" type="button" aria-expanded="false" aria-controls="nav-menu-{key}" data-menu-toggle>'
                      f'<span class="sr-only">{label} pages</span>{CHEVRON}</button>')
        else:
            opener = (f'<button class="nav-link nav-btn" type="button" aria-expanded="false" aria-controls="nav-menu-{key}" data-menu-toggle>'
                      f'{label}{CHEVRON}</button>')
        items.append(f'          <li class="nav-item has-menu{cur}" data-menu>{opener}{menu}</li>')
    items.append(f'          <li class="nav-item nav-login"><a class="nav-link" {client_login_href()}>{PERSON}Client login</a></li>')
    nav = '\n'.join(items)
    return f'''
  <header class="site-header" data-header>
    <div class="wrap header-inner">
      <a class="brand" href="{rel or './'}" aria-label="Blue Skies Financial Network, home">
        <img class="logo-rev" src="{rel}assets/brand/logo-reversed.svg" alt="" width="206" height="48">
        <img class="logo-pri" src="{rel}assets/brand/logo-primary.svg" alt="" width="206" height="48">
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-nav-toggle>
        <span class="bars" aria-hidden="true"></span><span class="sr-only">Menu</span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Main">
        <ul class="nav-list">
{nav}
        </ul>
        <a class="btn btn-small" href="{rel}#book" data-book>See if you're a fit.</a>
      </nav>
    </div>
  </header>
'''


def footer_nav(rel):
    cols = []
    for key, label, top, links in NAV:
        if links is None:
            continue
        rows = list(links)
        if key == 'services':
            rows.append(('pricing/', 'Pricing'))
        lis = ''.join(f'<li><a href="{rel}{path}">{text}</a></li>' for path, text in rows)
        head = f'<a href="{rel}{top}">{label} <span aria-hidden="true">&rarr;</span></a>' if top else label
        cols.append(f'          <div class="footer-col"><p class="footer-head">{head}</p><ul>{lis}</ul></div>')
    cols.append(f'          <div class="footer-col"><p class="footer-head">Client login</p><ul>'
                f'<li><a {client_login_href()}>Client portal</a></li>'
                f'<li><a href="{COPILOT_LOGIN}">Copilot Money</a></li></ul>'
                '<p class="footer-head footer-head-2">Contact</p>'
                '<address class="footer-contact"><p>Springville, Utah</p><p>In person locally<br>By video nationwide</p>'
                f'<p><a href="mailto:{EMAIL}">{EMAIL.replace("@", "@<wbr>")}</a></p>'  # if it must wrap: after the @
                '<!-- NEEDS TREVOR: business phone. Make it a link (tel:). -->'
                '<p class="pending">Phone coming soon</p></address></div>')
    return '\n'.join(cols)


def footer(rel):
    return f'''
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-top">
        <div class="footer-brand">
          <img class="footer-logo" src="{rel}assets/brand/logo-white.svg" alt="Blue Skies Financial Network" width="200" height="46" loading="lazy">
          <a class="btn btn-light btn-small btn-scribble" href="{rel}#book" data-book><span class="scribble">See if you're a fit. <span class="arrow" aria-hidden="true">&rarr;</span><svg class="scribble-line" viewBox="0 0 200 14" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M3 9.55 C 50 7.92, 150 6.88, 197 7.05 C 198.8 7.26, 198.6 8.06, 196.6 8.25 C 150 9.48, 50 10.92, 3.4 10.75 C 1.6 10.44, 1.7 9.74, 3 9.55 Z"/></svg></span></a>
          <div class="nl">
            <p class="footer-head" id="nl-title">The Blue Skies Approach</p>
            <p class="nl-text">Our weekly email for pilots. Anyone can subscribe.</p>
            <!-- NEEDS TREVOR: email service. Point this form at the service's signup and drop the "not open yet" message in site.js. -->
            <form class="nl-form" action="#" method="post" aria-labelledby="nl-title" data-newsletter novalidate>
              <label class="sr-only" for="nl-email">Email address</label>
              <input id="nl-email" type="email" name="email" placeholder="Your email" autocomplete="email" required>
              <button class="btn btn-light btn-small" type="submit">Subscribe</button>
            </form>
            <p class="nl-status" role="status"></p>
          </div>
        </div>
        <nav class="footer-nav" aria-label="Footer">
{footer_nav(rel)}
        </nav>
      </div>
      <div class="footer-legal">
        <p>Blue Skies Financial Network is not affiliated with or endorsed by any airline or flight school.</p>
        <!-- NEEDS TREVOR: regulatory disclosures (state registration wording from compliance). -->
        <p class="pending">Regulatory disclosures will appear here.</p>
        <ul class="footer-legal-links">
          <li><a href="{rel}privacy/">Privacy policy</a></li>
          <!-- NEEDS TREVOR: Form ADV Part 2A link (the PDF, or the firm's page on adviserinfo.sec.gov). -->
          <li class="pending">Form ADV Part 2A coming soon</li>
        </ul>
        <p>&copy; 2026 Blue Skies Financial Network</p>
      </div>
      <img class="footer-mark" src="{rel}assets/brand/wordmark-footer.svg" alt="" width="1180" height="193" loading="lazy">
    </div>
  </footer>

  <script src="{rel}assets/site.js" defer></script>
</body>
</html>
'''


BOOK_CLOCK = ('<svg class="book-ic" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="10" cy="10" r="7.5" fill="none" '
              'stroke="currentColor" stroke-width="1.6"/><path d="M10 5.8V10l2.8 1.8" fill="none" stroke="currentColor" stroke-width="1.6" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')
BOOK_TAG = ('<svg class="book-ic" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M3 10.6V4.2c0-.7.5-1.2 1.2-1.2h6.4l6.4 '
            '6.4c.5.5.5 1.2 0 1.7l-5.3 5.3c-.5.5-1.2.5-1.7 0z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'
            '<circle cx="7" cy="7" r="1.3" fill="currentColor"/></svg>')


def cta(rel):
    """The booking section at the bottom of every page: every "See if you're a fit" button jumps here (#book).
    Step 1 asks a few details; step 2 shows Calendly's calendar with them filled in, once CALENDLY is set (site.js).
    Until then step 2 shows a faded calendar and "opens soon"."""
    return f'''
    <!-- 4. Call to action: book the free intro call -->
    <section class="cta" id="book" aria-labelledby="cta-title">
      <div class="cta-clouds" aria-hidden="true"><span></span><span></span></div>
      <div class="wrap">
        <div class="reveal">
          <img class="cta-logo" src="{rel}assets/brand/logo-white.svg" alt="Blue Skies Financial Network" width="260" height="60" loading="lazy">
          <h2 id="cta-title">Let's plan your next leg.</h2>
          <p>Book a free 15-minute intro call to see if we're a fit.</p>
        </div>
        <div class="book reveal" style="--d:0.1s">
          <div class="book-top">
            <picture><source srcset="{rel}assets/img/trevor-avatar.webp" type="image/webp"><img class="book-avatar" src="{rel}assets/img/trevor-avatar.jpg" alt="" width="56" height="56" loading="lazy"></picture>
            <div>
              <p class="book-title">Free 15-minute intro call with Trevor</p>
              <ul class="book-meta">
                <li>{BOOK_CLOCK}15 minutes</li>
                <li>{BOOK_TAG}Free, no obligation</li>
              </ul>
            </div>
          </div>
          <div class="book-steps">
            <div class="book-step book-step-1">
              <p class="book-step-label"><span class="book-step-n">1</span>About you</p>
              <h3>Tell me where you are.</h3>
              <form class="book-form" action="#book" method="get" data-book-form>
                <div class="bk-field">
                  <label class="bk-label" for="bk-name">Name</label>
                  <input class="bk-input" id="bk-name" type="text" autocomplete="name" required>
                </div>
                <div class="bk-two">
                  <div class="bk-field">
                    <label class="bk-label" for="bk-email">Email</label>
                    <input class="bk-input" id="bk-email" type="email" autocomplete="email" required>
                  </div>
                  <div class="bk-field">
                    <label class="bk-label" for="bk-phone">Phone <span class="bk-opt">(optional)</span></label>
                    <input class="bk-input" id="bk-phone" type="tel" autocomplete="tel">
                  </div>
                </div>
                <div class="bk-field">
                  <label class="bk-label" for="bk-airline">Where you fly</label>
                  <select class="bk-input" id="bk-airline" required>
                    <option value="" selected disabled>Choose one</option>
                    <optgroup label="Airlines">{AIRLINE_OPTIONS}</optgroup>
                    <optgroup label="Not at an airline">{OTHER_OPTIONS}</optgroup>
                  </select>
                </div>
                <fieldset class="bk-field">
                  <legend class="bk-label">Your seat</legend>
                  <div class="bk-seats">{SEAT_OPTIONS}</div>
                </fieldset>
                <div class="bk-field">
                  <label class="bk-label" for="bk-note">Anything I should know? <span class="bk-opt">(optional)</span></label>
                  <textarea class="bk-input" id="bk-note" rows="3" placeholder="A raise, a new home, training loans, retirement..."></textarea>
                </div>
                <button class="btn bk-go" type="submit">Next: pick a time <span class="arrow" aria-hidden="true">&rarr;</span></button>
                <p class="bk-fine">I'll only use this to get ready for our call. See our <a href="{rel}privacy/">privacy policy</a>.</p>
              </form>
            </div>
            <div class="book-step book-step-2" id="book-time">
              <p class="book-step-label"><span class="book-step-n">2</span>Your call</p>
              <h3>Pick a time around your trips.</h3>
              <div class="book-slot" data-book-slot>
                <div class="book-cal" aria-hidden="true"></div>
                <div class="book-soon" role="status">
                  <p class="book-soon-h">Online booking opens soon</p>
                  <p>Until then, email <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll set up your intro call.</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
'''


