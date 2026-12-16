// Second, DOM-independent safe-zone check: screenshot each sampled time with and without the overlay layers (#ov, #cap, #sv) and
// report where overlay pixels actually are (bounding box of pixels that differ). Flags: top < 140, right > 918, left < 146, bottom > 1536.
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import { spawnSync } from 'node:child_process'; import fs from 'node:fs';
const R = new URL('..', import.meta.url).pathname; const STEP = Number(process.argv[2] || 0.5);
const br = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true);
fs.mkdirSync('/tmp/art_hc/px', { recursive: true }); const rows = [];
for (let t = 0; t < 60; t += STEP) {
  await pg.evaluate(async t => { document.getElementById('ov').style.visibility = 'visible'; document.getElementById('cap').style.visibility = 'visible'; document.getElementById('sv').style.visibility = 'visible'; await window.__seek(t); }, t);
  await pg.screenshot({ path: '/tmp/art_hc/px/a.png' });
  await pg.evaluate(() => { document.getElementById('ov').style.visibility = 'hidden'; document.getElementById('cap').style.visibility = 'hidden'; document.getElementById('sv').style.visibility = 'hidden'; });
  await pg.screenshot({ path: '/tmp/art_hc/px/b.png' });
  const o = spawnSync('python3', ['-c', `
import sys; from PIL import Image, ImageChops
a=Image.open('/tmp/art_hc/px/a.png').convert('RGB'); b=Image.open('/tmp/art_hc/px/b.png').convert('RGB')
d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>48 else 0)
bb=d.getbbox(); 
# first row/col with >= 6 differing pixels (ignore single stray pixels)
import numpy as np; m=np.array(d)>0; rs=np.where(m.sum(1)>=6)[0]; cs=np.where(m.sum(0)>=6)[0]
print(rs.min() if len(rs) else -1, rs.max() if len(rs) else -1, cs.min() if len(cs) else -1, cs.max() if len(cs) else -1)`], { encoding: 'utf8' }).stdout.trim().split(' ').map(Number);
  rows.push([t, ...o]);
}
const bad = rows.filter(r => r[1] >= 0 && (r[1] < 140 || r[2] > 1536 || r[3] < 146 || r[4] > 918));
console.log('samples', rows.length, 'min top y', Math.min(...rows.filter(r => r[1] >= 0).map(r => r[1])), 'max bottom y', Math.max(...rows.map(r => r[2])), 'min left x', Math.min(...rows.filter(r => r[3] >= 0).map(r => r[3])), 'max right x', Math.max(...rows.map(r => r[4])));
bad.slice(0, 40).forEach(r => console.log('OUTSIDE', 't=' + r[0], 'top', r[1], 'bottom', r[2], 'left', r[3], 'right', r[4]));
console.log('flagged samples:', bad.length);
await br.close();
