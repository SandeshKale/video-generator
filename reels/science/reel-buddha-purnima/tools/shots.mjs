import { chromium } from '/opt/node-tools/node_modules/playwright/index.mjs'; import { pathToFileURL } from 'node:url';
const R = new URL('..', import.meta.url).pathname, OUT = process.env.OUT || '/tmp/claude-0/s/177663297010/scratchpad/bp/shots/';
import fs from 'node:fs'; fs.mkdirSync(OUT, { recursive: true });
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('pageerror', e => console.log('PAGEERROR', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
console.log('miss', JSON.stringify(await pg.evaluate(() => window.__miss)));
for (const t of process.argv.slice(2).map(Number)) { await pg.evaluate(t => window.__seek(t), t); await pg.screenshot({ path: OUT + 't' + t.toFixed(1) + '.png' }); }
await br.close();
