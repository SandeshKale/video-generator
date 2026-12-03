// Purpose-built cover: the crow's sunlit portrait (AI frame from the reel's own clip, re-composed) full-bleed on top, fading
// into a deep leaf-green ground, sun-gold title. Render: bun cover-build.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/';
const b64 = p => readFileSync(p).toString('base64');
const font = (fam, file) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(A + 'fonts/' + file)}) format('woff2');font-display:block}`;
const hero = b64(R + 'cover/src_2.png'), logo = b64(A + 'brand/nerdlogic-profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${font('Anton', 'anton/anton-latin-400-normal.woff2')}${font('Inter', 'inter/inter-latin-800-normal.woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#0E2416;position:relative;font-family:Inter}
.hero{position:absolute;left:0;top:0;width:1080px;height:1920px;background:url(data:image/png;base64,${hero}) center 0/cover;filter:saturate(1.1) contrast(1.08)}
.fade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,36,22,.25) 0%,transparent 18%,transparent 52%,rgba(14,36,22,.92) 66%,#0E2416 76%)}
.tag{position:absolute;left:0;right:0;text-align:center;top:1150px;font:800 22px Inter;letter-spacing:.16em;color:#F3DDB0;opacity:.9}
.t1{position:absolute;left:0;right:0;top:1200px;text-align:center;font:400 230px/1 Anton;color:#FFD15C;letter-spacing:.01em;text-shadow:0 10px 0 #06140B,0 20px 50px rgba(0,0,0,.5)}
.t2{position:absolute;left:0;right:0;top:1440px;text-align:center;font:400 120px/1 Anton;color:#F3E9D6;letter-spacing:.04em}
.chip{position:absolute;right:160px;top:1665px;transform:translateY(-100%);width:120px;height:120px;border-radius:50%;
 border:6px solid #0E2416;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 3px #FFD15C}
</style></head><body><div class="hero"></div><div class="fade"></div>
<div class="tag">AI VIDEO · SCIENCE</div><div class="t1">CHEHRA</div><div class="t2">YAAD HAI!</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
