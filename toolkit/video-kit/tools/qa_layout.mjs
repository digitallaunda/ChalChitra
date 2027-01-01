// Layout audit for one film (used by qa.py). Run inside the video folder: node <kit>/tools/qa_layout.mjs [film.html]
// Samples the timeline every 0.5 s and reports, as JSON: text that leaves the frame, text outside the 9:16 safe zone, text overlapping text,
// text that is hard to read against what is behind it (pictures, low contrast), stretches with no text, crowded moments (too many words),
// stretches where the text does not change, when each text first appears, plus LEN / CAP / caption times / cues read from the page.
import puppeteer from 'puppeteer-core';
import { spawnSync } from 'node:child_process';
const html = process.argv[2] || 'film.html';
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new',
  args: ['--allow-file-access-from-files', '--force-device-scale-factor=1', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
const errors = []; page.on('pageerror', e => errors.push(String(e.message || e)));
await page.goto('file://' + process.cwd() + '/' + html, { waitUntil: 'networkidle0' });
await page.evaluate(() => window.__ready);
const meta = await page.evaluate(() => ({
  DUR: typeof DUR !== 'undefined' ? DUR : null, LEN: typeof LEN !== 'undefined' ? LEN : null, S: typeof S !== 'undefined' ? S : null,
  CAP: typeof CAP !== 'undefined' ? CAP : null, vo: window.__vo || null, cues: (window.__cues || []).length, cue_list: window.__cues || [], cap_times: window.__cap || null }));
const dur = meta.DUR || +(process.env.DUR || 60);
const collect = () => {
  const out = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let uid = 0;
  const id = e => e.__q || (e.__q = ++uid + Math.random());
  const chain = e => { const c = []; for (; e && e.nodeType === 1; e = e.parentElement) c.push(id(e)); return c; };
  const vis = el => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e); if (s.visibility === 'hidden' || s.display === 'none') return 0; o *= +s.opacity; } return o; };
  for (let n; (n = w.nextNode());) {
    const txt = n.textContent.trim(); if (!txt) continue; const el = n.parentElement; if (!el || el.closest('script,style,defs')) continue;
    const o = vis(el); if (o < 0.9) continue;
    const r = document.createRange(); r.selectNodeContents(n); const rs = [...r.getClientRects()].filter(q => q.width > 1 && q.height > 1); if (!rs.length) continue;
    const x0 = Math.min(...rs.map(q => q.left)), y0 = Math.min(...rs.map(q => q.top)), x1 = Math.max(...rs.map(q => q.right)), y1 = Math.max(...rs.map(q => q.bottom));
    const zone = el.closest('#end') ? 'end' : el.closest('#cap') ? 'cap' : el.closest('#tag') ? 'tag' : 'body';
    const cs = getComputedStyle(el), c = (cs.webkitTextFillColor && cs.webkitTextFillColor !== cs.color ? cs.webkitTextFillColor : (el.namespaceURI.includes('svg') ? cs.fill : cs.color)).match(/[\d.]+/g) || [0, 0, 0];
    let path = el.id ? '#' + el.id : (el.closest('[id]') ? '#' + el.closest('[id]').id + ' ' : '') + el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : '');
    out.push({ txt: txt.slice(0, 40), full: txt.slice(0, 200), path, zone, x0, y0, x1, y1, eid: id(el), chain: chain(el), rgb: c.slice(0, 3).map(Number), a: c[3] === undefined ? 1 : +c[3], fs: parseFloat(cs.fontSize) });
  }
  return out; };
// background statistics under each text box: screenshot with all text made invisible, pixels read in a helper page
const bgStats = async (items) => {
  await page.addStyleTag({ content: '*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;-webkit-text-stroke-color:transparent!important} text,tspan{fill:transparent!important;stroke:transparent!important}' }).then(h => page.__h = h);
  const png = await page.screenshot({ type: 'png' });
  await page.evaluate(h => h.remove(), page.__h);
  const g = spawnSync('ffmpeg', ['-v', 'error', '-i', 'pipe:0', '-f', 'rawvideo', '-pix_fmt', 'gray', 'pipe:1'], { input: png, maxBuffer: 1 << 26 }).stdout;   // 1080x1920 luminance
  return items.map(i => { const x0 = Math.max(0, Math.floor(i.x0)), y0 = Math.max(0, Math.floor(i.y0)), x1 = Math.min(1080, Math.ceil(i.x1)), y1 = Math.min(1920, Math.ceil(i.y1));
    if (x1 - x0 < 2 || y1 - y0 < 2 || g.length < 1080 * 1920) return null; const L = [], step = Math.max(1, Math.floor((x1 - x0) * (y1 - y0) / 4000));
    for (let k = 0, n = (x1 - x0) * (y1 - y0); k < n; k += step) L.push(g[(y0 + Math.floor(k / (x1 - x0))) * 1080 + x0 + k % (x1 - x0)]);
    L.sort((a, b) => a - b); return { p10: L[Math.floor(L.length * .25)], p50: L[Math.floor(L.length * .5)], p90: L[Math.floor(L.length * .75)] }; }); };
