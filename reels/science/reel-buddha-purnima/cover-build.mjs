// Cover (purpose-built, not a plain video frame): the prince leaving the gate under a full moon (AI-animated clip frame, watermark cropped), the number and the question in huge type.
// Render: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs -> cover.png + cover.jpg
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = new URL('.', import.meta.url).pathname, F = R + 'site/fonts/';
const b64 = p => readFileSync(p).toString('base64'), logo = b64(R + 'site/profile.jpg');
const ff = (n, s) => `@font-face{font-family:'Yatra';src:url(data:font/woff2;base64,${b64(F + `yatra-one-${s}-400-normal.woff2`)}) format('woff2');unicode-range:${s === 'latin' ? 'U+0000-00FF,U+2000-206F' : 'U+0900-097F,U+200C-200D'};font-display:block}`;
const nd = `@font-face{font-family:'NotoD';font-weight:700;src:url(data:font/woff2;base64,${b64(F + 'noto-sans-devanagari-devanagari-700-normal.woff2')}) format('woff2');unicode-range:U+0900-097F,U+200C-200D;font-display:block}`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff(0, 'devanagari')}${ff(0, 'latin')}${nd}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#0b0d24;position:relative;font-family:Yatra}
.n{position:absolute;left:0;right:0;top:262px;text-align:center;font:400 250px/1 Yatra;letter-spacing:-.02em;background:linear-gradient(180deg,#fff0c9 0%,#f6b756 55%,#d97a14 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 8px 18px rgba(0,0,0,.75))}
.s{position:absolute;left:0;right:0;top:515px;text-align:center;font:400 100px/1 Yatra;color:#f4ecd6;text-shadow:0 6px 18px rgba(0,0,0,.7)}
.q{position:absolute;left:0;right:0;top:1180px;text-align:center;font:400 116px/1.12 Yatra;color:#f4ecd6;text-shadow:0 6px 18px rgba(0,0,0,.8)}
.q b{font-weight:400;background:#f08a24;color:#190c02;padding:0 .18em .04em;border-radius:20px;text-shadow:none;display:inline-block;margin-top:-6px}
.tag{position:absolute;left:0;right:0;top:1450px;text-align:center;font:700 28px NotoD,Inter;color:#c9cdea;text-shadow:0 3px 10px rgba(0,0,0,.8)}
.chip{position:absolute;left:470px;top:1530px;width:140px;height:140px;border-radius:50%;border:6px solid #0b0d24;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 5px #b4f000}
</style></head><body><img src="data:image/png;base64,${b64(R + 'site/cover-bg.png')}" style="position:absolute;left:0;top:0;width:1080px;height:1920px"><div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(11,13,36,.82) 0%,rgba(11,13,36,.5) 28%,rgba(11,13,36,.06) 42%,rgba(11,13,36,.1) 56%,rgba(11,13,36,.78) 66%,rgba(11,13,36,.94) 80%,rgba(11,13,36,.98) 100%)"></div>
<div class="n">2,589</div><div class="s">साल</div><div class="q"><b>महल</b> क्यों<br>छोड़ा?</div><div class="tag">AI से बनी तस्वीर · सांकेतिक</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
