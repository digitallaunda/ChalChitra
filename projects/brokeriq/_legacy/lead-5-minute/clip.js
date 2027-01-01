// {CLIENT} shared helpers: deterministic frame-sequence clip player + cue list
window.__cues = [];
function sfx(t, type, gain = 1) { window.__cues.push({ t: +t.toFixed(3), type, gain }); }
function rng(seed) { let s = seed >>> 0 || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
const CLIPS = {"s20": 34, "s23": 52, "s24": 63, "s14": 49, "s9": 49, "s11": 68, "s10": 66, "s7": 42, "s4": 44, "s0": 40, "s3": 43, "s22": 50, "s1": 50};
const FR = {};
function preloadClips(names) {
  return Promise.all(names.flatMap(n => { FR[n] = []; return Array.from({ length: CLIPS[n] }, (_, i) => new Promise(r => {
    const im = new Image(); im.onload = () => im.decode().then(r, r); im.onerror = r; im.src = `clips/${n}/${String(i + 1).padStart(3, '0')}.jpg`; FR[n][i] = im; })); }));
}
// schedule: [{clip, start, end, speed}] — draws the active clip's frame for time t onto canvas
function clipPlayer(canvas, schedule) {
  const ctx = canvas.getContext('2d');
  return t => {
    let seg = null; for (const s of schedule) if (t >= s.start && t < s.end) seg = s;
    if (!seg) return;
    const n = CLIPS[seg.clip], f = Math.min(n - 1, Math.max(0, Math.floor((t - seg.start) * 30 * (seg.speed || 1)) + (seg.offset || 0)));
    const im = FR[seg.clip][f]; if (im && im.complete) ctx.drawImage(im, 0, 0, canvas.width, canvas.height);
  };
}
