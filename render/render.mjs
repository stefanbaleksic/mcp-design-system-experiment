// Render a page, save a screenshot, the DOM and axe-core results. DRAFT v0.1, 18 Dec 2026.
// usage: node render.mjs <url> <out-prefix>
// Same settings for reference stories and agent outputs:
//   Chromium (Playwright), viewport 1280x800, deviceScaleFactor 1, reduced motion, animations and transitions off,
//   wait for network idle and document.fonts.ready, then 500 ms; full-page PNG screenshot.
// Closed overlay rule (same for references and agent outputs): if the page shows exactly one visible interactive element and it is a
//   button whose accessible name contains open, toggle, launch or show, click it once and wait 800 ms before the screenshot.
// axe-core: tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa.
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
import fs from 'node:fs';

const [url, out] = process.argv.slice(2);
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
const page = await ctx.newPage();
const consoleErrors = [];
page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(m.text().slice(0, 300)); });
page.on('pageerror', (e) => consoleErrors.push('pageerror: ' + String(e.message).slice(0, 300)));
const res = { url, ok: false };
try {
  await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  await page.addStyleTag({ content: '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  const interactive = page.locator('button:visible, a[href]:visible, input:visible, select:visible, textarea:visible, [role="button"]:visible');
  res.opened_overlay = false;
  if ((await interactive.count()) === 1) {
    const el = interactive.first();
    const name = ((await el.getAttribute('aria-label')) || (await el.innerText()) || '').trim();
    if (/\b(open|toggle|launch|show)\b/i.test(name)) {
      await el.click(); await page.waitForTimeout(800); res.opened_overlay = name.slice(0, 60);
    }
  }
  await page.screenshot({ path: `${out}.png`, fullPage: true });
  fs.writeFileSync(`${out}.html`, await page.content());
  const axe = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
  const byImpact = {};
  for (const v of axe.violations) byImpact[v.impact || 'unknown'] = (byImpact[v.impact || 'unknown'] || 0) + v.nodes.length;
  fs.writeFileSync(`${out}.axe.json`, JSON.stringify({ axe_version: axe.testEngine.version, violations: axe.violations.map((v) => ({ id: v.id, impact: v.impact, nodes: v.nodes.length })) }, null, 1));
  const bodyText = (await page.evaluate(() => document.body.innerText || '')).trim();
  Object.assign(res, { ok: true, axe_version: axe.testEngine.version, axe_by_impact: byImpact, axe_rules: axe.violations.length,
    empty: bodyText.length === 0 && (await page.locator('body *:visible').count()) <= 2 });
} catch (e) {
  res.error = String(e.message).slice(0, 500);
}
res.console_errors = consoleErrors.slice(0, 20);
fs.writeFileSync(`${out}.render.json`, JSON.stringify(res, null, 1));
console.log(JSON.stringify(res));
await browser.close();
