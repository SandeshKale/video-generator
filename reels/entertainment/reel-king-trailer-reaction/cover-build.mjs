// Cover: standalone composition (not a video frame). bun cover-build.mjs -> cover.html + cover.png (1080x1920; grid crop = y 240-1680)
// "Ember Rose": a giant flat crown (the title's king), a 24 DEC ticket stub, 5-word title, creator chip bottom-right (clear of the view badge).
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const here = import.meta.dirname; const F = '../../../assets/fonts';
const prof = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(here, '../../../assets/brand/nerdlogic-profile.jpg')).toString('base64');
const ff = (fam, w, file) => `@font-face{font-family:'${fam}';font-weight:${w};src:url('${F}/${file}') format('woff2');font-display:block}`;
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
${ff('Anton',400,'anton/anton-latin-400-normal.woff2')}${ff('Bebas',400,'bebas-neue/bebas-neue-latin-400-normal.woff2')}
html,body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:#e5254d;font-family:Anton,sans-serif}
.ray{position:absolute;left:540px;top:760px;width:2800px;height:2800px;margin:-1400px 0 0 -1400px;background:repeating-conic-gradient(from 0deg,rgba(255,91,31,.55) 0 7.5deg,rgba(229,37,77,0) 7.5deg 15deg)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(13,10,11,0) 40%,rgba(13,10,11,.55) 100%)}
.tk{position:absolute;left:90px;top:262px;width:250px;height:120px;border-radius:14px;background:#0d0a0b;border:6px solid #f4ecdc;transform:rotate(7deg);display:flex;align-items:center;justify-content:center;font:400 84px Bebas;color:#ff5b1f;letter-spacing:3px}
svg{position:absolute;left:140px;top:330px;width:800px;height:620px;filter:drop-shadow(0 18px 0 #0d0a0b)}
.t1{position:absolute;left:0;right:0;top:1030px;text-align:center;font:400 244px/0.96 Anton;color:#f4ecdc;letter-spacing:-2px;text-shadow:10px 10px 0 #0d0a0b}
.t2{position:absolute;left:0;right:0;top:1270px;text-align:center;font:400 112px/1 Anton;color:#0d0a0b;white-space:nowrap}
.t2 b{background:#0d0a0b;color:#ff5b1f;padding:0 26px;display:inline-block;border-radius:14px;font-weight:400}
.chip{position:absolute;left:780px;top:1430px;width:160px;height:160px;border-radius:50%;border:10px solid #b4f000;outline:7px solid #0d0a0b;background:url(${prof}) center/cover}
</style></head><body><div id="c"><div class="ray"></div><div class="vig"></div>
<div class="tk">24 DEC</div>
<svg viewBox="-40 -20 880 660"><path d="M60 520 L10 150 L210 310 L400 40 L590 310 L790 150 L740 520 Z" fill="#f4ecdc"/><path d="M60 520 L10 150 L210 310 L400 40 L590 310 L790 150 L740 520 Z" fill="none" stroke="#0d0a0b" stroke-width="16" stroke-linejoin="round"/><rect x="60" y="500" width="680" height="84" rx="14" fill="#ff5b1f" stroke="#0d0a0b" stroke-width="16"/><circle cx="400" cy="46" r="34" fill="#e5254d" stroke="#0d0a0b" stroke-width="14"/><circle cx="10" cy="150" r="28" fill="#e5254d" stroke="#0d0a0b" stroke-width="14"/><circle cx="790" cy="150" r="28" fill="#e5254d" stroke="#0d0a0b" stroke-width="14"/><circle cx="250" cy="540" r="14" fill="#0d0a0b"/><circle cx="400" cy="540" r="14" fill="#0d0a0b"/><circle cx="550" cy="540" r="14" fill="#0d0a0b"/></svg>
<div class="t1">KING</div><div class="t2">TRAILER: <b>HIT</b> OR MISS?</div>
<div class="chip"></div></div></body></html>`;
fs.writeFileSync(path.join(here, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.join(here, 'cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(here, 'cover.png') }); await b.close(); console.log('cover.png');
