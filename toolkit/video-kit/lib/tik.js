// {CLIENT} — TikTok series shared runtime. Deterministic (seeded RNG, time-driven).
gsap.registerPlugin(CustomEase, SplitText);
CustomEase.create('emph', '0.05,0.7,0.1,1'); CustomEase.create('exit', '0.3,0,1,1'); CustomEase.create('glide', '0.4,0,0.2,1');
const D = { quick: .3, std: .5, slow: .9 };
window.__cues = []; const sfx = (t, type, g = 1) => window.__cues.push({ t: +t.toFixed(3), type, gain: g });
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const rng = seed => { let s = seed >>> 0 || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; };
const tl = gsap.timeline({ paused: true, defaults: { ease: 'emph' } });
const DYN = [];  // per-frame renderers: fn(t)

/* TikTok caption: words pop in one by one on white plates */
function popHook(sel, t, { each = .16 } = {}) {
  const lines = $$(sel + ' .ln');
  tl.from(lines, { scale: .3, autoAlpha: 0, y: 30, duration: .36, ease: 'back.out(2.4)', stagger: each }, t);
  lines.forEach((l, i) => sfx(t + i * each, 'pop', .25));
}
function outHook(sel, t) { tl.to(sel, { y: -60, autoAlpha: 0, scale: .9, duration: .25, ease: 'exit' }, t); }
function rise(sel, t, o = {}) { const sp = new SplitText(sel, { type: 'lines', linesClass: 'ml' }); sp.lines.forEach(l => { const w = document.createElement('div'); w.className = 'mask'; l.parentNode.insertBefore(w, l); w.appendChild(l); });
  tl.from(sp.lines, { yPercent: 115, duration: o.dur || D.std, ease: 'emph', stagger: o.stagger || .07 }, t); }
/* Auto-typing into an element between t0 and t1 */
function typeText(el, text, t0, t1) { const o = { n: 0 }; tl.to(o, { n: text.length, duration: t1 - t0, ease: 'none', onUpdate: () => { el.textContent = text.slice(0, Math.round(o.n)); } }, t0);
  for (let k = t0; k < t1; k += .07) sfx(k, 'type', .1); }
function shake(sel, t, amp = 18, n = 6) { tl.to(sel, { x: `+=${amp}`, duration: .04, yoyo: true, repeat: n, ease: 'none' }, t).set(sel, { x: 0 }, t + .04 * (n + 1)); }
/* Whip swipe: outgoing scene slides left with blur, incoming from right */
function whip(t, out, inn) { tl.to(out, { xPercent: -100, filter: 'blur(14px)', duration: .35, ease: 'exit' }, t)
  .set(inn, { autoAlpha: 1 }, t).fromTo(inn, { xPercent: 100, filter: 'blur(14px)' }, { xPercent: 0, filter: 'blur(0px)', duration: .4, ease: 'emph' }, t + .05)
  .set(out, { autoAlpha: 0 }, t + .4); sfx(t, 'whoosh', .6); }
function counter(el, from, to, t, dur, fmt) { const o = { v: from }; tl.to(o, { v: to, duration: dur, ease: 'expo.out', onUpdate: () => el.textContent = fmt(o.v) }, t); }
function pulse(sel, t, n = 4) { tl.to(sel, { scale: 1.06, duration: .3, yoyo: true, repeat: n, ease: 'sine.inOut' }, t); }

/* Canvas FX layer: rain, bokeh, confetti */
let fx, ctx; function fxInit() { fx = $('#fx'); if (!fx) return; fx.width = 1080; fx.height = 1920; ctx = fx.getContext('2d'); }
function rainLayer(t0, t1, density = 160, seed = 3) { const R = rng(seed); const drops = Array.from({ length: density }, () => ({ x: R() * 1180 - 50, y: R() * 1920, v: 1600 + R() * 900, l: 30 + R() * 50, a: .15 + R() * .35 }));
  DYN.push(t => { if (t < t0 || t > t1) return; ctx.save(); ctx.lineWidth = 2; ctx.lineCap = 'round';
    for (const d of drops) { const y = (d.y + d.v * t) % 2000 - 40, x = d.x - (y * .12); ctx.strokeStyle = `rgba(190,210,255,${d.a})`; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - d.l * .12, y + d.l); ctx.stroke(); } ctx.restore(); }); }
