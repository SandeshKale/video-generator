// Purpose-built cover (not a frame of the reel): dedicated Blender still (ring + coins) + a 5-word title block, designed inside the 3:4 grid crop (y 240-1680).
// usage: bun cover-build.mjs   (needs cover/ring.png from `blender/film.py cover cover 1080 1920 48`)
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import fs from 'node:fs';
const R = new URL('.', import.meta.url).pathname;
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:RZ;src:url(site/fonts/rozha-one-devanagari-400-normal.woff2);unicode-range:U+0900-097F;font-display:block}
@font-face{font-family:MK;font-weight:800;src:url(site/fonts/mukta-devanagari-800-normal.woff2);unicode-range:U+0900-097F;font-display:block}
@font-face{font-family:MK;font-weight:800;src:url(site/fonts/mukta-latin-800-normal.woff2);unicode-range:U+0000-00FF;font-display:block}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#050d12;overflow:hidden}
#c{position:absolute;inset:0;background:#050d12 url(cover/ring.png) center/cover no-repeat}
#c:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,13,18,.55) 0%,rgba(5,13,18,0) 24%,rgba(5,13,18,0) 52%,rgba(5,13,18,.86) 70%,rgba(5,13,18,.97) 100%)}
.t1{position:absolute;left:90px;top:1040px;font:800 168px/1 MK,sans-serif;color:#F3EBD8;text-shadow:0 8px 30px rgba(0,0,0,.85);white-space:nowrap}
.t2{position:absolute;left:90px;top:1228px;font:800 168px/1.02 MK,sans-serif;color:#1a1204;background:linear-gradient(135deg,#FFD97A,#F2B33D);padding:6px 34px 20px 34px;white-space:nowrap;clip-path:polygon(0 0,100% 0,100% calc(100% - 22px),calc(100% - 22px) 100%,0 100%)}
.chip{position:absolute;left:836px;top:1500px;width:148px;height:148px;border-radius:50%;padding:6px;background:conic-gradient(#FFD97A,#F2B33D,#9c6a16,#FFD97A);box-shadow:0 0 30px rgba(242,179,61,.5)}
.chip img{width:100%;height:100%;border-radius:50%;display:block;object-fit:cover}
</style></head><body><div id="c"></div><div class="t1">आपका सोना:</div><div class="t2">तारों की राख?</div><div class="chip"><img src="site/nerdlogic-profile.jpg"></div></body></html>`;
fs.writeFileSync(R + 'cover/cover.html', html.replaceAll('url(site/', 'url(../site/').replaceAll('url(cover/', 'url(').replace('src="site/', 'src="../site/'));
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover/cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
