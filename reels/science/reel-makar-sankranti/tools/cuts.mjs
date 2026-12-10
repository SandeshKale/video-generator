// writes audio/cuts.json = scene start times (except the first) from the page
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs';
const D = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + D + '/site/index.html'); await p.waitForFunction('window.__ready===true', null, { timeout: 60000 });
const c = await p.evaluate(() => window.__cuts()); await b.close();
const cuts = c.slice(1).map(x => +x.toFixed(3)); fs.writeFileSync(D + '/audio/cuts.json', JSON.stringify(cuts)); console.log(cuts.join(' '));
