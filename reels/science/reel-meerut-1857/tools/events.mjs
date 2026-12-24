import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs'; import { pathToFileURL } from 'node:url'; import fs from 'node:fs';
const R = new URL('..', import.meta.url).pathname;
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true);
const ev = await pg.evaluate(() => window.EV); fs.writeFileSync(R + 'audio/page-events.json', JSON.stringify(ev.map(e => [Math.round(e[0] * 1000) / 1000, e[1]]).sort((a, b) => a[0] - b[0]))); console.log(ev.length, 'events'); await br.close();
