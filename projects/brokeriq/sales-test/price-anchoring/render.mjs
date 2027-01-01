import puppeteer from 'puppeteer-core';
import { spawn } from 'node:child_process';
const [,, out='ad.mp4', mode='full'] = process.argv;
const FPS=30, T=+(process.env.DUR||20);
const browser = await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless:'new', args:['--allow-file-access-from-files','--force-device-scale-factor=1','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const page = await browser.newPage();
await page.setViewport({width:1080,height:1920,deviceScaleFactor:1});
await page.goto('file://'+process.cwd()+'/'+(process.env.HTML||'ad.html'),{waitUntil:'networkidle0'});
await page.evaluate(()=>window.__ready);
if (mode.startsWith('stills')) {
  for (const t of (process.env.TIMES||'1.6,3,5.2,7,10.5,15.5,19').split(',').map(Number)) { await page.evaluate(t=>window.__seek(t),t); await page.screenshot({path:`still_${t}.png`}); }
  await browser.close(); process.exit(0);
}
const cues = await page.evaluate(()=>window.__cues||[]);
(await import('node:fs')).writeFileSync(out+'.cues.json', JSON.stringify(cues));
const ff = spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-',
  '-c:v','libx264','-pix_fmt','yuv420p','-preset','slow','-crf','16','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for (let f=0; f<FPS*T; f++) {
  await page.evaluate(t=>window.__seek(t), f/FPS);
  const buf = await page.screenshot({type:'png'});
  if (!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
}
ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await browser.close();