const lin = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; };
const ratio = (a, b) => { const A = Math.max(a, b), B = Math.min(a, b); return (A + .05) / (B + .05); };
const samples = [], times = [0.1, 0.5]; for (let t = 1; t < dur; t += 0.5) times.push(+t.toFixed(2));
const lowc = {};
for (const t of times) {
  await page.evaluate(t => window.__seek(t), t);
  const items = await page.evaluate(collect); samples.push({ t, items });
  if (Number.isInteger(t) && t % 2 === 1 || t === 0.5) {                      // contrast: every 2 s and on the hook frame
    const chk = items.filter(i => i.zone !== 'end' && i.a > .5 && i.fs >= 14 && !items.some(e => e.zone === 'end'));
    if (chk.length) { const st = await bgStats(chk);
      chk.forEach((i, k) => { const s = st[k]; if (!s) return; const tl = 0.2126 * lin(i.rgb[0]) + 0.7152 * lin(i.rgb[1]) + 0.0722 * lin(i.rgb[2]);
        const worst = Math.min(ratio(tl, lin(s.p10)), ratio(tl, lin(s.p90))), mid = ratio(tl, lin(s.p50));
        if (mid < 3 || worst < 1.5) (lowc[`"${i.txt}" (${i.path}) contrast ${mid.toFixed(1)}:1, worst ${worst.toFixed(1)}:1`] ||= []).push(t); }); } }
}
await browser.close();
const key = i => i.path + '|' + i.txt, seen = (map, k, t) => { (map[k] = map[k] || []).push(t); };
const off = {}, unsafe = {}, overlap = {}, empty = [], appear = {}, crowded = []; let prevSet = null, stillFrom = 0; const still = [];
for (const s of samples) {
  if (s.items.some(i => i.zone === 'end')) s.items = s.items.filter(i => i.zone === 'end');   // the end card covers everything under it
  const body = s.items.filter(i => i.zone === 'body'), isEnd = s.items.some(i => i.zone === 'end');
  if (!body.length && !isEnd) empty.push(s.t);
  for (const i of s.items) if (i.zone === 'body' && !(i.full in appear)) appear[i.full] = s.t;
  const words = body.reduce((n, i) => n + i.full.split(/\s+/).filter(w => /[\p{L}\p{N}]/u.test(w)).length, 0);
  if (words > 16) crowded.push({ t: s.t, words });
  const set = isEnd ? '<end>' : body.map(key).sort().join('¦');
  if (set !== prevSet) { if (prevSet !== null && prevSet !== '<end>' && s.t - stillFrom >= 5) still.push({ from: stillFrom, to: s.t }); prevSet = set; stillFrom = s.t; }
  for (const i of s.items) {
    if (i.x0 < -4 || i.x1 > 1084 || i.y0 < -4 || i.y1 > 1924) seen(off, key(i), s.t);
    else if (i.zone === 'body' && (i.y0 < 220 || i.y1 > 1500 || i.x1 > 1000 || i.x0 < 30)) seen(unsafe, key(i) + ` [${Math.round(i.x0)},${Math.round(i.y0)}-${Math.round(i.x1)},${Math.round(i.y1)}]`, s.t);
  }
  const b = s.items.filter(i => i.zone !== 'tag');
  for (let a = 0; a < b.length; a++) for (let c = a + 1; c < b.length; c++) {
    const A = b[a], B = b[c]; if (A.eid === B.eid || A.chain.includes(B.eid) || B.chain.includes(A.eid)) continue;   // same element or parent/child
    const ix = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), iy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0); if (ix <= 0 || iy <= 0) continue;
    const small = Math.min((A.x1 - A.x0) * (A.y1 - A.y0), (B.x1 - B.x0) * (B.y1 - B.y0));
    if (ix * iy > 0.3 * small) seen(overlap, `"${A.txt}" (${A.path}) x "${B.txt}" (${B.path})`, s.t);
  }
}
const two = (m, n = 3) => Object.entries(m).filter(([, ts]) => ts.length >= n).map(([k, ts]) => ({ what: k, from: ts[0], to: ts[ts.length - 1], samples: ts.length }));
const runs = []; for (const t of empty) { const r = runs[runs.length - 1]; if (r && t - r[1] <= 0.51) r[1] = t; else runs.push([t, t]); }
const cr = []; for (const c of crowded) { const r = cr[cr.length - 1]; if (r && c.t - r.to <= 0.51) { r.to = c.t; r.words = Math.max(r.words, c.words); } else cr.push({ from: c.t, to: c.t, words: c.words }); }
console.log(JSON.stringify({ meta, errors, first_text_at: (samples.find(s => s.items.some(i => i.zone === 'body')) || {}).t ?? null,
  offscreen: two(off), unsafe: two(unsafe), overlap: two(overlap), empty: runs.filter(r => r[1] - r[0] >= 1.5).map(r => ({ from: r[0], to: r[1] })),
  contrast: two(lowc, 1), crowded: cr.filter(r => r.to - r.from >= 1), still, appear,
  stable_text: (() => { const c = {}; for (const s of samples) for (const x of new Set(s.items.filter(i => i.zone !== 'cap').map(i => i.full))) c[x] = (c[x] || 0) + 1; return Object.keys(c).filter(k => c[k] >= 2); })(),   // seen in 2+ samples: not a counter mid-count
  screen_text: [...new Set(samples.flatMap(s => s.items.filter(i => i.zone !== 'cap').map(i => i.full)))],
  end_text: [...new Set(samples.flatMap(s => s.items.filter(i => i.zone === 'end').map(i => i.full)))] }));
