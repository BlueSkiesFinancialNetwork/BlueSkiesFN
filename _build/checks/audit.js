const { chromium } = require('playwright');
const pages = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const w of [360, 1280]) {
    for (const u of pages) {
      const ctx = await b.newContext({ viewport: { width: w, height: 800 } });
      const p = await ctx.newPage(); const errs = []; let bytes = 0; const big = [];
      p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
      p.on('response', async r => { try { const l = +(r.headers()['content-length'] || 0); bytes += l; if (l > 400000) big.push(r.url().replace('http://127.0.0.1:8765/', '') + ' ' + Math.round(l / 1024) + 'K'); } catch (e) {} });
      await p.goto('http://127.0.0.1:8765/' + u, { waitUntil: 'networkidle' });
      await p.waitForTimeout(600);
      const r = await p.evaluate((w) => {
        const out = {};
        out.overflowX = document.documentElement.scrollWidth - window.innerWidth;
        if (out.overflowX > 0) out.wide = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > window.innerWidth + 1 && getComputedStyle(e).position !== 'fixed'; }).slice(0, 4).map(e => e.tagName + '.' + [...e.classList].join('.'));
        out.h1 = document.querySelectorAll('h1').length;
        const hs = [...document.querySelectorAll('main h1, main h2, main h3, main h4')].map(h => +h.tagName[1]); let skip = 0; for (let i = 1; i < hs.length; i++) if (hs[i] > hs[i - 1] + 1) skip++; out.headingSkips = skip;
        out.noAlt = [...document.images].filter(i => !i.hasAttribute('alt')).length;
        out.title = document.title.length; const d = document.querySelector('meta[name=description]'); out.desc = d ? d.content.length : 0;
        out.og = !!document.querySelector('meta[property="og:image"]');
        out.canonical = !!document.querySelector('link[rel=canonical]');
        if (w < 500) {
          const small = [...document.querySelectorAll('a, button, input, select, [role=button]')].filter(e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && (r.height < 24 || r.width < 24) && !e.closest('p, li, dd, td') ; });
          out.smallTargets = small.length; out.smallEx = small.slice(0, 3).map(e => (e.textContent.trim().slice(0, 25) || e.getAttribute('aria-label') || e.tagName) + ' ' + Math.round(e.getBoundingClientRect().width) + 'x' + Math.round(e.getBoundingClientRect().height));
          out.tinyText = [...document.querySelectorAll('main *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 12 && e.getBoundingClientRect().width > 0).length;
        }
        return out;
      }, w);
      console.log(w, u || '/', JSON.stringify(r), 'KB', Math.round(bytes / 1024), big.length ? 'BIG ' + big.join(', ') : '', errs.length ? 'ERR ' + errs.slice(0, 2).join(' | ') : '');
      await ctx.close();
    }
  }
  await b.close();
})();
