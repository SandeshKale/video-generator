// dump window.EV (sound events at the picture's cue times) -> audio/events.json
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import path from 'node:path'; import fs from 'node:fs';
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const p = await b.newPage();
await p.goto(pathToFileURL(path.resolve('site/index.html')).href); await p.waitForFunction(() => window.__ready === true);
const ev = await p.evaluate(() => window.EV.map(e => [Math.round(e[0] * 1000) / 1000, e[1]]));
fs.writeFileSync('audio/events.json', JSON.stringify(ev)); console.log(ev.length, 'events; miss', await p.evaluate(() => [...new Set(window.__miss)].join(',')));
await b.close();
