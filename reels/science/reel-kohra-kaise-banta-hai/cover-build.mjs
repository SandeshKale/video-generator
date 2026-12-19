// Cover (purpose-built, not a frame): foggy field photo washed light, three big buckets on a ledge, 3-word title.
// Render: bun cover-build.mjs -> cover.png (+ cover.html)
import { readFileSync, writeFileSync } from 'node:fs'; import { pathToFileURL } from 'node:url'; import { chromium } from 'playwright';
const R = new URL('.', import.meta.url).pathname, b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, f, rng) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(R + 'site/fonts/' + f)}) format('woff2');unicode-range:${rng};font-display:block}`;
const DEV = 'U+0900-097F,U+200C-200D', LAT = 'U+0000-00FF,U+2000-206F,U+2212,U+00D7';
function bucket(cx, y, s, lv) { const w = 1; return `<g transform="translate(${cx},${y}) scale(${s})"><clipPath id="c${cx}"><path d="M-60,-70 L60,-70 L48,70 L-48,70 Z"/></clipPath>
<rect x="-70" y="${70 - 140 * lv}" width="140" height="${140 * lv}" fill="url(#w)" clip-path="url(#c${cx})"/><path d="M-60,-70 L60,-70 L48,70 L-48,70 Z" fill="rgba(255,255,255,.18)" stroke="#0D1724" stroke-width="7" stroke-linejoin="round"/>
<path d="M-58,-70 Q0,-150 58,-70" fill="none" stroke="#0D1724" stroke-width="6"/><ellipse cx="0" cy="-70" rx="60" ry="10" fill="none" stroke="#0D1724" stroke-width="6"/></g>`; }
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Rozha', 400, 'rozha-one-devanagari-400-normal.woff2', DEV)}${ff('Rozha', 400, 'rozha-one-latin-400-normal.woff2', LAT)}${ff('Mukta', 800, 'mukta-devanagari-800-normal.woff2', DEV)}${ff('Mukta', 800, 'mukta-latin-800-normal.woff2', LAT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#DCE5EA}
.bg{position:absolute;inset:-60px;background:url(data:image/jpeg;base64,${b64(R + 'site/img/field.jpg')}) 50% 30%/cover;filter:brightness(1.18) contrast(.9) saturate(.8)}
.wash{position:absolute;inset:0;background:linear-gradient(180deg,rgba(232,238,242,.55) 0%,rgba(232,238,242,.15) 40%,rgba(232,238,242,.35) 100%)}
.t1,.t2{position:absolute;left:0;right:0;text-align:center;font:400 190px/1 Rozha;color:#0D1724;text-shadow:0 0 28px rgba(232,238,242,.95),0 0 10px rgba(232,238,242,.9)}
.t1{top:470px}.t2{top:690px;font-size:230px;color:#0B5A78}
.chip{position:absolute;left:780px;top:1450px;width:150px;height:150px;border-radius:50%;border:8px solid #0D1724;background:url(data:image/jpeg;base64,${b64(R + 'site/img/nerd.jpg')}) center/cover;box-shadow:0 0 0 5px #6FD6F2}
</style></head><body><div class="bg"></div><div class="wash"></div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"><defs><linearGradient id="w" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7FDDF6"/><stop offset="1" stop-color="#1E8FBF"/></linearGradient></defs>
<rect x="110" y="1330" width="860" height="46" rx="14" fill="#0D1724"/><ellipse cx="540" cy="1334" rx="420" ry="10" fill="rgba(0,0,0,.25)"/>
${bucket(300, 1190, 1.55, 1)}${bucket(540, 1190, 1.55, 1)}${bucket(780, 1190, 1.55, .8)}</svg>
<div class="t1">पूरा खेत</div><div class="t2">3 बाल्टी?</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
