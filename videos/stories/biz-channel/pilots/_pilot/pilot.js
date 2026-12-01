// Pilot composer for the discipline channel: time-based (no words.json), loads ../../_engine/lib.js first.
// A scene.js defines: DUR (s), BG_STYLE ('stick' | 'ink'), draw(t), EV (array of [t, kind]) and optionally VO
// (array of {id, at}). Frame 0 must already show the hook (it is the cover); the last LOOP s cross-fade into frame 0.
const LOOP = .4;
let DRAW = () => {}, EVTS = [], VOS = [];
const fade = (t, a, b, inn = .3, out = .3) => clamp(Math.min((t - a) / inn, (b - t) / out));   // 1 inside [a,b]
const rise = (t, a, d = .35) => (1 - eo((t - a) / d)) * 30;
// rich text: "*word*" = ember, "_word_" = steel. Centered lines, wrapped to max width.
function para(s, x, y, o = {}) {
  const size = o.size || 80, font = o.font || 'Futura', wt = o.wt || 700, lh = o.lh || size * 1.18, max = o.max || 900;
  ctx.save(); ctx.font = `${wt} ${size}px ${font}`; if (o.ls) ctx.letterSpacing = o.ls + 'px';
  let mode = null; const toks = s.split(/\s+/).filter(Boolean).map(w => { if (w === '/') return { w }; let m = mode;
    if (/^[*_]/.test(w)) { m = w[0] === '*' ? C.ember : C.steel; mode = m; w = w.slice(1); }
    if (/[*_][.,!?:;"']*$/.test(w)) { mode = null; w = w.replace(/[*_]([.,!?:;"']*)$/, '$1'); }
    return { w, col: m || o.col || INK(), wd: ctx.measureText(w).width }; });
  const sp = ctx.measureText(' ').width, lines = []; let cur = [], cw = 0;
  toks.forEach(k => { if (k.w === '/') { lines.push(cur); cur = []; cw = 0; return; } const add = (cur.length ? sp : 0) + k.wd; if (cur.length && cw + add > max) { lines.push(cur); cur = []; cw = 0; } cw += (cur.length ? sp : 0) + k.wd; cur.push(k); });
  if (cur.length) lines.push(cur);
  const top = o.valign === 'top' ? y : y - (lines.length - 1) * lh / 2;
  ctx.globalAlpha = o.a == null ? 1 : clamp(o.a); ctx.textBaseline = 'middle';
  lines.forEach((L, i) => { const tw = L.reduce((a, k) => a + k.wd, 0) + sp * (L.length - 1); let xx = o.al === 'left' ? x : x - tw / 2;
    L.forEach(k => { if (o.stroke) { ctx.lineWidth = o.stroke; ctx.strokeStyle = o.sc || BG(); ctx.lineJoin = 'round'; ctx.strokeText(k.w, xx, top + i * lh); } ctx.fillStyle = k.col; ctx.fillText(k.w, xx, top + i * lh); xx += k.wd + sp; }); });
  ctx.restore(); return lines.length * lh;
}
// a beat of text that fades/rises in at a and out at b
function beat(s, t, a, b, x, y, o = {}) { const k = fade(t, a, b, o.inn || .3, o.out || .25); if (k <= 0) return; ctx.save(); ctx.translate(0, a === 0 && t < .4 ? 0 : rise(t, a)); para(s, x, y, { ...o, a: k }); ctx.restore(); }
function inkBg() { ctx.fillStyle = C.ink; ctx.fillRect(0, 0, W, H); }
function paperBg() { ctx.fillStyle = C.paper; ctx.fillRect(0, 0, W, H); ctx.save(); ctx.globalAlpha = .07; ctx.strokeStyle = C.steel; ctx.lineWidth = 2; for (let y = 120; y < H; y += 64) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore(); }
function compose(t) { BOIL = Math.floor(t * 6); STYLE = window.BG_STYLE === 'stick' ? 'stick' : 'charcoal'; ctx.save(); (window.BG_STYLE === 'stick' ? paperBg : inkBg)(); DRAW(t); ctx.restore(); }
window.ready = new Promise(r => window.addEventListener('load', r)).then(() => Promise.all(['700 80px Futura', '500 40px Futura', '700 80px "Marker Felt"', '400 40px "Marker Felt"'].map(f => document.fonts.load(f)))).then(() => {
  DRAW = window.draw; EVTS = window.EV || []; VOS = window.VO || []; if (window.setup) setup();
  return { DUR, EV: EVTS, VO: VOS };
});
window.frame = (t, q = .92) => {
  const left = DUR - t;
  if (left < LOOP) { compose(0); TMP.getContext('2d').drawImage(cv, 0, 0); compose(t); ctx.save(); ctx.globalAlpha = eio(1 - left / LOOP); ctx.drawImage(TMP, 0, 0); ctx.restore(); }
  else compose(t);
  return cv.toDataURL('image/jpeg', q);
};
