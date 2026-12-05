// Render the deterministic overlay layer (site/index.html) to a transparent PNG sequence at 30 fps.
// usage: bun tools/overlay.mjs <outdir> [fps=30] [start=0] [end=dur]
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const [out, fpsA, sA, eA] = process.argv.slice(2);
const fps = +(fpsA || 30);
fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.resolve('site/index.html')).href);
await p.waitForFunction(() => window.__ready === true);
const dur = await p.evaluate(() => window.__reelDurationSec);
const n = Math.round(dur * fps), i0 = Math.round((+(sA || 0)) * fps), i1 = eA ? Math.round(+eA * fps) : n;
for (let i = i0; i < i1; i++) {
  const f = `${out}/${String(i).padStart(5, '0')}.png`;
  if (fs.existsSync(f)) continue;
  await p.evaluate(t => window.__seek(t), i / fps);
  await p.screenshot({ path: f, omitBackground: true });
}
console.log('miss', await p.evaluate(() => [...new Set(window.__miss)].join(',')));
await b.close();
