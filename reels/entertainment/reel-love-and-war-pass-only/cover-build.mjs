// Cover for reel-love-and-war. Run from this folder: bun cover-build.mjs  (needs Playwright's Chromium)
// cover-bg.jpg = a frame of shot22 (PASS clip) at 1.0 s (two generic pilots + performer, cabaret), made below with ffmpeg.
import { chromium } from 'playwright'; import { execFileSync } from 'node:child_process'; import { pathToFileURL, fileURLToPath } from 'node:url'; import path from 'node:path';
const R = path.dirname(fileURLToPath(import.meta.url));
execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', '1.0', '-i', R + '/clips/loveandwar-shot22.mp4', '-frames:v', '1', '-vf', 'scale=1080:1920:flags=lanczos', '-q:v', '2', R + '/cover-bg.jpg']);
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + '/cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
await pg.screenshot({ path: R + '/cover.png' }); await br.close(); console.log('cover.png');
