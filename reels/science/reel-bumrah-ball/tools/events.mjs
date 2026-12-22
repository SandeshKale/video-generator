// dump the page's shot (cut) times -> audio/shots.json (the mix places a tap on every cut)
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.resolve('site/index.html')); await p.waitForFunction(() => window.__ready === true);
const s = await p.evaluate(() => window.__shots()); fs.writeFileSync('audio/shots.json', JSON.stringify(s)); console.log(s.length, 'shots'); await b.close();
