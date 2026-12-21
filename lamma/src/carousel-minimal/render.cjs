// Render LAMMA carousel slides (HTML -> PNG 1080x1350) with Chromium.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const scale = Number(process.argv[2] || 1);
  const outDir = path.resolve(__dirname, process.argv[3] || '../../02_posts/carousel-hosting-math-minimal');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
  const files = fs.readdirSync(path.join(__dirname, 'html')).filter(f => f.endsWith('.html')).sort();
  for (const f of files) {
    await page.goto('file://' + path.join(__dirname, 'html', f));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const out = path.join(outDir, f.replace('.html', '.png'));
    await page.screenshot({ path: out });
    console.log(out);
  }
  await browser.close();
})();
