const { chromium } = require('playwright');
const [,, base, out, ...paths] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +process.env.W||1440, height: 900 } });
  for (const path of paths) {
    await p.goto(base + path, { waitUntil: 'load' });
    // reveal everything and let the page settle
    await p.evaluate(async () => { document.querySelectorAll('.reveal').forEach(e => e.classList.add('is-in')); for (let y = 0; y < document.body.scrollHeight; y += 700) { window.scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 120)); } window.scrollTo({ top: 0, behavior: 'instant' }); });
    await p.waitForTimeout(1500);
    const name = (path.replace(/\//g, '') || 'home');
    await p.screenshot({ path: `${out}/${name}.png`, fullPage: true });
    console.log(name, await p.evaluate(() => document.body.scrollHeight));
  }
  await b.close();
})();
