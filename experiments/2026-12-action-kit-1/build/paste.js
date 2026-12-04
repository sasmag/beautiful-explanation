const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext(); await ctx.grantPermissions(['clipboard-read','clipboard-write']);
  const p = await ctx.newPage(); await p.goto('file:///home/user/beautiful-explanation/experiments/2026-12-action-kit-1/rollenspiel.html');
  await p.evaluate(() => { Object.defineProperty(navigator, 'clipboard', { value: undefined, configurable: true }); });
  await p.click('#copy1'); const v = await p.inputValue('#prompt1');
  const clip = await p.evaluate(() => Promise.resolve()).then(()=>null);
  const p2 = await ctx.newPage(); await p2.setContent('<textarea id=t></textarea>'); await p2.focus('#t');
  await p2.keyboard.press('Control+V'); const pasted = await p2.inputValue('#t');
  console.log('fallback copy pasted equals:', pasted === v, pasted.length, v.length);
  await b.close();
})();
