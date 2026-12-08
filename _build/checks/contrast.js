// List every color-contrast and link-in-text-block failure (animations off), deduplicated by selector + colors.
const { chromium } = require('playwright');
const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js', { paths: [__dirname] }), 'utf8');
const pages = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const seen = new Map();
  for (const w of [1440, 390]) for (const rel of pages) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto('http://127.0.0.1:8765/' + rel, { waitUntil: 'networkidle' });
    await p.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' });
    await p.evaluate(() => document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-in')));
    // open every plan view on pricing so hidden rows get checked too
    for (const plan of rel.startsWith('pricing') ? ['both', 'planning', 'investing'] : [null]) {
      if (plan) { await p.click(`[data-plan-btn="${plan}"]`); await p.waitForTimeout(1500); } else { await p.waitForTimeout(1200); }
      await p.addScriptTag({ content: axeSrc });
      // .book-cal: the faded calendar preview in the booking box, decoration only, gone once the Calendly link is set.
      const r = await p.evaluate(async () => (await axe.run({ exclude: [['.book-cal']] }, { runOnly: ['color-contrast', 'link-in-text-block'] })).violations.flatMap(v => v.nodes.map(n => ({ id: v.id, t: n.target.join(' '), d: (n.any[0] && n.any[0].data) || {}, txt: (document.querySelector(n.target[0]) || {}).textContent }))));
      for (const x of r) { const cls = x.t.replace(/:nth-child\(\d+\)/g, '').replace(/\[[^\]]*\]/g, '').split(' ').slice(-2).join(' '); const k = `${rel} | ${x.id} | ${cls} | ${x.d.fgColor} on ${x.d.bgColor} = ${x.d.contrastRatio} (${x.d.fontSize})`; if (!seen.has(k)) seen.set(k, (x.txt || '').trim().replace(/\s+/g, ' ').slice(0, 50)); }
    }
    await p.close();
  }
  for (const [k, v] of seen) console.log(k, '|', v);
  await b.close();
})();
