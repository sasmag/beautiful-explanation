const { chromium } = require('playwright');
const K = 'file:///home/user/beautiful-explanation/experiments/2026-12-action-kit-1/';
const OUT = (process.argv[2] || '/tmp/kit1-shots') + '/'; require('fs').mkdirSync(OUT, {recursive: true}); // screenshots never go into the repo
(async () => {
  const b = await chromium.launch();
  const errs = [];
  async function pg(w, h) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    p.on('console', m => { if (m.type() === 'error') errs.push(`${w} ${p.url()}: ${m.text()}`); });
    p.on('pageerror', e => errs.push(`${w} ${p.url()}: ${e.message}`));
    return p;
  }
  // lesson desktop top + dialogue section
  let p = await pg(1280, 900);
  await p.goto(K + 'lektion.html'); await p.waitForTimeout(400);
  await p.screenshot({ path: OUT + 'lektion-desktop-top.png' });
  await p.evaluate(() => document.getElementById('s3').scrollIntoView());
  await p.waitForTimeout(200);
  await p.screenshot({ path: OUT + 'lektion-desktop-dialog.png' });
  const ow = await p.evaluate(() => document.documentElement.scrollWidth);
  console.log('lesson scrollWidth 1280:', ow);
  // lesson phone top + dialogue
  p = await pg(390, 844);
  await p.goto(K + 'lektion.html'); await p.waitForTimeout(400);
  await p.screenshot({ path: OUT + 'lektion-phone-top.png' });
  await p.evaluate(() => document.getElementById('s3').scrollIntoView());
  await p.screenshot({ path: OUT + 'lektion-phone-dialog.png' });
  console.log('lesson scrollWidth 390:', await p.evaluate(() => document.documentElement.scrollWidth));
  // job aid pdf
  p = await pg(1280, 900);
  await p.goto(K + 'arbeitshilfe.html'); await p.waitForTimeout(400);
  await p.pdf({ path: OUT + 'arbeitshilfe-a4.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  // check, one item, desktop and phone
  for (const [w, h, tag] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    p = await pg(w, h);
    await p.goto(K + 'pruefung.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(300);
    await p.fill('#code', 'DEMO');
    await p.check('input[name=lesson][value=ganz]');
    await p.check('input[name=conv][value=nie]');
    await p.getByRole('button', { name: 'Check beginnen' }).click();
    await p.waitForTimeout(300);
    await p.screenshot({ path: OUT + `pruefung-${tag}-item1.png`, fullPage: tag === 'desktop' });
    console.log('check h1', tag, await p.textContent('h1'), 'scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth));
  }
  console.log('errors:', errs.length ? errs.join('\n') : 'none');
  await b.close();
})();
