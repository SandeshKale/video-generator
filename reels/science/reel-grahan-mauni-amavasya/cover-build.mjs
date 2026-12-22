import { writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
const __dirname = dirname(fileURLToPath(import.meta.url));
const require = createRequire('/home/user/video-generator/package.json');
const { chromium } = require('playwright');
const F = '../../../assets/fonts';
// Hand-built annulus: amber ring + flare corona, thin Moon disc offset (not in the reel itself).
const cx = 540, cy = 830, R = 330;
const rays = Array.from({ length: 48 }, (_, i) => {
  const a = (i / 48) * Math.PI * 2, r1 = R + 30, r2 = R + 70 + (i % 3) * 38;
  return `<line x1="${cx + r1 * Math.cos(a)}" y1="${cy + r1 * Math.sin(a)}" x2="${cx + r2 * Math.cos(a)}" y2="${cy + r2 * Math.sin(a)}" stroke="#FFE8A3" stroke-width="${i % 3 ? 3 : 6}" stroke-linecap="round" opacity="${i % 3 ? .35 : .6}"/>`;
}).join('');
const html = `<!doctype html><html lang="hi"><head><meta charset="utf-8"><style>
@font-face{font-family:'Rozha';src:url('${F}/rozha-one/rozha-one-devanagari-400-normal.woff2');unicode-range:U+0900-097F,U+200C-200D,U+25CC;font-display:block}
@font-face{font-family:'Rozha';src:url('${F}/rozha-one/rozha-one-latin-400-normal.woff2');unicode-range:U+0000-00FF;font-display:block}
@font-face{font-family:'Mukta';font-weight:800;src:url('${F}/mukta/mukta-devanagari-800-normal.woff2');unicode-range:U+0900-097F,U+200C-200D,U+25CC;font-display:block}
@font-face{font-family:'Mukta';font-weight:800;src:url('${F}/mukta/mukta-latin-800-normal.woff2');unicode-range:U+0000-00FF;font-display:block}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#05060a;position:relative;overflow:hidden;font-family:'Mukta'}
.glow{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 540px 830px,rgba(255,159,28,.42) 0,rgba(255,159,28,.14) 420px,transparent 700px)}
svg{position:absolute;left:0;top:0}
.title{position:absolute;left:0;width:1080px;top:1235px;white-space:nowrap;text-align:center;font-family:'Rozha';font-size:158px;line-height:1.1;color:#F4F1E8;text-shadow:0 6px 24px rgba(0,0,0,.85),0 2px 4px rgba(0,0,0,.9)}
.date{position:absolute;left:110px;top:1405px;background:#FF4D2E;color:#F4F1E8;font-weight:800;font-size:56px;padding:2px 34px 8px;border-radius:12px;text-shadow:0 2px 6px rgba(0,0,0,.4)}
.logo{position:absolute;left:850px;top:1380px;width:120px;height:116px;}
.logo img{position:absolute;left:0;top:0;width:116px;height:116px;border-radius:50%;border:6px solid #2DD4BF;box-shadow:0 0 30px rgba(45,212,191,.6)}
</style></head><body><div class="glow"></div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<filter id="b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="b2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="40"/></filter></defs>
${rays}
<circle cx="${cx}" cy="${cy}" r="${R}" fill="#FF9F1C" filter="url(#b2)" opacity=".55"/>
<circle cx="${cx}" cy="${cy}" r="${R}" fill="#FF9F1C" filter="url(#b)"/>
<circle cx="${cx}" cy="${cy}" r="${R}" fill="#FFE8A3"/>
<circle cx="${cx}" cy="${cy}" r="${R-16}" fill="#FF9F1C" opacity=".0"/>
<circle cx="${cx+34}" cy="${cy-22}" r="${R-52}" fill="#05060a"/>
<circle cx="${cx+34}" cy="${cy-22}" r="${R-52}" fill="none" stroke="#FF9F1C" stroke-width="3" opacity=".6"/>
</svg>
<div class="title">आग का छल्ला</div>
<div class="date">6 फ़रवरी</div>
<div class="logo"><img src="site/img/nerd.jpg"></div>
</body></html>`;
writeFileSync(join(__dirname, 'cover.html'), html);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(pathToFileURL(join(__dirname, 'cover.html')).href);
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(500);
await page.screenshot({ path: join(__dirname, 'cover.png') });
await browser.close();
