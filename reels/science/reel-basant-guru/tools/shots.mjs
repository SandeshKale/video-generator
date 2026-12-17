import { createRequire } from 'module'; import { pathToFileURL } from 'node:url'; const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = new URL('..', import.meta.url).pathname; const ts = process.argv.slice(2).map(Number);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('pageerror', e => console.log('PAGEERR', e.message));
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true);
for (const t of ts) { await pg.evaluate(t => window.__seek(t), t); await pg.screenshot({ path: `/tmp/claude-0/s/177663297010/scratchpad/ee/b_${t}.png` }); }
await br.close();
