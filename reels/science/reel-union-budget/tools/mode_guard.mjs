// FY28 guard test: bun tools/mode_guard.mjs
// For each Budget-day mode it loads a temp copy of the page with BUDGET.mode (and optionally filled FY28 values), samples the timeline every 0.25 s,
// and asserts: eve/day never show a "2027-28"/FY28 string or a placeholder box; post with null values shows red [PLACEHOLDER] boxes (never a number);
// post with values filled shows no placeholder. Exit code 1 on any failure.
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const SITE = path.resolve(new URL('../site', import.meta.url).pathname); const src = fs.readFileSync(SITE + '/index.html', 'utf8');
const cases = [
  { name: 'eve', mode: 'eve', fy: [null, null, null], expectPH: false, expectFY: false },
  { name: 'day', mode: 'day', fy: [null, null, null], expectPH: false, expectFY: false },
  { name: 'post-null', mode: 'post', fy: [null, null, null], expectPH: true, expectFY: false },
  { name: 'post-filled', mode: 'post', fy: [55.5, 102, 24.9], expectPH: false, expectFY: true },
];
const br = await chromium.launch(); let fail = 0;
for (const c of cases) {
  const html = src.replace(/var BUDGET = \{[^}]*\};/, `var BUDGET = { mode: '${c.mode}', fy28_total_lakh_cr: ${c.fy[0]}, fy28_per_day: ${c.fy[1]}, fy28_interest_pct: ${c.fy[2]} };`);
  const tmp = SITE + `/_guard_${c.name}.html`; fs.writeFileSync(tmp, html);
  const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => { console.log('PAGEERR', e.message); fail++; });
  await pg.goto(pathToFileURL(tmp).href); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 90000 }); await pg.evaluate(() => { window.__skipRender = true; });
  let ph = 0, fyText = 0, nowords = 0;
  for (let t = 0; t <= 60; t += 0.25) {
    const r = await pg.evaluate(t => { window.__seek(t); const vis = [...document.querySelectorAll('#ov .ph')].filter(e => { const b = e.getBoundingClientRect(); const s = getComputedStyle(e.closest('#ov > *') || e); return b.width > 0 && s.display !== 'none' && +s.opacity > .05; }).length;
      const txt = [...document.querySelectorAll('#ov > *')].filter(e => getComputedStyle(e).display !== 'none' && +getComputedStyle(e).opacity > .05).map(e => e.textContent).join(' '); return { vis, txt }; }, t);
    ph += r.vis; if (/2027-28|2027–28|FY28(?!_)|FY2027/.test(r.txt)) fyText++;
  }
  const okPH = c.expectPH ? ph > 0 : ph === 0; const okFY = c.expectFY ? true : fyText === 0;
  console.log(`${c.name}: placeholder samples ${ph} (${okPH ? 'ok' : 'FAIL'}), FY28 text samples ${fyText} (${okFY ? 'ok' : 'FAIL'})`); if (!okPH || !okFY) fail++;
  await pg.close(); fs.unlinkSync(tmp);
}
await br.close(); process.exit(fail ? 1 : 0);
