/* Blue Skies Financial Network: page behaviour. Plain JS, no dependencies. */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var raf = window.requestAnimationFrame.bind(window);

  /* ---------- Booking links (one place to set the Calendly URL) ---------- */
  var config = document.getElementById('config');
  var calendly = config && config.getAttribute('data-calendly');
  if (calendly) {
    document.querySelectorAll('[data-book]').forEach(function (a) {
      a.href = calendly;
      a.target = '_blank';
      a.rel = 'noopener';
    });
  }

  /* ---------- Header: reversed logo over the sky, primary on the page ---------- */
  var header = document.querySelector('[data-header]');
  var heroEl = document.querySelector('.hero, .page-hero');
  function updateHeader() {
    if (!header) return;
    var limit = heroEl ? heroEl.getBoundingClientRect().bottom - header.offsetHeight : -1;
    header.classList.toggle('is-solid', !heroEl || limit <= 0);
  }

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('[data-nav-toggle]');
  function setNav(open) {
    if (!header || !toggle) return;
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

  /* ---------- Hero video: right file for the screen, never blocks the page ---------- */
  var video = document.querySelector('.hero-media video');
  if (video && !reduceMotion) {
    var saveData = navigator.connection && navigator.connection.saveData;
    if (!saveData) {
      var portrait = window.innerWidth / window.innerHeight < 0.8;
      var big = window.innerWidth * (window.devicePixelRatio || 1) > 2300;
      var src = video.getAttribute(portrait ? 'data-src-portrait' : big ? 'data-src-1440' : 'data-src-1080');
      video.src = src;
      video.muted = true;
      video.addEventListener('playing', function () { video.classList.add('is-playing'); }, { once: true });
      var tryPlay = function () { var p = video.play(); if (p && p.catch) p.catch(function () {}); };
      video.addEventListener('canplay', tryPlay, { once: true });
      video.load();
      // Pause while the hero is off screen or the tab is hidden.
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          entries.forEach(function (en) { if (en.isIntersecting && !document.hidden) tryPlay(); else video.pause(); });
        }, { threshold: 0.05 }).observe(video);
      }
      document.addEventListener('visibilitychange', function () { if (document.hidden) video.pause(); else tryPlay(); });
    }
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
        });
      });
      setTimeout(function () { leaving.remove(); }, 1000);
      current = next;
    }, 2500);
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

  /* ---------- Who We Serve: radar map (planes fly the routes between airports) ---------- */
  var radarEl = document.querySelector('[data-radar]');
  if (radarEl) initRadar(radarEl);

  function initRadar(root) {
    var dataEl = root.querySelector('[data-radar-data]');
    var map = root.querySelector('.radar-map');
    var canvas = root.querySelector('.radar-canvas');
    var ctx = canvas && canvas.getContext && canvas.getContext('2d');
    if (!dataEl || !map || !ctx) return;
    var data = JSON.parse(dataEl.textContent);
    var inv = data.inv;
    var RAD = Math.PI / 180;
    var hudCoord = root.querySelector('[data-hud-coord]');
    var hudInfo = root.querySelector('[data-hud-info]');
    var defaultCoord = hudCoord.textContent;
    var defaultInfo = hudInfo.textContent;
    var routeEls = Array.prototype.slice.call(root.querySelectorAll('.radar-routes path'));
    var ports = Array.prototype.slice.call(root.querySelectorAll('.port'));

    // Screen point (map units) back to latitude and longitude (inverse of the map projection).
    function toLL(x, y) {
      var X = (x - inv.ox) / inv.k, Y = (inv.oy - y) / inv.k, r0y = inv.r0 - Y;
      var l = Math.atan2(X, Math.abs(r0y)) * (r0y < 0 ? -1 : 1);
      return [l / inv.n / RAD - 96, Math.asin((inv.c - (X * X + r0y * r0y) * inv.n * inv.n) / (2 * inv.n)) / RAD];
    }
    function dm(v, pos, neg) {
      var h = v >= 0 ? pos : neg;
      v = Math.abs(v);
      var d = Math.floor(v), m = (v - d) * 60;
      if (m >= 59.95) { d += 1; m = 0; }
      return h + d + '°' + (m < 10 ? '0' : '') + m.toFixed(1) + "'";
    }
    function coordText(x, y) { var ll = toLL(x, y); return dm(ll[1], 'N', 'S') + ' / ' + dm(ll[0], 'E', 'W'); }

    // Routes are gentle curves; an arc-length table keeps the planes at an even speed.
    var routes = data.routes.map(function (r) {
      var a = data.ports[r[0]], b = data.ports[r[1]];
      var pts = [], len = 0, px = a[0], py = a[1];
      for (var i = 0; i <= 80; i++) {
        var t = i / 80, u = 1 - t;
        var x = u * u * a[0] + 2 * u * t * r[2] + t * t * b[0];
        var y = u * u * a[1] + 2 * u * t * r[3] + t * t * b[1];
        len += Math.hypot(x - px, y - py);
        pts.push([x, y, len]);
        px = x; py = y;
      }
      var la = toLL(a[0], a[1]), lb = toLL(b[0], b[1]);
      var f1 = la[1] * RAD, f2 = lb[1] * RAD, dl = (lb[0] - la[0]) * RAD;
      var course = (Math.atan2(Math.sin(dl) * Math.cos(f2), Math.cos(f1) * Math.sin(f2) - Math.sin(f1) * Math.cos(f2) * Math.cos(dl)) / RAD + 360) % 360;
      return { a: r[0], b: r[1], pts: pts, len: len, course: course };
    });

    function pointAt(route, s, rev) {
      var pts = route.pts;
      if (rev) s = route.len - s;
      s = Math.max(0, Math.min(route.len, s));
      var lo = 0, hi = pts.length - 1;
      while (hi - lo > 1) { var mid = (lo + hi) >> 1; if (pts[mid][2] < s) lo = mid; else hi = mid; }
      var p0 = pts[lo], p1 = pts[hi], span = p1[2] - p0[2] || 1, f = (s - p0[2]) / span;
      return [p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f];
    }
    function ease(t) { return 0.5 - 0.5 * Math.cos(Math.PI * t); }
    // Trail colour from tail to nose: beacon red, amber, then near white.
    var stops = [[0, 200, 64, 82], [0.55, 234, 132, 64], [0.85, 255, 198, 142], [1, 255, 238, 218]];
    function ramp(q) {
      for (var i = 1; i < stops.length; i++) {
        if (q <= stops[i][0]) {
          var a = stops[i - 1], b = stops[i], f = (q - a[0]) / (b[0] - a[0]);
          return [Math.round(a[1] + (b[1] - a[1]) * f), Math.round(a[2] + (b[2] - a[2]) * f), Math.round(a[3] + (b[3] - a[3]) * f)];
        }
      }
      return stops[stops.length - 1].slice(1);
    }

    var scale = 1, dpr = 1;
    var flights = [], pings = [], tracked = null, hoverBtn = null;
    var running = false, stoppedAt = 0, lastSpawn = -1e9, gap = 0, lastHud = 0;

    function maxFlights() { return scale < 0.6 ? 3 : 5; }
    function airborne() { return flights.filter(function (f) { return !f.landed; }); }

    // Flight level follows the hemispheric rule: odd thousands eastbound, even westbound.
    function flightLevel(route, rev) {
      var course = rev ? (route.course + 180) % 360 : route.course;
      var east = course < 180;
      var opts = route.len < 120 ? (east ? [210, 230, 250, 270] : [220, 240, 260, 280])
                                 : (east ? [330, 350, 370, 390] : [320, 340, 360, 380]);
      return opts[Math.floor(Math.random() * opts.length)];
    }

    function spawn(now, opts) {
      opts = opts || {};
      var busy = {};
      flights.forEach(function (f) { busy[f.r] = true; });
      var choices = [];
      routes.forEach(function (r, i) {
        if (busy[i]) return;
        if (opts.from && r.a !== opts.from && r.b !== opts.from) return;
        choices.push(i);
      });
      if (!choices.length) return;
      var idx = choices[Math.floor(Math.random() * choices.length)];
      var r = routes[idx];
      var rev = opts.from ? r.b === opts.from : Math.random() < 0.5;
      var dur = 2600 + r.len * 9;
      var f = {
        r: idx, rev: rev, dur: dur,
        t0: now - (opts.midway ? (0.15 + Math.random() * 0.55) * dur : 0),
        fl: flightLevel(r, rev),
        mach: (r.len < 120 ? 0.70 + Math.random() * 0.04 : 0.76 + Math.random() * 0.06).toFixed(2)
      };
      flights.push(f);
      tracked = f;
    }

    function resize() {
      var rect = map.getBoundingClientRect();
      if (!rect.width) return;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      scale = rect.width / data.W;
      canvas.width = Math.round(rect.width * dpr);
      canvas.height = Math.round(rect.height * dpr);
      if (!running) draw(stoppedAt || performance.now());
    }

    function draw(now) {
      var k = scale * dpr;
      var unit = dpr * Math.max(0.75, Math.min(1.1, scale));
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.lineCap = 'round';

      pings = pings.filter(function (p) { return now - p.t < 1600; });
      pings.forEach(function (p) {
        var q = (now - p.t) / 1600;
        ctx.beginPath();
        ctx.arc(p.x * k, p.y * k, (4 + q * 24) * unit, 0, Math.PI * 2);
        ctx.strokeStyle = 'rgba(255, 178, 128, ' + (0.7 * (1 - q)).toFixed(3) + ')';
        ctx.lineWidth = 1.3 * unit;
        ctx.stroke();
      });

      flights.forEach(function (f) {
        var r = routes[f.r];
        var p = Math.min(1, Math.max(0, (now - f.t0) / f.dur));
        var head = ease(p) * r.len;
        var trail = Math.min(r.len * 0.72, 320);
        var fade = p < 1 ? 1 : Math.max(0, 1 - (now - f.t0 - f.dur) / 1000);
        if (p >= 1 && !f.landed) {
          f.landed = true;
          var dest = data.ports[f.rev ? r.a : r.b];
          pings.push({ x: dest[0], y: dest[1], t: now });
        }
        if (fade <= 0) { f.gone = true; return; }
        var tail = Math.max(0, head - trail);
        ctx.globalCompositeOperation = 'lighter';
        var prev = pointAt(r, tail, f.rev);
        for (var s = tail + 4; s < head + 4; s += 4) {
          var sc = Math.min(s, head);
          var pt = pointAt(r, sc, f.rev);
          var q = 1 - (head - sc) / trail;
          var c = ramp(q);
          ctx.strokeStyle = 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (Math.pow(q, 1.4) * 0.95 * fade).toFixed(3) + ')';
          ctx.lineWidth = (0.7 + 1.7 * q) * unit;
          ctx.beginPath();
          ctx.moveTo(prev[0] * k, prev[1] * k);
          ctx.lineTo(pt[0] * k, pt[1] * k);
          ctx.stroke();
          prev = pt;
        }
        var h = pointAt(r, head, f.rev), hx = h[0] * k, hy = h[1] * k, gr = 15 * unit;
        var g = ctx.createRadialGradient(hx, hy, 0, hx, hy, gr);
        g.addColorStop(0, 'rgba(255, 240, 222, ' + (0.6 * fade).toFixed(3) + ')');
        g.addColorStop(1, 'rgba(255, 190, 140, 0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(hx, hy, gr, 0, Math.PI * 2); ctx.fill();
        ctx.globalCompositeOperation = 'source-over';
        ctx.fillStyle = 'rgba(255, 255, 255, ' + fade.toFixed(3) + ')';
        ctx.beginPath(); ctx.arc(hx, hy, 3.3 * unit, 0, Math.PI * 2); ctx.fill();
        f.hx = h[0]; f.hy = h[1];
      });
      flights = flights.filter(function (f) { return !f.gone; });
    }

    function updateHud() {
      if (hoverBtn) {
        hudCoord.textContent = hoverBtn.getAttribute('data-coord');
        hudInfo.textContent = 'K' + hoverBtn.getAttribute('data-code') + ' · ' + hoverBtn.getAttribute('data-place');
        return;
      }
      if (!tracked || tracked.landed) {
        var up = airborne();
        tracked = up.length ? up[up.length - 1] : null;
      }
      if (tracked && tracked.hx != null) {
        var r = routes[tracked.r];
        hudCoord.textContent = coordText(tracked.hx, tracked.hy);
        hudInfo.textContent = (tracked.rev ? r.b + ' → ' + r.a : r.a + ' → ' + r.b) + ' · FL' + tracked.fl + ' · M' + tracked.mach.slice(1);
      } else {
        hudCoord.textContent = defaultCoord;
        hudInfo.textContent = defaultInfo;
      }
    }

    function frame(now) {
      if (!running) return;
      if (airborne().length < maxFlights() && now - lastSpawn > gap) {
        spawn(now);
        lastSpawn = now;
        gap = 900 + Math.random() * 1700;
      }
      draw(now);
      if (now - lastHud > 140) { updateHud(); lastHud = now; }
      raf(frame);
    }
    var seeded = false;
    function start() {
      if (running) return;
      var now = performance.now();
      if (!seeded) {
        seeded = true;
        for (var i = 0; i < maxFlights() - 1; i++) spawn(now, { midway: true });
        lastSpawn = now; gap = 1200;
      } else if (stoppedAt) {
        var paused = now - stoppedAt;
        flights.forEach(function (f) { f.t0 += paused; });
        pings.forEach(function (p) { p.t += paused; });
        lastSpawn += paused;
      }
      running = true;
      raf(frame);
    }
    function stop() {
      if (!running) return;
      running = false;
      stoppedAt = performance.now();
    }

    // Airports: hover, focus or tap shows the name, lights its routes and sends a plane out.
    var lastLaunch = 0;
    function setHover(btn) {
      if (!btn) btn = ports.filter(function (p) { return p.classList.contains('is-on'); })[0] || null;
      hoverBtn = btn;
      var code = btn && btn.getAttribute('data-code');
      routeEls.forEach(function (el) {
        el.classList.toggle('is-lit', !!code && (el.getAttribute('data-a') === code || el.getAttribute('data-b') === code));
      });
      if (btn && running && performance.now() - lastLaunch > 1500) {
        lastLaunch = performance.now();
        spawn(lastLaunch, { from: code });
      }
      updateHud();
    }
    ports.forEach(function (btn) {
      btn.addEventListener('mouseenter', function () { setHover(btn); });
      btn.addEventListener('mouseleave', function () { setHover(null); });
      btn.addEventListener('focus', function () { setHover(btn); });
      btn.addEventListener('blur', function () { setHover(null); });
      btn.addEventListener('click', function () {
        var on = !btn.classList.contains('is-on');
        ports.forEach(function (o) { o.classList.remove('is-on'); });
        btn.classList.toggle('is-on', on);
        setHover(on ? btn : null);
      });
    });
    document.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('.port')) return;
      if (ports.some(function (p) { return p.classList.contains('is-on'); })) {
        ports.forEach(function (o) { o.classList.remove('is-on'); });
        setHover(null);
      }
    });
    root.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { ports.forEach(function (o) { o.classList.remove('is-on'); }); setHover(null); }
    });

    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(map);
    else window.addEventListener('resize', resize);
    resize();

    if (reduceMotion) {
      // One still frame: a few planes caught mid-flight.
      var now0 = performance.now(), still = 1e12;
      [3, 13, 30].forEach(function (i) {
        var idx = i % routes.length;
        flights.push({ r: idx, rev: false, dur: still, t0: now0 - 0.6 * still, fl: flightLevel(routes[idx], false), mach: '0.78' });
      });
      draw(now0);
      tracked = flights[0];
      updateHud();
      return;
    }
    if ('IntersectionObserver' in window) {
      var inView = false;
      new IntersectionObserver(function (entries) {
        inView = entries[0].isIntersecting;
        if (inView && !document.hidden) start(); else stop();
      }, { threshold: 0.05 }).observe(root);
      document.addEventListener('visibilitychange', function () {
        if (document.hidden) stop(); else if (inView) start();
      });
    } else {
      start();
    }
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
