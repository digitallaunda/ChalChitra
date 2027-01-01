// Synthesises music + SFX from cue list, mixes voiceover with ducking, writes stereo f32 WAV.
// usage: node mix.mjs config.json   {dur, style:'A'|'B', cues:'x.cues.json', vo:[{file,t,tempo}], out}
import fs from 'node:fs';
import { spawnSync } from 'node:child_process';
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const SR = 44100, N = Math.ceil(cfg.dur * SR);
const music = [new Float32Array(N), new Float32Array(N)], fx = [new Float32Array(N), new Float32Array(N)], vo = new Float32Array(N);
let seed = 12345; const rnd = () => ((seed = (seed * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
const TAU = Math.PI * 2;
function add(buf, i, v, pan = 0) { if (i < 0 || i >= N) return; buf[0][i] += v * (1 - Math.max(0, pan)); buf[1][i] += v * (1 + Math.min(0, pan)); }

/* ---------------- SFX ---------------- */
const S = {
  click(t, g) { const i0 = t * SR | 0; for (let k = 0; k < SR * .012; k++) { const e = Math.exp(-k / (SR * .002)); add(fx, i0 + k, g * (rnd() * .5 + Math.sin(TAU * 3200 * k / SR)) * e * .5); } },
  flap(t, g) { const i0 = t * SR | 0, f = 700 + rnd() * 250; let lp = 0, prev = 0;
    for (let k = 0; k < SR * .03; k++) { const n = rnd(); lp += .35 * (n - lp); const bp = lp - prev; prev = lp;
      const e = Math.exp(-k / (SR * .006)); add(fx, i0 + k, g * (bp * 1.6 + .5 * Math.sin(TAU * f * k / SR)) * e, rnd() * .3); } },
  tick(t, g) { const i0 = t * SR | 0; for (let k = 0; k < SR * .02; k++) { const e = Math.exp(-k / (SR * .003)); add(fx, i0 + k, g * Math.sin(TAU * 2400 * k / SR) * e); } },
  print(t, g) { const i0 = t * SR | 0; for (let j = 0; j < 4; j++) for (let k = 0; k < SR * .008; k++) {
      const e = Math.exp(-k / (SR * .0015)); add(fx, i0 + (j * SR * .022 | 0) + k, g * rnd() * e); }
    for (let k = 0; k < SR * .09; k++) add(fx, i0 + k, g * .25 * Math.sin(TAU * 180 * k / SR) * Math.sin(Math.PI * k / (SR * .09))); },
  pop(t, g) { const i0 = t * SR | 0; let ph = 0; for (let k = 0; k < SR * .12; k++) { const x = k / SR; const f = 250 + 750 * Math.exp(-x * 40);
      ph += TAU * f / SR; add(fx, i0 + k, g * .8 * Math.sin(ph) * Math.exp(-x * 30)); } },
  ding(t, g) { const i0 = t * SR | 0; const P = [[1568, 1, 1.4], [3136, .35, .7], [4704, .15, .4], [2093, .3, 1.0]];
    for (let k = 0; k < SR * 1.6; k++) { const x = k / SR; let v = 0; for (const [f, a, d] of P) v += a * Math.sin(TAU * f * x) * Math.exp(-x / d * 2.2);
      add(fx, i0 + k, g * .32 * v * Math.min(1, x * 400)); } },
  notif(t, g) { S.ding(t, g * .55); const i0 = (t + .11) * SR | 0;
    for (let k = 0; k < SR * .9; k++) { const x = k / SR; add(fx, i0 + k, g * .22 * Math.sin(TAU * 2349 * x) * Math.exp(-x * 4) * Math.min(1, x * 400)); } },
  thud(t, g) { const i0 = t * SR | 0; let ph = 0, lp = 0; for (let k = 0; k < SR * .4; k++) { const x = k / SR; const f = 45 + 90 * Math.exp(-x * 25);
      ph += TAU * f / SR; lp += .08 * (rnd() - lp); add(fx, i0 + k, g * (Math.sin(ph) * Math.exp(-x * 9) + lp * 2.5 * Math.exp(-x * 30))); } },
  whoosh(t, g, d = .6) { const i0 = t * SR | 0, n = d * SR | 0; let lp = 0, lp2 = 0;
    for (let k = 0; k < n; k++) { const u = k / n; const c = .02 + .5 * Math.sin(Math.PI * u) ** 2; lp += c * (rnd() - lp); lp2 += c * (lp - lp2);
      add(fx, i0 + k, g * 1.4 * (lp - lp2 * .4) * Math.sin(Math.PI * u) ** 2, -1 + 2 * u); } },
  boom(t, g) { const i0 = t * SR | 0; let ph = 0, lp = 0; for (let k = 0; k < SR * 1.8; k++) { const x = k / SR; ph += TAU * (32 + 70 * Math.exp(-x * 12)) / SR;
      lp += .03 * (rnd() - lp); add(fx, i0 + k, g * (1.1 * Math.sin(ph) * Math.exp(-x * 2.2) + lp * 3 * Math.exp(-x * 6))); }
    S.whoosh(t - .02, g * .3, .25); },
  shimmer(t, g) { const i0 = t * SR | 0; const F = [2093, 2637, 3136, 3951, 4699, 5274];
    for (let j = 0; j < F.length; j++) { const off = j * SR * .045 | 0;
      for (let k = 0; k < SR * 1.4; k++) { const x = k / SR; add(fx, i0 + off + k, g * .07 * Math.sin(TAU * F[j] * x) * Math.exp(-x * 2.6) * Math.min(1, x * 200), (j % 2 ? .5 : -.5)); } } },
  ping(t, g) { const i0 = t * SR | 0; const P = [[1975, 1, .22], [2637, .5, .16], [3951, .18, .09]];
    for (let k = 0; k < SR * .5; k++) { const x = k / SR; let v = 0; for (const [f, a, d] of P) v += a * Math.sin(TAU * f * x) * Math.exp(-x / d);
      add(fx, i0 + k, g * .28 * v * Math.min(1, x * 600), (((t * 7) % 2) - 1) * .5); } },
  type(t, g) { const i0 = t * SR | 0; let prev = 0; for (let k = 0; k < SR * .018; k++) { const n = rnd(); add(fx, i0 + k, g * (n - prev) * Math.exp(-k / (SR * .003))); prev = n; }
    for (let k = 0; k < SR * .03; k++) add(fx, i0 + k, g * .5 * Math.sin(TAU * 900 * k / SR) * Math.exp(-k / (SR * .006))); },
  send(t, g) { const i0 = t * SR | 0; let ph = 0; for (let k = 0; k < SR * .18; k++) { const x = k / SR; ph += TAU * (500 + 1400 * Math.min(1, x / .08)) / SR;
      add(fx, i0 + k, g * .5 * Math.sin(ph) * Math.exp(-x * 18)); } },
  ring(t, g) { for (let r = 0; r < 2; r++) { const i0 = (t + r * .32) * SR | 0;
      for (let k = 0; k < SR * .22; k++) { const x = k / SR; add(fx, i0 + k, g * .3 * (Math.sin(TAU * 440 * x) + Math.sin(TAU * 480 * x)) * Math.min(1, x * 80) * Math.min(1, (.22 - x) * 80)); } } },
  chime(t, g) { [[1046.5, 0], [1568, .06], [2093, .12], [2637, .2]].forEach(([f, d]) => { const i0 = (t + d) * SR | 0;
      for (let k = 0; k < SR * 2.2; k++) { const x = k / SR; add(fx, i0 + k, g * .16 * (Math.sin(TAU * f * x) + .3 * Math.sin(TAU * f * 2.01 * x)) * Math.exp(-x * 1.6) * Math.min(1, x * 300), f > 1600 ? .4 : -.4); } }); },
  engine(t, g) { const i0 = t * SR | 0, n = SR * .9 | 0; let ph = 0, lp = 0;
    for (let k = 0; k < n; k++) { const u = k / n; ph += TAU * (55 + 40 * Math.sin(Math.PI * u)) / SR; lp += .05 * (rnd() - lp);
      add(fx, i0 + k, g * (.5 * Math.sin(ph) + .4 * Math.sin(ph * 2.01) + lp * 1.5) * Math.sin(Math.PI * u) ** 1.5, -.6 + 1.2 * u); } },
  rewind(t, g) { const i0 = t * SR | 0, n = SR * 2.0 | 0; let ph = 0;
    for (let k = 0; k < n; k++) { const u = k / n; const f = 2400 - 1900 * u; ph += TAU * f / SR; const tick = Math.exp(-((k / SR * (8 + 22 * Math.sin(Math.PI * u))) % 1) * 18);
      add(fx, i0 + k, g * (.12 * Math.sin(ph) * Math.sin(Math.PI * u) + .35 * tick * (rnd() * .5 + .5) * Math.sin(Math.PI * u))); } },
  riser(t, g, d = .8) { const i0 = t * SR | 0, n = d * SR | 0; let lp = 0, ph = 0;
    for (let k = 0; k < n; k++) { const u = k / n; lp += (.02 + .4 * u) * (rnd() - lp); ph += TAU * (200 + 900 * u * u) / SR;
      add(fx, i0 + k, g * (lp * .9 + .15 * Math.sin(ph)) * u * u); } },
};
const cues = JSON.parse(fs.readFileSync(cfg.cues, 'utf8'));
for (const c of cues) (S[c.type] || (() => {}))(c.t, c.gain);

/* ---------------- music ---------------- */
const mtof = m => 440 * 2 ** ((m - 69) / 12);
function pluck(t, m, g, d = .35, pan = 0) { const i0 = t * SR | 0, f = mtof(m);
  for (let k = 0; k < SR * d * 2.5; k++) { const x = k / SR; let v = 0; for (let h = 1; h <= 5; h++) v += Math.sin(TAU * f * h * x) / (h * h * .8);
    add(music, i0 + k, g * v * Math.exp(-x / d) * Math.min(1, x * 300), pan); } }
function pad(t, m, g, d) { const i0 = t * SR | 0, f = mtof(m);
  for (let k = 0; k < SR * d; k++) { const x = k / SR, env = Math.min(1, x / .9) * Math.min(1, (d - x) / .9);
    const v = Math.sin(TAU * f * x) + .6 * Math.sin(TAU * f * 1.006 * x) + .3 * Math.sin(TAU * f * 2.003 * x);
    add(music, i0 + k, g * v * env, Math.sin(m) * .4); } }
function kick(t, g) { const i0 = t * SR | 0; let ph = 0; for (let k = 0; k < SR * .35; k++) { const x = k / SR; ph += TAU * (45 + 110 * Math.exp(-x * 30)) / SR;
    add(music, i0 + k, g * Math.sin(ph) * Math.exp(-x * 8)); } }
function hat(t, g) { const i0 = t * SR | 0; let prev = 0; for (let k = 0; k < SR * .04; k++) { const n = rnd(); add(music, i0 + k, g * (n - prev) * Math.exp(-k / (SR * .008)), .3); prev = n; } }
function clap(t, g) { const i0 = t * SR | 0; let lp = 0; for (let k = 0; k < SR * .15; k++) { lp += .5 * (rnd() - lp); const x = k / SR;
    add(music, i0 + k, g * (rnd() - lp) * (Math.exp(-x * 25) + .4 * Math.exp(-((x - .012) ** 2) / .00002)), -.2); } }
function bass(t, m, g, d) { const i0 = t * SR | 0, f = mtof(m); for (let k = 0; k < SR * d; k++) { const x = k / SR;
    add(music, i0 + k, g * (Math.sin(TAU * f * x) + .3 * Math.sin(TAU * f * 2 * x)) * Math.exp(-x * 2.5) * Math.min(1, x * 200)); } }

const prog = [[57, [69, 72, 76]], [53, [65, 69, 72]], [48, [67, 72, 76]], [55, [67, 71, 74]]]; // Am F C G
if (cfg.style === 'A') {
  const bpm = 116, b = 60 / bpm; let bar = 0;
  for (let t = 0; t < cfg.dur; t += 4 * b, bar++) { const [r, ch] = prog[bar % 4];
    bass(t, r - 12, .22, 4 * b); bass(t + 2.5 * b, r - 12, .16, 1.5 * b);
    for (let i = 0; i < 8; i++) pluck(t + i * b / 2, ch[[0, 1, 2, 1, 0, 2, 1, 2][i]] + (i == 4 ? 12 : 0), .055, .22, i % 2 ? .35 : -.35);
    for (let i = 0; i < 4; i++) { kick(t + i * b, .5); hat(t + i * b + b / 2, .16); if (i % 2) clap(t + i * b, .18); } }
} else if (cfg.style === 'TECH') {
  // minimal tech pulse, 118 bpm. Am9 - Fmaj7 - C - G6 colours, sub + clicky hats; drops out during the hook (cfg.mute)
  const bpm = 118, b = 60 / bpm; const P = [[45, [69, 72, 76, 83]], [41, [65, 69, 72, 76]], [48, [67, 72, 76, 79]], [43, [67, 71, 74, 76]]]; let bar = 0;
  for (let t = 0; t < cfg.dur; t += 4 * b, bar++) { const [r, ch] = P[bar % 4]; const full = t >= (cfg.drop ?? 3.9);
    for (const m of ch) pad(t, m - 12, full ? .026 : .02, 4 * b + .9);
    if (full) { bass(t, r - 12, .3, 2 * b); bass(t + 2 * b, r - 12, .24, 2 * b); }
    for (let i = 0; i < 16; i++) { const tt = t + i * b / 4;
      if (full && i % 4 === 0) kick(tt, .5);
      if (i % 2 === 1) hat(tt, full ? .09 : .05);
      if (full && (i === 4 || i === 12)) clap(tt, .13);
      if ([0, 3, 6, 10, 13].includes(i)) pluck(tt, ch[(i + bar) % 4] + 12, full ? .04 : .03, .18, i % 2 ? .4 : -.4); } }
} else if (cfg.style === 'LUX') {
  // cinematic: warm pad, sparse piano, sub pulse; builds after 5.5s, resolves at end card
  const bpm = 96, b = 60 / bpm; const P = [[50, [62, 65, 69, 72]], [46, [58, 62, 65, 69]], [43, [55, 62, 67, 70]], [45, [57, 61, 64, 69]]]; let bar = 0;
  for (let t = 0; t < cfg.dur; t += 4 * b, bar++) { const [r, ch] = P[bar % 4]; const lift = t > 5.4;
    for (const m of ch) pad(t, m - 12, .03, 4 * b + .9);
    bass(t, r - 12, .26, 4 * b);
    const pat = [0, 2, 1, 3, 2, 1, 3, 2];
    for (let i = 0; i < 8; i++) if (lift || i % 2 === 0) pluck(t + i * b / 2, ch[pat[i]] + 12, .045, .6, i % 2 ? .45 : -.45);
    for (let i = 0; i < 4; i++) { kick(t + i * b, lift ? .42 : .26); if (lift) hat(t + i * b + b / 2, .1); if (lift && i % 2) clap(t + i * b, .12); } }
} else {
  const bpm = 92, b = 60 / bpm; let bar = 0;
  for (let t = 0; t < cfg.dur; t += 4 * b, bar++) { const [r, ch] = prog[bar % 4]; const bright = t > 15.3;
    for (const m of ch) pad(t, m - 12, .035, 4 * b + .9);
    bass(t, r - 12, .2, 4 * b);
    for (let i = 0; i < 8; i++) if ((i * 3 + bar) % 3 !== 1) pluck(t + i * b / 2, ch[(i * 2 + bar) % 3] + 12, bright ? .05 : .03, .5, i % 2 ? .5 : -.5);
    for (let i = 0; i < 4; i++) { if (i % 2 === 0 || bright) kick(t + i * b, bright ? .5 : .32); if (t > 10 || bright) hat(t + i * b + b / 2, bright ? .16 : .08); if (bright && i % 2) clap(t + i * b, .18); } }
}

/* ---------------- voiceover ---------------- */
for (const v of cfg.vo) {
  const r = spawnSync('ffmpeg', ['-loglevel', 'error', '-i', v.file, '-af', `atempo=${v.tempo || 1}`, '-ac', '1', '-ar', String(SR), '-f', 'f32le', '-'], { maxBuffer: 1 << 28 });
  const a = new Float32Array(r.stdout.buffer, r.stdout.byteOffset, r.stdout.length / 4); const i0 = v.t * SR | 0;
  for (let k = 0; k < a.length && i0 + k < N; k++) vo[i0 + k] += a[k];
}
// ducking envelope
const out = Buffer.alloc(N * 8); let env = 0; const fadeOut = SR * 1.2;
for (let i = 0; i < N; i++) { const x = Math.abs(vo[i]); env = x > env ? env + (x - env) * .01 : env * .99993;
  const duck = 1 - .6 * Math.min(1, env / .06); const ts = i / SR; let mute = 1; for (const [a, z] of (cfg.mute || [])) { if (ts > a - .05 && ts < z) mute = Math.max(0, Math.min(1, (a - ts) / .05)); if (ts >= z && ts < z + .08) mute = (ts - z) / .08; } const mf = Math.min(1, i / (SR * .3)) * Math.min(1, (N - i) / fadeOut);
  for (let c = 0; c < 2; c++) out.writeFloatLE(.55 * music[c][i] * duck * mf * mute + .5 * fx[c][i] + vo[i], (i * 2 + c) * 4); }
fs.writeFileSync(cfg.out, out);
console.log('mixed', cues.length, 'cues');
