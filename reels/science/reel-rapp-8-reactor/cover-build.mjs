// bun cover-build.mjs -> cover.png (1080x1920, static)
import { chromium } from 'playwright'; import path from 'node:path';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.resolve('cover.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: 'cover.png' }); await b.close(); console.log('cover.png');
