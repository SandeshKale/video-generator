// Cover: diagonal split, Doom side (green) vs sandworm side (amber), DUNESDAY title, dates. Hero images are AI-clip frames used as art inside a designed layout. bun cover-build.mjs -> cover.png (+ cover.jpg)
import { chromium } from 'playwright'; import { readFileSync, writeFileSync } from 'node:fs'; import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, F = R + 'site/fonts/', b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(F + file)}) format('woff2');unicode-range:${ur};font-display:block}`;
const DV = 'U+0900-097F,U+200C-200D', LT = 'U+0000-00FF,U+2013-2014,U+2192';
const doom = b64(R + 'cover-src/doom.png'), worm = b64(R + 'cover-src/worm.png'), logo = b64(R + 'site/profile.jpg');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Barlow', 800, 'barlow-condensed-latin-800-normal.woff2', LT)}${ff('Yatra', 400, 'yatra-one-devanagari-400-normal.woff2', DV)}${ff('Yatra', 400, 'yatra-one-latin-400-normal.woff2', LT)}${ff('JB', 700, 'jetbrains-mono-latin-700-normal.woff2', LT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#0A0D12;position:relative}
.h{position:absolute;top:0;height:1920px}
.l{left:0;width:1080px;background:url(data:image/png;base64,${doom}) 38% 50%/cover;clip-path:polygon(0 0,640px 0,440px 1920px,0 1920px);filter:saturate(1.1) contrast(1.05)}
.r{left:0;width:1080px;background:url(data:image/png;base64,${worm}) 50% 50%/cover;clip-path:polygon(660px 0,1080px 0,1080px 1920px,460px 1920px)}
.tl{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,13,18,.55),rgba(10,13,18,0) 30%,rgba(10,13,18,0) 62%,rgba(10,13,18,.85));}
.blade{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(90deg,transparent 0,transparent 0);}
.title{position:absolute;left:0;right:0;top:560px;text-align:center;font:800 232px/0.9 Barlow;color:#F4F1E8;letter-spacing:.01em;text-shadow:0 8px 40px rgba(0,0,0,.6)}
.sub{position:absolute;left:0;right:0;top:810px;text-align:center;font:400 82px/1.2 Yatra;color:#F4F1E8}
.sub b{font-weight:400;display:inline-block;background:#2FD27A;color:#0A0D12;padding:12px 18px 0;margin:0 6px}
.d1,.d2{position:absolute;top:1360px;font:800 84px/1 Barlow;padding:16px 28px 10px;color:#0A0D12}
.d1{left:150px;background:#2FD27A}.d2{right:150px;background:#F0A23B}
.chip{position:absolute;left:150px;top:1530px;display:flex;align-items:center;gap:20px;font:800 64px Barlow;color:#F4F1E8;background:rgba(10,13,18,.9);padding:12px 26px 12px 12px}.chip i{width:92px;height:92px;border-radius:50%;border:5px solid #B4F000;background:url(data:image/jpeg;base64,${logo}) center/cover;display:block}
.ai{position:absolute;right:150px;top:1540px;font:700 24px JB;color:#EEF2F6;border:2px solid #9AA7B4;padding:8px 12px;background:rgba(10,13,18,.9)}
</style></head><body><div class="h l"></div><div class="h r"></div><div class="tl"></div>
<div class="title">DUNESDAY</div><div class="sub">पहले <b>कौन</b> सी?</div>
<div class="d1">17 DEC</div><div class="d2">18 DEC</div>
<div class="chip"><i></i>nerdlogic.co</div><div class="ai">AI ART · फ़िल्म से नहीं</div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
