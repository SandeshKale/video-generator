// cover for reel-perihelion: Almanac Sundial look — big engraved sun with a frozen thermometer in it, 4-word title block, nerdlogic chip. Static composition, rendered once.
import { writeFileSync, readFileSync } from 'node:fs'; import { chromium } from 'playwright'; import { dirname, join } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)); const F = '../../../assets/fonts';
const b64 = p => readFileSync(join(D, p)).toString('base64');
const prof = b64('site/profile.jpg');                      // nerdlogic logo, never the creator's photo
let rays = ''; for (let i = 0; i < 36; i++) { const a = i / 36 * Math.PI * 2, r0 = 372, r1 = i % 2 ? 440 : 480; rays += `<line x1="${540 + Math.cos(a) * r0}" y1="${640 + Math.sin(a) * r0}" x2="${540 + Math.cos(a) * r1}" y2="${640 + Math.sin(a) * r1}" stroke="#13243a" stroke-width="${i % 2 ? 10 : 16}" stroke-linecap="round"/>`; }
let flakes = ''; let s = 11; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 14; i++) flakes += `<text x="${(120 + rnd() * 840).toFixed(0)}" y="${(420 + rnd() * 500).toFixed(0)}" font-size="${(36 + rnd() * 46).toFixed(0)}" fill="#2f86c0" opacity=".75" font-family="Hind">✻</text>`;
const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Eczar;src:url('${F}/eczar/eczar-devanagari-800-normal.woff2');unicode-range:U+0900-097F;font-weight:800;font-display:block}
@font-face{font-family:Eczar;src:url('${F}/eczar/eczar-latin-800-normal.woff2');unicode-range:U+0000-00FF;font-weight:800;font-display:block}
@font-face{font-family:SMono;src:url('${F}/space-mono/space-mono-latin-700-normal.woff2');font-weight:700;font-display:block}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 42%,#ffd27a 0%,#ffb03a 48%,#f28c0f 100%);position:relative}
svg.a{position:absolute;inset:0}
.tt{position:absolute;z-index:3;left:96px;top:985px;padding:10px 44px 22px;background:#13243a;transform:rotate(-2deg);box-shadow:14px 14px 0 #f6edd6}
.tt b{display:block;font:800 156px/1.36 Eczar;color:#fbf3dc;white-space:nowrap}
.tt b i{font-style:normal;color:#8fd0f2}
.dt{position:absolute;z-index:3;left:106px;top:1478px;font:700 44px SMono;letter-spacing:.1em;color:#13243a;background:#f6edd6;border:4px solid #13243a;border-radius:999px;padding:8px 26px 10px}
.hn{position:absolute;z-index:4;left:112px;top:1590px;font:700 46px SMono;color:#13243a;white-space:nowrap}
.chip{position:absolute;z-index:4;right:112px;top:1500px;width:170px;height:170px;border-radius:50%;border:8px solid #13243a;box-shadow:0 0 0 6px #f6edd6;background:url(data:image/jpeg;base64,${prof}) center/cover}
</style>
<svg class="a" width="1080" height="1920" style="z-index:1">
<circle cx="540" cy="640" r="350" fill="#f6edd6" stroke="#13243a" stroke-width="14"/>${rays}
<circle cx="540" cy="640" r="282" fill="none" stroke="#13243a" stroke-width="4" stroke-dasharray="4 14"/>
${flakes}
<rect x="486" y="340" width="108" height="500" rx="54" fill="#fff9e8" stroke="#13243a" stroke-width="12"/>
<circle cx="540" cy="860" r="92" fill="#fff9e8" stroke="#13243a" stroke-width="12"/>
<rect x="516" y="640" width="48" height="220" rx="24" fill="#2f86c0"/><circle cx="540" cy="860" r="68" fill="#2f86c0"/>
${[0,1,2,3,4].map(i => `<line x1="606" y1="${390 + i * 95}" x2="${i % 2 ? 650 : 690}" y2="${390 + i * 95}" stroke="#13243a" stroke-width="8" stroke-linecap="round"/>`).join('')}
</svg>
<div class="dt">3 JAN 2027</div><div class="tt"><b>सूरज पास,<br>फिर <i>सर्दी?</i></b></div><div class="chip"></div><div class="hn">nerdlogic.co</div>`;
writeFileSync(join(D, 'cover.html'), html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto('file://' + join(D, 'cover.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(500);
await pg.screenshot({ path: join(D, 'cover.png') }); await br.close(); console.log('cover.png');
