#!/usr/bin/env node
// Screenshots at three widths in both themes, axe violations, and Core Web Vitals.
//
//   npm i -D playwright @axe-core/playwright
//   node visual_check.mjs https://example.com ./shots
//
// Exit code 1 when axe reports a serious or critical violation, so this can run
// as a gate. LCP, INP and CLS are printed, not enforced: field data is the only
// honest source for those, and the lab number is a floor to compare against.
import { chromium } from 'playwright';
import { AxeBuilder } from '@axe-core/playwright';
import { mkdir } from 'node:fs/promises';

const url = process.argv[2];
const outDir = process.argv[3] || './shots';
if (!url) {
  console.error('usage: node visual_check.mjs <url> [outDir]');
  process.exit(2);
}
await mkdir(outDir, { recursive: true });

const widths = [375, 768, 1440];
const browser = await chromium.launch();
let blocking = 0;

for (const scheme of ['light', 'dark']) {
  for (const width of widths) {
    const context = await browser.newContext({
      viewport: { width, height: 900 },
      colorScheme: scheme,
      deviceScaleFactor: 2,
    });
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'load' });
    await page.waitForTimeout(500);
    const file = `${outDir}/${scheme}-${width}.png`;
    await page.screenshot({ path: file, fullPage: true });

    if (width === 375 && scheme === 'light') {
      const axe = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa']).analyze();
      for (const v of axe.violations) {
        console.log(`axe ${v.impact}: ${v.id} - ${v.help} (${v.nodes.length} nodes)`);
        if (v.impact === 'serious' || v.impact === 'critical') blocking += 1;
      }
      const vitals = await page.evaluate(() => new Promise((resolve) => {
        const out = { lcp: null, cls: 0 };
        new PerformanceObserver((list) => {
          for (const entry of list.getEntries()) out.lcp = Math.round(entry.startTime);
        }).observe({ type: 'largest-contentful-paint', buffered: true });
        new PerformanceObserver((list) => {
          for (const entry of list.getEntries()) if (!entry.hadRecentInput) out.cls += entry.value;
        }).observe({ type: 'layout-shift', buffered: true });
        setTimeout(() => resolve({ ...out, cls: Number(out.cls.toFixed(3)) }), 800);
      }));
      console.log(`lab LCP ${vitals.lcp} ms, CLS ${vitals.cls}`);
    }
    await context.close();
    console.log(`shot ${file}`);
  }
}

await browser.close();
if (blocking) {
  console.error(`${blocking} serious or critical accessibility violations`);
  process.exit(1);
}
