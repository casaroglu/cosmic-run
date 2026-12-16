// Winner Stays On · episode template engine. A chapter = list of beats {t0,t1,shot,...params}.
// Templates documented in money-channel/era-battles/SHOT_TEMPLATES.md. Units = metres, 1920x1080.
import { card, DRAW as DRAWS } from "./props3d.js";
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = (t) => { t = cl(t); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerpV = (A, B, t) => A.map((v, i) => lerp(v, B[i], t));
const SK = 0.8, INK = "#1a1418";

// ---------- cast ----------
export const CAST = {
  hunter: { spec: { skin: "#e3b48c", shirt: "#e9dcc0", sleeve: "#e3b48c", pants: "#8a5a32", shoes: "#6b4428", armor: "fur", furCol: "#c98a3a", hat: "wild", hairCol: "#3a2a1a", beard: "#3a2a1a", seed: 3 }, prop: { kind: "spear", ang: 8 }, wpn: "spear", col: "#c98a3a", name: "HUNTER" },
  archer: { spec: { skin: "#e3b48c", shirt: "#3f7d4e", pants: "#b89a6a", shoes: "#5a3a22", hat: "hood", hatCol: "#9a7a52", seed: 4 }, prop: { kind: "bow", ang: 0, s: 1.1 }, wpn: "arrow", col: "#3f7d4e", name: "ARCHER" },
  legion: { spec: { skin: "#e3b48c", shirt: "#c0392b", sleeve: "#c0392b", pants: "#c0392b", shoes: "#6b4428", armor: "mail", hat: "galea", seed: 6 }, prop: { kind: "pilum", ang: 10 }, prop2: { kind: "scutum", s: 1.0, dx: 30, dy: -60 }, wpn: "pilum", col: "#c0392b", name: "LEGIONARY" },
  rider: { spec: { skin: "#e3b48c", shirt: "#2f6db5", sleeve: "#2a5f9e", pants: "#3a3344", shoes: "#5a3a22", hat: "steppe", horse: true, quiver: true, seed: 7 }, prop: { kind: "recurve", draw: 0.3, ang: 0, s: 1.3 }, wpn: "arrow", col: "#2f6db5", name: "HORSE ARCHER", horse: true },
  knight: { spec: { skin: "#e3b48c", shirt: "#8f98a3", sleeve: "#8f98a3", pants: "#7d858f", shoes: "#5f6772", armor: "mail", tabard: "#f4efe4", chevron: "#e0b030", hat: "nasal", hatCol: "#b9c2cc", horse: true, horseCol: "#c9ccd2", maneCol: "#6a6e78", trapper: "#f4efe4", saddle: "#c8a032", seed: 8 }, prop: { kind: "lance", ang: 70, pennant: "#e0b030" }, wpn: "lance", col: "#9aa3ad", name: "KNIGHT", horse: true },
  samurai: { spec: { skin: "#e3b48c", shirt: "#2b3a6a", sleeve: "#2b3a6a", pants: "#2b3a6a", shoes: "#2b2633", armor: "lamellar", lacquer: "#2b3a6a", lace: "#e07a2a", hat: "kabuto", hatCol: "#2b3a6a", hatBand: "#e07a2a", crest: "#f2c23a", horse: true, horseCol: "#3a2a20", blanket: "#e07a2a", seed: 9 }, prop: { kind: "yumi", draw: 0.3, ang: 0, s: 1.1, arrow: true }, wpn: "arrow", col: "#2b3a6a", name: "SAMURAI", horse: true },
  arq: { spec: { skin: "#e3b48c", shirt: "#c9a23a", sleeve: "#b08a2a", pants: "#6b4428", shoes: "#3a2a1a", jacket: "#c9a23a", hat: "brim", hatCol: "#2b2633", hatBand: "#c8321e", seed: 10 }, prop: { kind: "musket", ang: 78, rest: true, match: true }, wpn: "bullet", col: "#c9a23a", name: "ARQUEBUSIER" },
  rifleman: { spec: { skin: "#e3b48c", shirt: "#8a7a52", sleeve: "#7d6e48", pants: "#8a7a52", shoes: "#4a3a2a", belt: "#5a4a32", hat: "softcap", hatCol: "#7d6e48", seed: 11 }, prop: { kind: "boltrifle", ang: 88 }, wpn: "bullet", col: "#8a7a52", name: "RIFLEMAN" },
  mg: { spec: { skin: "#e3b48c", shirt: "#6b6f78", sleeve: "#5f636c", pants: "#5f636c", shoes: "#2b2b30", jacket: "#6b6f78", buttons: "#c9b46a", hat: "brodie", hatCol: "#6a7060", seed: 12 }, prop: null, wpn: "mg", col: "#6b6f78", name: "MACHINE GUNNER" },
  op: { spec: { skin: "#e3b48c", shirt: "#1f8a8a", sleeve: "#1f8a8a", pants: "#2b2f3a", shoes: "#1a1418", hat: "goggles", seed: 13 }, prop: { kind: "tablet" }, wpn: "drone", col: "#e07a2a", name: "DRONE" },
};
CAST.knightF = { ...CAST.knight, spec: { ...CAST.knight.spec, horse: false }, prop: null, horse: false };
CAST.riderF = { ...CAST.rider, spec: { ...CAST.rider.spec, horse: false }, prop: null, horse: false };
CAST.samuraiF = { ...CAST.samurai, spec: { ...CAST.samurai.spec, horse: false }, prop: null, horse: false };
export const RUNG_IDS = ["hunter", "archer", "legion", "rider", "knight", "samurai", "arq", "rifleman", "mg", "op"];
export let RUNGS = RUNG_IDS.map((k) => [CAST[k].name, CAST[k].col]);
export function setRungs(list) { RUNGS = list; }

let R = {};
function canvasTex(E, w, h, draw) { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); draw(g, w, h); const t = new E.THREE.CanvasTexture(c); t.colorSpace = E.THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
function post(E, txt, col) {
  const grp = E.group(null, [0, -50, 0]); E.box(0.1, 1.5, 0.1, E.mat("#6b4428"), [0, 0, 0], { parent: grp });
  const t = canvasTex(E, 512, 200, (g, w, h) => { g.fillStyle = col; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 30); g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); g.fillStyle = "#ffffff"; g.font = "900 96px CizgiFont, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, w / 2, h / 2 + 6); });
  const m = E.label(t, 2.4, 0.94, [0, 2.0, 0], { lit: false, parent: grp }); m.userData.noink = true; m.userData.bill = true; return grp;
}
function stick(E, len, col, rad = 0.03, fl = null) { const a = E.group(null, [0, -50, 0]); E.cyl(rad, rad, len, E.mat(col), [0, 0, 0], { parent: a, seg: 6, rot: [0, 0, Math.PI / 2], center: true }); if (fl) E.box(0.16, 0.12, 0.02, E.mat(fl), [len * 0.42, -0.06, 0], { parent: a }); return a; }

export function buildAll(E, imgs = {}, opts = {}) {
  const { S, T } = E; R.cam = E.camera; R.THREE = E.THREE; R.E = E;
  R.grounds = { grass: E.ground(T.grass("#9cb468"), 3000, 0.2, [0, -0.02, 0]), steppe: E.ground(T.grass("#b8b070"), 3000, 0.2, [0, -0.021, 0]), sand: E.ground(T.sand("#d8c08a"), 3000, 0.2, [0, -0.022, 0]), mud: E.ground(T.dirt("#7a6a52"), 3000, 0.2, [0, -0.023, 0]) };
  Object.values(R.grounds).forEach((m) => (m.userData.noink = true)); S.clouds();
  for (const [k, v] of Object.entries(CAST)) E.actor(k, v.spec, { wide: v.horse ? 2.4 : 1.6 });
  for (const k of opts.extra || []) E.actor(k.id, CAST[k.of].spec, { wide: CAST[k.of].horse ? 2.4 : 1.6 });
  R.clones = new Set((opts.extra || []).map((x) => x.id));
  R.arrows = []; for (let i = 0; i < 24; i++) R.arrows.push(stick(E, 0.85, "#e8d4a8", 0.03, "#e04848"));
  R.bullets = []; for (let i = 0; i < 16; i++) R.bullets.push(stick(E, 0.5, "#ffe27a", 0.025));
  R.spear = stick(E, 2.4, "#8a5a32"); R.pilum = stick(E, 2.0, "#8a5a32", 0.025); R.lance = stick(E, 3.2, "#e9d9a8", 0.04);
  R.posts = []; for (let i = 0; i < 4; i++) R.posts.push(null);
  R.postCache = {};
  R.cards = { vickers: card(E, "vickers", 2.0, 1.2), drone: card(E, "drone", 2.0, 1.32), wagon: card(E, "wagon", 3.2, 1.5), fence: card(E, "fence", 3.6, 2.0), sandbags: card(E, "sandbags", 3.4, 1.1), crate: card(E, "crate", 1, 1), chair: card(E, "chair", 0.9, 1.1), camel: card(E, "camel", 2.6, 2.2), stonewall: card(E, "stonewall", 4.4, 2.2), lowwall: card(E, "stonewall", 2.6, 0.9) };
  { const c = document.createElement("canvas"); c.width = 1024; c.height = 354; { const g0 = c.getContext("2d"); g0.fillStyle = "#6f6a60"; g0.fillRect(0, 0, 1024, 354); DRAWS.stonewall(g0, 1024, 354, {}); } const t = new E.THREE.CanvasTexture(c); t.colorSpace = E.THREE.SRGBColorSpace; R.wallBox = E.box(2.6, 0.9, 0.3, E.mat("#9a9488", { map: t }), [0, -50, 0]); }
  R.img = {}; for (const [k, src] of Object.entries(imgs)) { const im = new Image(); im.src = "../" + src; R.img[k] = im; }
}
function postAt(txt, col, pos) { const key = txt + col; if (!R.postCache[key]) R.postCache[key] = post(R.E, txt, col); const p = R.postCache[key]; p.position.set(...pos); p.visible = true; R.usedPosts.add(key); }
function resetScene() {
  R.arrows.forEach((a) => (a.visible = false)); R.bullets.forEach((a) => (a.visible = false)); [R.spear, R.pilum, R.lance].forEach((a) => (a.visible = false));
  Object.values(R.cards).forEach((c) => c.hide()); if (R.wallBox) R.wallBox.position.set(0, -50, 0); Object.values(R.postCache).forEach((p) => (p.visible = false)); R.usedPosts = new Set();
  Object.entries(R.grounds).forEach(([k, m]) => (m.visible = k === "grass"));
}
function ground(k) { Object.entries(R.grounds).forEach(([n, m]) => (m.visible = n === (k || "grass"))); }

// ---------- overlay primitives ----------
const FNT = (px, k, w = 900) => `${w} ${Math.round(px * k)}px CizgiFont, Nunito, sans-serif`;
export function outlined(g, txt, x, y, px, k, fill, lw = 12, align = "center") { g.font = FNT(px, k); g.textAlign = align; g.textBaseline = "middle"; g.lineJoin = "round"; if (lw) { g.lineWidth = lw * k; g.strokeStyle = INK; g.strokeText(txt, x, y); } g.fillStyle = fill; g.fillText(txt, x, y); }
function wrap(g, txt, maxW) { const words = String(txt).split(" "), lines = []; let cur = ""; for (const w of words) { const tr = cur ? cur + " " + w : w; if (g.measureText(tr).width > maxW && cur) { lines.push(cur); cur = w; } else cur = tr; } if (cur) lines.push(cur); return lines; }
function ladder(g, k, lit, champ, a = 1, flick = []) {
  if (a <= 0) return; g.save(); g.globalAlpha = a;
  const x = 24 * k, y0 = 150 * k, rh = 72 * k, wdt = 300 * k;
  g.fillStyle = "rgba(20,16,24,0.72)"; g.beginPath(); g.roundRect(x - 10 * k, y0 - 56 * k, wdt + 20 * k, rh * 10 + 70 * k, 22 * k); g.fill();
  g.font = FNT(28, k, 900); g.fillStyle = "#ffcf4a"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("THE LADDER", x + 12 * k, y0 - 28 * k);
  RUNGS.forEach(([name, col], i) => { const y = y0 + (9 - i) * rh, on = i < lit, me = i === champ; let al = on ? 1 : 0.32;
    if (flick.includes(i)) al = Math.floor(Date.now ? 0 : 0) || (Math.floor(R.tt * 8) % 2 ? 0.95 : 0.3);
    g.globalAlpha = a * al; g.fillStyle = me ? "#ffcf4a" : on ? col : "#3a3644"; g.beginPath(); g.roundRect(x, y, wdt, rh - 10 * k, 12 * k); g.fill();
    g.fillStyle = me ? INK : "#ffffff"; g.font = FNT(name.length > 13 ? 22 : 25, k, 900); g.textAlign = "left"; g.fillText(me ? `★  ${name}` : `${i + 1}   ${name}`, x + 16 * k, y + (rh - 10 * k) / 2); });
  g.restore();
}
function statCard(g, k, w, h, t, dur, title, l1, l2, col) {
  if (t <= 0 || t > dur) return; const s = ease(t / 0.35), out = t > dur - 0.4 ? ease((t - dur + 0.4) / 0.4) : 0;
  const cw = 600 * k, ch = 200 * k, x = w - cw - 40 * k, y = h - ch - 40 * k + (1 - s + out) * 280 * k;
  g.save(); g.fillStyle = "#f6efe0"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(x, y, cw, ch, 22 * k); g.fill(); g.stroke();
  g.fillStyle = col; g.beginPath(); g.roundRect(x, y, 28 * k, ch, [22 * k, 0, 0, 22 * k]); g.fill();
  g.fillStyle = INK; g.textAlign = "left"; g.textBaseline = "middle"; { let fs = 44; g.font = FNT(fs, k); while (g.measureText(title).width > cw - 80 * k && fs > 24) { fs -= 2; g.font = FNT(fs, k); } g.fillText(title, x + 56 * k, y + 52 * k); }
  g.font = FNT(30, k, 700); g.fillStyle = "#4a4450"; g.fillText(l1 || "", x + 56 * k, y + 108 * k);
  { let f2 = 36; g.font = FNT(f2, k, 900); while (g.measureText(l2 || "").width > cw - 80 * k && f2 > 20) { f2 -= 2; g.font = FNT(f2, k, 900); } g.fillStyle = col; g.fillText(l2 || "", x + 56 * k, y + 158 * k); } g.restore();
}
function stamp(g, k, w, h, t, txt, col = "#ffcf4a", y = 0.24) {
  if (t <= 0 || t > 2.2) return; const s = t < 0.18 ? 2.2 - 1.2 * (t / 0.18) : 1, a = t > 1.8 ? 1 - (t - 1.8) / 0.4 : 1;
  g.save(); g.globalAlpha = a; g.translate(w / 2, h * y); g.rotate(-0.05); g.scale(s, s);
  g.font = FNT(110, k); const tw = g.measureText(txt).width; g.fillStyle = INK; g.fillRect(-tw / 2 - 40 * k, -78 * k, tw + 80 * k, 156 * k);
  g.strokeStyle = col; g.lineWidth = 10 * k; g.strokeRect(-tw / 2 - 28 * k, -66 * k, tw + 56 * k, 132 * k); outlined(g, txt, 0, 6 * k, 110, k, col, 0); g.restore();
}
function dossier(g, k, w, t, dur, im, title, l1, credit, side = 1) {
  if (t <= 0 || t > dur || !im || !im.complete || !im.naturalWidth) return; const s = ease(t / 0.3), o = t > dur - 0.3 ? ease((t - dur + 0.3) / 0.3) : 0;
  const ph = 520 * k, pw = Math.min(ph * im.naturalWidth / im.naturalHeight, 760 * k), phh = pw * im.naturalHeight / im.naturalWidth, cw = Math.max(pw + 48 * k, 620 * k), ch = phh + 190 * k;
  const x = side > 0 ? w - cw - 60 * k : 380 * k, y = 50 * k - (1 - s) * 40 * k;
  g.save(); g.globalAlpha = s * (1 - o); g.translate(x + cw / 2, y + ch / 2); g.rotate(0.02 * side); g.translate(-(x + cw / 2), -(y + ch / 2));
  g.fillStyle = "#fbf8ef"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(x, y, cw, ch, 10 * k); g.fill(); g.stroke();
  g.drawImage(im, x + (cw - pw) / 2, y + 24 * k, pw, phh);
  g.fillStyle = INK; g.textAlign = "left"; g.textBaseline = "middle"; g.font = FNT(34, k); g.fillText(title, x + 26 * k, y + phh + 66 * k);
  g.font = FNT(26, k, 700); g.fillStyle = "#4a4450"; g.fillText(l1 || "", x + 26 * k, y + phh + 112 * k);
  g.font = FNT(22, k, 700); g.fillStyle = "#6a6470"; g.fillText(credit || "", x + 26 * k, y + phh + 152 * k);
  g.fillStyle = "#c8321e"; g.beginPath(); g.roundRect(x + cw - 200 * k, y + 34 * k, 176 * k, 40 * k, 8 * k); g.fill(); g.fillStyle = "#ffffff"; g.font = FNT(22, k); g.textAlign = "center"; g.fillText("REAL OBJECT", x + cw - 112 * k, y + 55 * k); g.restore();
}
function caption(g, k, w, h, t, dur, txt, small) {
  if (t <= 0 || t > dur || !txt) return; const a = Math.min(1, t / 0.25, (dur - t) / 0.3);
  g.save(); g.globalAlpha = a; g.font = FNT(54, k); g.font = FNT(32, k, 700); const sw = small ? g.measureText(small).width : 0; g.font = FNT(54, k); const tw = Math.max(g.measureText(txt).width, sw);
  g.fillStyle = "rgba(20,16,24,0.85)"; g.beginPath(); g.roundRect(w / 2 - tw / 2 - 34 * k + 160 * k, h - 200 * k, tw + 68 * k, small ? 150 * k : 96 * k, 18 * k); g.fill();
  outlined(g, txt, w / 2 + 160 * k, h - 152 * k, 54, k, "#ffcf4a", 0); if (small) { g.font = FNT(32, k, 700); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.fillText(small, w / 2 + 160 * k, h - 90 * k); } g.restore();
}
function source(g, k, w, h, txt, a = 1) { if (a <= 0 || !txt) return; g.save(); g.globalAlpha = 0.95 * cl(a); g.font = FNT(32, k, 800); const tw = g.measureText(txt).width; g.fillStyle = "rgba(20,16,24,0.6)"; g.beginPath(); g.roundRect(w - tw - 64 * k, h - 62 * k, tw + 40 * k, 48 * k, 10 * k); g.fill(); g.textAlign = "right"; g.textBaseline = "middle"; g.fillStyle = "#ffffff"; g.fillText(txt, w - 44 * k, h - 37 * k); g.restore(); }
function tag(g, k, w, h, txt) { g.save(); g.font = FNT(26, k, 800); g.fillStyle = "rgba(20,16,24,0.6)"; const tw = g.measureText(txt).width; g.beginPath(); g.roundRect(w - tw - 64 * k, 24 * k, tw + 40 * k, 44 * k, 10 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "right"; g.textBaseline = "middle"; g.fillText(txt, w - 44 * k, 47 * k); g.restore(); }
function proj(p, w, h) { const v = new R.THREE.Vector3(...p).project(R.cam); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h]; }
function beltFly(g, k, w, h, t, from, to) {
  if (t <= 0 || t > 1) return; const A = proj(from, w, h), B = proj(to, w, h), e = ease(t), x = lerp(A[0], B[0], e), y = lerp(A[1], B[1], e) - Math.sin(Math.PI * e) * 260 * k;
  g.save(); g.translate(x, y); g.rotate(e * 6.28); g.fillStyle = "#c8321e"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(-90 * k, -18 * k, 180 * k, 36 * k, 10 * k); g.fill(); g.stroke();
  g.fillStyle = "#f2c23a"; g.beginPath(); g.ellipse(0, 0, 48 * k, 38 * k, 0, 0, 6.3); g.fill(); g.stroke(); outlined(g, "★", 0, 3 * k, 46, k, "#c8321e", 0); g.restore();
}
function rounds(g, k, w, h, t, res) { // DUEL / HUNDRED / SUPPLY lights
  if (!res || t <= 0) return; const names = ["DUEL", "HUNDRED", "SUPPLY"], bw = 250 * k, x0 = w / 2 - 1.5 * bw - 20 * k + 160 * k, y = 40 * k;
  g.save(); names.forEach((n, i) => { const on = t > 0.3 + i * 0.45, r = res[i]; const col = !on ? "#3a3644" : r === "W" ? "#3fbf6a" : r === "L" ? "#e0393e" : "#9a94a6";
    g.globalAlpha = 0.95; g.fillStyle = "rgba(20,16,24,0.8)"; g.beginPath(); g.roundRect(x0 + i * (bw + 20 * k), y, bw, 96 * k, 16 * k); g.fill();
    g.fillStyle = col; g.beginPath(); g.roundRect(x0 + i * (bw + 20 * k) + 10 * k, y + 10 * k, 76 * k, 76 * k, 12 * k); g.fill();
    outlined(g, on ? (r === "W" ? "✓" : r === "L" ? "✗" : "=") : "", x0 + i * (bw + 20 * k) + 48 * k, y + 50 * k, 52, k, "#ffffff", 0);
    g.font = FNT(32, k); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(n, x0 + i * (bw + 20 * k) + 100 * k, y + 50 * k); }); g.restore();
}
function dim(g, w, h, a) { g.fillStyle = `rgba(16,12,20,${0.78 * a})`; g.fillRect(0, 0, w, h); }
function chapterCard(g, k, w, h, t, txt, sub) {
  if (t <= 0 || t > 2.6) return; const a = Math.min(1, t / 0.25, (2.6 - t) / 0.35), sx = ease(t / 0.35);
  g.save(); g.globalAlpha = a; g.fillStyle = INK; g.fillRect(0, h * 0.36, w * sx, h * 0.28);
  g.fillStyle = "#ffcf4a"; g.fillRect(0, h * 0.36, w * sx, 10 * k); g.fillRect(0, h * 0.64 - 10 * k, w * sx, 10 * k);
  outlined(g, txt, w / 2, h * 0.47, 96, k, "#ffcf4a", 0); if (sub) { g.font = FNT(40, k, 800); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.fillText(sub, w / 2, h * 0.565); } g.restore();
}

// ---------- staging helpers ----------
function actor(id, pos, o = {}) {
  const c = CAST[id] || CAST[o.of], hs = c.horse ? SK * 1.2 : SK, f = R.f, E = R.E;
  return { id, pos, scale: (o.scale || 1) * hs, flip: !!o.flip, roll: o.roll || 0, turn: o.turn ?? (o.flip ? -0.25 : 0.25),
    st: { face: o.face || "determined", arms: o.arms || (c.prop ? "holdR" : "hip"), legs: o.legs || "stand", phase: R.tt * 1.6, belt: !!o.belt, gallop: c.horse ? (o.gallop ?? 0.25) : undefined,
      prop: o.prop === null ? null : { ...(c.prop || {}), t: R.tt, ...(o.prop || {}) }, prop2: o.prop2 === null ? undefined : c.prop2 ? { ...c.prop2, ...(o.prop2 || {}) } : undefined,
      blink: E.blink(f, c.spec.seed), ...E.idle(f, c.spec.seed), ...(o.st || {}) } };
}
const fall = (id, tip) => (tip > 0.4 && CAST[id + "F"] ? id + "F" : id);
function c2(cx, d = 5.8, k = 0, y = 1.45, lookY = 1.2) { return { pos: [cx + lerp(0.25, -0.25, k), y, lerp(d + 0.6, d, k)], look: [cx, lookY, 0], fov: 38 }; }
function fly(obj, A, B, t, arc = 1.0) { const e = cl(t); obj.visible = t > 0; if (t <= 0) return; obj.position.set(lerp(A[0], B[0], e), lerp(A[1], B[1], e) + Math.sin(Math.PI * e) * arc, lerp(A[2], B[2], e)); const dx = B[0] - A[0]; obj.rotation.set(0, 0, (dx < 0 ? Math.PI : 0) + (dx < 0 ? -1 : 1) * Math.atan2((B[1] - A[1]) + Math.cos(Math.PI * e) * Math.PI * arc, Math.abs(dx) || 1) * 0.8); }
const handY = (id) => (CAST[id] && CAST[id].horse ? 2.2 : 1.35);

// attacks: attacker at xa, target at xb; t = local 0..1 progress of the attack window; returns hits
function attack(kind, xa, xb, t, FX, n = 6) {
  const dir = Math.sign(xb - xa) || 1, ya = 1.4;
  if (kind === "arrow") { n = Math.min(n, 22); for (let i = 0; i < n; i++) { const ti = t * (n + 2) - i; if (ti > 0) { const a = R.arrows[i % R.arrows.length]; fly(a, [xa + dir * 0.6, ya + 0.2, 0.1], [xb - dir * (0.2 + (i % 3) * 0.15), 1.0 + (i % 4) * 0.25, (i % 2) * 0.3], Math.min(ti / 0.9, 1), 0.6); } } }
  else if (kind === "spear") fly(R.spear, [xa + dir * 0.5, 1.5, 0], [xb - dir * 0.3, 0.6, 0.5], t, 1.6);
  else if (kind === "pilum") fly(R.pilum, [xa + dir * 0.5, 1.6, 0], [xb - dir * 0.3, 1.0, 0.2], t, 1.2);
  else if (kind === "bullet" || kind === "mg") { const ya = kind === "mg" ? 0.92 : 1.4, mx = kind === "mg" ? 1.9 : 0.9; const nb = kind === "mg" ? 12 : 1; for (let i = 0; i < nb; i++) { const ti = (t * (kind === "mg" ? 6 : 1) - i * 0.4) % 1; const b = R.bullets[i]; if (t > i * 0.05 && ti > 0 && ti < 1) { b.visible = true; b.position.set(lerp(xa + dir * mx, xb, ti), ya + (i % 3) * 0.06, (i % 2) * 0.1); b.rotation.set(0, 0, 0); } }
    if ((t * (kind === "mg" ? 12 : 1)) % 1 < 0.35) FX.push({ kind: "puff", pos: [xa + dir * (mx + 0.1), ya + 0.1, 0.3], size: kind === "mg" ? 0.7 : 1.0, t: (t * 6) % 1 }); }
  else if (kind === "drone") { const c = R.cards.drone; const e = cl(t); c.set({ spin: R.tt * 30, led: true }, [lerp(xa + dir * 0.8, xb, e), lerp(2.0, 1.0, e * e), 0.3]); if (t > 0.98) FX.push({ kind: "burst", pos: [xb, 1.0, 0.4], size: 1.6, t: cl((t - 0.98) * 20) }); }
}

// ---------- templates ----------
export const TPL = {
  payoff(L, b, X) { const k = b._cont ? 1 : L / b.dur, ch = b.champ || "rider"; X.light = b.light || "golden";
    X.A.push(actor(ch, [0.6, 0, 0], { scale: 1.06, turn: 0.1, face: "grin", arms: "point", belt: true }));
    (b.down || ["knightF"]).forEach((d, i) => X.A.push(actor(d, [3.3 + i * 0.9, 0.08, 0.2 + i * 1.2], { roll: Math.PI / 2 * 0.98, face: "sad", arms: "hang", st: { blink: 1 } })));
    (b.stand || ["samurai"]).forEach((s, i) => X.A.push(actor(s, [2.6 - i * 4.2, 0, -1.8], { flip: i > 0 ? false : true, face: "determined" })));
    if (b.wall !== false) R.wallBox.position.set(2.6, 0.45, -1.2);
    X.cam = { pos: lerpV([1.4, 1.6, 9.5], [1.7, 1.45, 5.8], ease(k)), look: [1.7, 1.35, -0.6], fov: 38 };
    if (b.stampAt != null) X.OV.push((g, w, h, kk) => stamp(g, kk, w, h, L - (b.stampAt < 1 ? b.stampAt * b.dur : b.stampAt), b.stamp || "WINNER STAYS ON", "#ffcf4a", 0.18)); },

  intro(L, b, X) { const c = CAST[b.who], walk = cl(L / 1.6), x = lerp(4.6, 1.6, ease(walk));
    X.A.push(actor(b.who, [x, 0, 0], { flip: true, face: b.face || "smug", legs: walk < 1 && !c.horse ? "walk" : "stand", gallop: c.horse ? (walk < 1 ? (R.tt * 2.6) % 1 : 0.25) : undefined, belt: b.belt }));
    if (b.vs) X.A.push(actor(b.vs, [-1.8, 0, -0.4], { face: b.vsFace || "smug", belt: true }));
    if (b.who === "mg") R.cards.vickers.set({}, [x - 0.9, 0, 0.5], 0); if (b.vs === "mg") R.cards.vickers.set({}, [-0.9, 0, 0.1], 0);
    if (b.who === "op") { R.cards.drone.set({ spin: R.tt * 30, led: true }, [x - 1.3, 1.45 + 0.1 * Math.sin(R.tt * 3), 0.3]); }
    X.cam = c2(b.vs ? 0 : 1.6, b.vs ? 6.2 : 4.6, L / b.dur, 1.5, 1.25);
    X.OV.push((g, w, h, k) => statCard(g, k, w, h, L - 0.5, b.dur - 0.5, b.title || c.name, b.l1, b.l2, c.col)); },

  duel(L, b, X) { const a = b.a, d = b.b, xa = -1.9, xb = 1.9, k = L / b.dur, ca = CAST[a], cd = CAST[d];
    const att = b.attacker || a, xatt = att === a ? xa : xb, xdef = att === a ? xb : xa, wpn = b.wpn || CAST[att].wpn;
    const t0 = b.at ?? 0.25, t1 = b.until ?? 0.7, at = cl((k - t0) / (t1 - t0)), loser = b.loser, tip = loser ? cl((k - t1 - 0.03) / 0.08) : 0;
    let xA = xa, xB = xb;
    if (b.action === "charge") { const mover = att === a ? "a" : "b"; const p = cl(k / t1); if (mover === "a") xA = lerp(-6, xb - 1.8, ease(p)); else xB = lerp(6, xa + 1.8, ease(p)); }
    if (b.action === "walkin") { const p = cl(k / 0.9); if (att === a) xB = lerp(5.5, xa + 1.8, p); else xA = lerp(-5.5, xb - 1.8, p); }
    const isL = (id) => loser === id, fx = (id) => (isL(id) && tip > 0 ? "shock" : at > 0 && at < 1 ? "determined" : "smug");
    const offA = a === "op", offD = d === "op";
    if (!offA) X.A.push(actor(isL(a) ? fall(a, tip) : a, [xA, 0, 0], { of: a, face: fx(a), roll: isL(a) ? -tip * Math.PI / 2 * 0.98 : 0, arms: att === a && at > 0 && at < 1 ? "point" : undefined, legs: b.action === "walkin" && att !== a && xA !== xa ? "walk" : "stand", gallop: ca.horse ? (b.action === "charge" && att === a && k < t1 ? (R.tt * 2.6) % 1 : 0.25) : undefined, belt: b.beltOn === a, prop: ca.prop && ca.prop.kind && /bow|recurve|yumi/.test(ca.prop.kind) ? { draw: att === a && at > 0 && at < 1 ? 0.4 + 0.4 * Math.abs(Math.sin(R.tt * 8)) : 0.2 } : {}, prop2: a === "legion" && b.shieldArrows ? { arrows: shieldArrows(at) } : {} }));
    if (!offD) X.A.push(actor(isL(d) ? fall(d, tip) : d, [xB, 0, 0], { of: d, flip: true, face: fx(d), roll: isL(d) ? tip * Math.PI / 2 * 0.98 : 0, arms: att === d && at > 0 && at < 1 ? "point" : undefined, legs: b.action === "walkin" && att !== d && xB !== xb ? "walk" : "stand", gallop: cd.horse ? (b.action === "charge" && att === d && k < t1 ? (R.tt * 2.6) % 1 : 0.25) : undefined, belt: b.beltOn === d, prop: cd.prop && cd.prop.kind && /bow|recurve|yumi/.test(cd.prop.kind) ? { draw: att === d && at > 0 && at < 1 ? 0.4 + 0.4 * Math.abs(Math.sin(R.tt * 8)) : 0.2 } : {}, prop2: d === "legion" && b.shieldArrows ? { arrows: shieldArrows(at) } : {} }));
    if (a === "mg" || d === "mg") { const xm = a === "mg" ? xA : xB, sg = a === "mg" ? 1 : -1; R.cards.vickers.set({ flash: wpn === "mg" && at > 0 && at < 1 && (R.f % 4 < 2) }, [xm + sg * 0.9, 0, 0.5], 0); }
    if (a === "op" || d === "op") { const xo = a === "op" ? xA : xB; X.OV.push((g, w, h, kk) => opInset(g, kk, w, h)); if (!(wpn === "drone" && at > 0)) R.cards.drone.set({ spin: R.tt * 30, led: true }, [xo + (a === "op" ? 0.9 : -0.9), 2.0 + 0.1 * Math.sin(R.tt * 3), 0.3]); }
    if (false) R.cards.vickers.set({ flash: at > 0 && at < 1 && (R.f % 4 < 2) }, [xatt + (att === a ? 0.9 : -0.9), 0, 0.5], 0);
    
    if (wpn !== "lance" && at > 0) attack(wpn, att === a ? xA : xB, att === a ? xB : xA, at, X.FX, b.n || 6);
    if (loser && tip > 0) { R.arrows.forEach((ar) => { if (ar.visible) { ar.position.y = lerp(ar.position.y, 0.12, tip); ar.rotation.z = lerp(ar.rotation.z, 0.15, tip); } }); R.bullets.forEach((bu) => (bu.visible = false)); }
    if (loser && tip > 0 && tip < 1) X.FX.push({ kind: "dust", pos: [isL(a) ? xA : xB, 0.5, 0.3], size: 1.4, t: tip });
    const st0 = (k - t1 - 0.1) * b.dur; if (loser && st0 > 0 && st0 < 2.2) X.FX.push({ kind: "stars", pos: [(isL(a) ? xA : xB) + (isL(a) ? -0.4 : 0.6), 0.55, 0.4], size: 1.2, t: st0 });
    if ((b.n || 0) >= 50) { [[a, xA, -1], [d, xB, 1]].forEach(([id, x0, sg]) => { if (id === "op") return; for (let i = 0; i < 4; i++) { const cid = `${id}_c${i}`; if (!R.clones.has(cid)) continue; const lose = isL(id), tp = lose ? cl(tip * 1.2 - i * 0.05) : 0; X.A.push(actor(cid, [x0 + sg * (0.9 + (i % 2) * 1.0), 0, -1.3 - Math.floor(i / 2) * 1.2], { of: id, flip: sg > 0, roll: lose ? sg * tp * Math.PI / 2 * 0.98 : 0, face: lose && tp > 0 ? "shock" : "determined" })); } });
      X.OV.push((g, w, h, kk) => { const P = proj([xA, 2.3, 0], w, h), Q = proj([xB, 2.3, 0], w, h); outlined(g, "×100", P[0], P[1] - 40 * kk, 60, kk, "#ffcf4a", 10); outlined(g, "×100", Q[0], Q[1] - 40 * kk, 60, kk, "#ffcf4a", 10); }); }
    if (b.counter) X.OV.push((g, w, h, kk) => counter(g, kk, w, b.counter, at));
    X.cam = c2((xA + xB) / 2, ca.horse || cd.horse ? 6.4 : 5.6, k, 1.5, ca.horse || cd.horse ? 1.5 : 1.2); },

  range(L, b, X) { if (true) { X.keep = true; X.ladA = 0; X.OV.push((g, w, h, k) => meterPanel(g, k, w, h, L, { dur: b.dur, kind: "bar", title: b.label || "REACH", note: b.small, source: b.source, rows: [{ label: CAST[b.a].name, value: b.ra[1], unit: "m", col: CAST[b.a].col }, { label: CAST[b.b].name, value: b.rb[1], unit: "m", col: CAST[b.b].col }] })); return; }
    const a = b.a, d = b.b, k = L / b.dur, ra = b.ra || [30, 50], rb = b.rb || [15, 20], far = Math.max(ra[1], rb[1]) + 6;
    X.A.push(actor(a, [0, 0, 0], { face: "smug" })); X.A.push(actor(d, [far, 0, 0], { flip: true, face: "determined" }));
    postAt(`${ra[1]} m`, CAST[a].col, [ra[1], 0, -2.2]); if (ra[0] !== ra[1] && ra[0] > 0) postAt(`${ra[0]} m`, CAST[a].col, [ra[0], 0, -2.2]); postAt(`${rb[1]} m`, CAST[d].col, [far - rb[1], 0, 2.2]);
    X.cam = { pos: lerpV([far * 0.5, far * 0.55, far * 0.62], [far * 0.5, far * 0.45, far * 0.55], ease(k)), look: [far * 0.5, 0, 0], fov: 46 };
    X.OV.push((g, w, h, kk) => { const A = proj([0, 0, 0], w, h), B = proj([far, 0, 0], w, h), Ra = proj([ra[1], 0, 0], w, h), Rb = proj([far - rb[1], 0, 0], w, h);
      g.save(); g.lineCap = "round"; g.globalAlpha = 0.85; g.strokeStyle = CAST[a].col; g.lineWidth = 34 * kk; g.beginPath(); g.moveTo(A[0], A[1] + 30 * kk); g.lineTo(lerp(A[0], Ra[0], ease(k * 3)), lerp(A[1], Ra[1], ease(k * 3)) + 30 * kk); g.stroke();
      g.strokeStyle = CAST[d].col; g.beginPath(); g.moveTo(B[0], B[1] + 70 * kk); g.lineTo(lerp(B[0], Rb[0], ease(k * 3 - 0.5)), lerp(B[1], Rb[1], ease(k * 3 - 0.5)) + 70 * kk); g.stroke(); g.restore();
      if (b.label) caption(g, kk, w, h, L - 0.6, b.dur - 0.6, b.label, b.small); }); },

  meter(L, b, X) { X.keep = true; X.ladA = 0; X.OV.push((g, w, h, k) => meterPanel(g, k, w, h, L, b)); },
  map(L, b, X) { X.keep = true; X.ladA = 0; X.OV.push((g, w, h, k) => mapPanel(g, k, w, h, L, b)); },
  quote(L, b, X) { X.keep = true; X.OV.push((g, w, h, k) => quotePanel(g, k, w, h, L, b)); },
  dossier(L, b, X) { X.keep = true; X.OV.push((g, w, h, k) => dossier(g, k, w, L, b.dur, R.img[b.img], b.title, b.l1, b.credit, b.side || 1)); },
  caption(L, b, X) { X.keep = true; },

  belt(L, b, X) { const w0 = b.to, l0 = b.from, xa = -1.0, xb = 0.9, k = L / b.dur;
    if (w0 === "op") { R.cards.drone.set({ spin: R.tt * 30, led: true }, [xa, 1.5 + 0.1 * Math.sin(R.tt * 3), 0.3]); X.OV.push((g, w, h, kk) => opInset(g, kk, w, h)); } else X.A.push(actor(w0, [xa, 0, 0], { face: L > 0.8 ? "grin" : "determined", arms: L > 0.8 ? "up" : undefined, belt: L > 0.9 }));
    if (l0 === "mg") R.cards.vickers.set({}, [xb + 1.4, 0, -0.8], 0);
    X.A.push(actor(b.standing ? l0 : fall(l0, 1), [xb, 0.08, -0.3], { flip: true, roll: b.standing ? 0 : Math.PI / 2 * 0.98, face: "sad", st: { blink: b.standing ? 0 : 1 } }));
    X.cam = c2(0.3, CAST[w0].horse || CAST[l0].horse ? 6.0 : 5.2, k, 1.5, 1.25);
    X.OV.push((g, w, h, kk) => { beltFly(g, kk, w, h, L / 0.7, [xb + 0.6, 0.4, 0], [xa, w0 === "op" ? 1.5 : handY(w0), 0]); stamp(g, kk, w, h, L - 0.75, b.lever, CAST[w0].col); rounds(g, kk, w, h, L - 0.2, b.rounds); }); },

  stay(L, b, X) { const ch = b.champ, cg = b.challenger, k = L / b.dur, loss = b.result !== "draw", tip = loss ? cl((L - 0.3) / 0.35) : 0;
    X.A.push(actor(ch, [-1.1, 0, 0], { face: loss ? "smug" : "determined", belt: true, arms: L > 1 && loss ? "up" : undefined }));
    X.A.push(actor(loss ? fall(cg, tip) : cg, [loss ? 0.8 : 1.6, loss ? 0.08 * tip : 0, 0], { flip: true, roll: tip * Math.PI / 2 * 0.98, face: loss ? "shock" : "determined" }));
    if (tip > 0 && tip < 1) X.FX.push({ kind: "dust", pos: [1.4, 0.5, 0.3], size: 1.4, t: tip });
    X.cam = c2(0.4, CAST[ch].horse || CAST[cg].horse ? 6.4 : 5.6, k, 1.5, 1.3);
    X.OV.push((g, w, h, kk) => { stamp(g, kk, w, h, L - 0.7, loss ? "BELT STAYS" : "DRAW · BELT STAYS", "#ffcf4a"); rounds(g, kk, w, h, L - 0.2, b.rounds); }); },

  corner(L, b, X) { const k = L / b.dur; X.light = "dramatic"; X.ladA = 0.5;
    X.A.push(actor(b.who, [0, 0, 0], { face: b.face || "think", turn: 0.15, scale: 1.05 }));
    X.cam = { pos: [lerp(1.4, 1.1, k), 1.5, lerp(4.4, 3.9, k)], look: [0.5, 1.25, 0], fov: 36 };
    X.OV.push((g, w, h, kk) => { const g0 = g.createRadialGradient(w * 0.42, h * 0.5, h * 0.25, w * 0.42, h * 0.5, h * 0.9); g0.addColorStop(0, "rgba(0,0,0,0)"); g0.addColorStop(1, "rgba(0,0,0,0.65)"); g.fillStyle = g0; g.fillRect(0, 0, w, h);
      const a = Math.min(1, L / 0.4, (b.dur - L) / 0.3); g.save(); g.globalAlpha = a; const cw = 700 * kk, x = w - cw - 80 * kk, y = h * 0.3; g.fillStyle = "#f6efe0"; g.strokeStyle = INK; g.lineWidth = 8 * kk; g.font = FNT(44, kk, 800); const lines = wrap(g, b.card || b.text || "", cw - 80 * kk);
      g.beginPath(); g.roundRect(x, y, cw, 130 * kk + lines.length * 58 * kk, 22 * kk); g.fill(); g.stroke(); g.fillStyle = CAST[b.who].col; g.font = FNT(30, kk); g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("LOSER'S CORNER", x + 40 * kk, y + 50 * kk);
      g.fillStyle = INK; g.font = FNT(44, kk, 800); lines.forEach((ln, i) => g.fillText(ln, x + 40 * kk, y + 110 * kk + i * 58 * kk)); g.restore(); }); },

  wall(L, b, X) { const k = L / b.dur, kind = b.kind || "stonewall";
    X.A.push(actor(b.who, [1.6, 0, -0.9], { flip: true, face: b.face || "smug" }));
    if (b.attack === "charge" && b.vs) { const hk = cl((k - 0.25) / 0.4); if (hk > 0 && hk < 1 && Math.floor(hk * 6) % 2 === 0) X.FX.push({ kind: "puff", pos: [0.3, 1.2, 0.3], size: 1.0, t: (hk * 6) % 1 }); }
    if (kind === "stonewall") R.wallBox.position.set(1.4, 0.45, -0.4); else R.cards[kind].set({}, [0.9, 0, -0.1]);
    if (!b.vs) { X.cam = c2(1.2, 5.4, k, 1.6, 1.3); return; }
    const hit = cl((k - 0.2) / 0.5), ca = CAST[b.vs]; X.A.push(actor(b.vs, [lerp(-5, -2.2, ease(cl(k / 0.3))), 0, 0.3], { face: hit > 0.8 ? "angry" : "determined", gallop: ca.horse ? (k < 0.3 ? (R.tt * 2.6) % 1 : 0.25) : undefined }));
    if (b.attack !== "charge" && b.attack !== false && hit > 0 && ca.wpn === "arrow") attack("arrow", -2.2, 0.6, hit, X.FX, 6);
    if (hit > 0.95 && b.attack !== "charge" && k < 0.95) X.FX.push({ kind: "stars", pos: [0.6, 1.4, 0.3], size: 1.0, t: (k - 0.7) * b.dur });
    X.cam = c2(-1.0, 6.6, k, 1.5, 1.2); },

  lineup(L, b, X) { const ids = b.ids || RUNG_IDS, k = L / b.dur, half = Math.ceil(ids.length / 2);
    ids.forEach((id, i) => { const back = i < half, j = back ? i : i - half; const xx = (j - (half - 1) / 2) * 2.1 + 1.2 + (back ? 0 : 0.5); if (id === "op") { R.cards.drone.set({ spin: R.tt * 30, led: true }, [xx, 2.0 + 0.1 * Math.sin(R.tt * 3), back ? -2.6 : 0.3]); if (b.champ === "op") X.OV.push((g, w, h, kk) => { const P = proj([xx, 2.9, back ? -2.6 : 0.3], w, h); outlined(g, "★", P[0], P[1], 80, kk, "#ffcf4a", 10); }); return; } X.A.push(actor(id, [xx, 0, back ? -2.6 : 0.3], { face: b.faces?.[id] || "smug", belt: id === b.champ })); });
    X.cam = { pos: [1.2 + lerp(-0.4, 0.4, k), 2.3, lerp(10.8, 10.0, ease(k))], look: [1.2, 1.1, -1.2], fov: 42 }; },

  rules(L, b, X) { X.ladA = 0; const kk0 = L / b.dur, st = b.step || 1;
    X.A.push(actor("hunter", [2.0, 0, 0], { flip: false, face: ["smug", "determined", "think", "grin", "wow", "sad"][(st - 1) % 6], belt: true }));
    X.A.push(actor("archer", [4.0, 0, 0], { flip: true, face: ["sly", "determined", "think", "smug", "wow", "grin"][(st - 1) % 6] }));
    X.cam = { pos: [lerp(0.6, 0.8, kk0), 1.6, 7.2], look: [0.6, 1.3, 0], fov: 40 };
    X.OV.push((g, w, h, k) => { g.fillStyle = "rgba(16,12,20,0.55)"; g.fillRect(0, 0, w * 0.5, h);
    const shown = b.step || (b.items || []).length; (b.items || []).forEach((it, i) => { if (i >= shown) return; const ti = i < shown - 1 ? 9 : L - 0.3; if (ti <= 0) return; const s = ease(ti / 0.3); const y = 90 * k + i * 140 * k;
      g.save(); g.globalAlpha = s; g.translate((1 - s) * 200 * k, 0); g.fillStyle = "#f6efe0"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(40 * k, y, 880 * k, 110 * k, 20 * k); g.fill(); g.stroke();
      g.fillStyle = "#ffcf4a"; g.beginPath(); g.roundRect(56 * k, y + 15 * k, 80 * k, 80 * k, 14 * k); g.fill(); g.stroke(); outlined(g, String(i + 1), 96 * k, y + 57 * k, 52, k, INK, 0);
      let fs = 42; g.font = FNT(fs, k, 900); while (g.measureText(it).width > 740 * k && fs > 26) { fs -= 2; g.font = FNT(fs, k, 900); } g.fillStyle = INK; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(it, 160 * k, y + 57 * k); g.restore(); }); }); },

  reach(L, b, X) { X.keep = true; X.ladA = 0; X.OV.push((g, w, h, k) => reachPanel(g, k, w, h, L, b)); },

  endcard(L, b, X) { X.keep = true; X.ladA = 0; X.OV.push((g, w, h, k) => { dim(g, w, h, Math.min(1, L / 0.5) * 1.15); const a = Math.min(1, L / 0.5);
    g.save(); g.globalAlpha = a; outlined(g, "WINNER STAYS ON", w / 2, h * 0.2, 92, k, "#ffcf4a", 14);
    g.font = FNT(54, k, 800); const lines = wrap(g, b.question || "", 1400 * k); lines.forEach((ln, i) => outlined(g, ln, w / 2, h * 0.42 + i * 74 * k, 58, k, "#ffffff", 10));
    const p = 1 + 0.04 * Math.sin(L * 4); g.translate(w / 2, h * 0.75); g.scale(p, p); g.fillStyle = "#e0393e"; g.beginPath(); g.roundRect(-260 * k, -60 * k, 520 * k, 120 * k, 60 * k); g.fill(); g.lineWidth = 8 * k; g.strokeStyle = INK; g.stroke(); outlined(g, "SUBSCRIBE", 0, 4 * k, 60, k, "#ffffff", 0); g.restore();
    if (L > b.dur - 0.6) { g.fillStyle = `rgba(0,0,0,${cl((L - b.dur + 0.6) / 0.5)})`; g.fillRect(0, 0, w, h); } }); },
};

function opInset(g, k, w, h) { const x = w - 520 * k, y = 30 * k; g.save(); g.fillStyle = "rgba(20,16,24,0.85)"; g.beginPath(); g.roundRect(x, y, 480 * k, 150 * k, 18 * k); g.fill(); g.lineWidth = 6 * k; g.strokeStyle = "#1f8a8a"; g.stroke();
  g.fillStyle = "#7cc4ff"; g.beginPath(); g.roundRect(x + 24 * k, y + 30 * k, 120 * k, 90 * k, 10 * k); g.fill(); g.strokeStyle = INK; g.lineWidth = 6 * k; g.stroke(); g.strokeStyle = "#1a1418"; g.lineWidth = 4 * k; g.beginPath(); g.moveTo(x + 40 * k, y + 100 * k); g.lineTo(x + 80 * k, y + 60 * k); g.lineTo(x + 100 * k, y + 80 * k); g.lineTo(x + 128 * k, y + 46 * k); g.stroke();
  g.font = FNT(34, k); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("THE OPERATOR", x + 170 * k, y + 52 * k); g.font = FNT(30, k, 800); g.fillStyle = "#7fe0e0"; g.fillText("somewhere else", x + 170 * k, y + 92 * k); g.fillText("5–15 km away", x + 170 * k, y + 126 * k); g.restore(); }
function shieldArrows(at) { const n = Math.floor(cl(at) * 14), sa = []; for (let i = 0; i < n; i++) sa.push([-60 + ((i * 37) % 110), -140 + ((i * 61) % 260), 160 + ((i * 23) % 40)]); return sa; }
function counter(g, k, w, c, at) { const n0 = c.from ?? 14, n1 = c.to ?? 0, n = Math.round(lerp(n0, n1, cl(at))); g.save(); const x = w - 560 * k, y = 40 * k;
  g.fillStyle = "rgba(20,16,24,0.82)"; g.beginPath(); g.roundRect(x, y, 520 * k, 190 * k, 18 * k); g.fill();
  g.font = FNT(54, k); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(`${c.label || "ARROWS"} ${n}`, x + 24 * k, y + 52 * k);
  const tot = Math.max(n0, n1), m = Math.min(tot, 16); for (let i = 0; i < m; i++) { const xx = x + 36 * k + i * 29 * k, on = i < Math.round(n * m / tot); g.fillStyle = on ? (c.col || "#e04848") : "#4a4450"; g.fillRect(xx - 8 * k, y + 92 * k, 16 * k, 48 * k); }
  g.font = FNT(24, k, 700); g.fillStyle = "#cfc8d6"; g.fillText(c.note || "", x + 24 * k, y + 168 * k); g.restore(); }
function insets(g, k, w, h, a, d) { // close-up portrait circles so long-range shots never show only specks
  [[a, 1], [d, 2]].forEach(([id, i]) => { const x = i === 1 ? 470 * k : w - 200 * k, y = h - 210 * k, r = 140 * k; g.save(); g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fillStyle = CAST[id].col; g.fill(); g.lineWidth = 8 * k; g.strokeStyle = INK; g.stroke();
    outlined(g, CAST[id].name, x, y + r + 34 * k, 34, k, "#ffffff", 8); const im = R.port && R.port[id]; if (im) { g.clip(); g.drawImage(im, x - r, y - r * 1.1, r * 2, r * 2.4); } g.restore(); }); }
function meterPanel(g, k, w, h, L, b) { dim(g, w, h, Math.min(1, L / 0.3)); const a = Math.min(1, L / 0.3, (b.dur - L) / 0.3); g.save(); g.globalAlpha = a;
  outlined(g, b.title || "", w / 2 + 120 * k, 130 * k, 70, k, "#ffcf4a", 12);
  const rows = b.rows || [], kind = b.kind || "bar", x0 = 420 * k, bw = 980 * k, maxV = Math.max(...rows.map((r) => r.value)) * (kind === "bar" ? 1.08 : 1);
  rows.forEach((r, i) => { const y = 260 * k + i * (rows.length > 3 ? 150 : 200) * k, p = ease((L - 0.4 - i * 0.5) / 1.4);
    g.font = FNT(40, k, 900); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(r.label, x0, y);
    if (kind === "bar") { const ww = bw * (r.value / maxV) * cl(p); g.fillStyle = "#3a3644"; g.beginPath(); g.roundRect(x0, y + 34 * k, bw, 70 * k, 14 * k); g.fill(); g.fillStyle = r.col || "#ffcf4a"; g.beginPath(); g.roundRect(x0, y + 34 * k, Math.max(ww, 2), 70 * k, 14 * k); g.fill();
      outlined(g, `${fmt(r.value * cl(p))} ${r.unit || ""}`, x0 + Math.max(ww, 2) + 20 * k, y + 70 * k, 46, k, "#ffffff", 8, "left"); }
    else if (kind === "stack") { const per = Math.min(40, r.value), n = Math.round(per * cl(p)); for (let j = 0; j < n; j++) { g.fillStyle = r.col || "#ffcf4a"; g.beginPath(); g.roundRect(x0 + j * 32 * k, y + 34 * k, 24 * k, 60 * k, 6 * k); g.fill(); }
      outlined(g, `${fmt(r.value * cl(p))} ${r.unit || ""}`, x0 + Math.min(per, r.value) * 32 * k + 20 * k, y + 64 * k, 46, k, "#ffffff", 8, "left"); if (r.value > per && p > 0.5) { g.font = FNT(30, k, 800); g.fillStyle = "#cfc8d6"; g.textAlign = "left"; g.fillText(`(each block = ${fmt(r.value / per)})`, x0, y + 120 * k); } }
    else if (kind === "calendar") { const n = Math.round(r.value * cl(p)); for (let j = 0; j < Math.min(n, 52); j++) { g.fillStyle = r.col || "#ffcf4a"; g.fillRect(x0 + (j % 26) * 46 * k, y + 34 * k + Math.floor(j / 26) * 46 * k, 38 * k, 38 * k); }
      outlined(g, `${fmt(r.value * cl(p))} ${r.unit || ""}`, x0 + bw + 20 * k, y + 54 * k, 46, k, "#ffffff", 8, "left"); } });
  if (b.note) { g.font = FNT(30, k, 700); g.fillStyle = "#cfc8d6"; g.textAlign = "center"; g.fillText(b.note, w / 2 + 120 * k, h - 260 * k); }
  if (b.source) source(g, k, w, h, b.source, 1); g.restore(); }
const fmt = (v) => (v >= 1000 ? Math.round(v).toLocaleString("en-US") : v >= 10 ? String(Math.round(v)) : String(Math.round(v * 10) / 10));
function mapPanel(g, k, w, h, L, b) { const a = Math.min(1, L / 0.3); g.save(); g.globalAlpha = a;
  if (b.ring == null && b.orbit == null) { g.fillStyle = "#cdb98a"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(120,100,60,0.25)"; g.lineWidth = 2 * k; for (let x = 0; x < w; x += 80 * k) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 80 * k) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    g.strokeStyle = "#5a8ac0"; g.lineWidth = 60 * k; g.beginPath(); g.moveTo(w * 0.62, -20); g.bezierCurveTo(w * 0.5, h * 0.35, w * 0.72, h * 0.6, w * 0.58, h + 20); g.stroke();
    const labs = b.labels || []; outlined(g, labs[0] || "", w / 2, 90 * k, 64, k, "#ffffff", 12);
    const spots = [[w * 0.6, h * 0.36], [w * 0.66, h * 0.72], [w * 0.36, h * 0.55]]; labs.slice(1).forEach((t, i) => { const tt = L - 0.5 - i * 1.0; if (tt <= 0) return; const [x, y] = spots[i % 3]; g.globalAlpha = a * ease(tt / 0.3);
      const tk = b.tokens ? b.tokens[i] : (i === 2 ? b.def || "knight" : b.att || "rider"); if (tk) token(g, k, x, y, CAST[tk], ""); outlined(g, t, x, y - (tk ? 80 : 0) * k, 46, k, "#ffffff", 10); g.globalAlpha = a; });
    g.font = FNT(28, k, 800); g.fillStyle = "#4a3a20"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("illustrative · not to scale", 40 * k, h - 40 * k); g.restore(); return; }
  g.fillStyle = "#cdb98a"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(120,100,60,0.25)"; g.lineWidth = 2 * k; for (let x = 0; x < w; x += 80 * k) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 80 * k) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  const cx = w * 0.5, cy = h * 0.52, ring = b.ring || 20, orbit = b.orbit || 29, mpx = (h * 0.36) / orbit, dc = CAST[b.def || "legion"], oc = CAST[b.att || "rider"];
  g.fillStyle = "rgba(192,57,43,0.18)"; g.beginPath(); g.arc(cx, cy, ring * mpx, 0, 6.3); g.fill(); g.setLineDash([16 * k, 12 * k]); g.strokeStyle = dc.col; g.lineWidth = 6 * k; g.beginPath(); g.arc(cx, cy, ring * mpx, 0, 6.3); g.stroke(); g.setLineDash([]);
  outlined(g, b.ringLabel || `${dc.name} REACH ${ring} m`, cx, cy + ring * mpx + 44 * k, 44, k, "#ffffff", 10);
  token(g, k, cx, cy, dc, b.def); const ang = L * 1.0, bx = cx + Math.cos(ang) * orbit * mpx, by = cy + Math.sin(ang) * orbit * mpx * 0.85;
  g.strokeStyle = oc.col; g.globalAlpha = a * 0.5; g.lineWidth = 8 * k; g.beginPath(); for (let i = 0; i < 30; i++) { const aa = ang - i * 0.03; const px = cx + Math.cos(aa) * orbit * mpx, py = cy + Math.sin(aa) * orbit * mpx * 0.85; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke(); g.globalAlpha = a;
  token(g, k, bx, by, oc, b.att); if (b.orbitLabel) outlined(g, b.orbitLabel, bx, by - 84 * k, 40, k, "#ffffff", 10);
  const fa = (L * 2.2) % 1; g.strokeStyle = "#5a3a22"; g.lineWidth = 6 * k; g.beginPath(); g.moveTo(lerp(bx, cx, fa), lerp(by, cy, fa)); g.lineTo(lerp(bx, cx, Math.min(1, fa + 0.1)), lerp(by, cy, Math.min(1, fa + 0.1))); g.stroke();
  const ra0 = b.resupplyAt == null ? 3 : b.resupplyAt < 1 ? b.resupplyAt * b.dur : b.resupplyAt; if (b.resupply && L > ra0) { const ct = L - ra0, camX = lerp(w + 100 * k, w * 0.84, ease(ct)); camelIcon(g, camX, h * 0.24, k * 1.5); if (ct > 1) outlined(g, b.resupplyLabel || "ARROWS +", camX, h * 0.24 + 150 * k, 44, k, "#3fbf6a", 10); }
  (b.labels || []).forEach((t, i) => outlined(g, t, w / 2, 70 * k + i * 60 * k, 48, k, "#ffffff", 10));
  g.font = FNT(28, k, 800); g.fillStyle = "#4a3a20"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("illustrative · not to scale", 40 * k, h - 40 * k); outlined(g, "TOP VIEW", w - 160 * k, h - 50 * k, 40, k, "#ffffff", 8); g.restore(); }
function token(g, k, x, y, c, id) { g.save(); g.fillStyle = c.col; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.arc(x, y, 42 * k, 0, 6.3); g.fill(); g.stroke(); outlined(g, (c.name || "").split(" ").map((s) => s[0]).join(""), x, y + 2 * k, 36, k, "#ffffff", 0); g.restore(); }
function camelIcon(g, x, y, k) { g.save(); g.translate(x, y); g.scale(k, k); g.fillStyle = "#c89a5a"; g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.ellipse(0, 0, 60, 30, 0, 0, 6.3); g.fill(); g.stroke(); g.beginPath(); g.ellipse(-10, -26, 24, 20, 0, 3.14, 6.28); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(50, -10); g.lineTo(78, -50); g.lineTo(96, -46); g.lineTo(66, 0); g.fill(); g.stroke(); for (const lx of [-40, -20, 20, 40]) { g.beginPath(); g.moveTo(lx, 20); g.lineTo(lx, 70); g.lineWidth = 9; g.stroke(); } g.fillStyle = "#8a5a32"; g.fillRect(-40, -12, 30, 30); g.strokeRect(-40, -12, 30, 30); g.restore(); }
function quotePanel(g, k, w, h, L, b) { const a = Math.min(1, L / 0.4, (b.dur - L) / 0.3); g.save(); g.globalAlpha = a; dim(g, w, h, 0.8);
  const cw = 1300 * k, x = w / 2 - cw / 2 + 120 * k; g.font = FNT(58, k, 800); const lines = wrap(g, `“${b.text}”`, cw - 120 * k), ch = 200 * k + lines.length * 76 * k, y = h / 2 - ch / 2;
  g.fillStyle = "#efe2c2"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(x, y, cw, ch, 16 * k); g.fill(); g.stroke();
  g.fillStyle = INK; g.textAlign = "left"; g.textBaseline = "middle"; lines.forEach((ln, i) => { g.font = FNT(58, k, 800); g.fillText(ln, x + 60 * k, y + 90 * k + i * 76 * k); });
  g.font = FNT(38, k, 900); g.fillStyle = "#8a2a1a"; g.textAlign = "right"; g.fillText(`— ${b.who}`, x + cw - 60 * k, y + ch - 56 * k); g.restore(); }
function reachPanel(g, k, w, h, L, b) { dim(g, w, h, Math.min(1, L / 0.3) * 1.1); g.save(); outlined(g, b.title || "REACH, FROM 20 m TO 10 km", w / 2, 110 * k, 64, k, "#ffcf4a", 12);
  const x0 = 140 * k, x1 = w - 140 * k, y = h * 0.62, lg = (m) => lerp(x0, x1, (Math.log10(m) - 1) / (Math.log10(20000) - 1));
  g.strokeStyle = "#ffffff"; g.lineWidth = 8 * k; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke();
  [10, 100, 1000, 10000].forEach((m) => { const x = lg(m); g.lineWidth = 5 * k; g.beginPath(); g.moveTo(x, y - 18 * k); g.lineTo(x, y + 18 * k); g.stroke(); g.font = FNT(32, k, 800); g.fillStyle = "#cfc8d6"; g.textAlign = "center"; g.textBaseline = "top"; g.fillText(m >= 1000 ? `${m / 1000} km` : `${m} m`, x, y + 30 * k); });
  const its = b.items || [], pts = []; its.forEach((it, i) => { const x = lg(it.m); let l = 0; while (pts.some((p, j) => Math.abs(p[0] - x) < 190 * k && p[2] === l)) l++; pts.push([x, y - 100 * k - l * 120 * k, l]); }); const shownT = (i) => (b._cont ? 9 : L - 0.5 - i * (b.step || 0.9));
  g.lineWidth = 6 * k; for (let i = 1; i < its.length; i++) { if (shownT(i) <= 0) break; g.strokeStyle = its[i].m < its[i - 1].m ? "#e0393e" : "rgba(255,255,255,0.5)"; g.setLineDash(its[i].m < its[i - 1].m ? [] : [10 * k, 10 * k]); g.beginPath(); g.moveTo(lg(its[i - 1].m), y - 8 * k); g.quadraticCurveTo((lg(its[i - 1].m) + lg(its[i].m)) / 2, y - 70 * k, lg(its[i].m), y - 8 * k); g.stroke(); } g.setLineDash([]);
  its.forEach((it, i) => { const ti = shownT(i); if (ti <= 0) return; const s = ease(ti / 0.35), x = pts[i][0], yy = pts[i][1], c = CAST[it.id];
    g.globalAlpha = s; g.strokeStyle = c.col; g.lineWidth = 5 * k; g.beginPath(); g.moveTo(x, y); g.lineTo(x, yy + 40 * k); g.stroke(); token(g, k, x, yy, c, it.id); outlined(g, it.label || `${it.m >= 1000 ? it.m / 1000 + " km" : it.m + " m"}`, x, yy - 66 * k, 34, k, "#ffffff", 8); g.globalAlpha = 1; });
  if (b.source) source(g, k, w, h, b.source, 1); g.restore(); }

// ---------- chapter runner ----------
export function makeChapter(BEATS, opt = {}) {
  const fps = 30, frames = opt.frames || Math.ceil((BEATS[BEATS.length - 1].t1) * fps) + 1;
  BEATS.forEach((b, i) => { b.dur = b.t1 - b.t0; if (i > 0 && BEATS[i - 1].shot === b.shot && (b.shot === "payoff" || b.shot === "reach")) b._cont = true; });
  // carry ladder state, light, ground forward
  let lad = opt.lad || [1, 0], light = "day", gnd = "grass", base = null;
  BEATS.forEach((b) => { if (b.lad) lad = b.lad; b._lad = lad; if (b.light) light = b.light; b._light = light; if (b.ground) gnd = b.ground; b._ground = gnd; if (!(b.shot in TPL)) throw new Error("unknown shot " + b.shot); const keepers = ["meter", "map", "quote", "dossier", "caption", "rules", "reach", "endcard"]; if (!keepers.includes(b.shot)) base = b; else b._base = b.over ? BEATS.find((x) => x.id === b.over) : base; });
  return {
    meta: { fps, frames, w: 1920, h: 1080, captions: false },
    build(E) { const ex = []; new Set(BEATS.filter((b) => b.shot === "duel" && (b.n || 0) >= 50).flatMap((b) => [b.a, b.b])).forEach((id) => { if (id !== "op") for (let i = 0; i < 4; i++) ex.push({ id: `${id}_c${i}`, of: id }); }); buildAll(E, opt.imgs || {}, { ...opt, extra: ex }); },
    frame(f, E) {
      const t = f / fps; R.f = f; R.tt = t; resetScene();
      const b = BEATS.find((x) => t >= x.t0 && t < x.t1) || BEATS[BEATS.length - 1];
      const X = { A: [], FX: [], OV: [], cam: null, light: b._light, ladA: b.ladA ?? 1, keep: false };
      ground(b._ground);
      TPL[b.shot](t - b.t0, b, X);
      if (X.keep) { const bb = b._base; if (bb) { const X2 = { A: [], FX: [], OV: [], cam: null, light: bb._light, ladA: 1 }; TPL[bb.shot](Math.min(t - bb.t0, bb.dur - 0.01), bb, X2); X.A = X2.A; X.FX = X2.FX; X.cam = X2.cam ? { ...X2.cam, pos: lerpV(X2.cam.pos, X2.cam.look, 0.08 * ease((t - b.t0) / b.dur)) } : null; X.light = X.light || X2.light; X.OV = [...X2.OV.filter(() => b.shot === "dossier" || b.shot === "caption"), ...X.OV]; } }
      if (!X.cam) X.cam = { pos: [0, 1.6, 7], look: [0, 1.2, 0], fov: 40 };
      const L = t - b.t0, ov = b.ov || {};
      return { cam: X.cam, light: X.light, actors: X.A, fx: X.FX, focusPt: X.cam.look, overlay: (g, w, h) => { const k = w / 1920;
        ladder(g, k, b._lad[0], b._lad[1], X.ladA, b.flick || []);
        X.OV.forEach((o) => o(g, w, h, k));
        if (ov.source) source(g, k, w, h, ov.source, Math.min(1, L * 3, (b.dur - L) * 3));
        if (ov.illustrative) tag(g, k, w, h, "illustrative");
        if (ov.stamp) stamp(g, k, w, h, L - ((ov.stampAt ?? 0.4) < 1 && ov.stampAt != null ? ov.stampAt * b.dur : (ov.stampAt ?? 0.4)), ov.stamp, ov.stampCol || "#ffcf4a");
        if (ov.chapter) chapterCard(g, k, w, h, L, ov.chapter, ov.sub);
        if (ov.caption) caption(g, k, w, h, L - (ov.capAt ?? 0.3), b.dur - (ov.capAt ?? 0.3), ov.caption, ov.small);
        if (ov.fadeIn && L < 0.5) { g.fillStyle = `rgba(0,0,0,${1 - L / 0.5})`; g.fillRect(0, 0, w, h); }
        if (ov.fadeOut && b.dur - L < 0.5) { g.fillStyle = `rgba(0,0,0,${1 - (b.dur - L) / 0.5})`; g.fillRect(0, 0, w, h); } } };
    },
  };
}
