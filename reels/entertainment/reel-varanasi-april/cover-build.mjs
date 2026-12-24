import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname; const br = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400); await pg.screenshot({ path: R + 'cover.png' }); await br.close();
