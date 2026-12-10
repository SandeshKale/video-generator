// cover for reel-quadrantids: bright ice ground (pops on a dark grid), giant "80", ember meteor, 3 words, creator chip. Static composition, rendered once.
import { writeFileSync, readFileSync } from 'node:fs'; import { chromium } from 'playwright'; import { dirname, join } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)); const F = '../../../assets/fonts';
const b64 = p => readFileSync(join(D, p)).toString('base64');
const prof = b64('site/profile_creator.jpg');
let stars = ''; let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 90; i++) { const x = rnd() * 1080, y = rnd() * 1920, r = .8 + rnd() * 2.2; stars += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r.toFixed(1)}" fill="#fff" opacity="${(.25 + rnd() * .5).toFixed(2)}"/>`; }
const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Anton;src:url('${F}/anton/anton-latin-400-normal.woff2');font-display:block}
@font-face{font-family:Rozha;src:url('${F}/rozha-one/rozha-one-devanagari-400-normal.woff2');unicode-range:U+0900-097F;font-display:block}
@font-face{font-family:Rozha;src:url('${F}/rozha-one/rozha-one-latin-400-normal.woff2');unicode-range:U+0000-00FF;font-display:block}
@font-face{font-family:Plex;src:url('${F}/ibm-plex-mono/ibm-plex-mono-latin-600-normal.woff2');font-display:block}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#a6e9ff 0%,#5fb8ff 46%,#2f6fe4 100%);position:relative}
svg.st{position:absolute;inset:0}
.n80{position:absolute;left:30px;top:330px;font:400 760px/0.9 Anton;color:#050914;letter-spacing:-14px;text-shadow:14px 14px 0 rgba(255,255,255,.35)}
.tt{position:absolute;left:110px;top:1150px;padding:18px 40px 26px;background:#050914;transform:rotate(-2deg);box-shadow:14px 14px 0 #ff8a3d}
.tt b{display:block;font:400 168px/1.1 Rozha;color:#e8f0ff}
.dt{position:absolute;left:112px;top:1062px;font:600 46px Plex;letter-spacing:.12em;color:#050914}
.chip{position:absolute;right:120px;top:1420px;width:190px;height:190px;border-radius:50%;border:8px solid #050914;box-shadow:0 0 0 6px #ff8a3d;background:url(data:image/jpeg;base64,${prof}) center/cover}
</style>
<svg class="st" width="1080" height="1920" style="z-index:0">${stars}</svg><svg class="st" width="1080" height="1920" style="z-index:5">
<defs><linearGradient id="m" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#ffb26a"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>
<g transform="rotate(24 540 560)"><rect x="-200" y="520" width="1200" height="56" rx="28" fill="url(#m)" opacity=".98"/><rect x="-200" y="538" width="1200" height="20" rx="10" fill="#ff8a3d" opacity=".5"/><circle cx="960" cy="548" r="46" fill="#fff"/><circle cx="960" cy="548" r="92" fill="#fff" opacity=".35"/></g>
<div class="n80">80</div><div class="dt">4 JAN · 2027</div><div class="tt"><b>टूटते तारे</b></div><div class="chip"></div>`;
writeFileSync(join(D, 'cover.html'), html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto('file://' + join(D, 'cover.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
await pg.screenshot({ path: join(D, 'cover.png') }); await br.close(); console.log('cover.png');
