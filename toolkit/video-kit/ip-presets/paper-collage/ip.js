// {{IP_NAME}} ({{BRAND}}) — LOCKED IP RUNTIME (preset paper-collage). Load after tik.js. Gives every episode the same captions, end card and finish.
// Usage in film.html:  const {S,T,END,DUR} = IP.timing(LEN);  ...beats...  IP.captions(CAP,S,LEN); IP.endcard(END); IP.finish(DUR);
gsap.registerPlugin(DrawSVGPlugin);
const IP = {
  // VO line starts with 0.25 s gaps; T(line, offset) = absolute time of a cue inside a line
  timing(LEN, lead = .3, gap = .25, tail = 3) { const S = []; let t = lead; LEN.forEach(d => { S.push(+t.toFixed(2)); t += d + gap; });
    const END = +t.toFixed(2); window.__vo = S.map((s, i) => ({ file: `vo/l${i + 1}.wav`, t: s }));
    return { S, T: (l, o = 0) => S[l - 1] + o, END, DUR: +(END + tail).toFixed(2) }; },
  // torn-paper edge: seeded jagged clip-path (same seed = same edge on every render)
  torn(el, seed, amp = 1.1) { const R = rng(seed), p = [], n = 26, j = () => (R() * amp).toFixed(2);
    for (let i = 0; i <= n; i++) p.push(`${(i / n * 100).toFixed(2)}% ${j()}%`); for (let i = 0; i <= n; i++) p.push(`${100 - +j()}% ${(i / n * 100).toFixed(2)}%`);
    for (let i = n; i >= 0; i--) p.push(`${(i / n * 100).toFixed(2)}% ${100 - +j()}%`); for (let i = n; i >= 0; i--) p.push(`${j()}% ${(i / n * 100).toFixed(2)}%`);
    el.style.clipPath = `polygon(${p.join(',')})`; },
  tornAll() { $$('.torn').forEach((e, i) => IP.torn(e, 11 + i * 7)); },
  // standard moves of this IP
  headIn(h, t) { tl.fromTo(h, { y: 40, rotation: -2, autoAlpha: 0 }, { y: 0, rotation: 0, autoAlpha: 1, duration: .4, ease: 'back.out(1.6)', immediateRender: false }, t); },
  out(s, t) { tl.to(s, { y: -30, autoAlpha: 0, duration: .2, ease: 'exit' }, t); },
  drop(s, t) { tl.fromTo(s, { y: -120, scale: 1.12, autoAlpha: 0 }, { y: 0, scale: 1, autoAlpha: 1, duration: .4, ease: 'back.out(1.4)', immediateRender: false }, t); sfx(t, 'flap', .5); },
  slam(s, t) { tl.fromTo(s, { scale: 2.3, autoAlpha: 0 }, { scale: 1, autoAlpha: .92, duration: .22, ease: 'power4.in', immediateRender: false }, t); sfx(t + .22, 'thud', .8); shake('#stage', t + .24, 7, 3); },
  swipe(s, t) { tl.to(s, { '--s': 1, duration: .35, ease: 'power2.out' }, t); sfx(t, 'whoosh', .25); },
  // captions: 'chunk|chunk|chunk' per VO line, timed by text length inside the line
  // CAPT (from tools/captions.py) = real word times per phrase; without it, a line's time is shared by text length
  captions(CAP, S, LEN, CAPT) { const cap = $('#cap');
    CAP.forEach((line, li) => { const parts = line.split('|'), tot = parts.join('').length; let t = S[li];
      parts.forEach((p, k) => { const ct = CAPT && CAPT[li] && CAPT[li][k]; if (ct) t = S[li] + ct[0];
        const d = ct ? ct[1] - ct[0] : LEN[li] * p.length / tot, el = document.createElement('div'); (window.__cap = window.__cap || []).push({ t, d, text: p }); el.className = 'c'; el.innerHTML = `<span>${p}</span>`; cap.appendChild(el);
        gsap.set(el, { autoAlpha: 0 }); tl.fromTo(el, { autoAlpha: 0 }, { autoAlpha: 1, duration: .05, immediateRender: false }, t); tl.to(el, { autoAlpha: 0, duration: .05 }, t + d - .04); t += d; }); }); },
  // project end card (#end is in the starter)
  endcard(END) { gsap.set('#end', { autoAlpha: 0 }); tl.fromTo('#end', { autoAlpha: 0 }, { autoAlpha: 1, duration: .3, immediateRender: false }, END); sfx(END, 'flap', .5);
    tl.fromTo('#end .h', { y: 40, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .5, immediateRender: false }, END + .2);
    tl.fromTo('#end img, #end .u', { y: 30, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .5, stagger: .12, immediateRender: false }, END + .6); sfx(END + .6, 'shimmer', .4); },
  // finish layer: all motion stepped to 12 fps, grain shifts on every step (cheap; re-seeding crashed Chrome)
  finish(DUR) { tl.to({}, { duration: .01 }, DUR);
    const gr = $('#grain'), base = window.__seek, R = rng(5), OFF = Array.from({ length: 9 }, () => [Math.round(R() * 40), Math.round(R() * 40)]);
    window.__seek = t => { base(Math.floor(t * 12) / 12); const o = OFF[Math.floor(t * 12) % 9]; gr.style.transform = `translate(${-o[0]}px,${-o[1]}px)`; }; },
};
