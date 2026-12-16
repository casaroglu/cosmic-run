// Winner Stays On · 60 s proof sample (ep 1 cold open + rungs 1-4). 1920x1080, units = metres.
// Script: money-channel/era-battles/FABLE_S1.md section 4b; numbers: era-battles/facts.md
export const meta = { fps: 30, frames: 1650, w: 1920, h: 1080, captions: false };
const FPS = 30, sec = (f) => f / FPS;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (t) => { t = cl(t); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerpV = (A, B, t) => A.map((v, i) => lerp(v, B[i], t));
const SK = 0.8; // card scale: 2.2 * 0.8 = 1.76 m people

const C = {
  hunter: { skin: "#e3b48c", shirt: "#e9dcc0", sleeve: "#e3b48c", pants: "#8a5a32", shoes: "#6b4428", armor: "fur", furCol: "#c98a3a", hat: "wild", hairCol: "#3a2a1a", beard: "#3a2a1a", seed: 3 },
  archer: { skin: "#e3b48c", shirt: "#3f7d4e", pants: "#b89a6a", shoes: "#5a3a22", hat: "hood", hatCol: "#9a7a52", seed: 4 },
  legion: { skin: "#e3b48c", shirt: "#c0392b", sleeve: "#c0392b", pants: "#c0392b", shoes: "#6b4428", armor: "mail", hat: "galea", seed: 6 },
  rider: { skin: "#e3b48c", shirt: "#2f6db5", sleeve: "#2a5f9e", pants: "#3a3344", shoes: "#5a3a22", hat: "steppe", horse: true, quiver: true, seed: 7 },
  knight: { skin: "#e3b48c", shirt: "#8f98a3", sleeve: "#8f98a3", pants: "#7d858f", shoes: "#5f6772", armor: "mail", tabard: "#f4efe4", hat: "nasal", seed: 8 },
  samurai: { skin: "#e3b48c", shirt: "#2b3a6a", sleeve: "#2b3a6a", pants: "#2b3a6a", shoes: "#2b2633", armor: "lamellar", lacquer: "#2b3a6a", lace: "#e07a2a", hat: "kabuto", hatCol: "#2b3a6a", hatBand: "#e07a2a", seed: 9 },
};
const RUNGS = [["HUNTER", "#c98a3a"], ["ARCHER", "#3f7d4e"], ["LEGIONARY", "#c0392b"], ["HORSE ARCHER", "#2f6db5"], ["KNIGHT", "#9aa3ad"], ["SAMURAI", "#2b3a6a"], ["ARQUEBUSIER", "#c9a23a"], ["RIFLEMAN", "#8a7a52"], ["MACHINE GUNNER", "#6b6f78"], ["DRONE", "#e07a2a"]];

let R = {};
function canvasTex(E, w, h, draw) { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); draw(g, w, h); const t = new E.THREE.CanvasTexture(c); t.colorSpace = E.THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
function decal(E, w, d, pos, draw, px = 64) {
  const t = canvasTex(E, Math.round(w * px), Math.round(d * px), draw);
  const m = E.plane(w, d, E.flat("#ffffff", { map: t, transparent: true }), pos, { rot: [-Math.PI / 2, 0, 0], noink: true });
  m.material.depthWrite = false; m.renderOrder = 2; m.castShadow = false; m.receiveShadow = false; return m;
}
function post(E, x, z, txt, col) {
  const grp = E.group(null, [x, 0, z]);
  E.box(0.1, 1.5, 0.1, E.mat("#6b4428"), [0, 0, 0], { parent: grp });
  const t = canvasTex(E, 512, 200, (g, w, h) => { g.fillStyle = col; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 30); g.fill(); g.lineWidth = 12; g.strokeStyle = "#1a1418"; g.stroke();
    g.fillStyle = "#ffffff"; g.font = "900 96px CizgiFont, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 6); });
  const m = E.label(t, 3.0, 1.17, [0, 2.0, 0], { lit: false, parent: grp }); m.userData.noink = true; m.userData.bill = true; return grp;
}

export function build(E) {
  const { S, T } = E;
  R.cam = E.camera; R.THREE = E.THREE;
  R.ground = E.ground(T.grass("#9cb468"), 3000, 0.2, [0, -0.02, 0]); R.ground.userData.noink = true; S.clouds();
  for (const [k, v] of Object.entries(C)) E.actor(k, v, { wide: k === "rider" ? 2.4 : 1.6 });
  R.target = E.group(null, [20, 0, -0.6]);
  E.cyl(0.45, 0.5, 0.9, E.mat("#d9b860", { map: T.plaster("#d9b860") }), [0, 0, 0], { parent: R.target, seg: 16 });
  R.post20 = post(E, 20, 1.2, "20 m", "#c98a3a"); R.post25 = post(E, 25, 1.2, "25 m", "#c98a3a");
  R.band = decal(E, 20, 6, [20, 0.01, 0], (g, w, h) => { g.fillStyle = "rgba(70,170,90,0.55)"; g.fillRect(0, 0, w, h); g.fillStyle = "#ffffff"; g.fillRect(0, 0, 10, h); g.fillRect(w - 10, 0, 10, h); });
  R.hatch = decal(E, 10, 6, [35, 0.012, 0], (g, w, h) => { g.fillStyle = "rgba(200,50,40,0.35)"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(200,40,30,0.9)"; g.lineWidth = 10; for (let x = -h; x < w; x += 40) { g.beginPath(); g.moveTo(x, h); g.lineTo(x + h, 0); g.stroke(); } });
  R.post30 = post(E, 30, -3.4, "30 m", "#3f7d4e"); R.post50 = post(E, 10, -3.4, "50 m", "#3f7d4e"); R.postNC = post(E, 35, 3.4, "NO COVER", "#c8321e");
  R.set2 = [R.band, R.hatch, R.post30, R.post50, R.postNC];
  R.set1 = [R.post20, R.post25];
  R.spear = E.group(null, [0, 0, 0]); E.cyl(0.03, 0.03, 2.4, E.mat("#8a5a32"), [0, 0, 0], { parent: R.spear, seg: 6, rot: [0, 0, Math.PI / 2], center: true });
  R.arrows = []; for (let i = 0; i < 8; i++) { const a = E.group(null, [0, -5, 0]); E.cyl(0.03, 0.03, 0.85, E.mat("#e8d4a8"), [0, 0, 0], { parent: a, seg: 5, rot: [0, 0, Math.PI / 2], center: true }); E.box(0.16, 0.12, 0.02, E.mat("#e04848"), [0.36, -0.06, 0], { parent: a }); R.arrows.push(a); }
  R.pilum = E.group(null, [0, -5, 0]); E.cyl(0.025, 0.025, 2.0, E.mat("#8a5a32"), [0, 0, 0], { parent: R.pilum, seg: 6, rot: [0, 0, Math.PI / 2], center: true });
  R.img = {}; for (const [k, src] of [["arrow", "img/met_717707_arrowhead.jpg"], ["shield", "img/yale_5959_scutum.jpg"], ["bow", "img/met_32139_bow.jpg"]]) { const im = new Image(); im.src = "../" + src; R.img[k] = im; }
}

// ---------- overlays (1920x1080 space; k = w/1920) ----------
const FNT = (px, k, w = 900) => `${w} ${Math.round(px * k)}px CizgiFont, Nunito, sans-serif`;
function outlined(g, txt, x, y, px, k, fill, lw = 12, align = "center") { g.font = FNT(px, k); g.textAlign = align; g.textBaseline = "middle"; g.lineJoin = "round"; if (lw) { g.lineWidth = lw * k; g.strokeStyle = "#1a1418"; g.strokeText(txt, x, y); } g.fillStyle = fill; g.fillText(txt, x, y); }
function ladder(g, k, lit, champ, flick = 0, a = 1) {
  if (a <= 0) return; g.save(); g.globalAlpha = a;
  const x = 24 * k, y0 = 150 * k, rh = 72 * k, wdt = 290 * k;
  g.fillStyle = "rgba(20,16,24,0.72)"; g.beginPath(); g.roundRect(x - 10 * k, y0 - 56 * k, wdt + 20 * k, rh * 10 + 70 * k, 22 * k); g.fill();
  g.font = FNT(28, k, 900); g.fillStyle = "#ffcf4a"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("THE LADDER", x + 12 * k, y0 - 28 * k);
  RUNGS.forEach(([name, col], i) => { const y = y0 + (9 - i) * rh, on = i < lit, me = i === champ;
    let al = on ? 1 : 0.32; if ((i === 4 || i === 5) && flick > 0) al = flick > 0.75 ? 0.32 : (Math.floor(flick * 24) % 2 ? 0.9 : 0.3);
    g.globalAlpha = a * al; g.fillStyle = me ? "#ffcf4a" : on ? col : "#3a3644"; g.beginPath(); g.roundRect(x, y, wdt, rh - 10 * k, 12 * k); g.fill();
    g.fillStyle = me ? "#1a1418" : "#ffffff"; g.font = FNT(25, k, 900); g.textAlign = "left"; g.fillText(me ? `★  ${name}` : `${i + 1}   ${name}`, x + 16 * k, y + (rh - 10 * k) / 2); });
  g.restore();
}
function statCard(g, k, w, t, title, l1, l2, col) {
  if (t <= 0) return; const s = ease(t / 0.35), out = t > 4.2 ? ease((t - 4.2) / 0.4) : 0; if (out >= 1) return;
  const cw = 560 * k, ch = 200 * k, x = w - cw - 40 * k, y = 1080 * k - ch - 40 * k + (1 - s + out) * 280 * k;
  g.save(); g.fillStyle = "#f6efe0"; g.strokeStyle = "#1a1418"; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(x, y, cw, ch, 22 * k); g.fill(); g.stroke();
  g.fillStyle = col; g.beginPath(); g.roundRect(x, y, 28 * k, ch, [22 * k, 0, 0, 22 * k]); g.fill();
  g.fillStyle = "#1a1418"; g.textAlign = "left"; g.textBaseline = "middle"; g.font = FNT(44, k); g.fillText(title, x + 56 * k, y + 52 * k);
  g.font = FNT(30, k, 700); g.fillStyle = "#4a4450"; g.fillText(l1, x + 56 * k, y + 108 * k);
  g.font = FNT(36, k, 900); g.fillStyle = col; g.fillText(l2, x + 56 * k, y + 158 * k); g.restore();
}
function stamp(g, k, w, h, t, txt, col = "#ffcf4a", y = 0.24) {
  if (t <= 0 || t > 2.2) return; const s = t < 0.18 ? 2.2 - 1.2 * (t / 0.18) : 1, a = t > 1.8 ? 1 - (t - 1.8) / 0.4 : 1;
  g.save(); g.globalAlpha = a; g.translate(w / 2, h * y); g.rotate(-0.05); g.scale(s, s);
  g.font = FNT(110, k); const tw = g.measureText(txt).width; g.fillStyle = "#1a1418"; g.fillRect(-tw / 2 - 40 * k, -78 * k, tw + 80 * k, 156 * k);
  g.strokeStyle = col; g.lineWidth = 10 * k; g.strokeRect(-tw / 2 - 28 * k, -66 * k, tw + 56 * k, 132 * k); outlined(g, txt, 0, 6 * k, 110, k, col, 0); g.restore();
}
function dossier(g, k, w, t, dur, im, title, l1, credit) {
  if (t <= 0 || t > dur || !im || !im.complete || !im.naturalWidth) return; const s = ease(t / 0.3), o = t > dur - 0.3 ? ease((t - dur + 0.3) / 0.3) : 0;
  const ph = 560 * k, pw = ph * im.naturalWidth / im.naturalHeight, cw = Math.max(pw + 48 * k, 620 * k), ch = ph + 190 * k;
  const x = w / 2 - cw / 2 + 120 * k, y = 50 * k - (1 - s) * 40 * k;
  g.save(); g.globalAlpha = s * (1 - o); g.translate(x + cw / 2, y + ch / 2); g.rotate(0.02); g.translate(-(x + cw / 2), -(y + ch / 2));
  g.fillStyle = "#fbf8ef"; g.strokeStyle = "#1a1418"; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(x, y, cw, ch, 10 * k); g.fill(); g.stroke();
  g.drawImage(im, x + (cw - pw) / 2, y + 24 * k, pw, ph);
  g.fillStyle = "#1a1418"; g.textAlign = "left"; g.textBaseline = "middle"; g.font = FNT(34, k); g.fillText(title, x + 26 * k, y + ph + 66 * k);
  g.font = FNT(26, k, 700); g.fillStyle = "#4a4450"; g.fillText(l1, x + 26 * k, y + ph + 112 * k);
  g.font = FNT(19, k, 700); g.fillStyle = "#7a7480"; g.fillText(credit, x + 26 * k, y + ph + 152 * k);
  g.fillStyle = "#c8321e"; g.beginPath(); g.roundRect(x + cw - 200 * k, y + 34 * k, 176 * k, 40 * k, 8 * k); g.fill(); g.fillStyle = "#ffffff"; g.font = FNT(22, k); g.textAlign = "center"; g.fillText("REAL OBJECT", x + cw - 112 * k, y + 55 * k); g.restore();
}
function caption(g, k, w, h, t, dur, txt, small) {
  if (t <= 0 || t > dur) return; const a = Math.min(1, t / 0.25, (dur - t) / 0.3);
  g.save(); g.globalAlpha = a; g.font = FNT(54, k); const tw = Math.max(g.measureText(txt).width, small ? 700 * k : 0); g.fillStyle = "rgba(20,16,24,0.82)"; g.beginPath(); g.roundRect(w / 2 - tw / 2 - 34 * k, h - 200 * k, tw + 68 * k, small ? 150 * k : 96 * k, 18 * k); g.fill();
  outlined(g, txt, w / 2, h - 152 * k, 54, k, "#ffcf4a", 0); if (small) { g.font = FNT(32, k, 700); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.fillText(small, w / 2, h - 90 * k); } g.restore();
}
function source(g, k, w, h, txt, a = 1) { if (a <= 0) return; g.save(); g.globalAlpha = 0.9 * cl(a); g.font = FNT(28, k, 700); g.textAlign = "right"; g.textBaseline = "bottom"; g.fillStyle = "#ffffff"; g.shadowColor = "#000"; g.shadowBlur = 6 * k; g.fillText(txt, w - 40 * k, h - 14 * k); g.restore(); }
function proj(p, w, h) { const v = new R.THREE.Vector3(...p).project(R.cam); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h]; }
function beltFly(g, k, w, h, t, from, to) {
  if (t <= 0 || t > 1) return; const A = proj(from, w, h), B = proj(to, w, h), e = ease(t), x = lerp(A[0], B[0], e), y = lerp(A[1], B[1], e) - Math.sin(Math.PI * e) * 260 * k;
  g.save(); g.translate(x, y); g.rotate(e * 6.28); g.fillStyle = "#c8321e"; g.strokeStyle = "#1a1418"; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(-90 * k, -18 * k, 180 * k, 36 * k, 10 * k); g.fill(); g.stroke();
  g.fillStyle = "#f2c23a"; g.beginPath(); g.ellipse(0, 0, 48 * k, 38 * k, 0, 0, 6.3); g.fill(); g.stroke(); outlined(g, "★", 0, 3 * k, 46, k, "#c8321e", 0); g.restore();
}
function arrowCounter(g, k, w, n, a = 1) { if (a <= 0) return; g.save(); g.globalAlpha = cl(a); g.translate(w - 40 * k, 40 * k); g.scale(1.55, 1.55); g.translate(-(w - 40 * k), -40 * k); const x = w - 520 * k, y = 40 * k;
  g.fillStyle = "rgba(20,16,24,0.78)"; g.beginPath(); g.roundRect(x, y, 480 * k, 170 * k, 18 * k); g.fill();
  g.font = FNT(40, k); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(`ARROWS ${n}`, x + 24 * k, y + 40 * k);
  for (let i = 0; i < 14; i++) { const xx = x + 36 * k + i * 30 * k, on = i < n; g.strokeStyle = on ? "#f2d49a" : "#4a4450"; g.lineWidth = 5 * k; g.beginPath(); g.moveTo(xx, y + 118 * k); g.lineTo(xx, y + 74 * k); g.stroke(); g.fillStyle = on ? "#e04848" : "#4a4450"; g.fillRect(xx - 6 * k, y + 110 * k, 12 * k, 12 * k); }
  g.font = FNT(20, k, 700); g.fillStyle = "#cfc8d6"; g.fillText("Example quiver: the Iceman's (14 arrows)", x + 24 * k, y + 148 * k); g.restore(); }
function camel(g, x, y, k) { g.save(); g.translate(x, y); g.scale(k, k); g.fillStyle = "#c89a5a"; g.strokeStyle = "#1a1418"; g.lineWidth = 5;
  g.beginPath(); g.ellipse(0, 0, 60, 30, 0, 0, 6.3); g.fill(); g.stroke(); g.beginPath(); g.ellipse(-10, -26, 24, 20, 0, 3.14, 6.28); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(50, -10); g.lineTo(78, -50); g.lineTo(96, -46); g.lineTo(66, 0); g.fill(); g.stroke();
  for (const lx of [-40, -20, 20, 40]) { g.beginPath(); g.moveTo(lx, 20); g.lineTo(lx, 70); g.lineWidth = 9; g.stroke(); }
  g.fillStyle = "#8a5a32"; g.fillRect(-40, -12, 30, 30); g.strokeRect(-40, -12, 30, 30); g.restore(); }
function topMap(g, k, w, h, t) {
  const a = Math.min(1, t / 0.3); if (a <= 0) return; g.save(); g.globalAlpha = a;
  g.fillStyle = "#cdb98a"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(120,100,60,0.25)"; g.lineWidth = 2 * k; for (let x = 0; x < w; x += 80 * k) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 80 * k) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  const cx = w * 0.52, cy = h * 0.5, mpx = 16 * k;
  g.fillStyle = "rgba(192,57,43,0.18)"; g.beginPath(); g.arc(cx, cy, 20 * mpx, 0, 6.3); g.fill(); g.setLineDash([16 * k, 12 * k]); g.strokeStyle = "#c0392b"; g.lineWidth = 5 * k; g.beginPath(); g.arc(cx, cy, 20 * mpx, 0, 6.3); g.stroke(); g.beginPath(); g.arc(cx, cy, 15 * mpx, 0, 6.3); g.stroke(); g.setLineDash([]);
  outlined(g, "JAVELIN 15–20 m", cx, cy + 20 * mpx + 36 * k, 34, k, "#ffffff", 8);
  g.fillStyle = "#c0392b"; g.strokeStyle = "#1a1418"; g.lineWidth = 5 * k; g.beginPath(); g.arc(cx, cy, 16 * k, 0, 6.3); g.fill(); g.stroke();
  const ang = t * 1.1, rr = 29 * mpx, bx = cx + Math.cos(ang) * rr, by = cy + Math.sin(ang) * rr * 0.85;
  g.strokeStyle = "rgba(47,109,181,0.5)"; g.lineWidth = 6 * k; g.beginPath(); for (let i = 0; i < 30; i++) { const aa = ang - i * 0.03; const px = cx + Math.cos(aa) * rr, py = cy + Math.sin(aa) * rr * 0.85; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke();
  g.fillStyle = "#2f6db5"; g.beginPath(); g.arc(bx, by, 18 * k, 0, 6.3); g.fill(); g.strokeStyle = "#1a1418"; g.stroke();
  const fa = (t * 2.2) % 1; g.strokeStyle = "#5a3a22"; g.lineWidth = 4 * k; g.beginPath(); g.moveTo(lerp(bx, cx, fa), lerp(by, cy, fa)); g.lineTo(lerp(bx, cx, Math.min(1, fa + 0.1)), lerp(by, cy, Math.min(1, fa + 0.1))); g.stroke();
  outlined(g, "GALLOP about 40 km/h", bx, by - 46 * k, 30, k, "#ffffff", 8);
  const ct = t - 4.9; if (ct > 0) { const camX = lerp(w + 100 * k, w * 0.84, ease(ct / 1.0)); camel(g, camX, h * 0.22, k); if (ct > 1.0) outlined(g, "ARROWS +", camX, h * 0.22 + 110 * k, 34, k, "#3fbf6a", 8); }
  g.font = FNT(24, k, 700); g.fillStyle = "#4a3a20"; g.textAlign = "left"; g.fillText("illustrative · not to scale", 40 * k, h - 40 * k);
  outlined(g, "TOP VIEW", w - 160 * k, h - 50 * k, 34, k, "#ffffff", 8); g.restore();
}

// ---------- shots ----------
export function frame(f, E) {
  const t = sec(f), A = [], FX = [], OV = [];
  let cam, light = "day", ladLit = 1, champ = 0, flick = 0, ladA = 1;
  const id = (s) => ({ blink: E.blink(f, s), ...E.idle(f, s) });
  [...R.set1, ...R.set2].forEach((m) => (m.visible = false)); R.target.visible = false; R.spear.visible = false; R.arrows.forEach((a) => (a.visible = false)); R.pilum.visible = false;
  const payoff = (k0) => {
    light = "golden"; ladLit = 4; champ = 3;
    A.push({ id: "rider", pos: [0.6, 0, 0], scale: SK * 1.25, turn: 0.1, st: { face: "grin", arms: "point", belt: true, gallop: 0.25, prop: { kind: "recurve", draw: 0.2, ang: 0, s: 1.3 }, ...id(7) } });
    A.push({ id: "knight", pos: [3.1, 0.08, -2.6], scale: SK, roll: Math.PI / 2 * 0.98, turn: 0.2, st: { face: "sad", arms: "hang", blink: 1 } });
    A.push({ id: "samurai", pos: [2.4, 0, -1.2], scale: SK, turn: -0.2, st: { face: "determined", arms: "holdR", prop: { kind: "bow", ang: 30, s: 1.3, arrow: false }, ...id(9) } });
    cam = { pos: lerpV([1.4, 1.6, 9.5], [1.7, 1.45, 5.8], ease(k0)), look: [1.7, 1.35, -0.6], fov: 38 };
  };
  if (t < 7.6) { payoff(t / 7.6); OV.push((g, w, h) => { const k = w / 1920; if (t > 5.5) stamp(g, k, w, h, Math.min(t - 5.5, 1.6), "WINNER STAYS ON", "#ffcf4a", 0.18); if (t < 0.5) { g.fillStyle = `rgba(0,0,0,${1 - t / 0.5})`; g.fillRect(0, 0, w, h); } }); }
  else if (t < 16.6) { // rung 1: hunter range test
    ladLit = 1; champ = 0; R.target.visible = true; R.post20.visible = t > 10.4; R.post25.visible = t > 14.4;
    const thrown = t > 12.6, fl = cl((t - 12.6) / 0.9);
    A.push({ id: "hunter", pos: [0, 0, 0], scale: SK, turn: 0.35, st: { face: thrown ? (t > 13.6 ? "sad" : "determined") : "smug", arms: thrown ? "point" : "holdR", belt: true, prop: thrown ? null : { kind: "spear", ang: t > 12.1 ? 70 : 8 }, ...id(3) } });
    if (thrown) { R.spear.visible = true; const x = lerp(0.6, 18.4, fl), y = 1.5 + Math.sin(Math.PI * fl) * 3.0; R.spear.position.set(x, fl >= 1 ? 0.55 : y, lerp(0, 1.0, fl)); R.spear.rotation.set(0, 0, fl >= 1 ? -0.5 : 0.4 - fl * 0.9); }
    cam = t < 10.2 ? { pos: [1.6, 1.5, 5.4], look: [0.6, 1.2, 0], fov: 38 } : E.camAt(f, [{ f: 306, pos: [-4, 1.7, 4.5], look: [10, 1.0, -5], fov: 40 }, { f: 498, pos: [-3.4, 1.7, 4.2], look: [11, 1.0, -4.6], fov: 38 }]);
    OV.push((g, w, h) => { const k = w / 1920; statCard(g, k, w, t - 8.2, "STONE AGE HUNTER", "Wooden spear, thrown by hand", "REACH about 20 m", "#c98a3a");
      caption(g, k, w, h, t - 10.4, 3.7, "20 m · 17% hit"); caption(g, k, w, h, t - 14.4, 2.2, "25 m · 0% hit");
      source(g, k, w, h, "Throwing test: Milks et al., 2019 (expert throwers)", (t - 10.4) * 2); });
  }
  else if (t < 25.9) { // rung 2: archer at x=60, hunter at x=20
    ladLit = t > 24.6 ? 2 : 1; champ = t > 24.6 ? 1 : 0; R.set2.forEach((m) => (m.visible = true));
    const run = t > 22.8, tip = cl((t - 24.0) / 0.35), hx = run ? 20 + Math.min(t - 22.8, 1.2) * 4.5 : 20;
    const walkIn = cl((t - 16.6) / 2.2), ax = lerp(64, 60, ease(walkIn));
    A.push({ id: "hunter", pos: [hx, 0, 0], scale: SK, roll: tip * Math.PI / 2 * 0.98, turn: 0.2, st: { face: tip > 0 ? "shock" : run ? "scared" : "determined", arms: run ? "up" : "holdR", legs: run && tip <= 0 ? "run" : "stand", phase: t * 2.4, belt: t < 24.6, prop: run ? null : { kind: "spear", ang: 8 }, ...id(3) } });
    A.push({ id: "archer", pos: [ax, 0, 0], scale: SK, flip: true, turn: -0.3, st: { face: t > 24.4 ? "grin" : "sly", arms: walkIn < 1 ? "hang" : "point", legs: walkIn < 1 ? "walk" : "stand", phase: t * 1.6, belt: t > 25.2, prop: { kind: "bow", draw: walkIn < 1 ? 0 : 0.5 + 0.3 * Math.sin(t * 6), ang: 0, s: 1.1, arrow: walkIn >= 1 }, ...id(4) } });
    R.arrows.forEach((a, i) => { const ti = 22.9 + i * 0.16; if (t > ti && i < 6) { a.visible = true; const fl = cl((t - ti) / 0.35); a.position.set(lerp(hx + 4, hx + 1.2 + (i % 3) * 0.7, fl), fl < 1 ? 1.6 + Math.sin(Math.PI * fl) * 0.8 : 0.25, i % 2 ? 0.5 : -0.4); a.rotation.set(0, 0, fl < 1 ? 0.1 : 0.7); } });
    if (tip > 0 && tip < 1) FX.push({ kind: "dust", pos: [hx, 0.5, 0.3], size: 1.4, t: tip });
    if (t > 24.35 && t < 25.6) FX.push({ kind: "stars", pos: [hx - 0.6, 0.9, 0.4], size: 1.3, t: t - 24.35 });
    cam = t < 19.2 ? { pos: [58.6, 1.5, 4.6], look: [60.4, 1.2, 0], fov: 38 } : t < 22.6 ? E.camAt(f, [{ f: 576, pos: [37, 26, 30], look: [37, 0, -2], fov: 50 }, { f: 678, pos: [36, 23, 27], look: [36, 0, -2], fov: 50 }]) : { pos: [hx + 2.6, 1.5, 5.6], look: [hx + 1.6, 1.1, 0], fov: 40 };
    OV.push((g, w, h) => { const k = w / 1920; statCard(g, k, w, t - 17.2, "ARCHER", "Yew bow, 1.82 m", "REACH 30–50 m", "#3f7d4e");
      dossier(g, k, w, t - 16.9, 2.0, R.img.arrow, "Stone arrowhead", "Italian peninsula, c. 10,000–5000 BC", "The Met, Gift of Garrett C. Pier, 1908 · Public domain");
      source(g, k, w, h, "Range: South Tyrol Museum of Archaeology (experiments)", t > 19.2 && t < 22.6 ? 1 : 0);
      if (t > 24.6) { beltFly(g, k, w, h, (t - 24.6) / 0.6, [hx, 0.4, 0], [60, 1.2, 0]); stamp(g, k, w, h, t - 24.9, "REACH", "#3f7d4e"); } });
  }
  else if (t < 37.3) { // rung 3: legionary vs archer at x=12
    ladLit = t > 36.4 ? 3 : 2; champ = t > 36.4 ? 2 : 1;
    const walk = cl((t - 26.0) / 9.6), lx = lerp(4.5, 10.6, walk), shot = cl((t - 30.4) / 5.0), n = Math.max(0, 14 - Math.floor(shot * 14.99)), tip = cl((t - 36.0) / 0.35);
    const sa = []; for (let i = 0; i < 12 - Math.max(0, n - 2); i++) sa.push([-60 + ((i * 37) % 110), -140 + ((i * 61) % 260), 160 + ((i * 23) % 40)]);
    A.push({ id: "legion", pos: [lx, 0, 0], scale: SK, turn: 0.3, st: { face: n < 10 && t < 35.4 ? "smug" : "determined", arms: "hold", legs: walk < 1 ? "walk" : "stand", phase: t * 1.5, belt: t > 36.8, prop: { kind: "pilum", ang: 10 }, prop2: { kind: "scutum", s: 1.0, dx: 30, dy: -60, arrows: t > 30.6 ? sa : [] }, ...id(6) } });
    A.push({ id: "archer", pos: [12, 0, 0], scale: SK, flip: true, roll: -tip * Math.PI / 2 * 0.98, turn: -0.3, st: { face: tip > 0 || t > 35.5 ? "shock" : t > 33 ? "nervous" : "think", arms: "point", belt: t < 36.4, prop: { kind: "bow", draw: n > 0 && t < 35.4 ? 0.4 + 0.4 * Math.abs(Math.sin(t * 8)) : 0, ang: 0, s: 1.1, arrow: n > 0 }, ...id(4) } });
    if (tip > 0 && tip < 1) FX.push({ kind: "dust", pos: [12, 0.5, 0.3], size: 1.4, t: tip });
    if (t > 36.3) FX.push({ kind: "stars", pos: [12.6, 0.9, 0.4], size: 1.3, t: t - 36.3 });
    { const hw = (12 - lx) / 2 + 2.0, cx = (lx + 12) / 2 - 0.5, d = 6.5; cam = { pos: [cx, 1.5, d], look: [cx, 1.2, 0], fov: Math.max(24, 2 * Math.atan(hw / 1.78 / d) * 180 / Math.PI) }; }
    OV.push((g, w, h) => { const k = w / 1920; statCard(g, k, w, t - 26.4, "ROMAN LEGIONARY", "Curved shield + javelin", "REACH 15–20 m", "#c0392b");
      dossier(g, k, w, t - 27.2, 3.0, R.img.shield, "Roman shield, Dura-Europos", "105.5 × 41 cm · three layers of glued wood", "Yale University Art Gallery · Public domain (CC0)");
      if (t > 30.3) arrowCounter(g, k, w, n, Math.min((t - 30.3) * 3, (37.2 - t) * 3));
      if (t > 36.4) { beltFly(g, k, w, h, (t - 36.4) / 0.6, [12, 0.4, 0], [10.6, 1.2, 0]); stamp(g, k, w, h, t - 36.6, "PROTECTION", "#c0392b"); } });
  }
  else if (t < 50.3) { // rung 4: horse archer
    ladLit = t > 48.8 ? 4 : 3; champ = t > 48.8 ? 3 : 2; ladA = t > 39.3 && t < 46.1 ? 0 : 1;
    if (t < 39.3) {
      const p = cl((t - 37.4) / 0.8), x = lerp(16, 1.5, ease(p));
      A.push({ id: "legion", pos: [-1.6, 0, -1.2], scale: SK, turn: 0.3, st: { face: "shock", arms: "hold", belt: true, prop: { kind: "pilum", ang: 10 }, prop2: { kind: "scutum", s: 1.0, dx: 30, dy: -60 }, look: Math.sin(t * 3), blink: 0 } });
      A.push({ id: "rider", pos: [x, 0, 1], scale: SK * 1.25, flip: true, turn: 0, st: { face: "grin", arms: "point", gallop: (t * 2.6) % 1, prop: { kind: "recurve", draw: 0.5, ang: 0, s: 1.3 }, ...id(7) } });
      cam = { pos: [0.2, 1.5, 7.2], look: [0.2, 1.3, -0.4], fov: 40 };
    } else {
      const ang = t * 0.9, rx = Math.cos(ang) * 4.2 + 0.5, rz = Math.sin(ang) * 2.2 - 3.2;
      const sa = []; for (let i = 0; i < 16; i++) sa.push([-70 + ((i * 37) % 140), -160 + ((i * 61) % 300), 150 + ((i * 29) % 60)]);
      A.push({ id: "legion", pos: [0, 0, 0], scale: SK, turn: 0.3, st: { face: "sad", arms: "hold", legs: "sit", belt: t < 48.8, prop2: { kind: "scutum", s: 1.0, dx: 30, dy: -40, arrows: sa }, ...id(6) } });
      A.push({ id: "rider", pos: [rx, 0, rz], scale: SK * 1.25, flip: Math.sin(ang) > 0, turn: 0, st: { face: "grin", arms: "point", belt: t > 49.3, gallop: (t * 2.6) % 1, prop: { kind: "recurve", draw: 0.5, ang: 0, s: 1.3 }, ...id(7) } });
      R.pilum.visible = true; R.pilum.position.set(1.8, 0.06, 1.4); R.pilum.rotation.set(0, 0.4, 0.05);
      cam = { pos: [1.2, 1.7, 6.6], look: [0.6, 1.1, -1.8], fov: 44 };
    }
    OV.push((g, w, h) => { const k = w / 1920; statCard(g, k, w, t - 38.0, "HORSE ARCHER", "Composite bow, on horseback", "SPEED about 40 km/h", "#2f6db5");
      if (t > 39.3 && t < 46.1) topMap(g, k, w, h, t - 39.3);
      caption(g, k, w, h, t - 46.2, 3.9, "CARRHAE · 53 BC", t > 47.1 ? "Plutarch: about 20,000 Romans killed" : "");
      if (t > 48.8) { beltFly(g, k, w, h, (t - 48.8) / 0.6, [0, 0.6, 0], [Math.cos(t * 0.9) * 4.2 + 0.5, 2.0, Math.sin(t * 0.9) * 2.2 - 3.2]); stamp(g, k, w, h, t - 49.1, "MOBILITY", "#2f6db5"); } });
  }
  else { payoff(1); flick = cl((t - 51.0) / 1.6);
    OV.push((g, w, h) => { const k = w / 1920; if (t > 51.0) { g.save(); g.font = FNT(22, k); g.fillStyle = "#ffcf4a"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("★ = CHAMPION, ON OUR LADDER", 30 * k, (150 + 10 * 72 + 50) * k); g.restore(); }
      if (t > 54.5) { g.fillStyle = `rgba(0,0,0,${cl((t - 54.5) / 0.25)})`; g.fillRect(0, 0, w, h); } }); }
  return { cam, light, actors: A, fx: FX, focusPt: cam.look, overlay: (g, w, h, s) => { ladder(g, w / 1920, ladLit, champ, flick, ladA); OV.forEach((o) => o(g, w, h, s)); } };
}
