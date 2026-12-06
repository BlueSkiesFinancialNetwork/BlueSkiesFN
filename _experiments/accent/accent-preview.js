/* Color idea, preview only: a small panel to switch Gold, Cream and Coral on and off.
   The choice carries from page to page. Not part of the live site. */
(function () {
  'use strict';
  var KEY = 'bs-accent';
  var ALL = ['gold', 'cream', 'coral'];
  var root = document.documentElement;
  function read() {
    try { var v = localStorage.getItem(KEY); if (v !== null) return v; } catch (e) {}
    return 'gold cream';
  }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  root.setAttribute('data-accent', read());

  function build() {
    var css = document.createElement('style');
    css.textContent =
      '.acc-panel{position:fixed;left:14px;bottom:14px;z-index:9999;display:flex;align-items:center;gap:6px;padding:6px 8px 6px 12px;border-radius:999px;background:rgba(255,255,255,.96);box-shadow:0 10px 30px -10px rgba(11,42,74,.45),0 0 0 1px rgba(0,75,141,.12);font:600 12px/1 Poppins,system-ui,sans-serif;color:#0B2A4A}' +
      '.acc-panel b{font-weight:600;margin-right:2px;white-space:nowrap}' +
      '.acc-panel button{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px;border:1px solid rgba(0,75,141,.25);border-radius:999px;background:#fff;color:#0B2A4A;font:inherit;cursor:pointer}' +
      '.acc-panel button[aria-pressed="true"]{background:#0B2A4A;border-color:#0B2A4A;color:#fff}' +
      '.acc-panel i{width:10px;height:10px;border-radius:50%;box-shadow:0 0 0 1px rgba(11,42,74,.25)}' +
      '.acc-panel .acc-min{width:28px;justify-content:center;padding:0;border:0;background:transparent;font-size:15px}' +
      '.acc-panel.is-min button:not(.acc-min),.acc-panel.is-min b{display:none}' +
      '.acc-panel.is-min{padding:6px}' +
      '@media (max-width:480px){.acc-panel{left:8px;bottom:8px;gap:4px;padding:5px 6px 5px 10px;font-size:11px}.acc-panel button{height:26px;padding:0 8px}}';
    document.head.appendChild(css);

    var panel = document.createElement('div');
    panel.className = 'acc-panel';
    panel.setAttribute('role', 'group');
    panel.setAttribute('aria-label', 'Color idea preview');
    panel.innerHTML = '<b>Colors</b>' +
      '<button type="button" data-acc="gold"><i style="background:#F5B841"></i>Gold</button>' +
      '<button type="button" data-acc="cream"><i style="background:#FBF6EE"></i>Cream</button>' +
      '<button type="button" data-acc="coral"><i style="background:#E8945A"></i>Coral</button>' +
      '<button type="button" class="acc-min" aria-label="Hide the color switch">&times;</button>';
    document.body.appendChild(panel);

    function sync() {
      var on = (root.getAttribute('data-accent') || '').split(/\s+/);
      panel.querySelectorAll('[data-acc]').forEach(function (b) {
        b.setAttribute('aria-pressed', String(on.indexOf(b.getAttribute('data-acc')) > -1));
      });
    }
    panel.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      if (b.classList.contains('acc-min')) {
        var min = panel.classList.toggle('is-min');
        b.innerHTML = min ? '&#9680;' : '&times;';
        b.setAttribute('aria-label', min ? 'Show the color switch' : 'Hide the color switch');
        return;
      }
      var name = b.getAttribute('data-acc');
      var on = (root.getAttribute('data-accent') || '').split(/\s+/).filter(Boolean);
      on = on.indexOf(name) > -1 ? on.filter(function (n) { return n !== name; }) : on.concat(name);
      var v = ALL.filter(function (n) { return on.indexOf(n) > -1; }).join(' ');
      root.setAttribute('data-accent', v);
      save(v);
      sync();
    });
    sync();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
