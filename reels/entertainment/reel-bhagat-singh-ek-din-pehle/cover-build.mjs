// Standalone cover (grid-first: key content y 420-1500, x 90-990; nothing in the play-icon corner or the view-badge corner). 3 words: "एक दिन पहले".  Run: bun cover-build.mjs
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const { chromium } = await import(process.env.PW || 'playwright');
const D = path.dirname(new URL(import.meta.url).pathname);
const srv = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.woff2') ? 'font/woff2' : f.endsWith('.jpg') ? 'image/jpeg' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); r.end(b); } }); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
const html = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Tr;font-display:block;src:url(cover-assets/tiro-devanagari-hindi-devanagari-400-normal.woff2);unicode-range:U+0900-097F}
@font-face{font-family:Tr;font-display:block;src:url(cover-assets/tiro-devanagari-hindi-latin-400-normal.woff2);unicode-range:U+0020-00FF}
@font-face{font-family:Nd;font-weight:700;font-display:block;src:url(cover-assets/noto-sans-devanagari-devanagari-700-normal.woff2)}
@font-face{font-family:Px;font-weight:600;font-display:block;src:url(cover-assets/ibm-plex-mono-latin-600-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#0B0A0C;font-family:Tr,Nd}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#6A3A1C 0%,#2A170C 42%,#0B0A0C 80%)}
.bars{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(0,0,0,.0) 0 118px,rgba(0,0,0,.55) 118px 150px)}
.sheet{position:absolute;width:400px;height:500px;background:#EADFC6;color:#1A130C;box-shadow:0 34px 70px rgba(0,0,0,.7);overflow:hidden}
.sheet:before{content:'';position:absolute;left:0;right:0;top:0;height:26px;background:repeating-linear-gradient(90deg,#17130F 0 18px,transparent 18px 34px)}
.sheet .t{position:absolute;top:60px;width:100%;text-align:center;font:600 28px/1 Px;letter-spacing:.12em;color:#6B5A3F}
.sheet .n{position:absolute;top:110px;width:100%;text-align:center;font:400 270px/1 Tr}
.sheet .b{position:absolute;top:410px;width:100%;text-align:center;font:700 40px/1 Nd;color:#6B5A3F}
.s1{left:90px;top:470px;transform:rotate(-5deg)}
.s2{left:560px;top:520px;transform:rotate(4deg);background:#E0482F;color:#FFF3E6}.s2 .t{color:#FFD9C7}.s2 .b{color:#FFE5D6}
.x{position:absolute;left:70px;top:690px;width:440px;height:14px;background:#E0482F;transform:rotate(-30deg);transform-origin:50% 50%;left:70px}
.tb{position:absolute;left:90px;top:1110px;width:900px;height:250px;background:#E0482F;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 50px rgba(0,0,0,.6)}
.tb div{font:400 168px/1.1 Tr;color:#FFF6E8;padding-bottom:12px}
.chip{position:absolute;left:806px;top:1400px;width:170px;height:170px;border-radius:50%;border:8px solid #B4F000;overflow:hidden;background:#0B0A0C;box-shadow:0 0 40px rgba(180,240,0,.35)}.chip img{width:100%;height:100%;object-fit:cover}
.fl{position:absolute;top:1440px;width:70px;height:90px}
</style><div class=bg></div><div class=bars></div>
<div class="sheet s1"><div class=t>तय · मार्च 1931</div><div class=n>24</div><div class=b>फाँसी की तारीख़</div></div>
<div class="sheet s2"><div class=t>हुआ · मार्च 1931</div><div class=n>23</div><div class=b>शाम को</div></div>
<div class=x></div>
<div class=tb><div>एक दिन पहले</div></div>
<svg class=fl style="left:100px" viewBox="0 0 120 140"><path d="M60 8 C84 44 98 66 98 94 C98 120 80 134 60 134 C40 134 22 120 22 94 C22 66 40 52 60 8 Z" fill="#F2B95A"/><path d="M60 60 C72 80 78 92 78 106 C78 120 70 128 60 128 C50 128 42 120 42 106 C42 92 50 80 60 60 Z" fill="#FFF0C8"/></svg>
<svg class=fl style="left:210px" viewBox="0 0 120 140"><path d="M60 8 C84 44 98 66 98 94 C98 120 80 134 60 134 C40 134 22 120 22 94 C22 66 40 52 60 8 Z" fill="#F2B95A"/><path d="M60 60 C72 80 78 92 78 106 C78 120 70 128 60 128 C50 128 42 120 42 106 C42 92 50 80 60 60 Z" fill="#FFF0C8"/></svg>
<svg class=fl style="left:320px" viewBox="0 0 120 140"><path d="M60 8 C84 44 98 66 98 94 C98 120 80 134 60 134 C40 134 22 120 22 94 C22 66 40 52 60 8 Z" fill="#F2B95A"/><path d="M60 60 C72 80 78 92 78 106 C78 120 70 128 60 128 C50 128 42 120 42 106 C42 92 50 80 60 60 Z" fill="#FFF0C8"/></svg>
<div class=chip><img src=cover-assets/nerdlogic-profile.jpg></div>`;
fs.writeFileSync(path.join(D, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(`http://127.0.0.1:${port}/cover.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(D, 'cover.png') }); await b.close(); srv.close(); console.log('cover.png');
