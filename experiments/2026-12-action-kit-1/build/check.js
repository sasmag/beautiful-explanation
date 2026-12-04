const { chromium } = require('playwright');
const URL = 'file:///home/user/beautiful-explanation/experiments/2026-12-action-kit-1/rollenspiel.html';
(async () => {
  const browser = await chromium.launch();
  for (const [name, vp, clip] of [['desktop', {width:1280,height:900}, true], ['mobile', {width:390,height:844}, true], ['desktop-noclip', {width:1280,height:900}, false]]) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1 });
    if (clip) await ctx.grantPermissions(['clipboard-read','clipboard-write']);
    const page = await ctx.newPage();
    const errs = [];
    page.on('console', m => { if (m.type() === 'error' || m.type()==='warning') errs.push(m.type()+': '+m.text()); });
    page.on('pageerror', e => errs.push('pageerror: ' + e.message));
    page.on('request', r => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) errs.push('network: ' + r.url()); });
    await page.goto(URL);
    if (name === 'desktop-noclip') {
      await page.evaluate(() => { Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true }); });
    }
    await page.screenshot({ path: `${name}-top.png`, fullPage: false });
    await page.screenshot({ path: `${name}-full.png`, fullPage: true });
    // set parameters
    await page.check('input[name=schwierigkeit][value=schwer]');
    await page.check('input[name=frage][value=nein]');
    let v = await page.inputValue('#prompt1');
    const head = v.slice(0, v.indexOf('Mögliche Werte'));
    console.log(name, 'HEAD after schwer/nein:\n' + head);
    await page.check('input[name=ursache][value="gehindert"]');
    v = await page.inputValue('#prompt1');
    console.log(name, 'HEAD after gehindert:\n' + v.slice(0, v.indexOf('Mögliche Werte')));
    console.log(name, 'fall row hidden:', await page.isHidden('#fall-row'));
    // check section 5 untouched
    console.log(name, 'section5 Ausweichen line intact:', v.includes('Ausweichen: "Rückzug", "Verteidigung"'), 'Schwierigkeit header intact:', v.includes('\nSchwierigkeit:\n- leicht'));
    await page.check('input[name=ursache][value="zufällig"]');
    await page.click('#copy1');
    await page.waitForTimeout(300);
    const status = await page.textContent('#status1');
    let clipText = null;
    if (clip) clipText = await page.evaluate(() => navigator.clipboard.readText());
    v = await page.inputValue('#prompt1');
    const sel = await page.evaluate(() => { const t = document.getElementById('prompt1'); return t.selectionEnd - t.selectionStart; });
    console.log(name, 'status:', status, '| clipboard equals textarea:', clipText === v, '| selection length:', sel, '/', v.length);
    console.log(name, 'Fallnummer line:', v.match(/^Fallnummer:.*$/m)[0]);
    await page.click('#copy2'); await page.waitForTimeout(200);
    console.log(name, 'status2:', await page.textContent('#status2'));
    const ov = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    console.log(name, 'horizontal overflow px:', ov);
    console.log(name, 'errors:', JSON.stringify(errs));
    await page.screenshot({ path: `${name}-after.png`, fullPage: false });
    await ctx.close();
  }
  // no-JS
  const ctx = await browser.newContext({ javaScriptEnabled: false, viewport: {width:390,height:844} });
  const page = await ctx.newPage(); await page.goto(URL);
  console.log('nojs prompt length', (await page.inputValue('#prompt1')).length, 'form visible', await page.isVisible('#settings'));
  await page.screenshot({ path: 'nojs-full.png', fullPage: true });
  await browser.close();
})();
