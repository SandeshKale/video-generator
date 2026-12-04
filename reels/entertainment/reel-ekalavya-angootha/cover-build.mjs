// Purpose-built cover: saffron ground (the reel's robe/caption accent), the guru's raised palm between the two faces
// inside a temple-arch window (AI frame from the reel's own clip, re-composed), one 3-word title. Render: bun cover-build.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/';
const b64 = p => readFileSync(p).toString('base64');
const font = (fam, file) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(A + 'fonts/' + file)}) format('woff2');font-display:block}`;
const hero = b64(R + 'cover/src_41.5.png'), logo = b64(A + 'brand/nerdlogic-profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${font('Anton', 'anton/anton-latin-400-normal.woff2')}${font('Inter', 'inter/inter-latin-800-normal.woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#E9952C;position:relative;font-family:Inter}
.grain{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#F6B451 0%,#E9952C 45%,#B8641A 100%)}
.rays{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 46%,rgba(255,236,190,.10) 0 4deg,transparent 4deg 12deg);mask:radial-gradient(circle at 50% 46%,#000 0 30%,transparent 70%)}
.arch{position:absolute;left:150px;top:300px;width:780px;height:880px;border-radius:390px 390px 26px 26px;overflow:hidden;
 border:10px solid #2A140A;box-shadow:0 30px 70px rgba(60,20,0,.55),0 0 0 4px #F6C46B inset}
.arch img{position:absolute;left:-150px;top:-360px;width:1080px;height:1920px;object-fit:cover;filter:saturate(1.08) contrast(1.06)}
.arch::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent 60%,rgba(20,8,2,.55))}
.tag{position:absolute;left:186px;top:1120px;font:800 22px Inter;letter-spacing:.16em;color:#F3E6CF;opacity:.85}
.t1{position:absolute;left:0;right:0;top:1200px;text-align:center;font:400 92px Anton;letter-spacing:.02em;color:#2A140A}
.t2{position:absolute;left:0;right:0;top:1290px;text-align:center;font:400 236px/1 Anton;letter-spacing:-.01em;color:#F7EEDD;
 text-shadow:0 10px 0 #2A140A,0 18px 40px rgba(40,10,0,.45)}
.badge{position:absolute;left:150px;top:420px;transform:translateY(-100%);margin-top:-16px}
.chip{position:absolute;right:160px;top:1665px;transform:translateY(-100%);width:120px;height:120px;border-radius:50%;
 border:6px solid #2A140A;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 3px #F6C46B}
</style></head><body><div class="grain"></div><div class="rays"></div>
<div class="arch"><img src="data:image/png;base64,${hero}"></div>
<div class="tag">AI VIDEO · MAHABHARAT</div>
<div class="t1">GURU NE MAANGA</div><div class="t2">ANGOOTHA</div>
<div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
