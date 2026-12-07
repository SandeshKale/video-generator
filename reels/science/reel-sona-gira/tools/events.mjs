import { chromium } from 'playwright'; import path from 'path'; import fs from 'fs';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.resolve('site/index.html')); await p.waitForFunction(() => window.__ready === true);
const ev = await p.evaluate(() => window.EV); fs.writeFileSync('site/events.json', JSON.stringify(ev)); console.log(ev.length, 'events; misses', await p.evaluate(() => window.__ws.length)); await b.close();
