// Capture relight.html frame by frame at a fixed timestep, then encode with ffmpeg.
//   node render.js <page_url> <out_dir> [workers=3]
// Needs Node 18+, Playwright with Chromium (npm i playwright; npx playwright install chromium) and ffmpeg.
// The page must be served over http (e.g. `python3 -m http.server 8765` in the folder that holds relight.html).
const { chromium } = (() => { try { return require('playwright'); } catch { console.error('Missing playwright: npm i playwright && npx playwright install chromium'); process.exit(1); } })();
const { execFileSync } = require('child_process');
const fs = require('fs'); const path = require('path');
const [url, out, workers = '3'] = process.argv.slice(2);
if (!url || !out) { console.error('usage: node render.js <page_url> <out_dir> [workers]'); process.exit(1); }
const frames = path.join(out, 'frames'); fs.mkdirSync(frames, { recursive: true });
const ARGS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'];

async function open() {
  const b = await chromium.launch({ args: ARGS });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(url);
  await p.waitForFunction('window.ready === true', null, { timeout: 120000 });
  return [b, p];
}

(async () => {
  const [b0, p0] = await open();
  const [dur, fps] = await p0.evaluate(() => [window.DUR, 30]);
  await b0.close();
  const total = Math.round(dur * fps), n = Number(workers), per = Math.ceil(total / n);
  const t0 = Date.now();
  await Promise.all([...Array(n).keys()].map(async w => {
    const [b, p] = await open();
    for (let f = w * per; f < Math.min(total, (w + 1) * per); f++) {
      await p.evaluate(t => renderAt(t), f / fps);            // fixed timestep: time comes from the frame number
      await p.screenshot({ path: path.join(frames, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 94 });
    }
    await b.close();
  }));
  console.log(`${total} frames in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  const mp4 = path.join(out, 'relight.mp4');
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(frames, 'f%05d.jpg'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'slow', '-movflags', '+faststart', mp4], { stdio: 'inherit' });
  const probe = execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,nb_frames', '-of', 'csv=p=0', mp4]).toString().trim();
  console.log('wrote', mp4, probe, `(expected 1080,1920,${total})`);
})();
