// probe: for every 2.5 s slot at three times, save the clean footage (overlays and captions hidden) and the bounding boxes of the visible overlay elements.
// usage: bun tools/face_overlay_probe.mjs <outdir>     then: python3 tools/face_overlay_check.py <outdir>
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import fs from 'node:fs';
const R = new URL('..', import.meta.url).pathname; const out = process.argv[2] || '/root/gm/fc'; fs.mkdirSync(out, { recursive: true });
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 90000 });
const res = [];
for (let i = 0; i < 24; i++) for (const dt of [.7, 1.5, 2.2]) {
  const t = i * 2.5 + dt; await pg.evaluate(t => window.__seek(t), t);
  const boxes = await pg.evaluate(() => [...document.querySelectorAll('#ov > *')].filter(e => getComputedStyle(e).display !== 'none' && +getComputedStyle(e).opacity > .3).map(e => { const r = e.getBoundingClientRect(); return { x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height), txt: (e.textContent || '').trim().slice(0, 28) }; }));
  await pg.evaluate(() => { document.getElementById('ov').style.visibility = 'hidden'; document.getElementById('cap').style.visibility = 'hidden'; });
  const f = `${out}/s${String(i).padStart(2, '0')}_${dt}.png`; await pg.screenshot({ path: f });
  await pg.evaluate(() => { document.getElementById('ov').style.visibility = ''; document.getElementById('cap').style.visibility = ''; });
  res.push({ slot: i, t, file: f, boxes });
}
fs.writeFileSync(out + '/probe.json', JSON.stringify(res)); await br.close(); console.log('probe', res.length);
