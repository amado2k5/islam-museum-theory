// Draw a film frame by frame from the site's own stage, in step with the measured speech, and join it to the voice.
//   node film/render.mjs short|long[.<lang>] [--from 10 --to 20] [--still 12.5,40 out-prefix] [--workers 8] [--only 4,6] [--out file.mp4]
// Needs: dist/ built and served (SITE, default http://localhost:8766), Chrome, ffmpeg, and puppeteer-core (PUPPETEER).
import { spawn, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const here = path.dirname(new URL(import.meta.url).pathname), args = process.argv.slice(2), name = args[0];
const opt = (k, d) => { const i = args.indexOf('--' + k); return i < 0 ? d : args[i + 1]; };
const puppeteer = createRequire(process.env.PUPPETEER || import.meta.url)('puppeteer-core');
const SITE = process.env.SITE || 'http://localhost:8766', FPS = 30, W = 1920, H = 1080, PREROLL = 8;
const dir = path.join(here, 'build', name), timing = JSON.parse(fs.readFileSync(path.join(dir, 'timing.json')));

async function stage(browser) {
  const page = await browser.newPage();
  await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
  page.on('pageerror', e => { throw new Error('page error: ' + e.message); });
  await page.goto(SITE + (name.includes('.') ? `/${name.split('.')[1]}/?film` : '/?film'), { waitUntil: 'networkidle0' });
  await page.addStyleTag({ path: path.join(here, 'film.css') });
  await page.addScriptTag({ path: path.join(here, 'direct.js') });
  await page.evaluate((n, t) => window.film.begin(n, t), name.split('.')[0], timing);
  const lost = await page.evaluate(async () => {  // every face the page declares, or no film: a face that failed to load is drawn in another one
    const all = [...document.fonts]; await Promise.all(all.map(f => f.load().catch(() => {}))); await document.fonts.ready;
    return all.filter(f => f.status !== 'loaded').map(f => `${f.family} ${f.weight} ${f.style}`);
  });
  if (lost.length) throw new Error('fonts did not load: ' + lost.join(', '));
  return page;
}
const launch = () => puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--hide-scrollbars', '--force-color-profile=srgb'] });
const settle = (page, t) => page.evaluate((a, b, f) => { for (let k = Math.max(0, a); k < b; k++) window.film.at(k / f); }, Math.round((t - PREROLL) * FPS), Math.round(t * FPS), FPS);

if (args.includes('--still')) {
  const b = await launch(), p = await stage(b), out = args[args.indexOf('--still') + 2];
  for (const [k, t] of args[args.indexOf('--still') + 1].split(',').entries()) {
    await settle(p, +t); await p.evaluate(v => window.film.at(v), +t);
    await p.screenshot({ path: `${out}-${k}.jpg`, type: 'jpeg', quality: 88 });
  }
  await b.close(); process.exit();
}

const from = Math.round(opt('from', 0) * FPS), to = Math.round(Math.min(opt('to', timing.length), timing.length) * FPS), n = +opt('workers', 8), size = Math.ceil((to - from) / n);
const started = Date.now(); let done = 0, queue = Promise.resolve();
const inTurn = f => (queue = queue.then(f));  // the pages load one after another: a small server drops connections when they all ask at once
const only = opt('only', '') && opt('only', '').split(',').map(Number);  // draw these pieces again and keep the others
const pieces = await Promise.all(Array.from({ length: n }, async (_, w) => {
  const a = from + w * size, z = Math.min(to, a + size), file = path.join(dir, `piece-${String(w).padStart(2, '0')}.mp4`);
  if (a >= z) return null;
  if (only && !only.includes(w)) return file;
  const [b, p] = await inTurn(async () => { const b = await launch(); return [b, await stage(b)]; });
  await settle(p, a / FPS);
  const enc = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709', file], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let k = a; k < z; k++) {
    await p.evaluate(v => window.film.at(v), k / FPS);
    const shot = await p.screenshot({ type: 'jpeg', quality: 95, optimizeForSpeed: true });
    if (!enc.stdin.write(shot)) await new Promise(r => enc.stdin.once('drain', r));
    if (++done % 900 === 0) console.log(`${done} of ${to - from} frames, ${Math.round((Date.now() - started) / 1000)} s`);
  }
  enc.stdin.end(); await new Promise(r => enc.on('close', r)); await b.close();
  return file;
}));
const list = path.join(dir, 'pieces.txt'), out = opt('out', path.join(dir, `${name}.mp4`));
fs.writeFileSync(list, pieces.filter(Boolean).map(f => `file '${f}'`).join('\n'));
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-ss', String(from / FPS), '-i', path.join(dir, 'voice.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: ['ignore', 'inherit', 'inherit'] });
console.log(out, `${Math.round((Date.now() - started) / 1000)} s`);
process.exit();  // the page server would keep the program open
