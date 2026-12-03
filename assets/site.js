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
