// bun cover-build.mjs -> cover.png (1080x1920); the 3:4 grid crop is y 240-1680
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname;
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready); await new Promise(r => setTimeout(r, 600));
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
