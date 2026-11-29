// Toast & Pixi · TIP 6 "First Game: Make an Obby" (Don't Be Toast) — built from scripts/TIPS-1_series.md (14 shots)
import { makeToast, makePixi, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, fit, label, stepCard, stepCards, chip, failScreen, proTip, commentAsk } from "./common/tips_ui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSH = 14, FAIL = 7, PRO = 8, STEP1 = 9, REC = 12, LAST = 13, LOOPN = 14;
const CARDS = [["FIRST GAME = AN OBBY"], ["START FROM THE", "OBBY TEMPLATE"], ["PLAYTEST OFTEN"]];
const card = (E, w, h, draw) => { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
// ---------- layout ----------
const TP = [0.2, 0, 0.3];             // Toast's spot
const EAS = [-1.5, 0, -0.2];          // easel
const BASE = [-0.5, 0, -1.9];         // pile base
const START = [2.6, 0, -0.4];         // Pixi's course: start pad, three blocks (tops), finish flag
const BLK = [[3.75, 0.6, -1.4, "#ff4d4d"], [4.9, 1.0, -2.4, "#ffc21a"], [6.05, 1.4, -3.4, "#3f8fe0"]];
const FIN = [7.2, 0, -4.4];
const CRATE = [3.9, 0, 1.3];
const LIGHT = { sun: "#fff4e6", sunI: 1.35, az: -35, el: 55, sky: "#eef3f8", ground: "#8a8f96", hemiI: 1.0, amb: 0.28, top: "#cfdcea", bot: "#f6f8fa", fog: "#eef2f6", fogNear: 35, fogFar: 140, card: "#ffffff", sat: 1.1, warm: 0.0, con: 1.05, vig: 0.26 };
// pile (upright, relative to BASE): [item, y, extra rotation y]
const STACK = { car: 0, dragon: 1.42, door: 1.42 + 2.5, road: 1.42 + 2.5 + 2.35 };
const rotX = (p, a) => [p[0], p[1] * Math.cos(a) - p[2] * Math.sin(a), p[1] * Math.sin(a) + p[2] * Math.cos(a)];
const add3 = (o, p) => [o[0] + p[0], o[1] + p[1], o[2] + p[2]];

function halfCar(E) { const g = E.group(null, [0, -60, 0]), M = (c) => E.mat(c), red = M("#ff4d4d"), cut = M("#b8b8be");
  E.box(2.0, 0.6, 2.1, [red, red, red, red, red, cut], [0, 0.35, 0.0], { parent: g });
  E.box(1.7, 0.55, 0.9, [red, red, red, red, E.flat("#9fd8ff"), cut], [0, 0.95, -0.55], { parent: g });
  for (const x of [-0.95, 0.95]) E.cyl(0.36, 0.36, 0.3, M("#1a1a1a"), [x, 0.36, 0.55], { parent: g, center: true, rot: [0, 0, Math.PI / 2], seg: 12 });
  for (const x of [-0.65, 0.65]) E.box(0.36, 0.18, 0.05, E.flat("#fffbe0"), [x, 0.5, 1.06], { parent: g, noShadow: true });
  E.box(0.05, 0.6, 2.1, M("#8a8a92"), [0, 0.35, -1.06], { parent: g, rot: [0, Math.PI / 2, 0] });
  return g; }
function doorFrame(E) { const g = E.group(null, [0, -60, 0]), w = E.mat("#ffffff"), d = E.mat("#3f8fe0");
  for (const x of [-0.65, 0.65]) E.box(0.14, 2.35, 0.2, w, [x, 0, 0], { parent: g }); E.box(1.44, 0.14, 0.2, w, [0, 2.2, 0], { parent: g });
  E.box(1.16, 2.18, 0.08, d, [0, 0.02, 0], { parent: g }); E.box(0.7, 0.6, 0.02, E.mat("#9fd8ff"), [0, 1.35, 0.05], { parent: g }); E.sphere(0.07, E.mat("#ffe14a"), [0.42, 1.1, 0.08], { parent: g });
  return g; }
function road(E) { const g = E.group(null, [0, -60, 0]); E.box(2.0, 0.15, 2.6, E.mat("#3a3d48"), [0, 0, 0], { parent: g });
  for (const z of [-0.85, 0, 0.85]) E.box(0.14, 0.02, 0.45, E.flat("#ffffff"), [0, 0.15, z], { parent: g, noShadow: true }); for (const x of [-0.9, 0.9]) E.box(0.08, 0.02, 2.6, E.flat("#ffe14a"), [x, 0.15, 0], { parent: g, noShadow: true }); return g; }
function dragon(E) { return blocky(E, { skin: "#9aa0a8", shirt: "#9aa0a8", sleeve: "#9aa0a8", cuff: "#8a9098", pants: "#8a9098", shoe: "#7a8088",
  face: { skin: "#9aa0a8", iris: "#2a2a30", brow: "#5a5f66" },
  build: (P, E, M) => { const { HW, HH, HD, TH } = P.dims, g = M("#9aa0a8"), dk = M("#7a8088");
    E.box(0.8, 0.42, 0.5, g, [0, 0.02, HD / 2 + 0.22], { parent: P.head }); for (const s of [-1, 1]) E.box(0.09, 0.09, 0.05, dk, [s * 0.2, 0.36, HD / 2 + 0.48], { parent: P.head });
    for (const s of [-1, 1]) E.box(0.14, 0.4, 0.14, dk, [s * 0.32, HH + 0.1, -0.1], { parent: P.head, rot: [-0.3, 0, s * 0.25] });
    for (let i = 0; i < 3; i++) E.box(0.5 - i * 0.12, 0.4 - i * 0.08, 0.6, g, [0, 0.05 + i * 0.05, -0.45 - i * 0.55], { parent: P.torso });
    for (let i = 0; i < 3; i++) E.box(0.12, 0.16, 0.14, dk, [0, TH + 0.02 - i * 0.22, -0.3], { parent: P.torso }); } }); }
function easel(E) { const g = E.group(null, EAS, 0.35), wd = E.mat("#a8743e");
  for (const [x, r] of [[-0.6, 0.12], [0.6, -0.12]]) E.box(0.1, 2.5, 0.1, wd, [x, 0, 0.1], { parent: g, rot: [-0.12, 0, r] }); E.box(0.1, 2.3, 0.1, wd, [0, 0, -0.45], { parent: g, rot: [0.3, 0, 0] });
  E.box(1.5, 0.08, 0.2, wd, [0, 0.95, 0.12], { parent: g });
  const t = card(E, 760, 640, (c, w, h) => { c.fillStyle = "#fffdf4"; c.fillRect(0, 0, w, h); c.strokeStyle = "#cfc6a8"; c.lineWidth = 3; for (let y = 120; y < h; y += 70) { c.beginPath(); c.moveTo(30, y); c.lineTo(w - 30, y); c.stroke(); }
    c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = INK; fit(c, "MY FIRST GAME:", 92, w - 60); c.fillText("MY FIRST GAME:", w / 2, 80);
    fit(c, "OPEN WORLD", 100, w - 60); c.fillText("OPEN WORLD", w / 2, 220);
    const a = "+ ", b = "100", d = " CARS"; let s = fit(c, a + b + d, 100, w - 60); const wa = c.measureText(a).width, wb = c.measureText(b).width, wd2 = c.measureText(d).width, x0 = w / 2 - (wa + wb + wd2) / 2; c.textAlign = "left";
    c.fillText(a, x0, 360); c.fillStyle = "#e0262b"; c.fillText(b, x0 + wa, 360); c.fillStyle = INK; c.fillText(d, x0 + wa + wb, 360);
    const a2 = "+ ", b2 = "DRAGONS"; s = fit(c, a2 + b2, 110, w - 60); const wa2 = c.measureText(a2).width, wb2 = c.measureText(b2).width, x2 = w / 2 - (wa2 + wb2) / 2; c.fillText(a2, x2, 510); c.fillStyle = "#e0262b"; c.fillText(b2, x2 + wa2, 510); });
  E.plane(1.45, 1.22, E.mat("#ffffff", { map: t }), [0, 1.6, 0.2], { parent: g, noShadow: true });
  return g; }
function checkpoint(E) { const g = E.group(null, [0, -60, 0]); E.box(0.9, 0.06, 0.9, E.flat("#5dff6a"), [0, 0, 0], { parent: g });
  const t = card(E, 128, 128, (c, w, h) => { c.fillStyle = "#5dff6a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#ffffff"; c.lineWidth = 16; c.lineCap = "round"; c.beginPath(); c.moveTo(30, 66); c.lineTo(56, 92); c.lineTo(100, 38); c.stroke(); });
  const p = E.plane(0.8, 0.8, E.flat("#ffffff", { map: t }), [0, 0.065, 0], { parent: g, rot: [-Math.PI / 2, 0, 0], noShadow: true, noink: true });
  const halo = E.box(1.0, 0.02, 1.0, E.flat("#b6ffbc", { transparent: true, opacity: 0.4 }), [0, 0.005, 0], { parent: g, noShadow: true }); halo.userData.noink = true; return g; }
function crate(E) { const g = E.group(null, CRATE, -0.35), wd = E.mat("#c8975a"), dk = E.mat("#9a6e3c");
  const t = card(E, 512, 300, (c, w, h) => { c.fillStyle = "#c8975a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#9a6e3c"; c.lineWidth = 14; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = "#2a1a10"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = F(110, 1, 900); fit(c, "OBBY", 120, w - 60); c.fillText("OBBY", w / 2, 95); fit(c, "TEMPLATE", 96, w - 60); c.fillText("TEMPLATE", w / 2, 210); });
  E.box(1.2, 0.85, 0.9, [wd, wd, wd, wd, E.mat("#ffffff", { map: t }), wd], [0, 0, 0], { parent: g });
  const lid = E.group(g, [0, 0.85, -0.45]); E.box(1.26, 0.1, 0.96, dk, [0, 0, 0.45], { parent: lid }); g.userData.lid = lid; return g; }
function flag(E) { const g = E.group(null, [0, -60, 0]); E.cyl(0.05, 0.05, 2.0, E.mat("#e8e8ee"), [0, 0, 0], { parent: g, seg: 8 });
  const t = card(E, 160, 110, (c, w, h) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 6; x++) { c.fillStyle = (x + y) % 2 ? "#111" : "#fff"; c.fillRect(x * w / 6, y * h / 4, w / 6 + 1, h / 4 + 1); } });
  const { THREE } = E; E.plane(0.8, 0.55, E.mat("#ffffff", { map: t, side: THREE.DoubleSide }), [0.42, 1.7, 0], { parent: g, noShadow: true }); return g; }
