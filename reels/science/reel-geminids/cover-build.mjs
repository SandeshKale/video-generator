import { chromium } from 'playwright'; import path from 'node:path';
const R = path.dirname(new URL(import.meta.url).pathname);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + R + '/cover.html'); await p.evaluate(async () => { await document.fonts.load('800 40px Mukta', 'तारे'); await document.fonts.load('800 40px Num', '150'); await document.fonts.ready; });
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
