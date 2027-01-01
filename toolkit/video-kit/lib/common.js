// Shared helpers for the A/B ad templates. CFG is injected per airport by build_ab.py.
window.__cues = [];
function sfx(t, type, gain = 1) { window.__cues.push({ t: +t.toFixed(3), type, gain }); }
function rng(seed) { let s = seed >>> 0 || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
function bindText() {
  document.querySelectorAll('[data-t]').forEach(el => { el.innerHTML = CFG[el.dataset.t]; });
  document.querySelectorAll('[data-if]').forEach(el => { if (!CFG[el.dataset.if]) el.remove(); });
}
function fitText(ids, max) {
  for (const id of ids) { const el = document.getElementById(id); if (!el) continue;
    let fs = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > max && fs > 30) { fs -= 2; el.style.fontSize = fs + 'px'; } }
}
// Full-screen diagonal swipe used between scenes: covers screen at t+0.3, clears by t+0.65
function swipe(tl, t, sel, hide, show) {
  tl.fromTo(sel, { xPercent: -130 }, { xPercent: 130, duration: 0.7, ease: 'power2.inOut', immediateRender: false }, t);
  tl.set(hide, { autoAlpha: 0 }, t + 0.33).set(show, { autoAlpha: 1 }, t + 0.33);
  sfx(t + 0.05, 'whoosh', 0.9);
}
// Camera-follow route: world div moves so the car stays framed, then zooms out to show whole route
function makeRoute(opts) {
  const { world, path, car, trail, cam } = opts; const off = opts.off || [39, 70];
  const P = document.querySelector(path), L = P.getTotalLength();
  const T = document.querySelector(trail);
  T.style.strokeDasharray = L; T.style.strokeDashoffset = L;
  const st = { p: 0, z: 0 };
  const bb = P.getBBox(); const cx = bb.x + bb.width / 2, cy = bb.y + bb.height / 2;
  const fitS = Math.min(900 / bb.width, 820 / bb.height);
  function draw() {
    const p = Math.max(0, Math.min(1, st.p));
    const a = P.getPointAtLength(p * L), b = P.getPointAtLength(Math.min(L, p * L + 4));
    const a0 = P.getPointAtLength(Math.max(0, p * L - 4));
    const ang = (p >= 0.999 ? Math.atan2(a.y - a0.y, a.x - a0.x) : Math.atan2(b.y - a.y, b.x - a.x)) * 180 / Math.PI + 90;
    gsap.set(car, { x: a.x - off[0], y: a.y - off[1], rotation: ang });
    T.style.strokeDashoffset = L * (1 - p);
    const s = cam.s0 + (fitS - cam.s0) * st.z;
    const fx = a.x + (cx - a.x) * st.z, fy = a.y + (cy - a.y) * st.z;
    gsap.set(world, { x: 540 - fx * s, y: cam.y - fy * s + (cam.yFit - cam.y) * st.z, scale: s, transformOrigin: '0 0' });
  }
  return { st, draw };
}
