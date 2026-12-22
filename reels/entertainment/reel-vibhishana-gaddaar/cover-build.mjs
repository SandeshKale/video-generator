// Purpose-built cover: ember-red ground, the crowning (Ram holds the crown over the kneeling Vibhishana) as a tall
// full-bleed plate cut on a slant, gold 3-word question. AI frame from the reel's own clip, re-composed. Render: bun cover-build.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/';
const b64 = p => readFileSync(p).toString('base64');
const font = (fam, file) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(A + 'fonts/' + file)}) format('woff2');font-display:block}`;
const hero = b64(R + 'cover/src_40.5.png'), logo = b64(A + 'brand/nerdlogic-profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${font('Anton', 'anton/anton-latin-400-normal.woff2')}${font('Inter', 'inter/inter-latin-800-normal.woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#D9432A;position:relative;font-family:Inter}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 80%,#F0683E 0%,#D9432A 40%,#8E1F14 100%)}
.plate{position:absolute;left:0;top:0;width:1080px;height:1230px;overflow:hidden;clip-path:polygon(0 0,100% 0,100% 88%,0 100%)}
.plate img{position:absolute;left:-40px;top:-170px;width:1160px;height:2062px;object-fit:cover;filter:saturate(1.1) contrast(1.08)}
.plate::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,4,2,.35) 0%,transparent 22%,transparent 70%,rgba(60,8,4,.55) 100%)}
.edge{position:absolute;left:0;top:0;width:1080px;height:1236px;clip-path:polygon(0 100%,100% 87.4%,100% 88.4%,0 101%);background:#F4C25B}
.tag{position:absolute;left:150px;top:300px;font:800 22px Inter;letter-spacing:.16em;color:#F6EBD9;text-shadow:0 2px 8px rgba(0,0,0,.7)}
.t1{position:absolute;left:0;right:0;top:1190px;text-align:center;font:400 150px/1 Anton;color:#2B0A05;letter-spacing:.01em}
.t2{position:absolute;left:0;right:0;top:1330px;text-align:center;font:400 220px/1 Anton;color:#F7D26A;letter-spacing:.01em;
 text-shadow:0 10px 0 #4A0E07,0 20px 44px rgba(40,5,0,.5)}
.chip{position:absolute;right:160px;top:1665px;transform:translateY(-100%);width:120px;height:120px;border-radius:50%;
 border:6px solid #2B0A05;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 3px #F4C25B}
</style></head><body><div class="glow"></div><div class="plate"><img src="data:image/png;base64,${hero}"></div><div class="edge"></div>
<div class="tag">AI VIDEO · RAMAYANA</div>
<div class="t1">GADDAAR KO</div><div class="t2">TAAJ?</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
