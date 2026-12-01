// Cover: grid-first (central 3:4 safe, key content y 420-1500). One army block (39 lakh, Adi Parva sum) next to the red toll column (166 crore, Stri Parva) to scale,
// over the AI army plate; title in Hindi, 5 tokens: "39 लाख या 166 करोड़?". Profile chip bottom-right inside the crop.
import { chromium } from 'playwright'; import fs from 'node:fs'; import { join, dirname } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)), A = join(D, '../../../assets'), b64 = p => fs.readFileSync(p).toString('base64');
const font = (fam, w, f, t) => `@font-face{font-family:${fam};font-weight:${w};src:url(data:font/${t};base64,${b64(f)});font-display:block}`;
const prof = 'data:image/jpeg;base64,' + b64(join(A, 'brand/nerdlogic-profile.jpg')), plain = 'data:image/jpeg;base64,' + b64(join(D, 'cover/plain.jpg')), army = 'data:image/png;base64,' + b64(join(D, 'cover/army_block.png'));
let col = ''; for (let i = 1; i < 35; i++) col += `<i style="bottom:${i * 34}px"></i>`;
const html = `<!doctype html><meta charset=utf-8><style>
${font('Yatra', 400, join(A, 'fonts/yatra-one/yatra-one-merged-400.ttf'), 'ttf')}${font('Mono', 700, join(A, 'fonts/ibm-plex-mono/ibm-plex-mono-latin-700-normal.woff2'), 'woff2')}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#0E0B08 url(${plain}) center/cover;position:relative}
body:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,11,8,.55),rgba(14,11,8,.25) 40%,rgba(14,11,8,.85) 75%)}
.blk{position:absolute;left:200px;top:1030px;width:150px;height:150px;background:#F1EADA url(${army}) center/cover;outline:6px solid #F1EADA}
.colm{position:absolute;left:600px;top:0;width:190px;height:1180px;background:#C8352A}.colm i{position:absolute;left:0;right:0;height:5px;background:#7A1F18}
.x{position:absolute;left:375px;top:1050px;font:400 104px Yatra;color:#F1EADA}
.t1{position:absolute;left:150px;top:1220px;font:400 150px/1.05 Yatra;color:#D9B26A;text-shadow:0 6px 18px rgba(0,0,0,.7)}
.t2{position:absolute;left:150px;top:1380px;font:400 120px/1.05 Yatra;color:#F1EADA;text-shadow:0 6px 18px rgba(0,0,0,.7)}
.tag{position:absolute;left:150px;top:440px;font:700 24px Mono;color:#F1EADA;letter-spacing:.08em;background:rgba(14,11,8,.7);padding:6px 12px}
.face{position:absolute;right:162px;top:1395px;width:120px;height:120px;border-radius:50%;border:6px solid #b4f000;box-shadow:0 0 0 6px #0E0B08;overflow:hidden}.face img{width:100%;height:100%;object-fit:cover}
</style><div class=tag>AI IMAGE</div><div class=colm>${col}</div><div class=blk></div><div class=x>×421</div>
<div class=t1>39 लाख या</div><div class=t2>166 करोड़?</div><div class=face><img src="${prof}"></div></html>`;
fs.writeFileSync(join(D, 'cover.html'), html);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + join(D, 'cover.html')); await p.waitForTimeout(800); await p.screenshot({ path: join(D, 'cover.png') }); await b.close(); console.log('cover ok');
