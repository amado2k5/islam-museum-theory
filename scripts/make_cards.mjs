// Draw the picture a shared link shows, one for each language, from the words of the built site itself, so its count is never an old one.
//   node scripts/make_cards.mjs     (needs dist/ built, Chrome and puppeteer-core: PUPPETEER)
import fs from 'node:fs';
import { createRequire } from 'node:module';
const puppeteer = createRequire(process.env.PUPPETEER || import.meta.url)('puppeteer-core');
const root = new URL('..', import.meta.url).pathname, font = f => `url(data:font/woff2;base64,${fs.readFileSync(`${root}web/fonts/${f}`).toString('base64')})`;
const mark = fs.readFileSync(root + 'web/logo-mark.svg', 'utf8');
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
for (const lang of ['en', ...fs.readdirSync(root + 'dist').filter(d => /^[a-z]{2}$/.test(d) && fs.existsSync(`${root}dist/${d}/index.html`))]) {
  const p = await b.newPage(), rtl = ['ar', 'ur'].includes(lang);
  await p.setViewport({ width: 1200, height: 630 });
  await p.setContent(fs.readFileSync(`${root}dist/${lang === 'en' ? '' : lang + '/'}index.html`, 'utf8').replace(/<script[\s\S]*?<\/script>/g, ''), { waitUntil: 'domcontentloaded' });
  const [title, line] = await p.evaluate(() => [document.querySelector('#opening h1').innerHTML, document.querySelector('#opening p').textContent]);
  await p.setContent(`<html lang="${lang}" dir="${rtl ? 'rtl' : 'ltr'}"><style>
@font-face{font-family:S;font-style:italic;src:${font('source-serif-4-latin-400-italic.woff2')}}@font-face{font-family:S;src:${font('source-serif-4-latin-400-normal.woff2')}}@font-face{font-family:S;font-weight:600;src:${font('source-serif-4-latin-600-normal.woff2')}}
@font-face{font-family:SX;font-style:italic;src:${font('source-serif-4-latin-ext-400-italic.woff2')}}@font-face{font-family:SX;src:${font('source-serif-4-latin-ext-400-normal.woff2')}}@font-face{font-family:SX;font-weight:600;src:${font('source-serif-4-latin-ext-600-normal.woff2')}}
@font-face{font-family:A;src:${font('amiri-arabic-700-normal.woff2')}}@font-face{font-family:N;src:${font('noto-naskh-arabic-arabic-400-normal.woff2')}}
body{margin:0;width:1200px;height:630px;background:linear-gradient(#0c2c3c,#071b27);color:#f9f8f6;display:flex;align-items:center;overflow:hidden;font-family:S,SX,N}svg{width:430px;height:430px;margin-inline:60px 40px;flex:none}
h1{font:italic 400 84px/1.05 S,SX;margin:0 0 26px;letter-spacing:-1.5px;max-width:600px}h1 b{font-style:normal;font-weight:600}[dir=rtl] h1{font:700 104px/1.55 A;letter-spacing:0;margin:0}
p{font-size:32px;line-height:1.4;color:#cdd8dc;max-width:560px;margin:0 0 28px}[dir=rtl] p{line-height:1.8}div div{direction:ltr;font:26px/1 S;color:#e3bd68}[dir=rtl] div div{text-align:right}</style>
<body>${mark}<div><h1>${title}</h1><p>${line}</p><div>https://theory.islam.museum</div></div></body></html>`);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: `${root}web/card${lang === 'en' ? '' : '.' + lang}.png` });
  console.log(lang, line);
}
await b.close();
