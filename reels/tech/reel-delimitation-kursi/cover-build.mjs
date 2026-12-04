// Cover: the 36-tile chair board (Blender mockup render, no text) full-bleed, graphite fade, Anton title. Render: bun cover-build.mjs
import { chromium } from 'playwright';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, A = R + '../../../assets/';
const b64 = p => readFileSync(p).toString('base64');
const font = (fam, file) => `@font-face{font-family:'${fam}';src:url(data:font/woff2;base64,${b64(A + 'fonts/' + file)}) format('woff2');font-display:block}`;
const hero = b64(R + 'cover/board.png'), logo = b64(A + 'brand/nerdlogic-profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
${font('Anton', 'anton/anton-latin-400-normal.woff2')}${font('Inter', 'inter/inter-latin-800-normal.woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#1d1a18;position:relative;font-family:Inter}
  .hero{position:absolute;left:0;top:690px;width:1080px;height:1080px;background:url(data:image/png;base64,${hero}) center/cover}) center/cover;transform:translateY(-300px)}
.veil{position:absolute;left:0;right:0;top:690px;height:1080px;background:linear-gradient(180deg,#1d1a18 0%,rgba(29,26,24,0) 14%,rgba(29,26,24,0) 86%,#1d1a18 100%)}
.t1{position:absolute;left:0;right:0;top:250px;text-align:center;font:400 150px/1 Anton;color:#F1E6D3;text-shadow:0 6px 0 #0b0a09}
.t2{position:absolute;left:0;right:0;top:400px;text-align:center;font:400 200px/1 Anton;color:#E8591A;text-shadow:0 8px 0 #0b0a09}
.tag{position:absolute;left:0;right:0;top:612px;text-align:center;font:800 30px Inter;letter-spacing:.16em;color:#F1E6D3}
.chip{position:absolute;left:480px;top:1590px;width:120px;height:120px;border-radius:50%;border:6px solid #1d1a18;background:url(data:image/jpeg;base64,${logo}) center/cover;box-shadow:0 0 0 3px #E8591A}) center/cover;box-shadow:0 0 0 3px #E8591A}
</style></head><body><div class="hero"></div><div class="veil"></div>
<div class="t1">KAM BACHCHE</div><div class="t2">KAM KURSI?</div><div class="tag">543 to 824 SEATS · DELIMITATION</div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
