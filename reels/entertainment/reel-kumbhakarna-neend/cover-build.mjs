// Purpose-built cover: night-indigo ground with stars, the sleeping giant inside a full-moon window with a cyan rim,
// one short title. AI frame from the reel's own clip, re-composed. Render: bun cover-build.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/';
const b64 = p => readFileSync(p).toString('base64');
const font = (fam, file) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(A + 'fonts/' + file)}) format('woff2');font-display:block}`;
const hero = b64(R + 'cover/src_1.5.png'), logo = b64(A + 'brand/nerdlogic-profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${font('Anton', 'anton/anton-latin-400-normal.woff2')}${font('Inter', 'inter/inter-latin-800-normal.woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#141B3A;position:relative;font-family:Inter}
.grain{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 36%,#2B3C78 0%,#18214A 45%,#0B0F24 100%)}
.rays{position:absolute;inset:0;background-image:radial-gradient(2px 2px at 12% 18%,#cfe9ff,transparent),radial-gradient(2px 2px at 84% 12%,#cfe9ff,transparent),radial-gradient(3px 3px at 72% 28%,#fff,transparent),radial-gradient(2px 2px at 22% 64%,#cfe9ff,transparent),radial-gradient(2px 2px at 90% 58%,#cfe9ff,transparent),radial-gradient(3px 3px at 8% 40%,#fff,transparent),radial-gradient(2px 2px at 60% 8%,#fff,transparent)}
.arch{position:absolute;left:150px;top:300px;width:780px;height:780px;border-radius:50%;overflow:hidden;
 border:8px solid #4AD2F0;box-shadow:0 0 90px rgba(74,210,240,.55),0 30px 70px rgba(0,0,0,.6)}
.arch img{position:absolute;left:-330px;top:-540px;width:1080px;height:1920px;object-fit:cover;filter:saturate(1.08) contrast(1.06)}
.arch::after{content:'';position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,transparent 55%,rgba(8,10,30,.55))}
.tag{position:absolute;left:0;right:0;text-align:center;top:1110px;font:800 22px Inter;letter-spacing:.16em;color:#CFE9FF;opacity:.85}
.t1{position:absolute;left:0;right:0;top:1180px;text-align:center;font:400 120px Anton;letter-spacing:.02em;color:#4AD2F0}
.t2{position:absolute;left:0;right:0;top:1310px;text-align:center;font:400 220px/1 Anton;letter-spacing:-.01em;color:#F1F3F8;
 text-shadow:0 10px 0 #0B0F24,0 18px 40px rgba(0,0,0,.5)}
.badge{position:absolute;left:150px;top:420px;transform:translateY(-100%);margin-top:-16px}
.chip{position:absolute;right:160px;top:1665px;transform:translateY(-100%);width:120px;height:120px;border-radius:50%;
 border:6px solid #0B0F24;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 3px #4AD2F0}
</style></head><body><div class="grain"></div><div class="rays"></div>
<div class="arch"><img src="data:image/png;base64,${hero}"></div>
<div class="tag">AI VIDEO · RAMAYANA</div>
<div class="t1">6 MAHINE KI</div><div class="t2">NEEND</div>
<div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
