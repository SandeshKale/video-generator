// Cover (purpose-built composition, not a plain frame): the hero silhouette (AI-animated clip frame, watermark cropped) under the question and the answer in huge type.
// Render: node cover-build.mjs  -> cover.png + cover.jpg + cover-grid.png (3:4 grid-crop check)
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = new URL('.', import.meta.url).pathname, F = R + 'site/fonts/';
const b64 = p => readFileSync(p).toString('base64'), logo = b64(R + 'site/profile.jpg');
const ff = (w, s) => `@font-face{font-family:'Baloo';font-weight:${w};src:url(data:font/woff2;base64,${b64(F + `baloo-2-${s}-${w}-normal.woff2`)}) format('woff2');unicode-range:${s === 'latin' ? 'U+0000-00FF' : 'U+0900-097F,U+200C-200D'};font-display:block}`;
const h = n => { let x = (n * 2654435761) >>> 0; x ^= x >>> 15; x = Math.imul(x, 2246822519) >>> 0; x ^= x >>> 13; return (x & 0xffff) / 65535; };
let rain = ''; for (let k = 0; k < 260; k++) { const x = h(k * 7 + 1) * 1200 - 60, y = h(k * 7 + 4) * 1920, l = 40 + h(k * 7 + 3) * 50; if (x > 200 && x < 880 && y > 980 && y < 1500) continue; rain += `<line x1="${x}" y1="${y}" x2="${x - l * .18}" y2="${y + l}" stroke="rgba(190,215,220,${.15 + .25 * h(k * 7 + 5)})" stroke-width="3" stroke-linecap="round"/>`; }
function ridge(cx, cy, w, hh, s) { let p = `M${cx - w / 2},${cy}`; const n = 26; for (let i = 0; i <= n; i++) { const f = i / n, e = Math.pow(Math.sin(Math.PI * f), .7); p += ` L${cx - w / 2 + f * w},${cy - hh * e * (.78 + .22 * h(s + i)) - (i % 3 === 1 ? 12 * e : 0)}`; } for (let i = n; i >= 0; i--) { const f = i / n; p += ` L${cx - w / 2 + f * w},${cy + 60 * Math.pow(Math.sin(Math.PI * f), 1.6) * (.7 + .3 * h(s + 90 + i))}`; } return p + 'Z'; }
let trees = ''; for (let i = 0; i < 40; i++) { const f = .06 + .88 * h(200 + i), x = 170 + f * 740, y = 960 - 240 * Math.pow(Math.sin(Math.PI * f), .7) * (.75 + .1 * h(300 + i)) + 26 * h(400 + i); trees += `<circle cx="${x}" cy="${y}" r="${11 + 11 * h(500 + i)}" fill="${i % 2 ? '#2F5E3A' : '#3E7445'}"/>`; }
let lamps = ''; for (let i = 0; i < 16; i++) lamps += `<circle cx="${270 + i * 36 + 14 * h(1100 + i)}" cy="${1500 + 26 * h(1200 + i)}" r="${6 + 3 * h(1300 + i)}" fill="#FFC66B"/>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff(800, 'devanagari')}${ff(800, 'latin')}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#0E171B;position:relative;font-family:Baloo}
svg{position:absolute;left:0;top:0}
.t1{position:absolute;left:0;right:0;top:1030px;text-align:center;font:800 150px/1.0 Baloo;color:#F6EEDD;text-shadow:0 6px 18px rgba(0,0,0,.6)}
.t2{position:absolute;left:0;right:0;top:1370px;text-align:center;font:800 150px/1 Baloo;background:linear-gradient(180deg,#FFE0A3,#E4A44E 55%,#B97A2C);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 6px 14px rgba(0,0,0,.7))}
.chip{position:absolute;left:480px;top:1640px;width:120px;height:120px;border-radius:50%;border:6px solid #0E171B;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 4px #E4A44E}
</style></head><body><img src="data:image/png;base64,${b64(R + 'site/cover-bg.png')}" style="position:absolute;left:0;top:0;width:1080px;height:1920px"><div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(8,14,16,0) 0%,rgba(8,14,16,.05) 40%,rgba(8,14,16,.72) 58%,rgba(8,14,16,.9) 78%,rgba(8,14,16,.96) 100%)"></div>
<div class="t1">पहाड़<br>कितना भारी?</div><div class="t2">13 करोड़ टन</div><div style="position:absolute;left:0;right:0;top:1545px;text-align:center;font:700 28px Baloo;color:#C9D4D4">AI से बनी तस्वीर · सांकेतिक</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
