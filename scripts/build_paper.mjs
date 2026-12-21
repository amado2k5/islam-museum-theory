// Make the PDFs of the white paper from paper/*.md, with headless Chrome, and note which text each was made from.
//   PUPPETEER=<a file beside node_modules/puppeteer-core> node scripts/build_paper.mjs
import { createRequire } from 'module';
import { execFileSync } from 'child_process';
import { createHash } from 'crypto';
import fs from 'fs';
import path from 'path';
const root = path.resolve(import.meta.dirname, '..'), dir = path.join(root, 'paper');
const p = createRequire(process.env.PUPPETEER || import.meta.url)('puppeteer-core');
const b = await (p.default || p).launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const made = {};
const css = `@page{size:A4;margin:22mm 21mm 20mm}
*{box-sizing:border-box}body{margin:0;color:#14222a;font:400 10.4pt/1.52 "Source Serif 4",serif}
h1,h2,h3{line-height:1.22;break-after:avoid;text-wrap:balance}h1{font-size:23pt;margin:0 0 5mm;font-weight:600}h2{font-size:14.5pt;margin:8mm 0 2.6mm;font-weight:600}h3{font-size:11.6pt;margin:5mm 0 1.8mm;font-weight:600}
p,ul,ol{margin:0 0 3mm;orphans:3;widows:3}li{margin-bottom:1.2mm}ul,ol{padding-inline-start:6mm}a{color:#0f5d68;text-decoration:none}
table{border-collapse:collapse;width:100%;font:400 8.6pt/1.35 Inter,sans-serif;margin:2mm 0 4mm;break-inside:avoid}th,td{border-bottom:.3pt solid #b9b3a4;padding:1.6mm 1.6mm;text-align:start;vertical-align:top}th{font-weight:600}
img{display:block;width:118mm;margin:4mm auto 2mm;border-radius:2mm;break-inside:avoid}.mark{height:15mm;margin:0 0 6mm}
hr{border:0;border-top:.4pt solid #b9b3a4}
:lang(ar) body{font-family:"Noto Naskh Arabic","Source Serif 4",serif;font-size:11.2pt;line-height:1.8}:lang(ar) :is(h1,h2,h3){font-family:Amiri,serif;font-weight:700;line-height:1.4}:lang(ar) em{font-style:normal;font-weight:600}:lang(ar) table{font-family:"Noto Naskh Arabic",sans-serif;font-size:9.4pt}`;
const fonts = fs.readFileSync(path.join(root, 'web/page.css'), 'utf8').match(/@font-face\{[^}]*\}/g).join('\n')
  .replace(/url\(\/fonts\/([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${fs.readFileSync(path.join(root, 'web/fonts', f)).toString('base64')})`);
const logo = fs.readFileSync(path.join(root, 'web/logo-mark-light.svg'), 'utf8').replace('<svg', '<svg class="mark"');
for (const lang of ['en', 'ar']) {
  const src = path.join(dir, `theory-of-islam.${lang}.md`), name = `theory-of-islam.${lang}.pdf`;
  let body = execFileSync(path.join(root, '.venv/bin/python'), ['-c', 'import sys,markdown;print(markdown.markdown(open(sys.argv[1]).read(),extensions=["tables","sane_lists"]))', src], { encoding: 'utf8' });
  body = body.replace(/src="\/paper\/([^"]+)"/g, (_, f) => `src="data:image/png;base64,${fs.readFileSync(path.join(dir, f)).toString('base64')}"`);
  const title = fs.readFileSync(src, 'utf8').split('\n')[0].slice(2);
  const g = await b.newPage();
  await g.setContent(`<!doctype html><html lang="${lang}"${lang === 'ar' ? ' dir="rtl"' : ''}><meta charset="utf-8"><title>${title}</title><style>${fonts}${css}</style><body>${logo}${body}`, { waitUntil: 'load' });
  await g.evaluate(() => document.fonts.ready);
  await g.pdf({ path: path.join(dir, name), format: 'A4', preferCSSPageSize: true, printBackground: true, tagged: true, outline: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font:8px Helvetica;color:#667">theory.islam.museum &nbsp;·&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  made[name] = createHash('sha256').update(fs.readFileSync(src)).digest('hex');
}
fs.writeFileSync(path.join(dir, 'made.json'), JSON.stringify(made, null, 1) + '\n');
await b.close();
