// bun tools/avatar-explainer/covers.mjs  -> cover.png per reel: the creator's exact photo (only scaled/cropped), at most 5 words
import { chromium } from 'playwright'; import fs from 'node:fs';
const root = new URL('../../', import.meta.url).pathname, covers = JSON.parse(fs.readFileSync(root + 'tools/avatar-explainer/covers.json'));
const b64 = f => fs.readFileSync(root + f).toString('base64');
const face = (w, u, range) => `@font-face{font-family:M;font-weight:800;src:url(data:font/woff2;base64,${b64(`assets/fonts/mukta/mukta-${u}-800-normal.woff2`)});unicode-range:${range}}`;
const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
for (const [slug, { cover: [a, b] }] of Object.entries(covers)) {
  await pg.setContent(`<style>${face(800, 'devanagari', 'U+0900-097F,U+20B9')}${face(800, 'latin', 'U+0000-00FF')}
  body{margin:0;width:1080px;height:1920px;background:radial-gradient(900px 800px at 50% 30%,#0b4a53,#06333A 75%);font-family:M;text-align:center;overflow:hidden;position:relative}
  div{position:absolute;left:0;width:1080px;line-height:1.25;font-weight:800}</style>
  <img src="data:image/jpeg;base64,${b64('assets/avatar/user_avatar.jpg')}" style="position:absolute;left:90px;top:860px;width:900px;border-radius:450px;border:12px solid #45F1C2">
  <div style="top:330px;font-size:170px;color:#f1f3f8">${a}</div><div style="top:560px;font-size:150px"><span style="background:#45F1C2;color:#06232a;padding:10px 40px;border-radius:30px">${b}</span></div>
  <div style="top:210px;font-size:44px;color:#cfeee4">nerdlogic.co</div>`);
  await pg.evaluate(() => document.fonts.ready); await pg.screenshot({ path: `${root}reels/tech/${slug}/cover.png` }); console.log('cover', slug);
}
await br.close();
