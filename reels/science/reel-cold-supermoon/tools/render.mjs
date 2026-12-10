// usage: bun tools/render.mjs A B out.mp4  -> frames [A,B) of the 60 s film: overlay page (transparent PNG) over build/base.mp4, x264 CRF 18, 1080x1920@30
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import path from 'node:path'; import { spawn } from 'node:child_process';
const root = path.resolve(import.meta.dirname, '..'); const A = +process.argv[2], B = +process.argv[3], out = process.argv[4];
const ff = spawn('ffmpeg', ['-v','error','-y','-i',path.join(root,'build/base.mp4'),'-reinit_filter','0','-f','image2pipe','-framerate','30','-c:v','png','-i','-',
  '-filter_complex',`[0:v]trim=start_frame=${A}:end_frame=${B},setpts=PTS-STARTPTS[b];[1:v]setpts=PTS-STARTPTS[o];[b][o]overlay=shortest=1,format=yuv420p`,
  '-r','30','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
const br = await chromium.launch(); const p = await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.log('PAGEERR',e.message);process.exit(2)});
await p.goto(pathToFileURL(path.join(root,'site/index.html')).href); await p.waitForFunction(()=>window.__ready===true,null,{timeout:60000});
const t0=Date.now();
for (let i=A;i<B;i++){ await p.evaluate(t=>window.__seek(t), i/30); const buf=await p.screenshot({omitBackground:true,type:'png'}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); if((i-A)%60===0) console.log('frame',i,((Date.now()-t0)/1000).toFixed(0)+'s'); }
ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await br.close(); console.log('done',out);
