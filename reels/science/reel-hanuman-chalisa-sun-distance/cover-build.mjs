// Cover: flat Sun (rings) over a night field, a tiny Earth at the end of a dotted sight line, big Devanagari title. Render: bun cover-build.mjs  -> cover.png + cover.jpg
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/fonts/mukta/';
const b64 = p => readFileSync(p).toString('base64'), logo = b64(R + '../../../assets/brand/nerdlogic-profile.jpg');
const f = (w, file) => `@font-face{font-family:'Mukta';font-weight:${w};src:url(data:font/woff2;base64,${b64(A + file)}) format('woff2');unicode-range:U+0900-097F,U+200C-200D;font-display:block}`;
const fl = `@font-face{font-family:'Mukta';font-weight:800;src:url(data:font/woff2;base64,${b64(A + 'mukta-latin-800-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF;font-display:block}`;
let stars = ''; for (let i = 0; i < 80; i++) { const h = n => { let x = (n * 2654435761) >>> 0; x ^= x >>> 15; x = Math.imul(x, 2246822519) >>> 0; x ^= x >>> 13; return (x & 0xffff) / 65535; }; stars += `<circle cx="${h(i * 3 + 1) * 1080}" cy="${h(i * 3 + 2) * 1920}" r="${1.5 + h(i * 3 + 3) * 2.6}" fill="${['#9298D4', '#FFF4E2', '#FFC84A'][i % 3]}" opacity=".55"/>`; }
const dots = Array.from({ length: 14 }, (_, i) => { const q = (i + 1) / 15; const x = 800 + (230 - 800) * q, y = 1500 + (1560 - 1500) * q; return `<circle cx="${x}" cy="${y}" r="7" fill="#FFC84A"/>`; }).join('');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${f(800, 'mukta-devanagari-800-normal.woff2')}${fl}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#1D2052;position:relative;font-family:Mukta}
svg{position:absolute;left:0;top:0}
.t1{position:absolute;left:0;right:0;top:250px;text-align:center;font:800 190px/1.05 Mukta;color:#FFF4E2}
.t2{position:absolute;left:0;right:0;top:1100px;text-align:center;font:800 120px/1.1 Mukta;color:#FFC84A}
.t3{position:absolute;left:0;right:0;top:1250px;text-align:center;font:800 54px/1.2 Mukta;color:#9298D4}
.chip{position:absolute;left:480px;top:1640px;width:120px;height:120px;border-radius:50%;border:6px solid #1D2052;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 4px #FFC84A}
</style></head><body><svg width="1080" height="1920" viewBox="0 0 1080 1920">${stars}
<circle cx="760" cy="1020" r="560" fill="#252A63"/><circle cx="760" cy="1020" r="450" fill="#30367C"/><circle cx="760" cy="1020" r="360" fill="#F2A12F"/>
<clipPath id="c"><circle cx="760" cy="1020" r="360"/></clipPath><circle cx="716" cy="976" r="360" fill="#FFC84A" clip-path="url(#c)"/>
${dots}<circle cx="230" cy="1560" r="22" fill="#3A5FD9"/><circle cx="226" cy="1556" r="22" fill="#4D7CFE"/></svg>
<div class="t1">सूरज कितना<br>दूर?</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
