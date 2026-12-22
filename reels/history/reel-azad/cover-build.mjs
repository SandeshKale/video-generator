// Cover: 3-panel stack (tricolour / courtroom / diya, AI-video frames used as art), title "मेरा नाम आज़ाद". 3 words.
import { chromium } from 'playwright'; import { readFileSync, writeFileSync } from 'node:fs';
const R = new URL('.', import.meta.url).pathname, F = R + 'site/fonts/', b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(F + file)}) format('woff2');unicode-range:${ur}}`;
const DV = 'U+0900-097F,U+200C-200D', LT = 'U+0000-00FF,U+2013-2014,U+2192';
const flag = b64(R + 'cover-src/flag.png'), court = b64(R + 'cover-src/court.png'), diya = b64(R + 'cover-src/diya.png'), logo = b64(R + 'site/profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Yatra', 400, 'yatra-one-devanagari-400-normal.woff2', DV)}${ff('Mukta', 800, 'mukta-devanagari-800-normal.woff2', DV)}${ff('Mukta', 800, 'mukta-latin-800-normal.woff2', LT)}${ff('JB', 700, 'jetbrains-mono-latin-700-normal.woff2', LT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#07090d;position:relative}
.p{position:absolute;left:0;width:1080px;height:640px;background-size:cover;background-position:50% 50%}
.p1{top:0;background-image:url(data:image/png;base64,${flag})}.p2{top:640px;background-image:url(data:image/png;base64,${court})}.p3{top:1280px;background-image:url(data:image/png;base64,${diya})}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,13,.5),rgba(7,9,13,.1) 30%,rgba(7,9,13,.55) 62%,rgba(7,9,13,.85))}
.t1{position:absolute;left:0;right:0;top:640px;text-align:center;font:400 130px/1.1 Yatra;color:#F3EEE2;text-shadow:0 6px 30px rgba(0,0,0,.7)}
.t2{position:absolute;left:0;right:0;top:810px;text-align:center}.t2 span{display:inline-block;font:400 280px/1.15 Yatra;background:#F59A23;color:#07090d;padding:0 40px}
.chip{position:absolute;left:150px;top:1480px;background:rgba(7,9,13,.85);padding:14px 30px 14px 14px;display:flex;align-items:center;gap:22px;font:800 52px/1 Mukta;color:#F3EEE2}.chip img{width:96px;height:96px;border-radius:50%;border:5px solid #B4F000}
.ai{position:absolute;left:150px;top:150px;font:700 24px/1 JB;color:#F3EEE2;border:2px solid rgba(243,238,226,.7);padding:10px 14px;background:rgba(7,9,13,.55)}
</style></head><body><div class="p p1"></div><div class="p p2"></div><div class="p p3"></div><div class="sh"></div>
<div class="ai">AI ART · प्रतीकात्मक</div><div class="t1">मेरा नाम</div><div class="t2"><span>आज़ाद</span></div>
<div class="chip"><img src="data:image/jpeg;base64,${logo}">nerdlogic.co</div></body></html>`;
writeFileSync(R + 'cover.html', html);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await pg.setContent(html); await pg.waitForTimeout(500); await pg.screenshot({ path: R + 'cover.png' }); await b.close(); console.log('cover');
