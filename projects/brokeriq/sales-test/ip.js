// Sales Tactics (test) (BrokerIQ) — LOCKED IP RUNTIME (preset dark-data). Load after tik.js.
// Usage in film.html:  const {S,T,END,DUR} = IP.timing(LEN);  ...beats...  IP.captions(CAP,S,LEN); IP.endcard(END); IP.finish(DUR);
gsap.registerPlugin(DrawSVGPlugin);
const IP = {
  timing(LEN, lead = .3, gap = .25, tail = 3) { const S = []; let t = lead; LEN.forEach(d => { S.push(+t.toFixed(2)); t += d + gap; });
    const END = +t.toFixed(2); window.__vo = S.map((s, i) => ({ file: `vo/l${i + 1}.wav`, t: s }));
    return { S, T: (l, o = 0) => S[l - 1] + o, END, DUR: +(END + tail).toFixed(2) }; },
  // standard moves of this IP
  headIn(h, t) { tl.fromTo(h, { y: 50, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .45, ease: 'emph', immediateRender: false }, t); },
  out(s, t) { tl.to(s, { y: -40, autoAlpha: 0, duration: .25, ease: 'exit' }, t); },
  show(s, t, d = .4) { tl.fromTo(s, { autoAlpha: 0 }, { autoAlpha: 1, duration: d, immediateRender: false }, t); },
  pop(s, t) { tl.fromTo(s, { scale: .4, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: .4, ease: 'back.out(2.2)', immediateRender: false }, t); sfx(t, 'pop', .4); },
  slideIn(s, t) { tl.fromTo(s, { x: -80, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: .45, ease: 'emph', immediateRender: false }, t); },
  slam(s, t) { tl.fromTo(s, { scale: 2.2, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: .25, ease: 'power4.in', immediateRender: false }, t); sfx(t + .25, 'thud', .8); shake('#stage', t + .27, 8, 3); },
  count(el, from, to, t, dur = .8, fmt = x => Math.round(x).toLocaleString('en-IN')) { counter(el, from, to, t, dur, fmt); sfx(t, 'tick', .4); },
  // CAPT (from tools/captions.py) = real word times per phrase; without it, a line's time is shared by text length
  captions(CAP, S, LEN, CAPT) { const cap = $('#cap');
    CAP.forEach((line, li) => { const parts = line.split('|'), tot = parts.join('').length; let t = S[li];
      parts.forEach((p, k) => { const ct = CAPT && CAPT[li] && CAPT[li][k]; if (ct) t = S[li] + ct[0];
        const d = ct ? ct[1] - ct[0] : LEN[li] * p.length / tot, el = document.createElement('div'); (window.__cap = window.__cap || []).push({ t, d, text: p }); el.className = 'c'; el.innerHTML = `<span>${p}</span>`; cap.appendChild(el);
        gsap.set(el, { autoAlpha: 0 }); tl.fromTo(el, { y: 16, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .12, immediateRender: false }, t); tl.to(el, { autoAlpha: 0, duration: .08 }, t + d - .04); t += d; }); }); },
  endcard(END) { gsap.set('#end', { autoAlpha: 0 }); tl.fromTo('#end', { autoAlpha: 0 }, { autoAlpha: 1, duration: .35, immediateRender: false }, END); sfx(END, 'whoosh', .4);
    tl.fromTo('#end .h', { y: 40, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .5, immediateRender: false }, END + .2);
    tl.fromTo('#end img, #end .u', { y: 30, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: .5, stagger: .12, immediateRender: false }, END + .6); sfx(END + .6, 'shimmer', .4); },
  finish(DUR) { tl.to('#grid', { x: -120, y: -120, duration: DUR, ease: 'none' }, 0); tl.to({}, { duration: .01 }, DUR); },
};
