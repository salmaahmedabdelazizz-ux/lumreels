// Renders reel.html frame-by-frame with Playwright, then encodes H.264 with ffmpeg.
// usage: node render-reel.cjs [fps=30] [outDir=../../02_posts/reel] [only=<t1,t2,...> for stills]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const fps = Number(process.argv[2] || 30);
const outDir = path.resolve(__dirname, process.argv[3] || '../../02_posts/reel-bilhana');
const only = process.argv[4] ? process.argv[4].split(',').map(Number) : null;
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const frames = path.join(outDir, '_frames'); fs.rmSync(frames, { recursive: true, force: true }); fs.mkdirSync(frames);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'reel.html'));
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(()=>{}))); });
  // warm every stage once so CSS mask images are decoded before capture
  for (const w of [1, 4, 6.4, 7.6, 9]) await page.evaluate(t => window.render(t), w);
  await page.waitForTimeout(800);
  const dur = await page.evaluate(() => window.DURATION);
  const times = only || Array.from({ length: Math.round(dur * fps) }, (_, i) => i / fps);
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(t => window.render(t), times[i]);
    await page.screenshot({ path: path.join(frames, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 93 });
  }
  await browser.close();
  if (only) { console.log('stills in', frames); return; }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(frames, 'f%05d.jpg'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
    path.join(outDir, 'lamma-bilhana-reel-silent.mp4')]);
  console.log('encoded', times.length, 'frames');
})();
