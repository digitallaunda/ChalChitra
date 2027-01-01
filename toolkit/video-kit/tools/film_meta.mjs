// Read a film's own duration and voice timings from its page.   node film_meta.mjs [film.html]   -> {"dur": 47.2, "vo": [{"file":"vo/l1.wav","t":0.3}, ...]}
import puppeteer from 'puppeteer-core';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--allow-file-access-from-files'] });
const page = await browser.newPage(); await page.goto('file://' + process.cwd() + '/' + (process.argv[2] || 'film.html'), { waitUntil: 'networkidle0' });
await page.evaluate(() => window.__ready);
console.log(JSON.stringify(await page.evaluate(() => ({ dur: typeof DUR !== 'undefined' ? DUR : null, vo: window.__vo || [] }))));
await browser.close();
