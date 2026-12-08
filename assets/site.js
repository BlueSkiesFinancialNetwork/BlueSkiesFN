/* Blue Skies Financial Network: page behaviour. Plain JS, no dependencies. */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var raf = window.requestAnimationFrame.bind(window);

  /* ---------- Booking boxes: Calendly's calendar for the free mutual fit call (#book, at the bottom of each page) ---------- */
  // Every "See if you're a fit" button jumps to the box. The mutual fit call link is set once, in CALENDLY in
  // _build/common.py. A box can carry its own link instead (data-calendly: the free reviews, REVIEW_CALENDLY).
  // Visitors pick a day and time first; Calendly then asks for their details, right in the box.
  var config = document.getElementById('config');
  var calendly = (config && config.getAttribute('data-calendly')) || '';
  var calendlyOk = /^https:\/\/calendly\.com\/[^\s"'<>]+$/;
  function fillSlot(slot) {
    if (slot.hasAttribute('data-filled')) return;
    slot.setAttribute('data-filled', '');
    var link = slot.hasAttribute('data-calendly') ? slot.getAttribute('data-calendly') : calendly;
    if (calendlyOk.test(link)) {
      // Calendly's own inline embed, without its event details (the box's left side already shows them).
      var frame = document.createElement('iframe');
      frame.src = link + (link.indexOf('?') < 0 ? '?' : '&') + 'embed_type=Inline&embed_domain=' +
        encodeURIComponent(location.hostname || 'localhost') + '&hide_event_type_details=1&hide_gdpr_banner=1&primary_color=004b8d';
      frame.title = slot.getAttribute('data-book-title') || 'Book your free 30-minute mutual fit call';
      frame.loading = 'lazy';
      frame.className = 'book-frame';
      slot.textContent = '';
      slot.appendChild(frame);
      slot.classList.add('is-live');
      return;
    }
    // Not set yet: draw this month's calendar, faded, behind the "opens soon" note.
    var cal = slot.querySelector('.book-cal');
    var now = new Date(), y = now.getFullYear(), mo = now.getMonth();
    var lead = new Date(y, mo, 1).getDay(), days = new Date(y, mo + 1, 0).getDate();
    var html = '<span class="book-cal-h">Select a day</span><span class="book-cal-m">' +
      now.toLocaleDateString('en-US', { month: 'long', year: 'numeric' }) + '</span><div class="book-cal-grid">';
    'SMTWTFS'.split('').forEach(function (d) { html += '<span class="dow">' + d + '</span>'; });
    for (var i = 0; i < lead; i++) html += '<span></span>';
    for (var d = 1; d <= days; d++) {
      var wd = (lead + d - 1) % 7;
      html += '<span' + (d > now.getDate() && wd > 0 && wd < 6 ? ' class="open"' : '') + '>' + d + '</span>';
    }
    if (cal) cal.innerHTML = html + '</div>';
  }

  // Free Reviews page: a tab for each review, each with its own booking box. A review's "Book this review" button
  // picks its tab on the way down; a seat page's button picks it on arrival. Without JS, all three boxes simply show,
  // one after another.
  var rvTabs = [].slice.call(document.querySelectorAll('[data-rv-tab]'));
  function pickReview(key, focus) {
    rvTabs.forEach(function (t) {
      var on = t.getAttribute('data-rv-tab') === key;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      var panel = document.getElementById(t.getAttribute('aria-controls'));
      if (!panel) return;
      panel.hidden = !on;
      if (on) [].forEach.call(panel.querySelectorAll('[data-book-slot]'), fillSlot);
    });
  }
  if (rvTabs.length) {
    // A seat page's "Book your free … review" button lands here as ?review=<key>#book: open that review's tab.
    var keys = rvTabs.map(function (t) { return t.getAttribute('data-rv-tab'); });
    var asked = (/[?&]review=([\w-]+)/.exec(location.search) || [])[1];
    pickReview(keys.indexOf(asked) >= 0 ? asked : keys[0]);
    rvTabs.forEach(function (t, i) {
      t.addEventListener('click', function () { pickReview(t.getAttribute('data-rv-tab')); });
      t.addEventListener('keydown', function (e) {
        var n = rvTabs.length, j = { ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: n - 1 }[e.key];
        if (j === undefined) return;
        e.preventDefault();
        pickReview(rvTabs[(j + n) % n].getAttribute('data-rv-tab'), true);
      });
    });
    [].forEach.call(document.querySelectorAll('[data-review]'), function (a) {
      a.addEventListener('click', function () { pickReview(a.getAttribute('data-review')); });
    });
  }
  [].forEach.call(document.querySelectorAll('[data-book-slot]'), function (slot) {
    if (!slot.closest('[hidden]')) fillSlot(slot); // a hidden tab's box is filled when it's picked
  });

  /* ---------- Visitor stats: count the actions that matter ---------- */
  // Only when the stats script is on the page (ANALYTICS in _build/site_meta.py). Plausible records the page each
  // action happens on, so it can show which pages lead to a booking.
  function track(name, props) {
    if (typeof window.plausible === 'function') window.plausible(name, props ? { props: props } : undefined);
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a, button');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (a.hasAttribute('data-book')) track('Book a call');
    else if (a.hasAttribute('data-client-login')) track('Client login');
    else if (href.indexOf('mailto:') === 0) track('Email');
    else if (href.indexOf('tel:') === 0) track('Phone');
  });
  // Calendly tells the page when someone books (the embed posts a message), and which review it was.
  // It also says how tall its page is, so the box grows to fit (its questions after you pick a time, for one).
  window.addEventListener('message', function (e) {
    if (e.origin !== 'https://calendly.com' || !e.data) return;
    var frame = [].filter.call(document.querySelectorAll('.book-frame'), function (f) { return f.contentWindow === e.source; })[0];
    if (!frame) return;
    var slot = frame.closest('[data-book-slot]');
    if (e.data.event === 'calendly.event_scheduled') {
      var review = slot && slot.getAttribute('data-book-review');
      track((slot && slot.getAttribute('data-book-goal')) || 'Fit call booked', review ? { review: review } : null);
    }
    if (e.data.event === 'calendly.page_height' && e.data.payload) {
      var h = parseInt(e.data.payload.height, 10);
      if (h > 300 && h < 3000) frame.style.height = h + 'px';
    }
  });

  /* ---------- Header: reversed logo over the sky, primary on the page ---------- */
  var header = document.querySelector('[data-header]');
  var heroEl = document.querySelector('.hero, .page-hero');
  function updateHeader() {
    if (!header) return;
    var limit = heroEl ? heroEl.getBoundingClientRect().bottom - header.offsetHeight : -1;
    header.classList.toggle('is-solid', !heroEl || limit <= 0);
  }

  /* ---------- Main menu dropdowns ---------- */
  // On a computer a group opens on hover; its arrow (or the About label) opens it by click, tap or keyboard.
  // On a phone the arrow opens the list underneath, accordion style.
  var menus = Array.prototype.slice.call(document.querySelectorAll('[data-menu]'));
  var phoneMenu = window.matchMedia('(max-width: 1000px)'); // same breakpoint as the phone menu in site.css
  var canHover = window.matchMedia('(hover: hover) and (pointer: fine)');
  function setMenu(li, open) {
    li.classList.toggle('is-open', open);
    var t = li.querySelector('[data-menu-toggle]');
    if (t) t.setAttribute('aria-expanded', String(open));
  }
  function closeMenus(except) { menus.forEach(function (m) { if (m !== except) setMenu(m, false); }); }
  menus.forEach(function (li) {
    var t = li.querySelector('[data-menu-toggle]');
    var timer = null;
    function hoverable() { return !phoneMenu.matches && canHover.matches; }
    t.addEventListener('click', function () {
      var open = !li.classList.contains('is-open');
      if (!open && hoverable() && li.matches(':hover')) return; // already open under the pointer
      if (!phoneMenu.matches) closeMenus(li);
      setMenu(li, open);
    });
    li.addEventListener('mouseenter', function () {
      if (!hoverable()) return;
      clearTimeout(timer); closeMenus(li); setMenu(li, true);
    });
    li.addEventListener('mouseleave', function () {
      if (!hoverable()) return;
      timer = setTimeout(function () { setMenu(li, false); }, 220);
    });
    li.addEventListener('focusout', function (e) {
      if (!phoneMenu.matches && !li.contains(e.relatedTarget)) setMenu(li, false);
    });
    li.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && li.classList.contains('is-open')) { e.stopPropagation(); setMenu(li, false); t.focus(); }
    });
  });
  document.addEventListener('click', function (e) {
    if (!phoneMenu.matches && !(e.target.closest && e.target.closest('[data-menu]'))) closeMenus();
  });
  phoneMenu.addEventListener && phoneMenu.addEventListener('change', function () { closeMenus(); });

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('[data-nav-toggle]');
  var closingTimer;
  function setNav(open) {
    if (!header || !toggle) return;
    if (!open) closeMenus();
    // keep the header blur off until the menu has faded out (see .nav-closing in site.css)
    clearTimeout(closingTimer);
    if (!open && header.classList.contains('nav-open')) {
      header.classList.add('nav-closing');
      closingTimer = setTimeout(function () { header.classList.remove('nav-closing'); }, 450);
    } else if (open) {
      header.classList.remove('nav-closing');
    }
    header.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (toggle) {
    toggle.addEventListener('click', function () { setNav(!header.classList.contains('nav-open')); });
    document.querySelectorAll('#site-nav a').forEach(function (a) {
      a.addEventListener('click', function () { setNav(false); });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });
  }

  /* ---------- Logo: on the home page, glide back to the top instead of reloading ---------- */
  // From any other page the logo is a plain link home, which opens at the top.
  var brand = document.querySelector('[data-header] .brand');
  if (brand) {
    brand.addEventListener('click', function (e) {
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; // new tab or window: leave it alone
      function page(p) { return p.replace(/index\.html$/, ''); }
      if (page(brand.pathname) !== page(location.pathname)) return;
      e.preventDefault();
      setNav(false);
      if (location.hash && history.replaceState) history.replaceState(null, '', location.pathname + location.search);
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  /* ---------- Gold pen strokes: drawn in each time they come into view ---------- */
  /* A stroke draws when it scrolls into view, is wiped once it is fully off screen, and draws again on the way back
     (Trevor's call). Redraws use a short wait (.is-redraw in site.css); the first draw keeps its page-specific wait.
     One marked data-draw-on-word (the home hero button) also waits for the rotating heading to reach that word,
     so it comes in just after "Captains" appears (the 0.3 s wait is in site.css).
     If the button is off screen at that moment, it draws when the visitor comes back to it. */
  var scribbles = document.querySelectorAll('.scribble');
  if (scribbles.length && !reduceMotion && 'IntersectionObserver' in window) {
    var rotEl = document.querySelector('[data-rotator]');
    var rotWords = rotEl ? rotEl.getAttribute('data-words').split('|') : [];
    var wordsShown = {};
    var cueReached = function (el) {
      var w = el.getAttribute('data-draw-on-word');
      return !w || rotWords.indexOf(w) < 0 || wordsShown[w];
    };
    var drawScribble = function (el) { el.classList.add('is-drawn'); };
    // Draw once the stroke is a little way up from the bottom edge...
    var drawIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        en.target.inView = en.isIntersecting;
        if (en.isIntersecting && cueReached(en.target)) drawScribble(en.target);
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    // ...and wipe it only when it is completely off screen, so it never vanishes while someone can see it.
    var wipeIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting && en.target.classList.contains('is-drawn')) {
          en.target.classList.remove('is-drawn');
          en.target.classList.add('is-redraw');
        }
      });
    });
    scribbles.forEach(function (el) { el.classList.add('is-waiting'); drawIO.observe(el); wipeIO.observe(el); });
    if (rotEl) rotEl.addEventListener('rotator:word', function (e) {
      wordsShown[e.detail] = true;
      scribbles.forEach(function (el) {
        if (el.getAttribute('data-draw-on-word') === e.detail && el.inView && !el.classList.contains('is-drawn')) drawScribble(el);
      });
    });
  }

  /* ---------- Hero video: right file for the screen, never blocks the page ---------- */
  var video = document.querySelector('.hero-media video');
  if (video && !reduceMotion) {
    var saveData = navigator.connection && navigator.connection.saveData;
    if (!saveData) {
      var portrait = window.innerWidth / window.innerHeight <= 0.65; // tall phone screens; small phones and tablets take the wide file
      var big = window.innerWidth * (window.devicePixelRatio || 1) > 2300;
      var size = portrait ? 'portrait' : big ? '1440' : '1080';
      var h264 = video.getAttribute('data-src-' + size);
      video.muted = true;
      var heroBtn = document.querySelector('.hero-pause');
      var heroReady = false, heroInView = true, userPaused = false, armed = false;
      var showState = function () {
        if (!heroBtn) return;
        var paused = video.paused;
        heroBtn.classList.toggle('is-paused', paused);
        heroBtn.setAttribute('aria-label', paused ? 'Play the background video' : 'Pause the background video');
      };
      // Some browsers and in-app viewers won't start a video on their own (an iPhone in Low Power Mode, for one).
      // Then the first tap, click or key press anywhere starts it, and so does the play button.
      var gestures = ['pointerdown', 'touchend', 'click', 'keydown'];
      var onGesture = function () { tryPlay(); };
      var arm = function (on) {
        if (armed === on) return;
        armed = on;
        gestures.forEach(function (t) { (on ? document.addEventListener : document.removeEventListener).call(document, t, onGesture, true); });
      };
      var tryPlay = function () {
        if (!heroReady || userPaused || !heroInView || document.hidden) return;
        var p = video.play();
        if (p && p.catch) p.catch(function (e) { if (e && e.name === 'NotAllowedError') { arm(true); showState(); } });
      };
      video.addEventListener('playing', function () { video.classList.add('is-playing'); arm(false); showState(); });
      video.addEventListener('pause', showState);
      if (heroBtn) heroBtn.addEventListener('click', function () {
        if (video.paused) { userPaused = false; tryPlay(); } else { userPaused = true; video.pause(); }
      });
      // If a newer format won't load after all, fall back to the H.264 file every browser plays.
      video.addEventListener('error', function () { if (video.getAttribute('src') !== h264) { video.src = h264; video.load(); tryPlay(); } });
      pickHeroFile(size, h264).then(function (src) {
        video.src = src;
        heroReady = true;
        if (heroBtn) heroBtn.hidden = false;
        tryPlay();
      });
      // Pause while the hero is off screen or the tab is hidden.
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          entries.forEach(function (en) { heroInView = en.isIntersecting; if (heroInView) tryPlay(); else video.pause(); });
        }, { threshold: 0.05 }).observe(video);
      }
      document.addEventListener('visibilitychange', function () { if (document.hidden) video.pause(); else tryPlay(); });
    }
  }

  // The smallest file this browser plays smoothly: AV1, then HEVC, then the H.264 file every browser plays.
  // All three look the same; AV1 is about a third the size of H.264. On phones and tablets AV1 is used only
  // when the device decodes it in hardware, so it doesn't cost battery.
  function pickHeroFile(size, h264) {
    var mc = navigator.mediaCapabilities;
    if (!window.Promise || !mc || !mc.decodingInfo) return { then: function (cb) { cb(h264); } };
    var d = { portrait: [720, 1344, '05', 'L93'], '1080': [1920, 1080, '08', 'L120'], '1440': [2560, 1440, '12', 'L150'] }[size];
    var touch = window.matchMedia('(pointer: coarse)').matches;
    var probe = document.createElement('video');
    var options = [
      { src: h264.replace(/\.mp4$/, '.av1.mp4'), type: 'video/mp4; codecs="av01.0.' + d[2] + 'M.08"', efficient: touch },
      { src: h264.replace(/\.mp4$/, '.hevc.mp4'), type: 'video/mp4; codecs="hvc1.1.6.' + d[3] + '.90"', efficient: false }
    ];
    function plays(o) {
      if (!probe.canPlayType(o.type)) return Promise.resolve(false);
      return mc.decodingInfo({ type: 'file', video: { contentType: o.type, width: d[0], height: d[1], bitrate: 1500000, framerate: 24 } })
        .then(function (r) { return r.supported && r.smooth && (!o.efficient || r.powerEfficient); }, function () { return false; });
    }
    return plays(options[0]).then(function (yes) {
      return yes ? options[0].src : plays(options[1]).then(function (yes2) { return yes2 ? options[1].src : h264; });
    });
  }

  /* ---------- Rotating word ---------- */
  var rot = document.querySelector('[data-rotator]');
  if (rot && !reduceMotion) {
    var words = rot.getAttribute('data-words').split('|');
    var i = 0;
    var current = rot.querySelector('.rotator-word');
    setInterval(function () {
      if (document.hidden) return;
      i = (i + 1) % words.length;
      var next = document.createElement('span');
      next.className = 'rotator-word';
      next.textContent = words[i];
      rot.appendChild(next);
      var leaving = current;
      raf(function () {
        raf(function () {
          leaving.classList.remove('is-current');
          leaving.classList.add('is-leaving');
          next.classList.add('is-current');
          rot.dispatchEvent(new CustomEvent('rotator:word', { detail: next.textContent })); // the hero's gold stroke listens for this
        });
      });
      setTimeout(function () { leaving.remove(); }, 800);
      current = next;
    }, 1875);
  }

  /* ---------- Reveal on scroll ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- Airline logo rows (home): an airline is never on screen in both rows at once ----------
     Row 2 holds row 1's nine logos in reverse order and moves the other way at the same speed, so the rows are
     mirror images of each other about two fixed vertical lines, half a round of logos apart. An airline leaves one
     row at one of those lines and comes back in the other row, like a belt running round. Put the lines a quarter
     round either side of the strip's middle, and make one round more than twice the strip's width (plus the widest
     logo): a logo has then left one row before its twin can show in the other. */
  var mqRows = document.querySelectorAll('.marquee');
  if (mqRows.length === 2 && !reduceMotion) {
    var mqSec = mqRows[0].parentNode;
    var mqTracks = [mqRows[0].querySelector('.marquee-track'), mqRows[1].querySelector('.marquee-track')];
    var mqW = 0;
    var mqLayout = function () {
      var W = mqRows[0].clientWidth;
      if (!W || W === mqW) return;  // phones fire resize when the address bar moves: only the width matters here
      mqW = W;
      mqSec.style.removeProperty('--mq-gap');
      var list = mqTracks[0].querySelector('.marquee-list');
      var items = list.children, n = items.length / 2;  // each list holds the nine logos twice
      var base = parseFloat(getComputedStyle(list).columnGap) || 0;  // the spacing the CSS gives at this width
      var sum = 0, widest = 0;
      for (var i = 0; i < n; i++) {
        var w = items[i].getBoundingClientRect().width;
        sum += w; widest = Math.max(widest, w);
      }
      var fade = 0.09 * W;      // each end's fade (CSS: .marquee::before, ::after)
      var half = W + widest + 16;  // half a round must be at least this: not even a sliver of a logo in both rows
      var gap = Math.max(base, Math.ceil((2 * half - sum) / n));
      var L = sum + n * gap;    // one round of all nine logos
      mqSec.style.setProperty('--mq-gap', gap + 'px');
      // Same speed as before on bigger screens; a quarter slower on phones, where the logos cross the strip quickly.
      var pace = W < 640 ? 0.75 : 1;
      mqSec.style.setProperty('--mq-dur', (68 * L / (sum + n * base) / pace).toFixed(2) + 's');
      // Row 1 starts with Delta, just clear of the left fade (one round back, so the track still covers the left end).
      var m1 = Math.round(fade) - L;
      // The two centres of one airline always add up to m1 + m2 + L - gap (mod L): set that to W + L/2 to put the
      // mirror lines at W/2 +/- L/4. Row 2 keeps a shift between -L and 0 so its track always covers both ends.
      var m2 = (((W + L / 2 + gap - m1) % L) + L) % L - L;
      mqTracks[0].style.marginLeft = m1 + 'px';
      mqTracks[1].style.marginLeft = m2 + 'px';
    };
    mqLayout();
    var mqTimer;
    window.addEventListener('resize', function () { clearTimeout(mqTimer); mqTimer = setTimeout(mqLayout, 150); });
    // Hold both rows at the start until the strip comes into view, so Delta leads when it's first seen. Then, as the
    // rows fade in, they pick up speed gently over about two seconds instead of jumping straight to full speed.
    // Both rows start in the same frame and speed up together, which keeps them in step.
    if ('IntersectionObserver' in window) {
      mqSec.classList.add('mq-wait');
      var mqIO = new IntersectionObserver(function (entries) {
        if (!entries[0].isIntersecting) return;
        mqIO.disconnect();
        var anims = [];
        if (mqTracks[0].getAnimations) mqTracks.forEach(function (t) { anims = anims.concat(t.getAnimations()); });
        anims.forEach(function (a) { a.playbackRate = 0; });
        mqSec.classList.remove('mq-wait');
        if (!anims.length) return;
        var t0 = performance.now(), RAMP = 2200;
        (function ramp(now) {
          var k = Math.min(1, Math.max(0, (now - t0) / RAMP));
          var rate = (1 - Math.cos(Math.PI * k)) / 2;  // eases in and out
          anims.forEach(function (a) { a.playbackRate = rate; });
          if (k < 1) raf(ramp);
        })(t0);
      }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });  // the same moment the rows fade in (Reveal on scroll)
      mqIO.observe(mqRows[0]);
    }
    // The button under the strip pauses and restarts both rows together.
    var mqBtn = mqSec.querySelector('.mq-pause');
    if (mqBtn) {
      mqBtn.hidden = false;
      mqBtn.addEventListener('click', function () {
        var paused = mqSec.classList.toggle('is-paused');
        mqBtn.classList.toggle('is-paused', paused);
        mqBtn.setAttribute('aria-label', paused ? 'Play the airline logos' : 'Pause the airline logos');
      });
    }
  }

  /* ---------- Who we serve: flip tiles ---------- */
  var tiles = Array.prototype.slice.call(document.querySelectorAll('[data-tile]'));
  function flip(tile, on, moveFocus) {
    var front = tile.querySelector('.tile-front');
    var back = tile.querySelector('.tile-back');
    tile.classList.toggle('is-flipped', on);
    front.setAttribute('aria-expanded', String(on));
    if (on) { back.removeAttribute('inert'); front.setAttribute('tabindex', '-1'); }
    else { back.setAttribute('inert', ''); front.removeAttribute('tabindex'); }
    back.style.pointerEvents = on ? 'auto' : 'none';
    front.style.pointerEvents = on ? 'none' : 'auto';
    if (moveFocus) (on ? back.querySelector('.tile-link') : front).focus({ preventScroll: true });
  }
  tiles.forEach(function (tile) {
    flip(tile, false, false);
    tile.querySelector('.tile-front').addEventListener('click', function () {
      tiles.forEach(function (t) { if (t !== tile && t.classList.contains('is-flipped')) flip(t, false, false); });
      flip(tile, true, true);
    });
    tile.querySelector('[data-tile-close]').addEventListener('click', function (e) {
      e.preventDefault();
      flip(tile, false, true);
    });
    tile.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && tile.classList.contains('is-flipped')) flip(tile, false, true);
    });
  });

  /* ---------- Seat cards: titles line up (home page and Who We Serve) ---------- */
  // Side by side, each part under a card's title (its one-line problem, its text, its button) takes the height of the
  // tallest card's, so a line that wraps in one card never pushes its title out of line with the others. (A title
  // that wraps itself just starts higher.) The home cards' text only counts where it always shows (touch screens);
  // with a mouse it opens on hover, one card at a time. The free review boxes under the home cards line up the same
  // way (name and question), so their "What we look at" rows and buttons start level.
  var touchOnly = window.matchMedia('(hover: none)');
  var evenSets = [['.serve .tile-front', [['.tile-problem'], ['.tile-blurb > span', true]]],
                  ['.serve .tile-review', [['.tile-review-name'], ['.tile-review-q']]],
                  ['.hub-tiles .hub-tile', [['.tile-problem'], ['.hub-blurb'], ['.hub-go']]]];
  function evenCards() {
    evenSets.forEach(function (set) {
      var cards = [].slice.call(document.querySelectorAll(set[0]));
      if (cards.length < 2) return;
      var sideBySide = cards[1].getBoundingClientRect().left > cards[0].getBoundingClientRect().left + 10;
      set[1].forEach(function (part) {
        var els = cards.map(function (c) { return c.querySelector(part[0]); }).filter(Boolean);
        els.forEach(function (el) { el.style.minHeight = ''; });
        if (!sideBySide || (part[1] && !touchOnly.matches)) return;
        var tallest = Math.max.apply(null, els.map(function (el) { return el.getBoundingClientRect().height; }));
        els.forEach(function (el) { el.style.minHeight = tallest + 'px'; });
      });
    });
  }
  if (document.querySelector('.serve .tile-front, .hub-tiles')) {
    evenCards();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(evenCards);
    var evenTimer;
    window.addEventListener('resize', function () { clearTimeout(evenTimer); evenTimer = setTimeout(evenCards, 120); });
    if (touchOnly.addEventListener) touchOnly.addEventListener('change', evenCards);
  }

  /* ---------- Approach: wing lines draw as each step reaches mid-screen ---------- */
  var steps = document.querySelector('[data-steps]');
  var stepEls = steps ? Array.prototype.slice.call(steps.querySelectorAll('.step')) : [];
  var bars = document.querySelectorAll('.wing-bar, .wing-label');
  var routeFill = steps && steps.querySelector('.route-fill');
  function updateSteps() {
    if (!steps) return;
    var mid = window.innerHeight * 0.58;
    var reached = 0;
    stepEls.forEach(function (s, idx) {
      var on = reduceMotion || s.getBoundingClientRect().top < mid;
      s.classList.toggle('is-active', on);
      if (on) reached = idx + 1;
    });
    bars.forEach(function (b) { b.classList.toggle('is-drawn', Number(b.getAttribute('data-bar')) <= reached); });
    if (routeFill) {
      var r = steps.getBoundingClientRect();
      var p = reduceMotion ? 1 : Math.min(1, Math.max(0, (mid - r.top) / r.height));
      routeFill.style.setProperty('--progress', p.toFixed(4));
      routeFill.style.height = (p * 100).toFixed(2) + '%';
    }
  }

  /* ---------- FAQ: one answer open at a time, smooth open and close ---------- */
  var faqItems = Array.prototype.slice.call(document.querySelectorAll('.faq-item'));
  function animateItem(item, open) {
    var body = item.querySelector('.faq-answer');
    if (reduceMotion || !body.animate) { item.open = open; return; }
    if (item._anim) item._anim.cancel();
    if (open) item.open = true;
    var h = body.scrollHeight;
    var anim = body.animate(
      open ? [{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }]
           : [{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }],
      { duration: open ? 520 : 380, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }
    );
    item._anim = anim;
    anim.onfinish = function () { item._anim = null; if (!open) item.open = false; };
  }
  faqItems.forEach(function (item) {
    item.removeAttribute('name'); // we manage "one open at a time" ourselves, with animation
    item.querySelector('summary').addEventListener('click', function (e) {
      e.preventDefault();
      var opening = !item.open || (item._anim && item._anim.playState === 'running' && !item._opening);
      faqItems.forEach(function (other) { if (other !== item && other.open) { other._opening = false; animateItem(other, false); } });
      item._opening = opening;
      animateItem(item, opening);
    });
  });

  /* ---------- Who We Serve: route map (blue routes draw on between random airports, a little more than one a second) ---------- */
  var mapEl = document.querySelector('[data-map]');
  if (mapEl) initMap(mapEl);

  function initMap(root) {
    var dataEl = root.querySelector('[data-map-data]');
    var stage = root.querySelector('.map-stage');
    var svg = root.querySelector('.map-svg');
    var layer = root.querySelector('[data-map-routes]');
    if (!dataEl || !stage || !svg || !layer) return;
    var data = JSON.parse(dataEl.textContent);
    var NS = 'http://www.w3.org/2000/svg';
    var defs = svg.querySelector('defs');
    var codes = Object.keys(data.ports);
    var ports = Array.prototype.slice.call(root.querySelectorAll('.map-port'));
    var active = [];
    var running = false, timer = null, unit = 1, uid = 0;
    var recent = [], lastOut = {}; // recent departure cities, newest first; last departure time per city

    function measure() {
      var w = stage.getBoundingClientRect().width;
      unit = w ? data.W / w : 1; // map units per screen pixel
    }
    function make(tag, attrs, parent) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      if (parent) parent.appendChild(e);
      return e;
    }
    function dist(a, b) {
      var p = data.ports[a], q = data.ports[b];
      return Math.hypot(q[0] - p[0], q[1] - p[1]);
    }
    // A gentle arc between two airports, bowed to the north like a great-circle route.
    function arc(a, b) {
      var p = data.ports[a], q = data.ports[b];
      var dx = q[0] - p[0], dy = q[1] - p[1], len = Math.hypot(dx, dy);
      var px = dy / len, py = -dx / len;
      if (py > 0 || (Math.abs(py) < 0.2 && px > 0)) { px = -px; py = -py; }
      var bow = Math.min(0.16 * len, 60);
      return { p: p, q: q, c: [(p[0] + q[0]) / 2 + px * bow, (p[1] + q[1]) / 2 + py * bow], len: len };
    }
    // The first part of the curve, from the start to fraction t (de Casteljau split).
    function partial(r, t) {
      var p = r.p, c = r.c, q = r.q, u = 1 - t;
      var c1x = p[0] + t * (c[0] - p[0]), c1y = p[1] + t * (c[1] - p[1]);
      var ex = u * u * p[0] + 2 * u * t * c[0] + t * t * q[0];
      var ey = u * u * p[1] + 2 * u * t * c[1] + t * t * q[1];
      return { d: 'M' + p[0] + ' ' + p[1] + 'Q' + c1x.toFixed(1) + ' ' + c1y.toFixed(1) + ' ' + ex.toFixed(1) + ' ' + ey.toFixed(1), x: ex, y: ey };
    }
    function ease(t) { return 0.5 - Math.cos(Math.PI * t) / 2; } // gentle start and finish

    // One flight: a line from sky blue at the start to navy at the end, led by a navy dot.
    function route(a, b, still) {
      var key = a < b ? a + b : b + a;
      if (active.some(function (x) { return x.key === key; }) || active.length >= 8) return;
      var r = arc(a, b);
      var id = 'map-route-' + (++uid);
      var grad = make('linearGradient', { id: id, gradientUnits: 'userSpaceOnUse', x1: r.p[0], y1: r.p[1], x2: r.q[0], y2: r.q[1] }, defs);
      make('stop', { offset: '0', 'stop-color': '#82CAFF' }, grad);
      make('stop', { offset: '0.5', 'stop-color': '#2B75B3' }, grad);
      make('stop', { offset: '1', 'stop-color': '#004B8D' }, grad);
      var g = make('g', { 'class': 'map-flight' }, layer);
      var line = make('path', { 'class': 'map-route', stroke: 'url(#' + id + ')', d: partial(r, still ? 1 : 0.001).d }, g);
      var rec = { key: key, a: a, b: b };
      active.push(rec);
      if (still) return;
      recent.unshift(a);
      recent.length = Math.min(recent.length, 4);
      lastOut[a] = performance.now();
      var plane = make('circle', { 'class': 'map-plane', r: (3.6 * unit).toFixed(2), cx: r.p[0], cy: r.p[1] }, g);
      var dur = 1100 + r.len * 3.4, t0 = performance.now();
      function step(now) {
        var t = Math.min(1, (now - t0) / dur), seg = partial(r, Math.max(0.001, ease(t)));
        line.setAttribute('d', seg.d);
        plane.setAttribute('cx', seg.x.toFixed(1));
        plane.setAttribute('cy', seg.y.toFixed(1));
        if (t < 1) raf(step); else arrive();
      }
      function arrive() {
        var ring = make('circle', { 'class': 'map-ping', cx: r.q[0], cy: r.q[1], r: (5 * unit).toFixed(2) }, g);
        if (ring.animate) {
          ring.animate([{ transform: 'scale(1)', opacity: 0.75 }, { transform: 'scale(3.6)', opacity: 0 }], { duration: 1600, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'forwards' });
          plane.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 900, easing: 'ease-out', fill: 'forwards' });
        } else {
          ring.remove(); plane.remove();
        }
        setTimeout(fade, 1000);
      }
      function fade() {
        if (g.animate) g.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 1400, easing: 'ease-in-out', fill: 'forwards' }).onfinish = done;
        else done();
      }
      function done() {
        g.remove();
        grad.remove();
        active = active.filter(function (x) { return x !== rec; });
      }
      raf(step);
    }

    // Spread the routes out: a new route leaves from a city that hasn't sent one recently,
    // and neither end is a city a route on screen is already using.
    function choose(ok) {
      var list = codes.filter(ok);
      return list.length ? list[Math.floor(Math.random() * list.length)] : null;
    }
    function inUse() {
      var used = {};
      active.forEach(function (x) { used[x.a] = used[x.b] = true; });
      return used;
    }
    function pickFrom() {
      var used = inUse();
      return choose(function (c) { return recent.indexOf(c) < 0 && !used[c]; }) ||
        choose(function (c) { return c !== recent[0]; });
    }
    function pickTo(from) {
      var used = inUse();
      return choose(function (c) { return c !== from && !used[c] && dist(from, c) >= 110; }) ||
        choose(function (c) { return c !== from && dist(from, c) >= 110; });
    }
    function spawn() {
      if (!running) return;
      var max = stage.getBoundingClientRect().width < 600 ? 5 : 7;
      if (active.length < max) { var a = pickFrom(); route(a, pickTo(a)); }
      timer = setTimeout(spawn, 650 + Math.random() * 400);
    }
    function start() { if (running) return; running = true; spawn(); }
    function stop() { running = false; clearTimeout(timer); }

    // Airports: hover, focus or tap shows the name and sends a route out from that airport
    // (unless that airport sent one in the last few seconds).
    var lastSend = 0;
    function sendFrom(btn) {
      var a = btn.getAttribute('data-code'), now = performance.now();
      if (reduceMotion || now - lastSend < 500 || now - (lastOut[a] || -1e9) < 3000) return;
      lastSend = now;
      route(a, pickTo(a));
    }
    ports.forEach(function (btn) {
      btn.addEventListener('mouseenter', function () { sendFrom(btn); });
      btn.addEventListener('focus', function () { sendFrom(btn); });
      btn.addEventListener('click', function () {
        var on = !btn.classList.contains('is-on');
        ports.forEach(function (o) { o.classList.remove('is-on'); });
        btn.classList.toggle('is-on', on);
        if (on) sendFrom(btn);
      });
    });
    function clearTips() { ports.forEach(function (o) { o.classList.remove('is-on'); }); }
    document.addEventListener('click', function (e) {
      if (!(e.target.closest && e.target.closest('.map-port'))) clearTips();
    });
    root.addEventListener('keydown', function (e) { if (e.key === 'Escape') clearTips(); });

    measure();
    if ('ResizeObserver' in window) new ResizeObserver(measure).observe(stage);
    else window.addEventListener('resize', measure);

    if (reduceMotion) {
      route('SEA', 'ATL', true);
      route('LAX', 'JFK', true);
      route('ORD', 'MIA', true);
      route('LAS', 'CLT', true);
      return;
    }
    if ('IntersectionObserver' in window) {
      var inView = false;
      new IntersectionObserver(function (entries) {
        inView = entries[0].isIntersecting;
        if (inView && !document.hidden) start(); else stop();
      }, { threshold: 0.15 }).observe(stage);
      document.addEventListener('visibilitychange', function () {
        if (document.hidden) stop(); else if (inView) start();
      });
    } else {
      start();
    }
  }

  /* ---------- Our Services: sticky section bar (highlights the section in view) ---------- */
  var svcBar = document.querySelector('[data-svc-bar]');
  if (svcBar) initSvcBar(svcBar);

  function headerOffset() {
    return parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 76;
  }

  function initSvcBar(bar) {
    var inner = bar.querySelector('.svc-bar-inner');
    var links = Array.prototype.slice.call(bar.querySelectorAll('[data-spy]'));
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute('data-spy')); });
    var current = null, ticking = false;
    function update() {
      ticking = false;
      var line = headerOffset() + bar.offsetHeight + 40;
      var active = null;
      targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top <= line) active = i; });
      var last = targets[targets.length - 1];
      if (last && last.getBoundingClientRect().bottom < line) active = null; // past the last section
      if (active !== current) {
        current = active;
        links.forEach(function (a, i) {
          a.classList.toggle('is-active', i === active);
          if (i === active) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
        });
        if (active !== null && inner.scrollWidth > inner.clientWidth + 1) {
          var a = links[active];
          inner.scrollTo({ left: a.offsetLeft - (inner.clientWidth - a.offsetWidth) / 2, behavior: reduceMotion ? 'auto' : 'smooth' });
        }
      }
      bar.classList.toggle('is-stuck', bar.getBoundingClientRect().top <= headerOffset() + 12.5);
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; raf(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- Our Services: planning checkpoints (a card opens its detail panel below its row) ---------- */
  var cpGrid = document.querySelector('[data-checkpoints]');
  if (cpGrid) initCheckpoints(cpGrid);

  function initCheckpoints(grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.cp-card'));
    var items = cards.map(function (c) { return c.parentNode; });
    var panel = grid.querySelector('[data-cp-panel]');
    var details = Array.prototype.slice.call(panel.querySelectorAll('[data-cp-detail]'));
    var open = -1;
    panel.hidden = true;
    details.forEach(function (d) { d.hidden = true; });
    items.forEach(function (it, i) { it.style.order = 2 * i; });

    function cols() { return getComputedStyle(grid).gridTemplateColumns.split(' ').length || 1; }
    function place(i) {
      var n = cols();
      panel.style.order = 2 * Math.min(Math.floor(i / n) * n + n - 1, items.length - 1) + 1;
    }
    // Scroll as little as needed to show the chosen card and its panel below the sticky bar;
    // if both can't fit, show the top of the panel.
    function reveal(i) {
      var bar = document.querySelector('[data-svc-bar]');
      var top = (bar ? bar.getBoundingClientRect().bottom : headerOffset()) + 16;
      var bottom = window.innerHeight - 20;
      var cardTop = cards[i].getBoundingClientRect().top, p = panel.getBoundingClientRect();
      var y = 0;
      if (p.bottom - cardTop <= bottom - top) {
        if (p.bottom > bottom) y = p.bottom - bottom;
        if (cardTop - y < top) y = cardTop - top;
      } else {
        // Too tall for both: keep the whole panel in view and as much of the card above it as fits.
        y = Math.min(p.bottom - bottom, p.top - top);
      }
      if (Math.abs(y) > 2) window.scrollBy({ top: y, behavior: reduceMotion ? 'auto' : 'smooth' });
    }
    function show(i, moveFocus) {
      var n = cols(), sameRow = open >= 0 && Math.floor(open / n) === Math.floor(i / n), opening = panel.hidden || !sameRow;
      open = i;
      cards.forEach(function (c, k) { c.setAttribute('aria-expanded', k === i ? 'true' : 'false'); });
      details.forEach(function (d, k) { d.hidden = k !== i; });
      panel.setAttribute('aria-labelledby', 'cp-head-' + i);
      place(i);
      panel.hidden = false;
      if (!reduceMotion && panel.animate) {
        if (opening) panel.animate([{ opacity: 0, transform: 'translateY(-10px)' }, { opacity: 1, transform: 'none' }], { duration: 480, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
        else details[i].animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, easing: 'ease-out' });
      }
      if (moveFocus) details[i].querySelector('.cp-d-head').focus({ preventScroll: true });
      reveal(i);
    }
    function hide(returnFocus) {
      if (open < 0) return;
      var i = open;
      open = -1;
      cards[i].setAttribute('aria-expanded', 'false');
      panel.hidden = true;
      if (returnFocus) cards[i].focus();
    }
    cards.forEach(function (c, i) {
      c.addEventListener('click', function () { if (open === i) hide(false); else show(i, false); });
    });
    panel.querySelector('[data-cp-close]').addEventListener('click', function () { hide(true); });
    Array.prototype.forEach.call(panel.querySelectorAll('[data-cp-go]'), function (b) {
      b.addEventListener('click', function () { show(Number(b.getAttribute('data-cp-go')), true); });
    });
    grid.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open >= 0) hide(true); });
    window.addEventListener('resize', function () { if (open >= 0) place(open); });
  }

  /* ---------- Pricing: service selector (shows the sections for the chosen service) ---------- */
  var pricing = document.querySelector('[data-pricing]');
  if (pricing) initPricing(pricing);

  function initPricing(root) {
    var bar = root.querySelector('[data-pr-switch]');
    var opts = Array.prototype.slice.call(root.querySelectorAll('[data-plan-btn]'));
    var calc = root.querySelector('[data-calc]');
    var calcUpdate = calc ? initCalc(calc, root) : function () {};

    function setPlan(plan, focus) {
      if (root.getAttribute('data-plan') === plan) { if (focus) focusOpt(plan); return; }
      // If the reader is down the page, start them at the top of the new view, just under the selector.
      var barTop = bar ? bar.getBoundingClientRect().top : 0;
      var stuck = bar && barTop <= headerOffset() + 13 && root.getBoundingClientRect().top < headerOffset();
      root.setAttribute('data-plan', plan);
      opts.forEach(function (b) {
        var on = b.getAttribute('data-plan-btn') === plan;
        b.setAttribute('aria-checked', String(on));
        b.tabIndex = on ? 0 : -1;
        b.classList.toggle('is-active', on);
      });
      if (focus) focusOpt(plan);
      calcUpdate();
      if (stuck) {
        var first = null, secs = root.querySelectorAll('.pr-sec');
        for (var i = 0; i < secs.length && !first; i++) { if (secs[i].offsetParent !== null) first = secs[i]; }
        if (first) window.scrollTo({ top: window.pageYOffset + first.getBoundingClientRect().top - (headerOffset() + bar.offsetHeight + 12), behavior: 'auto' });
      }
      if (!reduceMotion) {
        root.querySelectorAll('.pr-sec').forEach(function (s) {
          if (s.offsetParent !== null && s.animate) s.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'none' }], { duration: 520, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
        });
      }
      onScroll();
    }
    function focusOpt(plan) {
      opts.forEach(function (b) { if (b.getAttribute('data-plan-btn') === plan) b.focus(); });
    }
    opts.forEach(function (b, i) {
      b.addEventListener('click', function () { setPlan(b.getAttribute('data-plan-btn'), false); });
      b.addEventListener('keydown', function (e) {
        var d = (e.key === 'ArrowRight' || e.key === 'ArrowDown') ? 1 : (e.key === 'ArrowLeft' || e.key === 'ArrowUp') ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        setPlan(opts[(i + d + opts.length) % opts.length].getAttribute('data-plan-btn'), true);
      });
    });
    root.querySelectorAll('[data-plan-go]').forEach(function (b) {
      b.addEventListener('click', function () {
        setPlan(b.getAttribute('data-plan-go'), false);
        var sec = document.getElementById('investment-fees');
        if (sec) window.scrollTo({ top: window.pageYOffset + sec.getBoundingClientRect().top - headerOffset() - (bar ? bar.offsetHeight : 0) - 12, behavior: reduceMotion ? 'auto' : 'smooth' });
      });
    });
    if (bar) {
      var stuckTick = false;
      var table = root.querySelector('.pr-table'), headCell = table && table.querySelector('thead th');
      var checkStuck = function () {
        stuckTick = false;
        bar.classList.toggle('is-stuck', bar.getBoundingClientRect().top <= headerOffset() + 12.5);
        // While the tier names are pinned, cover the strip above them so rows don't show around the selector.
        if (headCell) {
          var pin = parseFloat(getComputedStyle(headCell).top) || 0;
          table.classList.toggle('is-stuck', table.getBoundingClientRect().top < pin - 1 && headCell.getBoundingClientRect().top <= pin + 1);
        }
      };
      window.addEventListener('resize', checkStuck);
      window.addEventListener('scroll', function () { if (!stuckTick) { stuckTick = true; raf(checkStuck); } }, { passive: true });
      checkStuck();
    }
  }

  /* ---------- Pricing: fee calculator (yearly growth, compared with an advisor charging a percentage of assets) ---------- */
  function initCalc(calc, root) {
    // Visitor stats: count the first time someone uses the calculator on each page view.
    var used = false;
    function countUse() { if (!used) { used = true; track('Fee calculator'); } }
    calc.addEventListener('input', countUse);
    calc.addEventListener('click', function (e) { if (e.target.closest('button')) countUse(); });
    var tiers = JSON.parse(calc.getAttribute('data-tiers'));
    var bands = JSON.parse(calc.getAttribute('data-bands'));
    var YEARS = Number(calc.getAttribute('data-years')), GROWTH = Number(calc.getAttribute('data-growth'));
    // Round amounts the slider steps through: [from, to (exclusive), step] for each stretch.
    var values = [];
    JSON.parse(calc.getAttribute('data-steps')).forEach(function (r) { for (var v = r[0]; v < r[1]; v += r[2]) values.push(v); });
    var slider = calc.querySelector('.calc-range');
    var out = {};
    calc.querySelectorAll('[data-out]').forEach(function (el) { out[el.getAttribute('data-out')] = el; });
    var barAdv = calc.querySelector('[data-bar="adv"]'), barBs = calc.querySelector('[data-bar="bs"]');
    var breakBtn = calc.querySelector('[data-break-toggle]'), breakList = calc.querySelector('#calc-break');
    // Start from the chips the page marks as chosen.
    var state = {};
    calc.querySelectorAll('[data-chips]').forEach(function (g) {
      var on = g.querySelector('[aria-checked="true"]');
      state[g.getAttribute('data-chips')] = on && on.getAttribute('data-v');
    });
    var liveTimer = null;

    function aum(v, disc) {
      var fee = 0, left = v, last = bands[bands.length - 1];
      for (var i = 0; i < bands.length && left > 0; i++) {
        var part = Math.min(left, bands[i][0]);
        fee += part * (disc ? bands[i][2] : bands[i][1]);
        left -= part;
      }
      if (left > 0) fee += left * (disc ? last[2] : last[1]); // above $10M: the lowest rate
      return fee;
    }
    function r100(n) { return Math.round(n / 100) * 100; }
    function money(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
    function pct(r) { return (r * 100).toFixed(2) + '%'; }

    function update() {
      var plan = root.getAttribute('data-plan');
      if (plan === 'planning') return;
      var both = plan === 'both';
      var pos = Math.max(0, Math.min(values.length - 1, Number(slider.value)));
      var v = values[pos], t = tiers[state.tier], RATE = Number(state.rate);
      var inv = 0, adv = 0, bal = v;
      for (var y = 0; y < YEARS; y++) { inv += aum(bal, both); adv += bal * RATE; bal *= 1 + GROWTH; }
      inv = r100(inv); adv = r100(adv);
      var planFee = both ? t.base * YEARS : 0, init = both ? t.init : 0;
      var bs = planFee + inv + init;

      slider.style.setProperty('--f', String(pos / (values.length - 1)));
      slider.setAttribute('aria-valuetext', money(v));
      out.assets.textContent = money(v);
      out.kicker.textContent = 'Starting at ' + money(v) + ', over ' + YEARS + ' years';
      // Usually less; the Captain tier against a 0.80% advisor at the low end of the slider costs more, and the page says so.
      var save = adv - bs; save = (save < 0 ? -1 : 1) * r100(Math.abs(save)); // round the amount, not toward +infinity
      out.big.innerHTML = save === 0 ? 'You’d pay about the same'
        : 'You’d pay about <strong>' + money(Math.abs(save)) + '</strong> ' + (save > 0 ? 'less' : 'more');
      out.adv.textContent = money(adv);
      out.bs.textContent = out['bs-solo'].textContent = money(bs);
      out.tier.textContent = t.name;
      out.base.textContent = money(t.base);
      out.rate.textContent = out.rate2.textContent = out['n-rate'].textContent = pct(RATE);
      out.plan.textContent = money(planFee);
      out.inv.textContent = money(inv);
      out.init.textContent = money(init);
      out['n-start'].textContent = money(v);
      out['n-tier'].textContent = t.name;
      out['n-base'].textContent = money(t.base);
      out['n-init'].textContent = money(t.init);
      var top = Math.max(adv, bs) || 1;
      barAdv.style.width = (100 * adv / top).toFixed(2) + '%';
      barBs.style.width = (100 * bs / top).toFixed(2) + '%';

      clearTimeout(liveTimer);
      liveTimer = setTimeout(function () {
        out.live.textContent = out.kicker.textContent + ': ' + out.big.textContent + ', ' + money(bs) + ' compared with ' + money(adv) + '.';
      }, 700);
    }

    slider.addEventListener('input', update);
    breakBtn.addEventListener('click', function () {
      var open = breakBtn.getAttribute('aria-expanded') !== 'true';
      breakBtn.setAttribute('aria-expanded', String(open));
      breakList.hidden = !open;
      if (open && !reduceMotion && breakList.animate) breakList.animate([{ opacity: 0, transform: 'translateY(-6px)' }, { opacity: 1, transform: 'none' }], { duration: 360, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
    });
    calc.querySelectorAll('[data-chips]').forEach(function (group) {
      var key = group.getAttribute('data-chips');
      var chips = Array.prototype.slice.call(group.querySelectorAll('[role="radio"]'));
      function pick(chip, focus) {
        chips.forEach(function (c) { var on = c === chip; c.setAttribute('aria-checked', String(on)); c.tabIndex = on ? 0 : -1; });
        state[key] = chip.getAttribute('data-v');
        if (focus) chip.focus();
        update();
      }
      chips.forEach(function (c, i) {
        c.addEventListener('click', function () { pick(c, false); });
        c.addEventListener('keydown', function (e) {
          var d = (e.key === 'ArrowRight' || e.key === 'ArrowDown') ? 1 : (e.key === 'ArrowLeft' || e.key === 'ArrowUp') ? -1 : 0;
          if (!d) return;
          e.preventDefault();
          pick(chips[(i + d + chips.length) % chips.length], true);
        });
      });
    });
    update();
    return update;
  }

  /* ---------- Newsletter signup (footer) ---------- */
  // Not connected to an email service yet: check the address, then say signups aren't open. Nothing is sent.
  document.querySelectorAll('[data-newsletter]').forEach(function (form) {
    var input = form.querySelector('input[type="email"]');
    var status = form.parentNode.querySelector('.nl-status');
    input.addEventListener('input', function () { input.removeAttribute('aria-invalid'); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!input.value.trim() || !input.checkValidity()) {
        input.setAttribute('aria-invalid', 'true');
        status.textContent = 'Please enter a valid email address.';
        input.focus();
        return;
      }
      input.removeAttribute('aria-invalid');
      track('Newsletter signup');
      status.textContent = 'Signups aren’t open yet. Check back soon.';
    });
  });

  /* ---------- Client login: until the portal link is in, say it's coming soon ---------- */
  var loginLinks = document.querySelectorAll('[data-client-login]');
  if (loginLinks.length) {
    var toast = document.createElement('div'), toastTimer;
    toast.className = 'toast';
    toast.setAttribute('role', 'status');
    document.body.appendChild(toast);
    loginLinks.forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        toast.textContent = 'Client login is coming soon.';
        toast.classList.add('is-on');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () { toast.classList.remove('is-on'); }, 3200);
      });
    });
  }

  /* ---------- Scroll loop ---------- */
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    raf(function () { updateHeader(); updateSteps(); ticking = false; });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  updateHeader();
  updateSteps();
})();
