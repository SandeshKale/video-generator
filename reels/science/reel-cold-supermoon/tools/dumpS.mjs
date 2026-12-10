// usage: bun tools/dumpS.mjs -> build/S.json (shot start times + clip shot list from the page)
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import path from 'node:path'; import fs from 'node:fs';
const root = path.resolve(import.meta.dirname, '..'); fs.mkdirSync(path.join(root,'build'),{recursive:true});
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto(pathToFileURL(path.join(root,'site/index.html')).href); await p.waitForFunction(()=>window.__ready===true,null,{timeout:30000});
const d=await p.evaluate(()=>({S:K.S,NS:K.NS,CLIPS:K.CLIPS})); fs.writeFileSync(path.join(root,'build/S.json'),JSON.stringify(d)); console.log(JSON.stringify(d)); await b.close();