function bokehLayer(t0, t1, n = 26, seed = 9, hue = '255,196,92') { const R = rng(seed); const b = Array.from({ length: n }, () => ({ x: R() * 1080, y: R() * 1920, r: 30 + R() * 110, v: 18 + R() * 40, a: .08 + R() * .22, p: R() * 6 }));
  DYN.push(t => { if (t < t0 || t > t1) return; for (const o of b) { const x = (o.x - o.v * t + 1300) % 1300 - 110, y = o.y + Math.sin(t * .6 + o.p) * 30;
      const g = ctx.createRadialGradient(x, y, 0, x, y, o.r); g.addColorStop(0, `rgba(${hue},${o.a})`); g.addColorStop(.7, `rgba(${hue},${o.a * .5})`); g.addColorStop(1, `rgba(${hue},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, o.r, 0, 6.29); ctx.fill(); } }); }
function confetti(t0, cx = 540, cy = 900, n = 140, seed = 4) { const R = rng(seed), C = ['#FAE31E', '#22e07a', '#ffffff', '#5b8cff', '#ff4757'];
  const p = Array.from({ length: n }, () => { const a = R() * 6.283, s = 900 + R() * 1300; return { vx: Math.cos(a) * s, vy: Math.sin(a) * s - 700, c: C[Math.floor(R() * 5)], w: 10 + R() * 14, h: 6 + R() * 8, r: R() * 6, vr: (R() - .5) * 18 }; });
  DYN.push(t => { const dt = t - t0; if (dt < 0 || dt > 2.6) return; for (const q of p) { const x = cx + q.vx * dt * Math.exp(-dt * 1.2), y = cy + (q.vy * dt) * Math.exp(-dt * 1.2) + 900 * dt * dt;
      ctx.save(); ctx.translate(x, y); ctx.rotate(q.r + q.vr * dt); ctx.globalAlpha = Math.max(0, 1 - dt / 2.6); ctx.fillStyle = q.c; ctx.fillRect(-q.w / 2, -q.h / 2, q.w, q.h); ctx.restore(); } });
  sfx(t0, 'pop', .6); sfx(t0 + .02, 'shimmer', .5); }
function seekAll(t) { tl.seek(t, false); if (ctx) ctx.clearRect(0, 0, 1080, 1920); DYN.forEach(f => f(t)); }
window.__seek = seekAll;
function ready(build) { window.__ready = document.fonts.ready.then(() => { fxInit(); build(); }).then(() => Promise.all([...document.images].map(i => i.decode().catch(() => {})))); }

/* ---- Motion set (refs/DIGEST.md §1-5: eases measured from ~4,300 moves in pro launch films). Skill: production. ----
   Entries land (decelerate), exits leave (accelerate, cut while still moving). Never an ease-out on an exit. */
CustomEase.create('softLand', 'M0,0 ' + Array.from({ length: 30 }, (_, i) => { const t = (i + 1) / 30; return `L${t.toFixed(3)},${((1 - Math.exp(-3.41 * t)) / (1 - Math.exp(-3.41))).toFixed(4)}`; }).join(' '));   // workhorse entry
CustomEase.create('snapSettle', 'M0,0 C0.03,0.4 0.06,0.54 0.1,0.54 0.3,0.86 0.6,1 1,1');   // hero / CTA entry: 54% of the travel in the first 10% of the time
gsap.registerEase('accelExit', p => Math.pow(p, 2.6));                                    // every exit
CustomEase.create('snappy', '0.16,1,0.3,1'); CustomEase.create('swift', '0.4,0,0.2,1'); CustomEase.create('exitFast', '0.7,0,0.84,0');
CustomEase.create('anticip', '0.5,-0.32,0.25,1'); CustomEase.create('overshoot', '0.34,1.45,0.64,1');
const spring = (name, z, w) => { const wd = w * Math.sqrt(1 - z * z), T = 3.9 / (z * w), y = t => 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + z * w / wd * Math.sin(wd * t));
  CustomEase.create(name, 'M0,0 ' + Array.from({ length: 60 }, (_, i) => `L${((i + 1) / 60).toFixed(4)},${(i === 59 ? 1 : y((i + 1) / 60 * T)).toFixed(4)}`).join(' ')); return +T.toFixed(2); };
// closed-form springs; the value is the settle time to use as the tween duration
const SPR = { wordRise: spring('wordRise', .6, 22), popIn: spring('popIn', .62, 18), letterDrop: spring('letterDrop', .5, 26) };
// default durations in seconds at 30 fps (calm = x1.2 for explainer pacing; never slow a snap)
const M = { move: .40, fade: .20, blur: .23, exit: .40, snap: .08, calm: 1.2,
  stagger: { parts: .02, chips: .035, list: .055, counted: .12 } };   // a whole stagger wave stays at or under 0.6 s
