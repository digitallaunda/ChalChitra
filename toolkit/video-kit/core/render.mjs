// Render one film: HTML timeline -> mp4.   node render.mjs <out.mp4> [stills]     env: DUR, HTML, TIMES (stills), SEG (seconds per segment, default 5), FRESH=1
// The film is rendered in segments kept in out/.seg/<name>/. A crash (Chrome "Target closed", "detached Frame") restarts only the
// current segment, up to 3 times, and a re-run after any stop resumes from the finished segments. Segments are thrown away when
// the film's HTML, the IP style files or the duration change. One render at a time on this Mac.
import puppeteer from 'puppeteer-core';
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto';
const [,, out='ad.mp4', mode='full'] = process.argv;
const FPS=30, T=+(process.env.DUR||20), HTML=process.env.HTML||'ad.html', SEG=+(process.env.SEG||5);
const launch = async () => { const browser = await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless:'new', args:['--allow-file-access-from-files','--force-device-scale-factor=1','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const page = await browser.newPage(); await page.setViewport({width:1080,height:1920,deviceScaleFactor:1});
  await page.goto('file://'+process.cwd()+'/'+HTML,{waitUntil:'networkidle0'}); await page.evaluate(()=>window.__ready); return {browser,page}; };
if (mode.startsWith('stills')) { const {browser,page} = await launch();
  for (const t of (process.env.TIMES||'1.6,3,5.2,7,10.5,15.5,19').split(',').map(Number)) { await page.evaluate(t=>window.__seek(t),t); await page.screenshot({path:`still_${t}.png`}); }
  await browser.close(); process.exit(0); }
const dir = path.join(path.dirname(out), '.seg', path.basename(out, '.mp4')); fs.mkdirSync(dir, {recursive:true});
const dep = [HTML, '../style.css', '../ip.js', 'tik.js', 'tik.css'].map(f => fs.existsSync(f) ? crypto.createHash('sha1').update(fs.readFileSync(f)).digest('hex') : '-').join(',');
const stamp = `${dep}|${T}|${SEG}|${FPS}`, sf = path.join(dir, 'stamp');
if (process.env.FRESH || !fs.existsSync(sf) || fs.readFileSync(sf, 'utf8') !== stamp) { for (const f of fs.readdirSync(dir)) fs.rmSync(path.join(dir, f)); fs.writeFileSync(sf, stamp); }
const total = Math.round(FPS*T), nseg = Math.ceil(total/(FPS*SEG)); let cuesDone = false, testCrash = process.env.VB_TEST_CRASH;
async function segment(k) {
  const file = path.join(dir, `seg_${String(k).padStart(3,'0')}.mp4`), tmp = file + '.part.mp4';
  const {browser,page} = await launch();
  try {
    if (!cuesDone) { fs.writeFileSync(out+'.cues.json', JSON.stringify(await page.evaluate(()=>window.__cues||[]))); cuesDone = true; }
    const ff = spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
      '-c:v','libx264','-pix_fmt','yuv420p','-preset','slow','-crf','16',tmp],{stdio:['pipe','inherit','inherit']});
    ff.stdin.on('error', () => {});
    for (let f = k*FPS*SEG; f < Math.min(total, (k+1)*FPS*SEG); f++) {
      if (testCrash !== undefined && +testCrash === k && f === k*FPS*SEG + 5) { testCrash = undefined; await browser.close(); }   // self-test only
      await page.evaluate(t=>window.__seek(t), f/FPS);
      const buf = await page.screenshot({type:'png'});
      if (!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    }
    ff.stdin.end(); const code = await new Promise(r=>ff.on('close',r)); if (code !== 0) throw new Error('ffmpeg exit '+code);
    fs.renameSync(tmp, file);
  } finally { await browser.close().catch(()=>{}); }
}
for (let k = 0; k < nseg; k++) {
  const file = path.join(dir, `seg_${String(k).padStart(3,'0')}.mp4`);
  if (fs.existsSync(file)) { console.log(`segment ${k+1}/${nseg} kept`); continue; }
  for (let a = 1; ; a++) {
    try { await segment(k); console.log(`segment ${k+1}/${nseg} done`); break; }
    catch (e) { console.log(`segment ${k+1}/${nseg} failed (try ${a}): ${String(e.message||e).slice(0,90)}`); if (a >= 3) { console.log('render stopped; run the same command again to resume'); process.exit(1); } }
  }
}
if (!fs.existsSync(out+'.cues.json')) { const {browser,page} = await launch(); fs.writeFileSync(out+'.cues.json', JSON.stringify(await page.evaluate(()=>window.__cues||[]))); await browser.close(); }
fs.writeFileSync(path.join(dir,'list.txt'), Array.from({length:nseg},(_,k)=>`file 'seg_${String(k).padStart(3,'0')}.mp4'`).join('\n'));
const r = spawnSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',path.join(dir,'list.txt'),'-c','copy','-movflags','+faststart',out],{stdio:'inherit'});
process.exit(r.status||0);