function pad(E, col, w = 1.2) { const g = E.group(null, [0, -60, 0]); E.box(w, 0.14, w, E.mat(col), [0, 0, 0], { parent: g }); return g; }
function block(E, col, top) { const g = E.group(null, [0, -60, 0]); E.box(1.1, top, 1.1, E.mat(col), [0, 0, 0], { parent: g }); E.box(1.14, 0.08, 1.14, E.mat("#ffffff"), [0, top - 0.04, 0], { parent: g }); return g; }

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E)); R.D = dragon(E);
  // BUILD MODE: grey grid to the horizon under a pale sky
  const gt = card(E, 128, 128, (g) => { g.fillStyle = "#c4c8ce"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#9aa0a8"; g.lineWidth = 4; g.strokeRect(0, 0, 128, 128); g.strokeStyle = "#b3b8bf"; g.lineWidth = 2; g.beginPath(); g.moveTo(64, 0); g.lineTo(64, 128); g.moveTo(0, 64); g.lineTo(128, 64); g.stroke(); });
  gt.wrapS = gt.wrapT = THREE.RepeatWrapping; gt.repeat.set(200, 200); gt.anisotropy = 8;
  const fl = E.plane(400, 400, E.mat("#ffffff", { map: gt }), [0, 0, -60], { rot: [-Math.PI / 2, 0, 0] }); fl.castShadow = false;
  // Toast's hard hat + hammer
  const { HH, HD, HW } = R.T.dims, hat = E.mat("#ffd21a");
  R.hat = E.group(R.T.head, [0, HH + 0.02, 0]); E.box(HW + 0.26, 0.34, HD + 0.24, hat, [0, 0, -0.02], { parent: R.hat }); E.box(HW + 0.5, 0.06, HD + 0.5, hat, [0, 0, 0.08], { parent: R.hat }); E.box(0.16, 0.1, HD + 0.3, E.mat("#e6b800"), [0, 0.34, -0.02], { parent: R.hat });
  R.hammer = E.group(R.T.elbows[1], [0, -0.42, 0.1]); E.box(0.08, 0.08, 0.75, E.mat("#a8743e"), [0, -0.04, 0.3], { parent: R.hammer }); E.box(0.16, 0.18, 0.4, E.mat("#5a6070"), [0, -0.09, 0.7], { parent: R.hammer, rot: [0, Math.PI / 2, 0] });
  // plan scroll (shot 13)
  const sc = card(E, 900, 380, (c, w, h) => { c.fillStyle = "#fffdf4"; c.fillRect(0, 0, w, h); c.strokeStyle = "#cfc6a8"; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12); c.textAlign = "center"; c.textBaseline = "middle";
    c.fillStyle = GREEN; fit(c, "OBBY", 130, w - 60); c.fillText("OBBY", w / 2, 95);
    c.fillStyle = INK; const a = "+ ", b = "100", d = " CARS"; fit(c, "+ 100 CARS", 96, w - 60); const wa = c.measureText(a).width, wb = c.measureText(b).width, wd = c.measureText(d).width, x0 = w / 2 - (wa + wb + wd) / 2; c.textAlign = "left"; c.fillText(a, x0, 205); c.fillStyle = "#e0262b"; c.fillText(b, x0 + wa, 205); c.fillStyle = INK; c.fillText(d, x0 + wa + wb, 205);
    const a2 = "+ ", b2 = "DRAGONS"; fit(c, a2 + b2, 96, w - 60); const wa2 = c.measureText(a2).width, wb2 = c.measureText(b2).width, x2 = w / 2 - (wa2 + wb2) / 2; c.fillText(a2, x2, 315); c.fillStyle = "#e0262b"; c.fillText(b2, x2 + wa2, 315); });
  R.scroll = E.group(null, [0, -60, 0]); R.scrollP = E.plane(1.5, 0.63, E.mat("#ffffff", { map: sc, side: THREE.DoubleSide }), [0, 0, 0], { parent: R.scroll, noShadow: true });
  for (const x of [-0.78, 0.78]) E.cyl(0.06, 0.06, 0.72, E.mat("#e8dcc0"), [x, 0, 0], { parent: R.scroll, center: true, seg: 10 });
  R.easel = easel(E);
  R.car = halfCar(E); R.door = doorFrame(E); R.road = road(E);
  R.start = pad(E, "#19a0e0", 1.3); R.blocks = BLK.map(([x, top, z, c]) => block(E, c, top)); R.flag = flag(E); R.finPad = pad(E, "#ffffff", 1.2);
  R.crate = crate(E); R.cps = [0, 1, 2].map(() => checkpoint(E));
  // Toast's own little obby (shot 13)
  R.tStart = pad(E, "#19a0e0", 1.1); R.tBlocks = BLK.map(([x, top, z, c]) => block(E, c, top * 0.8)); R.tFlag = flag(E);
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, D } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 28; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSH && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0), segE = (i) => (L[i] ? Math.round(L[i].e * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, caption = true, grade = null, skip = [], pinned = [];
  // ---- reset ----
  [T, P, D].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  const hide = (o) => o.position.set(0, -60, 0);
  [R.car, R.door, R.road, R.scroll, R.flag, R.finPad, ...R.cps, R.tStart, ...R.tBlocks, R.tFlag].forEach(hide);
  R.hammer.visible = true; R.hat.visible = true; R.crate.userData.lid.rotation.x = 0; R.crate.visible = n >= 2 && n !== LAST && n !== 1 && n !== LOOPN && n !== STEP1 && n !== 11;
  R.easel.visible = n !== LAST;
  let todo = "3", fin = 0, finFlash = 0, todoPop = -99, plays = 0;
  const place = (o, p, rot = [0, 0, 0], s = 1) => { o.position.set(...p); o.rotation.set(rot[0], rot[1], rot[2], "YXZ"); o.scale.setScalar(Math.max(0.01, s)); };
  // course (start pad always, blocks appear over time)
  const nBlocks = n <= 1 || n === LOOPN ? 3 : n === 2 ? (fs >= 30 ? 1 : 0) : n <= 8 ? 2 : n === 9 ? (fs >= 14 ? 3 : 2) : 3;
  place(R.start, [START[0], 0, START[2]]);
  let b3shift = 0;
  R.blocks.forEach((b, i) => { if (i < nBlocks) { const s = n === 2 && i === 0 ? X.back(sp(S(2) + 30, S(2) + 38)) : n === 9 && i === 2 ? X.back(sp(S(9) + 14, S(9) + 22)) : 1; place(b, [BLK[i][0], 0, BLK[i][2]], [0, 0, 0], s); } else hide(b); });
  const flagOn = n === 1 || n === LOOPN || n >= 10 || (n === 9 && fs >= 34);
  if (flagOn || n === 9) place(R.finPad, [FIN[0], 0, FIN[2]]);
  if (flagOn) place(R.flag, [FIN[0] - 0.2, 0.14 + (n === 9 ? 0.6 * (1 - X.easeIn(sp(S(9) + 30, S(9) + 36))) : 0), FIN[2]]);
  const cpOn = n === 1 || n === LOOPN || n >= 11;
  const cpPos = [[START[0], 0.15, START[2]], [BLK[0][0], BLK[0][1] + 0.02, BLK[0][2]], [BLK[1][0], BLK[1][1] + 0.02, BLK[1][2]]];
  if (cpOn) R.cps.forEach((c, i) => place(c, cpPos[i]));
  // ---- pile ----
  const pileAt = (lean, list = ["car", "dragon", "door", "road"]) => {
    for (const k of list) { const y = STACK[k], p = add3(BASE, rotX([0, y, 0], lean));
      if (k === "car") place(R.car, p, [lean, 0.5, 0]);
      if (k === "door") place(R.door, p, [lean, -0.2, 0]);
      if (k === "road") place(R.road, add3(p, rotX([0, 0.08, 0], lean)), [lean, 0.3, 0]);
      if (k === "dragon") D.pose({ pos: p, pitch: lean, yaw: 0.25, scale: 1.12, armL: [0, 1.57], armR: [0, 1.57], face: "deadpan" }); } };
  const TPOSE = { armL: [0, 1.57], armR: [0, 1.57] };
  const LEAN = 0.42;
  const loopPic = (lean, face) => { pileAt(lean); const TL = [TP[0] + 1.3, 0, TP[2] + 0.6], yw = 0.45; T.pose({ pos: TL, yaw: yw, armR: [-3.0, -0.2], elbowR: 0.25, armL: [-2.6, 0.5], elbowL: 0.3, head: [-0.12, 0, 0], face });
    const hy = T.dims.H - T.dims.HH / 2; cam = { pos: [TL[0] + Math.sin(yw) * 4.2, hy - 0.5, TL[2] + Math.cos(yw) * 4.2], look: [TL[0], hy + 0.3, TL[2]], fov: 50 }; todo = "9,999"; pinned.push(T); };
  const toastAt = (face, o = {}) => T.pose({ pos: TP, yaw: -0.2, armL: [0.05, 0.12], armR: [-0.3, 0.1], elbowR: 0.9, face, ...o });
  // after the fall: where everything lies (shots 7-12)
  const REST = { car: [[-1.6, 0, 0.9], [0, 1.1, 0.15]], road: [[1.3, 0.35, 0.9], [0.0, -0.4, 0.35]], door: [[TP[0] - 0.7, 0.45, TP[2] - 0.4], [-Math.PI / 2, 0.2, 0]], dragon: [[TP[0] + 0.05, 0.75, TP[2] - 0.2], [-Math.PI / 2 + 0.05, 0.6, 0]] };
  const squashT = (face) => T.pose({ pos: [TP[0], 0, TP[2] + 0.7], yaw: -0.2, stretch: [1.3, 0.42], armL: [0, 1.4], armR: [0, 1.4], face });
  const rubble = () => { place(R.car, ...REST.car); place(R.road, ...REST.road); place(R.door, ...REST.door); D.pose({ pos: REST.dragon[0], pitch: REST.dragon[1][0], yaw: REST.dragon[1][1], scale: 1.12, ...TPOSE, face: "deadpan" }); };

  switch (n) {
    case 1: case LOOPN: {
      loopPic(LEAN + (n === 1 ? fs * 0.0012 : 0), n === 1 ? say("toast", "scared") : "scared");
      OV.push(label("FIRST GAME.", 250, 130, 1, "#ffffff"), label("TOO BIG.", 390, 160, 1, "#ffe14a"));
      if (n === 1) {}
      else { caption = false; if (fs < 6) shk = [S(LOOPN), 0.12, 6]; }
      break; }
    case 2: { // WIDE: empty grid; Toast at his easel, hammer on his shoulder; Pixi sets down a start pad and one block
      T.pose({ pos: [EAS[0] + 1.05, 0, EAS[2] + 0.6], yaw: -0.5, armR: [-2.6, 0.5], elbowR: 2.2, armL: [0.05, 0.12], face: "smug", head: [0, -0.3, 0] });
      const pk = X.smooth(sp(S(2) + 18, S(2) + 30));
      P.pose({ pos: [BLK[0][0] - 0.9, 0, BLK[0][2] + 0.9], yaw: -0.5, armL: [X.lerp(-1.4, -0.8, pk), 0.1], armR: [X.lerp(-1.4, -0.8, pk), -0.1], elbowL: 0.3, elbowR: 0.3, lean: 0.25 * pk, face: say("pixi", "deadpan") });
      cam = { pos: [0.8, 5.5, 13.0], look: [1.8, 0.8, -1.8], fov: 56 };
      break; }
    case 3: { // CU: Toast taps the easel with the hammer
      const tap = Math.max(0, Math.sin(X.clamp((fs - 18) / 14) * Math.PI));
      T.pose({ pos: [EAS[0] + 1.05, 0, EAS[2] + 0.6], yaw: -0.15, armR: [X.lerp(-1.4, -2.2, tap), X.lerp(-0.6, -0.9, tap)], elbowR: 0.6, armL: [0.05, 0.12], face: say("toast", "smug") });
      const hy = T.dims.H - T.dims.HH / 2; cam = { pos: [EAS[0] + 0.9, hy + 0.25, EAS[2] + 5.0], look: [EAS[0] + 0.45, hy - 0.4, EAS[2] + 0.2], fov: 44 };
      break; }
    case 4: { // MED: he hammers the ground three times: half a car, the dragon, the door. Each pops up unfinished; he moves on
      const hits = [S(4) + 12, S(4) + 36, S(4) + 60], spots = [[-2.2, 0, -1.2], [-0.2, 0, -2.6], [1.4, 0, -1.6]];
      const k = hits.filter((h) => f >= h).length, cur = Math.min(2, hits.filter((h) => f >= h - 12).length);
      const sw = (h) => { const u = (f - (h - 12)) / 12; return u < 0 || u > 1.3 ? 0 : u < 1 ? Math.sin(u * Math.PI / 2) : 1 - (u - 1) / 0.3; };
      const s0 = Math.max(...hits.map(sw));
      const tgt = spots[Math.max(0, Math.min(2, hits.findIndex((h) => f < h + 6)))] || spots[2];
      T.pose({ pos: [tgt[0] + 1.25, 0, tgt[2] + 0.5], yaw: -0.5, armR: [X.lerp(-2.8, -0.5, s0), 0], elbowR: 0.2, lean: 0.25 * s0, armL: [0.05, 0.12], face: s0 > 0.8 ? "grin" : "happy" });
      if (f >= hits[0]) place(R.car, spots[0], [0, 0.5, 0], X.back(sp(hits[0], hits[0] + 8)));
      if (f >= hits[1]) D.pose({ pos: spots[1], yaw: 0.25, scale: 1.12 * Math.max(0.01, X.back(sp(hits[1], hits[1] + 8))), ...TPOSE, face: "deadpan" });
      if (f >= hits[2]) place(R.door, spots[2], [0, -0.2, 0], X.back(sp(hits[2], hits[2] + 8)));
      hits.forEach((h) => { if (f >= h && f < h + 6) FXS.push({ kind: "puff", pos: [spots[hits.indexOf(h)][0], 0.2, spots[hits.indexOf(h)][2] + 0.6], size: 0.9, t: (f - h) / 6 }); });
      cam = { pos: [2.6, 3.0, 7.0], look: [-0.5, 1.3, -1.8], fov: 54 };
      todo = k === 0 ? "3" : k === 1 ? "100" : k === 2 ? "200" : "300"; todoPop = hits[k - 1] || -99;
      break; }
    case 5: { // WIDE: no room left, so he stacks them; the pile leans; he adds the road on top
      const a = [S(5) + 2, S(5) + 14, S(5) + 26], RD = S(5) + 46;
      const lean = X.lerp(0, 0.16, X.smooth(sp(S(5) + 30, S(5) + 70)));
      const from = { car: [-2.2, 0, -1.2], dragon: [-0.2, 0, -2.6], door: [1.4, 0, -1.6] };
      ["car", "dragon", "door"].forEach((k, i) => { const u = X.smooth(sp(a[i], a[i] + 10)), p0 = from[k], p1 = add3(BASE, rotX([0, STACK[k], 0], lean));
        const p = [X.lerp(p0[0], p1[0], u), X.lerp(p0[1], p1[1], u) + 1.6 * Math.sin(Math.PI * u), X.lerp(p0[2], p1[2], u)];
        if (u >= 1) pileAt(lean, [k]); else if (k === "car") place(R.car, p, [0, 0.5, 0]); else if (k === "door") place(R.door, p, [0, -0.2, 0]); else D.pose({ pos: p, yaw: 0.25, scale: 1.12, ...TPOSE, face: "deadpan" }); });
      if (f >= RD) { const u = X.smooth(sp(RD, RD + 12)), p1 = add3(BASE, rotX([0, STACK.road + 0.08, 0], lean)), p0 = [TP[0], 2.6, TP[2]]; if (u < 1) place(R.road, [X.lerp(p0[0], p1[0], u), X.lerp(p0[1], p1[1], u) + 2.0 * Math.sin(Math.PI * u), X.lerp(p0[2], p1[2], u)], [0, 0.3, 0]); else pileAt(lean, ["road"]); }
      const lift = X.smooth(sp(RD - 8, RD)) * (1 - X.smooth(sp(RD + 12, RD + 20)));
      T.pose({ pos: [TP[0], 0, TP[2] + 0.4], yaw: -0.15, armR: [X.lerp(-0.3, -3.0, lift), 0.2], armL: [X.lerp(0.05, -3.0, lift), 0.2], elbowR: 0.2, head: [-0.4, 0, 0], face: say("toast", "happy") });
      R.hammer.visible = lift < 0.3;
      cam = { pos: [3.4, 3.2, 11.0], look: [-0.3, 3.0, -1.2], fov: 52 };
      todo = "9,999"; todoPop = S(5) + 2; finFlash = Math.sin(f * 0.6) > 0 ? 1 : 0;
      break; }
    case 6: { // CRASH: the pile's shadow covers him; eyes pop
      pileAt(0.24);
      const z = X.back(sp(S(6) + 3, S(6) + 9)), ep = X.spring(sp(S(6) + 7, S(6) + 19));
      T.pose({ pos: TP, yaw: -0.15, head: [-0.25, 0, 0], armL: [-0.3, 0.3], armR: [-0.3, 0.3], face: f >= S(6) + 5 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.1 * ep });
      const hy = T.dims.H - T.dims.HH / 2;
      cam = { pos: [X.lerp(2.0, TP[0] + 0.4, z), X.lerp(2.2, hy, z), X.lerp(6.4, TP[2] + 4.0, z)], look: [X.lerp(-0.2, TP[0], z), X.lerp(2.3, hy - 0.05, z), X.lerp(-1.0, TP[2], z)], fov: X.lerp(54, 46, z) };
      if (f >= S(6) + 4) shk = [S(6) + 4, 0.05, 6];
      grade = { uCon: 1.05 }; FXS.push(); todo = "9,999";
      // shadow darkening
      OV.push((g, w, h) => { g.save(); g.globalAlpha = 0.22 * X.smooth(sp(S(6), S(6) + 10)); g.fillStyle = "#1a1626"; g.fillRect(0, 0, w, h); g.restore(); });
      break; }
    case FAIL: { // LOW: the pile comes down on him; the dragon lands last, still in its T-pose. Fail screen
      const q = f - S(FAIL), lean = X.lerp(LEAN, 1.05, X.easeIn(X.clamp(q / 10)));
      const land = { car: 14, road: 17, door: 20, dragon: 27 };
      for (const k of ["car", "dragon", "door", "road"]) { const u = X.easeIn(X.clamp((q - 8) / (land[k] - 8))); const y = STACK[k] + (k === "road" ? 0.08 : 0);
        const p0 = add3(BASE, rotX([0, y, 0], lean)), r0 = [lean, k === "car" ? 0.5 : k === "door" ? -0.2 : k === "road" ? 0.3 : 0.25, 0];
        const [p1, r1] = REST[k]; const p = q < 8 ? p0 : [X.lerp(p0[0], p1[0], u), X.lerp(p0[1], p1[1], u), X.lerp(p0[2], p1[2], u)], r = q < 8 ? r0 : [X.lerp(r0[0], r1[0], u), X.lerp(r0[1], r1[1], u), X.lerp(r0[2], r1[2], u)];
        if (k === "dragon") D.pose({ pos: p, pitch: r[0], yaw: r[1], scale: 1.12, ...TPOSE, face: "deadpan" }); else place(R[k], p, r); }
      if (q < 18) T.pose({ pos: [TP[0] + 1.3, 0, TP[2] + 0.6], yaw: 0.45, armR: [-3.0, -0.2], elbowR: 0.25, armL: [-2.6, 0.5], elbowL: 0.3, head: [-0.35, 0, 0], face: "scared" });
      else squashT(f >= IMP ? "dizzy" : "shock");
      [14, 17, 20, 27].forEach((h) => { if (q >= h && q < h + 6) FXS.push({ kind: "puff", pos: [TP[0], 0.3, TP[2] + 0.8], size: 1.2, t: (q - h) / 6 }); });
      const ci = X.smooth(sp(S(FAIL) + 8, S(FAIL) + 26));
      cam = { pos: [X.lerp(3.4, 1.6, ci), X.lerp(0.3, 1.2, ci), X.lerp(6.4, 7.2, ci)], look: [X.lerp(-0.4, 0.0, ci), X.lerp(3.1, 0.9, ci), X.lerp(-1.2, 0.0, ci)], fov: 60 };
      todo = "9,999";
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; OV.push(...failScreen(X, f, IMP, 6)); }
      pinned.push(T);
      break; }
    case PRO: { // MED: Pixi rolls in
      rubble(); squashT("dizzy");
      const rk = X.smooth(sp(S(PRO), S(PRO) + 20)), px = X.lerp(4.6, 1.9, rk), pz = X.lerp(0.2, 1.4, rk);
      P.boardAt([px, 0, pz], -Math.PI / 2 + 0.35, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: -0.4, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [1.4, 2.0, 7.6], look: [0.9, 1.2, 0.6], fov: 50 };
      OV.push(proTip(X, f, wordF(4, "pro") - 2));
      todo = "9,999"; skip.push(P, T);
      break; }
    case STEP1: { // Step 1: Pixi puts down the third block and plants the finish flag; FINISHED: 1
      const b2 = BLK[1];
      const walk = X.smooth(sp(S(9) + 16, S(9) + 30));
      P.pose({ pos: [X.lerp(b2[0] - 0.4, FIN[0] - 1.0, walk), 0, X.lerp(b2[2] + 1.3, FIN[2] + 1.0, walk)], yaw: -0.5, legL: walk > 0 && walk < 1 ? Math.sin(f * 0.6) * 0.35 : 0, legR: walk > 0 && walk < 1 ? -Math.sin(f * 0.6) * 0.35 : 0,
        armL: f < S(9) + 16 ? [-1.2, 0.1] : f < S(9) + 36 ? [-2.4, 0.1] : [-0.4, 0.2], armR: f < S(9) + 16 ? [-1.2, -0.1] : f < S(9) + 36 ? [-2.4, -0.1] : [-0.4, 0.2], elbowL: 0.3, elbowR: 0.3, face: say("pixi", "deadpan") });
      cam = { pos: [2.3, 3.0, 7.4], look: [5.0, 1.4, -2.4], fov: 52 };
      todo = "9,999"; fin = f >= S(9) + 36 ? 1 : 0; todoPop = -99;
      break; }
    case 10: { // Step 2: the crate opens; three checkpoint pads hop out and snap onto the start pad and two blocks
      const op = X.back(sp(S(10) + 10, S(10) + 20)); R.crate.userData.lid.rotation.x = -1.9 * Math.min(1, op);
      const hopA = [S(10) + 24, S(10) + 38, S(10) + 52];
      R.cps.forEach((c, i) => { const a = hopA[i]; if (f < a) return; const u = X.smooth(sp(a, a + 14)), p0 = [CRATE[0], 0.95, CRATE[2]], p1 = cpPos[i];
        place(c, [X.lerp(p0[0], p1[0], u), X.lerp(p0[1], p1[1], u) + 1.8 * Math.sin(Math.PI * u), X.lerp(p0[2], p1[2], u)], [0, u * 6.28, 0]); });
      P.pose({ pos: [CRATE[0] - 1.7, 0, CRATE[2] + 0.1], yaw: 0.8, armR: [X.lerp(-0.2, -1.6, X.smooth(sp(S(10) + 4, S(10) + 12))), -0.1], elbowR: 0.3, armL: [-0.2, 0.15], face: say("pixi", "deadpan") });
      cam = { pos: [1.6, 3.4, 8.6], look: [3.6, 0.9, -1.4], fov: 52 };
      todo = "9,999"; fin = 1;
      break; }
    case 11: { // Step 3: Pixi runs the course, misses the last jump, reappears on the nearest checkpoint, slides that block closer and makes it
      const q = fs, hopA = (a, b, u) => [X.lerp(a[0], b[0], u), X.lerp(a[1], b[1], u) + 1.0 * Math.sin(Math.PI * u), X.lerp(a[2], b[2], u)];
      const s0 = [START[0], 0.14, START[2]], s1 = [BLK[0][0], BLK[0][1], BLK[0][2]], s2 = [BLK[1][0], BLK[1][1], BLK[1][2]];
      const SL = 0.45, s3 = [BLK[2][0], BLK[2][1], BLK[2][2]], s3b = [BLK[2][0] - SL, BLK[2][1], BLK[2][2] + SL];
      b3shift = X.smooth(X.clamp((q - 50) / 10));
      place(R.blocks[2], [X.lerp(s3[0], s3b[0], b3shift), 0, X.lerp(s3[2], s3b[2], b3shift)]);
      let pos, face = "deadpan", vis = true, arms = [-0.4, 0.3];
      if (q < 12) pos = hopA(s0, s1, X.clamp(q / 12));
      else if (q < 24) pos = hopA(s1, s2, X.clamp((q - 12) / 12));
      else if (q < 40) { const u = X.clamp((q - 24) / 10); const short = [X.lerp(s2[0], s3[0], 0.7), s2[1], X.lerp(s2[2], s3[2], 0.7)]; pos = u < 1 ? hopA(s2, short, u) : [short[0], X.lerp(short[1], -0.2, X.easeIn(X.clamp((q - 34) / 6))), short[2]]; face = q > 30 ? "shock" : "deadpan"; arms = q > 30 ? [-2.6, 0.6] : arms; vis = q < 40; }
      else if (q < 62) { pos = [s2[0], s2[1], s2[2]]; face = "deadpan"; arms = q >= 48 && q < 60 ? [-1.5, -0.1] : arms; }
      else { const u = X.clamp((q - 62) / 12); pos = u < 1 ? hopA(s2, s3b, u) : s3b; face = u >= 1 ? "happy" : "deadpan"; arms = u >= 1 ? [-2.9, 0.4] : arms; }
      if (vis) P.pose({ pos, yaw: -0.65, armL: arms, armR: arms, legL: -0.3, legR: 0.3, face: say("pixi", face) });
      if (q >= 40 && q < 48) FXS.push({ kind: "puff", pos: [s2[0], s2[1] + 0.6, s2[2]], size: 1.0, t: (q - 40) / 8 });
      if (q >= 40 && q < 46) flash = 0.12 * (1 - (q - 40) / 6);
      cam = { pos: [2.6, 3.2, 7.6], look: [4.9, 1.3, -2.4], fov: 52 };
      todo = "9,999"; fin = 1; plays = q < 42 ? 1 : 2;
      break; }
    case REC: { // recap + fourth small grey card + SUBSCRIBE
      const pt = X.smooth(sp(S(REC) + 4, S(REC) + 14));
      P.pose({ pos: [START[0] + 0.1, 0.14, START[2] + 0.1], yaw: -0.2, armL: [X.lerp(-0.1, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.2, 0.2], face: say("pixi", "smug") });
      cam = { pos: [START[0] + 0.5, 1.5, START[2] + 6.4], look: [START[0] + 0.4, 3.55, START[2]], fov: 50 };
      const g4 = pop(wordF(8, "next") - 2, 8);
      OV.push((g, w) => { if (g4 <= 0.01) return; stepCard("", ["NEXT: A TYCOON"], 540, 948, 0.68 * g4, 1, { bg: "#d9dce1", tab: 0, size: 70 })(g, w); });
      OV.push(commentAsk("OBBY", 540, 1100, pop(wordF(8, "comment") - 2, 8)));
      todo = "9,999"; fin = 1;
      break; }
    case LAST: { // Toast in front of his own clean three-block obby, flag and all; then he unrolls the plan
      const ox = -3.6, oz = -1.2;
      place(R.tStart, [ox, 0, oz + 1.0]); R.tBlocks.forEach((b, i) => place(b, [ox + 1.0 + i * 0.95, 0, oz - i * 0.85]));
      place(R.tFlag, [ox + 3.9, 0, oz - 2.6]);
      const ur = X.smooth(sp(wordF(9, "with") - 8, wordF(9, "with") + 4));
      const showS = f >= wordF(9, "with") - 8;
      T.pose({ pos: [-1.5, 0, 0.9], yaw: 0.2, armL: showS ? [-1.35, 0.15] : [0.05, 0.12], armR: showS ? [-1.35, -0.15] : [-0.6, -0.6], elbowL: showS ? 0.4 : 0, elbowR: showS ? 0.4 : 1.5, face: say("toast", showS ? "grin" : "smug"), head: [0, 0.1, 0] });
      R.hammer.visible = false;
      if (showS) { T.root.updateMatrixWorld(true); const v = new THREE.Vector3(); T.torso.getWorldPosition(v); place(R.scroll, [v.x + 0.12, v.y + 0.55, v.z + 0.85], [0, 0.2, 0]); R.scroll.scale.set(Math.max(0.05, ur), 1, 1); }
      cam = { pos: [-3.0, 2.4, 8.0], look: [-2.3, 1.4, -0.8], fov: 52 };
      todo = "9,999"; fin = 1;
      break; }
  }
  unclip([T, P], { gap: 0.2, skip, pinned });
  // ---- counter: TO-DO / FINISHED ----
  const showCounter = n >= 2 && n <= LAST && !(n === FAIL && f >= IMP);
  if (showCounter) { OV.push(label(`TO-DO: ${todo}`, 82, 76, 1, todo === "3" ? "#ffe14a" : "#ff7a5a", 0.75 + 0.25 * (f - todoPop < 6 ? pop(todoPop, 5) : 1)));
    OV.push(label(`FINISHED: ${fin}`, 150, 50, 1, fin ? "#7dff7a" : finFlash ? "#ff4d4d" : "#ffffff", 1 + 0.12 * finFlash)); }
  if (n === 11) OV.push(label(`PLAYTESTS: ${plays}`, 640, 50, 1, "#ffffff", plays === 2 && fs < 48 ? 1 + 0.2 * pop(S(11) + 42, 5) : 1));
  if (n !== 1 && n !== LOOPN && !(n === FAIL && f >= IMP)) OV.push((g, w, h) => { const k = w / 1080; g.save(); g.font = F(34, k); const tw = g.measureText("BUILD MODE").width + 40 * k; g.fillStyle = "rgba(40,44,54,0.78)"; g.beginPath(); g.roundRect(24 * k, h - 92 * k, tw, 58 * k, 14 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("BUILD MODE", 44 * k, h - 62 * k); g.restore(); });
  OV.push(...stepCards(X, f, n, S, CARDS, STEP1, { recY: (i) => 310 + i * 212, recS: 0.88 }));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light: LIGHT, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
