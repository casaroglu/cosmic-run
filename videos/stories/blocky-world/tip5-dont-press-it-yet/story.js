// Toast & Pixi · TIP 5 "Don't Press It Yet" (Don't Be Toast) — built from scripts/TIPS-1_series.md (15 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, fit, label, stepCards, chip, failScreen, proTip, commentAsk } from "./common/tips_ui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSH = 15, FAIL = 8, PRO = 9, STEP1 = 10, REC = 13, LAST = 14, LOOPN = 15;
const CARDS = [["EARLY MONEY", "UPGRADES FIRST"], ["REBIRTH = RESET +", "PERMANENT BONUS"], ["REBIRTH WHEN", "PROGRESS SLOWS"]];
const card = (E, w, h, draw) => { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
// ---------- layout ----------
const PY = 0.12;                       // plot slab top
const OT = [0, 0, 0], OP = [3.2, 0, -10.5];   // Toast's plot (front), Pixi's plot (behind, right)
const FH = 2.4, SW = 4.4, SZ0 = -1.9, SZ1 = -0.1, SZC = -1.0;   // factory floor shells (plot-local)
const BELT = [-1.75, 1.15], BZ = -1.0, BY = 0.62;                  // belt x range, z, top height
const DROPX = [-1.45, -0.55], COLX = 1.75;
const PADS = [[-1.45, 1.25, "DROPPER 2"], [0.05, 1.25, "FASTER BELT"]];
const PED = [1.55, 1.35];             // ground pedestal (plot-local x,z)
const ROOFY = PY + 3 * FH + 0.15;     // Toast's roof top (3 floors)
const RPED = [1.35, -0.85];           // roof pedestal (plot-local x,z)
const TROOF = [0.35, -0.75];          // Toast on his roof
const LP = 16;                        // loop picture = shot 8 local frame 16
const add3 = (o, p) => [o[0] + p[0], o[1] + p[1], o[2] + p[2]];

function rng(seed) { let s = seed * 9301 + 49297; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
function donutMesh(E, parent, s = 1, icing = "#ff7fb8") { const { THREE } = E, g = E.group(parent, [0, -60, 0]);
  const d = new THREE.Mesh(new THREE.TorusGeometry(0.16 * s, 0.075 * s, 6, 12), E.mat("#e7b06a")); d.rotation.x = Math.PI / 2; E.add(d, g);
  const i = new THREE.Mesh(new THREE.TorusGeometry(0.16 * s, 0.065 * s, 6, 12), E.mat(icing)); i.rotation.x = Math.PI / 2; i.position.y = 0.035 * s; i.scale.set(1, 1, 0.7); E.add(i, g); return g; }
// break-into-cubes: cubes sampled in a box, fly out, fall and shrink away (t in seconds since the break)
function burst(E, c, s, cols, n, seed) { const r = rng(seed), parts = [];
  for (let i = 0; i < n; i++) { const sz = 0.16 + r() * 0.22, m = E.box(sz, sz, sz, E.mat(cols[i % cols.length]), [0, -60, 0], { center: true, noShadow: true });
    const p0 = [c[0] + (r() - 0.5) * s[0], c[1] + (r() - 0.5) * s[1], c[2] + (r() - 0.5) * s[2]];
    parts.push({ m, p0, v: [(p0[0] - c[0]) * 1.6 + (r() - 0.5) * 2.4, 1.5 + r() * 4.5, (p0[2] - c[2]) * 1.6 + (r() - 0.5) * 2.4], sp: [r() * 12 - 6, r() * 12 - 6], life: 0.75 + r() * 0.5 }); }
  return { at(t) { parts.forEach((p) => { if (t < 0 || t > p.life) { p.m.position.y = -60; return; } const y = Math.max(0.1, p.p0[1] + p.v[1] * t - 6 * t * t); p.m.position.set(p.p0[0] + p.v[0] * t, y, p.p0[2] + p.v[2] * t); p.m.rotation.set(p.sp[0] * t, p.sp[1] * t, 0); p.m.scale.setScalar(Math.max(0.01, 1 - Math.pow(t / p.life, 2))); }); } };
}
function dropper(E, parent, x, z, col) { const g = E.group(parent, [x, PY, z - 0.55]), m = E.mat(col), dk = E.mat("#3a4250");
  E.box(0.34, 1.75, 0.34, m, [0, 0, 0], { parent: g }); E.box(0.3, 0.22, 0.75, m, [0, 1.55, 0.3], { parent: g });
  E.cyl(0.2, 0.09, 0.32, dk, [0, 1.25, 0.55], { parent: g, seg: 10 }); E.box(0.42, 0.42, 0.42, E.mat("#ffe14a"), [0, 1.8, 0], { parent: g });
  const lbl = card(E, 128, 128, (c, w, h) => { c.fillStyle = "#ffe14a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e7b06a"; c.lineWidth = 22; c.beginPath(); c.arc(64, 64, 34, 0, 7); c.stroke(); c.strokeStyle = "#ff7fb8"; c.lineWidth = 12; c.beginPath(); c.arc(64, 60, 34, Math.PI, 2 * Math.PI); c.stroke(); });
  E.plane(0.36, 0.36, E.mat("#ffffff", { map: lbl }), [0, 2.01, 0.215], { parent: g, noShadow: true });
  g.userData.tap = [x, PY + 1.25, z]; return g; }
function belt(E, parent, z, x0, x1) { const { THREE } = E, g = E.group(parent, [0, PY, z]), L = x1 - x0;
  const tx = card(E, 256, 64, (c, w, h) => { c.fillStyle = "#2b2f3a"; c.fillRect(0, 0, w, h); c.fillStyle = "#454b5c"; for (let i = 0; i < 4; i++) c.fillRect(i * 64 + 8, 0, 22, h); }); tx.wrapS = THREE.RepeatWrapping; tx.repeat.set(L * 2, 1);
  const top = E.mat("#ffffff", { map: tx }), side = E.mat("#5d6578");
  E.box(L, 0.16, 0.7, [side, side, top, side, side, side], [(x0 + x1) / 2, BY - 0.16 - PY, 0], { parent: g });
  for (const x of [x0 + 0.15, x1 - 0.15]) for (const s of [-1, 1]) E.box(0.1, BY - 0.16 - PY, 0.1, E.mat("#8a93a6"), [x, 0, s * 0.28], { parent: g });
  for (const s of [-1, 1]) E.box(L, 0.08, 0.06, E.mat("#ffe14a"), [(x0 + x1) / 2, BY - PY - 0.04, s * 0.37], { parent: g });
  g.userData.tex = tx; return g; }
function collector(E, parent, x, z) { const g = E.group(parent, [x, PY, z]), m = E.mat("#2fbf4a");
  const t = card(E, 256, 160, (c, w, h) => { c.fillStyle = "#2fbf4a"; c.fillRect(0, 0, w, h); c.fillStyle = "#ffffff"; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, "CASH", 110, w - 30); c.fillText("CASH", w / 2, h / 2 + 4); });
  E.box(0.95, 0.95, 0.95, [m, m, m, m, E.mat("#ffffff", { map: t }), m], [0, 0, 0], { parent: g }); E.box(1.05, 0.1, 1.05, E.mat("#1f8a33"), [0, 0.95, 0], { parent: g }); return g; }
function padSign(E, parent, x, z, txt) { const g = E.group(parent, [x, PY, z]);
  E.box(1.05, 0.06, 1.05, E.mat("#7dff7a", { emissive: "#1d5a1d" }), [0, 0, 0], { parent: g });
  const t = card(E, 512, 300, (c, w, h) => { c.fillStyle = "#ffffff"; c.beginPath(); c.roundRect(6, 6, w - 12, h - 12, 30); c.fill(); c.lineWidth = 12; c.strokeStyle = "#2fbf4a"; c.stroke(); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle";
    fit(c, txt, 104, w - 60); c.fillText(txt, w / 2, 112); c.fillStyle = "#2fbf4a"; c.font = F(34); c.fillText("$ 250", w / 2, 232); });
  E.box(0.06, 0.75, 0.06, E.mat("#8a6a46"), [0, 0, -0.62], { parent: g }); E.plane(0.95, 0.56, E.mat("#ffffff", { map: t }), [0, 0.98, -0.6], { parent: g, noShadow: true });
  return g; }
function pedestal(E, parent, pos) { const g = E.group(parent, pos), stone = E.mat("#5a6070");
  const t = card(E, 700, 420, (c, w, h) => { c.fillStyle = "#1d2a52"; c.beginPath(); c.roundRect(6, 6, w - 12, h - 12, 34); c.fill(); c.lineWidth = 12; c.strokeStyle = "#ffe14a"; c.stroke(); c.textAlign = "center"; c.textBaseline = "middle";
    c.fillStyle = "#ffe14a"; fit(c, "REBIRTH:", 92, w - 80); c.fillText("REBIRTH:", w / 2, 84);
    const l1a = "RESET", l1b = " EVERYTHING."; let s = fit(c, l1a + l1b, 78, w - 70); const wa = c.measureText(l1a).width, wb = c.measureText(l1b).width, x0 = w / 2 - (wa + wb) / 2; c.textAlign = "left";
    c.fillStyle = "#ff3b3b"; c.fillText(l1a, x0, 200); c.fillStyle = "#ffffff"; c.fillText(l1b, x0 + wa, 200); c.textAlign = "center";
    c.fillStyle = "#ffffff"; fit(c, "KEEP A PERMANENT", 70, w - 70); c.fillText("KEEP A PERMANENT", w / 2, 296); fit(c, "BONUS.", 70, w - 70); c.fillText("BONUS.", w / 2, 370); });
  E.box(1.25, 1.05, 0.7, [stone, stone, stone, stone, E.mat("#ffffff", { map: t }), stone], [0, 0, 0], { parent: g });
  E.box(1.35, 0.1, 0.8, E.mat("#3a4250"), [0, 1.05, 0], { parent: g });
  E.cyl(0.36, 0.4, 0.12, E.mat("#2a2f3a"), [0, 1.15, 0], { parent: g, seg: 20 });
  const dark = E.cyl(0.3, 0.3, 0.14, E.mat("#6a1a1a"), [0, 1.27, 0], { parent: g, seg: 20 });
  const lit = E.cyl(0.3, 0.3, 0.14, E.flat("#ff2a2a"), [0, 1.27, 0], { parent: g, seg: 20 });
  const halo = E.cyl(0.55, 0.55, 0.02, E.flat("#ff8080", { transparent: true, opacity: 0.45 }), [0, 1.3, 0], { parent: g, seg: 24 }); halo.userData.noink = true; halo.castShadow = false;
  g.userData = { dark, lit, halo, signTex: t };
  g.userData.set = (on, press = 0, glow = 1) => { dark.visible = !on; lit.visible = on; halo.visible = on && glow > 0.05; halo.scale.setScalar(1 + 0.25 * glow); dark.position.y = lit.position.y = 1.27 - 0.08 * press; };
  return g; }
// one floor of a factory: open-front box (back + sides + roof slab) with a dropper and a belt inside
function shell(E, parent, k, wallCol, trimCol, withMachines) { const g = E.group(parent, [0, PY + k * FH, SZC]), w = E.mat(wallCol), tr = E.mat(trimCol), D = SZ1 - SZ0;
  E.box(SW, FH, 0.14, w, [0, 0, -D / 2 + 0.07], { parent: g });
  for (const s of [-1, 1]) E.box(0.16, FH, D, w, [s * (SW / 2 - 0.08), 0, 0], { parent: g });
  E.box(SW + 0.1, 0.15, D + 0.1, tr, [0, FH, 0], { parent: g });
  for (const s of [-1, 1]) E.box(0.2, FH, 0.2, tr, [s * (SW / 2 - 0.1), 0, D / 2 - 0.1], { parent: g });
  E.box(SW, 0.2, 0.2, tr, [0, FH - 0.2, D / 2 - 0.1], { parent: g });
  if (withMachines) { const m = E.group(g, [0, -PY, -SZC]); dropper(E, m, -1.45, BZ, "#9aa3b2"); const b = belt(E, m, BZ, BELT[0], 1.6); g.userData.belt = b; }
  return g; }
function plotSlab(E, o, edge) { E.box(5.4, 0.1, 5.4, E.mat(edge), [o[0], 0, o[2]]); E.box(5.0, PY, 5.0, E.mat("#9aa0aa"), [o[0], 0.0, o[2]]);
  for (let i = -2; i <= 2; i++) { E.box(5.0, 0.005, 0.03, E.mat("#8a909a"), [o[0], PY, o[2] + i], { noShadow: true }); E.box(0.03, 0.005, 5.0, E.mat("#8a909a"), [o[0] + i, PY, o[2]], { noShadow: true }); } }

function makePlot(E, o, edge, wallCol, trimCol, seed) {
  const P = { o, g: E.group(null, o) }; plotSlab(E, o, edge);
  P.drop = [dropper(E, P.g, DROPX[0], BZ, "#5b8fd0"), dropper(E, P.g, DROPX[1], BZ, "#5b8fd0")];
  P.belt = belt(E, P.g, BZ, BELT[0], BELT[1]); P.col = collector(E, P.g, COLX, BZ);
  P.pads = PADS.map(([x, z, t]) => padSign(E, P.g, x, z, t));
  P.ped = pedestal(E, P.g, [PED[0], PY, PED[1]]);
  P.shells = [0, 1, 2].map((k) => shell(E, P.g, k, wallCol, trimCol, k > 0));
  P.donuts = [0, 1, 2, 3].map(() => Array.from({ length: 10 }, (_, i) => donutMesh(E, P.g, 1, ["#ff7fb8", "#7a4a2a", "#ffffff", "#19e0c6"][i % 4])));
  const cols = [wallCol, trimCol, "#9aa3b2", "#2b2f3a"];
  P.bShell = [0, 1, 2].map((k) => burst(E, add3(o, [0, PY + k * FH + FH / 2, SZC]), [SW, FH, 1.8], cols, 46, seed + k * 7));
  P.bBase = burst(E, add3(o, [-0.4, PY + 0.7, BZ]), [3.0, 1.4, 0.8], ["#5b8fd0", "#2b2f3a", "#5d6578", "#ffe14a"], 26, seed + 31);
  P.bDrop2 = burst(E, add3(o, [DROPX[1], PY + 0.9, BZ - 0.5]), [0.5, 1.8, 0.5], ["#5b8fd0", "#ffe14a"], 12, seed + 41);
  return P;
}
// state of a plot this frame
function setPlot(E, P, st, t) {
  const { THREE } = E;
  P.drop[0].visible = st.drops >= 1; P.drop[1].visible = st.drops >= 2; P.belt.visible = st.drops >= 1 || st.beltOnly;
  P.drop.forEach((d, i) => { const sc = st.dropPop && st.dropPop[i] != null ? st.dropPop[i] : 1; d.scale.setScalar(Math.max(0.01, sc)); });
  P.belt.scale.setScalar(st.beltPop ?? 1);
  P.shells.forEach((s, k) => { const vis = k < st.floors; s.visible = vis; const sc = st.floorPop && st.floorPop[k] != null ? st.floorPop[k] : 1; s.scale.set(1, Math.max(0.01, sc), 1); if (st.floorY) s.position.y = PY + k * FH + (st.floorY[k] || 0); else s.position.y = PY + k * FH; });
  const roof = st.floors >= 3 && st.roofPed;
  P.ped.position.set(roof ? RPED[0] : PED[0], roof ? ROOFY + (st.floorY ? st.floorY[2] || 0 : 0) : PY, roof ? RPED[1] : PED[1]);
  P.ped.visible = st.ped !== false; P.ped.userData.set(!!st.lit, st.press || 0, st.lit ? 0.6 + 0.4 * Math.sin(t * 9) : 0);
  P.padGlow = st.padGlow;
  // belt motion + donut flow
  const v = st.speed ?? 0.7, rate = st.rate ?? 0.9; P.belt.userData.tex.offset.x = -t * v * 1.0;
  P.shells.forEach((s) => { if (s.userData.belt) s.userData.belt.userData.tex.offset.x = -t * 0.9; });
  const flows = [];
  if (st.drops >= 1 && !st.noFlow) flows.push([DROPX[0], PY, BELT[1], 0]);
  if (st.drops >= 2 && !st.noFlow) flows.push([DROPX[1], PY, BELT[1], 0.37]);
  for (let k = 1; k < Math.min(3, st.floors); k++) flows.push([-1.45, PY + k * FH + (st.floorY ? st.floorY[k] || 0 : 0), 1.6, 0.2 * k]);
  P.donuts.forEach((pool, fi) => { const fl = flows[fi]; pool.forEach((d, j) => { if (!fl) { d.position.y = -60; return; }
    const [dx, y0, x1, ph] = fl, Pp = 1 / rate, age = ((t + ph) % Pp) + j * Pp, tf = 0.3, top = y0 + BY - PY + 0.08;
    if (st.single != null) { if (j > 0) { d.position.y = -60; return; } const a = st.single; if (a < 0) { d.position.y = -60; return; } const x = dx + v * Math.max(0, a - tf); if (x > x1 + 0.2) { d.position.y = -60; return; } d.position.set(dx, a < tf ? y0 + 1.2 - (1.2 - (BY - PY + 0.08)) * (a / tf) ** 2 : top, BZ); d.position.x = x; d.rotation.set(0, 0, -(x - dx) * 3); return; }
    if (age < tf) { d.position.set(dx, y0 + 1.2 - (1.2 - (BY - PY + 0.08)) * (age / tf) ** 2, BZ); d.rotation.set(0, 0, 0); return; }
    const x = dx + v * (age - tf); if (x > x1 + 0.25) { d.position.y = -60; return; }
    d.position.set(x, top, BZ); d.rotation.set(0, 0, -(x - dx) * 2.5); }); });
}

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  // ground: flat green field + a few blocky trees and the park sign far away
  const gt = card(E, 64, 64, (g) => { g.fillStyle = "#62c24a"; g.fillRect(0, 0, 64, 64); g.fillStyle = "#58b542"; for (let i = 0; i < 18; i++) g.fillRect((i * 37) % 60, (i * 23) % 60, 6, 6); g.strokeStyle = "rgba(0,0,0,0.10)"; g.lineWidth = 2; g.strokeRect(1, 1, 62, 62); });
  gt.wrapS = gt.wrapT = THREE.RepeatWrapping; gt.magFilter = THREE.NearestFilter; gt.repeat.set(120, 120);
  const fl = E.plane(240, 240, E.mat("#ffffff", { map: gt }), [0, 0, -40], { rot: [-Math.PI / 2, 0, 0] }); fl.castShadow = false;
  const r = rng(5), wood = E.mat("#7a5232"), leaf = E.mat("#3f9a3a");
  for (const [x, z] of [[-9, -6], [-12, -16], [11, -4], [14, -18], [-6, -26], [9, -30], [-16, -30], [20, -10], [-20, -12], [4, -34]]) { const h = 3 + Math.floor(r() * 2); for (let y = 0; y < h; y++) E.box(1, 1, 1, wood, [x, y, z]); for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) E.box(1, 1, 1, leaf, [x + dx, h, z + dz]); E.box(1, 1, 1, leaf, [x, h + 1, z]); }
  for (let i = 0; i < 7; i++) { const c = E.box(4 + r() * 4, 0.8, 2 + r() * 2, E.flat("#ffffff", { fog: false }), [(r() - 0.5) * 80, 22 + r() * 6, -40 - r() * 30], { noShadow: true, center: true }); c.userData.noink = true; }
  const sg = card(E, 1024, 300, (g, w, h) => { g.fillStyle = "#3a1240"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 60); g.fill(); g.lineWidth = 14; g.strokeStyle = "#ff4fa3"; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffe14a"; fit(g, "DONUT TYCOON", 150, w - 90); g.fillText("DONUT TYCOON", w / 2, h / 2 + 6); });
  const sgp = E.group(null, [-5.5, 0, -16]); for (const x of [-2, 2]) E.box(0.25, 4.5, 0.25, E.mat("#8a6a46"), [x, 0, 0], { parent: sgp }); E.plane(5.2, 1.5, E.mat("#ffffff", { map: sg }), [0, 4.6, 0.15], { parent: sgp });
  R.PT = makePlot(E, OT, "#3f6fd8", "#cfe0ff", "#5b8fd0", 11);
  R.PP = makePlot(E, OP, "#ff4fa3", "#ffd1e3", "#ff7fb8", 51);
  // coins (Pixi's collector)
  R.coins = Array.from({ length: 8 }, () => { const m = E.cyl(0.14, 0.14, 0.05, E.mat("#ffc21a", { emissive: "#6a4a00" }), [0, -60, 0], { center: true, seg: 14, rot: [Math.PI / 2, 0, 0] }); return m; });
  // Pixi's pointing hand for the INSERT (sleeve + finger)
  R.fhand = E.group(null, [0, -50, 0]); E.box(0.27, 0.6, 0.3, E.mat("#23232e"), [0, 0.25, 0], { parent: R.fhand, center: true }); E.box(0.29, 0.07, 0.32, E.mat("#19e0c6"), [0, -0.07, 0], { parent: R.fhand, center: true }); E.box(0.25, 0.2, 0.27, E.mat("#c98d62"), [0, -0.2, 0], { parent: R.fhand, center: true }); E.box(0.07, 0.2, 0.07, E.mat("#c98d62"), [0, -0.38, 0.06], { parent: R.fhand, center: true });
}

// ---------- the bar graph (2D, over Pixi's factory) ----------
const graph = (x, y, k0, green, a = 1) => (g, w) => { if (a <= 0) return; const k = w / 1080, W = 560, H = 300; g.save(); g.globalAlpha = a; g.translate(x * k, y * k);
  g.fillStyle = "rgba(255,255,255,0.92)"; g.strokeStyle = INK; g.lineWidth = 9 * k; g.beginPath(); g.roundRect(-W / 2 * k, -H / 2 * k, W * k, H * k, 26 * k); g.fill(); g.stroke();
  g.strokeStyle = INK; g.lineWidth = 7 * k; g.beginPath(); g.moveTo((-W / 2 + 40) * k, (-H / 2 + 30) * k); g.lineTo((-W / 2 + 40) * k, (H / 2 - 36) * k); g.lineTo((W / 2 - 26) * k, (H / 2 - 36) * k); g.stroke();
  const hs = [0.14, 0.38, 0.62, 0.8, 0.86, 0.88, 0.89, 0.895], n = hs.length, bw = 48, gap = (W - 90 - n * bw) / (n - 1);
  for (let i = 0; i < n; i++) { const kk = Math.max(0, Math.min(1, k0 * n - i)); if (kk <= 0) continue; const hh = hs[i] * (H - 90) * X_ease(kk), bx = -W / 2 + 56 + i * (bw + gap), by = H / 2 - 40;
    g.fillStyle = i >= 4 ? (green ? GREEN : "#9aa0aa") : "#ffc21a"; g.fillRect(bx * k, (by - hh) * k, bw * k, hh * k); g.strokeStyle = INK; g.lineWidth = 5 * k; g.strokeRect(bx * k, (by - hh) * k, bw * k, hh * k); }
  g.restore(); };
const X_ease = (t) => 1 - Math.pow(1 - t, 3);

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 36; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;   // fail-screen freeze
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSH && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0), segE = (i) => (L[i] ? Math.round(L[i].e * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, light = "day", grade = null, caption = true, skip = [], pinned = [];
  [T, P].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  R.fhand.position.set(0, -50, 0); R.coins.forEach((c) => (c.position.y = -60));
  [R.PT, R.PP].forEach((Q) => { Q.bShell.forEach((b) => b.at(-1)); Q.bBase.at(-1); Q.bDrop2.at(-1); });
  // ---- counter values ----
  let reb = 0, cps = 4, cpsPop = -99, rebPop = -99;
  // ---- plot states (defaults) ----
  const pixiFloors = n <= 3 ? 0 : n === 4 ? (fs < 34 ? 1 : 2) : n === 5 ? (fs < 26 ? 2 : 3) : 3;
  const pst = { drops: n === 2 ? (fs >= 52 ? 2 : 1) : 2, floors: pixiFloors, speed: n >= 5 ? 1.6 : 0.9, rate: n >= 5 ? 2.2 : 1.1, lit: false, roofPed: false };
  if (n === 2) pst.dropPop = [1, X.back(sp(S(2) + 52, S(2) + 60))];
  if (n === 4) pst.floorPop = [1, X.back(sp(S(4) + 34, S(4) + 42)), 1];
  if (n === 5) pst.floorPop = [1, 1, X.back(sp(S(5) + 26, S(5) + 34))];
  let tst = { drops: 1, floors: 0, speed: 0.7, rate: 0.9, lit: false };
  const T_ON = (pos, o = {}) => T.pose({ pos, ...o });
  // Toast standing by his ground pedestal
  const TPED = add3(OT, [PED[0] - 1.05, PY, PED[1] + 0.1]);
  const standPed = (face, o = {}) => T.pose({ pos: TPED, yaw: 0.55, armL: [0.05, 0.12], armR: [0.05, 0.12], face, ...o });
  const pressPose = (k) => ({ armR: [X.lerp(0.05, -1.05, k), X.lerp(0.12, -0.05, k)], elbowR: X.lerp(0, 0.35, k), lean: 0.12 * k });
  // ---- shot 8 state machine (also the loop picture at q = LP) ----
  const RT = add3(OT, [TROOF[0], ROOFY, TROOF[1]]);
  const fall = (q, slow) => {         // q: local frame of shot 8 (float)
    const press = X.smooth(X.clamp((q - 1) / 3)); tst = { drops: 1, floors: 3, speed: 0.9, rate: 1.1, lit: true, press: press * (q < 20 ? 1 : 0), roofPed: true, floorY: [0, 0, 0], floorPop: [1, 1, 1], noFlow: true };
    const b0 = 7, b1 = 12, b2 = 21;
    tst.floorPop = [q < b0 ? 1 : 0, q < b1 ? 1 : 0, q < b2 ? 1 : 0];
    R.PT.bShell[0].at((q - b0) / FPS); R.PT.bShell[1].at((q - b1) / FPS); R.PT.bShell[2].at((q - b2) / FPS);
    const hop = X.smooth(X.clamp((q - 12) / 4)) * 0.45;
    let y = RT[1] + hop, face = q < 6 ? "grin" : q < 12 ? "happy" : "scared";
    if (q >= b2) { const k = X.easeIn(X.clamp((q - b2) / 11)); y = X.lerp(RT[1] + hop, PY - 0.38, k); face = "scared"; }
    if (q >= b2) tst.ped = false;
    const air = q >= 12, landed = q >= b2 + 11;
    if (!landed) T.pose({ pos: [RT[0], y, RT[2]], yaw: air ? 0.2 : 0.55, armR: [-1.05, -0.05], elbowR: 0.35, lean: 0.12, armL: air ? [-2.2, 0.9] : [0.05, 0.12], elbowL: air ? 0.4 : 0, legL: air ? -0.55 : 0, legR: air ? 0.45 : 0, kneeL: air ? 0.6 : 0, kneeR: air ? 0.3 : 0, face, head: [-0.12 * (air ? 1 : 0), 0, 0] });
    else T.pose({ pos: [RT[0], PY - 0.38, RT[2] + 0.4], yaw: 0.45, legL: -2.0, legR: -2.0, kneeL: 2.2, kneeR: 2.2, armL: [-0.3, 1.25], armR: [-0.5, 1.15], elbowR: 0.5, elbowL: 0.3, face: q >= 36 ? "dizzy" : "shock" });
    if (q >= b2 + 11 && q < b2 + 17) FXS.push({ kind: "puff", pos: [RT[0], 0.3, RT[2] + 0.8], size: 1.3, t: (q - b2 - 11) / 6 });
    if (landed) tst.floors = 0;
    if (q >= b2 + 11) tst = { ...tst, floors: 0, drops: 0, ped: false };
    return { landed };
  };
  const LOOPT = { pos: [TROOF[0], ROOFY + 0.45, TROOF[1]], yaw: 0.2, armR: [-1.05, -0.05], elbowR: 0.35, lean: 0.12, armL: [-2.2, 0.9], elbowL: 0.4, legL: -0.55, legR: 0.45, kneeL: 0.6, kneeR: 0.3, head: [-0.12, 0, 0] };
  const LOOPCAM = { pos: [-2.6, 1.1, 11.5], look: [0.4, 4.6, -1.0], fov: 52 };
  const loopPic = (q) => { fall(q); pinned.push(T); cam = { ...LOOPCAM }; reb = 3; };

  switch (n) {
    case 1: case LOOPN: {
      loopPic(n === 1 ? LP + fs * 0.08 : LP);
      T.pose({ ...LOOPT, face: n === 1 ? say("toast", "scared") : "scared" });
      { const hd = [RT[0], RT[1] + 0.45 + T.dims.H - T.dims.HH / 2, RT[2]], dr = [Math.sin(0.2), 0, Math.cos(0.2)];
        cam = { pos: [hd[0] + dr[0] * 3.6, hd[1] - 0.4, hd[2] + dr[2] * 3.6], look: [hd[0], hd[1] + 0.3, hd[2]], fov: 50 }; }
      OV.push(label("REBIRTHED", 250, 130, 1, "#ffffff"), label("TOO EARLY", 390, 150, 1, "#ffe14a"));
      if (n === 1) {}
      else { caption = false; if (fs < 6) shk = [S(LOOPN), 0.12, 6]; }
      break; }
    case 2: { // WIDE: both plots, one dropper each; Toast's button lights; Pixi stepping onto DROPPER 2 points at his button without looking
      const on = f >= S(2) + 14; tst.lit = on; tst.drops = 1;
      standPed(on ? "happy" : "deadpan", { yaw: X.lerp(0.2, 0.55, X.smooth(sp(S(2) + 14, S(2) + 24))), head: [0, on ? 0.3 : 0, 0] });
      const pk = X.smooth(sp(segF(1) - 8, segF(1) + 4)), wk = X.smooth(sp(S(2), S(2) + 40));
      const pp = add3(OP, [X.lerp(-2.6, PADS[0][0], wk), PY, X.lerp(1.6, PADS[0][1] + 0.1, wk)]);
      P.pose({ pos: pp, yaw: -0.2, head: [0.25, -0.35, 0], legL: wk < 1 ? Math.sin(f * 0.6) * 0.35 : 0, legR: wk < 1 ? -Math.sin(f * 0.6) * 0.35 : 0, armL: [X.lerp(-0.1, -1.5, pk), X.lerp(0.2, -0.2, pk)], elbowL: 0.1, armR: [-0.1, 0.2], face: say("pixi", "deadpan") });
      cam = { pos: [-2.4, 6.6, 12.5], look: [2.0, 1.0, -5.5], fov: 54 };
      reb = 0; cps = 4;
      break; }
    case 3: { // CU: Toast reads the sign, smug
      tst.lit = true; standPed(say("toast", "smug"), { yaw: 0.35, head: [0.15, 0.25, 0.06] });
      const hp = add3(TPED, [0, 0, 0]); const hy = T.dims.H - T.dims.HH / 2 + PY;
      cam = { pos: [hp[0] - 0.6, hy + 0.2, hp[2] + 4.6], look: [hp[0] + 0.45, hy - 0.3, hp[2]], fov: 44 };
      reb = 0; cps = 4;
      break; }
    case 4: { // MED: he presses; dropper and belt break into cubes, one new dropper appears; behind him Pixi's plot has two floors
      const P0 = S(4) + 8, B = P0 + 4;
      const pk = X.smooth(sp(S(4), P0)), up = X.smooth(sp(P0 + 3, P0 + 9));
      tst.lit = f < B; tst.press = pk * (1 - up);
      tst.drops = f < B ? 1 : 0; tst.beltOnly = false;
      const back = B + 26; if (f >= back) { tst.drops = 1; tst.dropPop = [X.back(sp(back, back + 8)), 1]; tst.beltPop = X.back(sp(back, back + 8)); }
      R.PT.bBase.at((f - B) / FPS);
      standPed(f < B ? "grin" : f < back ? "shock" : "happy", { ...pressPose(pk * (1 - up)) });
      cam = { pos: [-3.0, 2.6, 7.4], look: [1.3, 1.9, -3.0], fov: 46 };
      reb = f < B ? 0 : 1; rebPop = B; cps = f < B ? 4 : 1; cpsPop = B;
      break; }
    case 5: { // MED: buys one pad, the button lights, presses again at once. Behind him Pixi: three floors + coins
      const wk = X.smooth(sp(S(5), S(5) + 12)), pad = add3(OT, [PADS[0][0], PY, PADS[0][1]]);
      const D2 = S(5) + 14, ON = S(5) + 20, P0 = S(5) + 26, B = P0 + 3;
      tst.drops = f < D2 ? 1 : 2; tst.dropPop = [1, X.back(sp(D2, D2 + 8))]; tst.lit = f >= ON && f < B;
      const pk = X.smooth(sp(ON, P0)), up = X.smooth(sp(P0 + 2, P0 + 8)); tst.press = pk * (1 - up);
      if (f >= B) { tst.drops = 0; }
      const back = B + 22; if (f >= back) { tst.drops = 1; tst.dropPop = [X.back(sp(back, back + 8)), 1]; tst.beltPop = X.back(sp(back, back + 8)); }
      R.PT.bBase.at((f - B) / FPS); R.PT.bDrop2.at((f - B) / FPS);
      const pos = [X.lerp(pad[0] + 0.2, TPED[0], X.smooth(sp(D2 - 2, ON))), PY, X.lerp(pad[2], TPED[2], X.smooth(sp(D2 - 2, ON)))];
      T.pose({ pos, yaw: 0.55, armL: [0.05, 0.12], ...pressPose(pk * (1 - up)), face: say("toast", f < B ? "grin" : "happy") });
      // coins flying into Pixi's collector
      R.coins.forEach((c, i) => { const ph = ((t * 1.4 + i / 8) % 1), a = add3(OP, [1.1, PY + 2.6 + (i % 3) * 1.6, BZ]), b = add3(OP, [COLX, PY + 1.0, BZ]); if (f < S(5) + 30) { c.position.y = -60; return; } c.position.set(X.lerp(a[0], b[0], ph), X.lerp(a[1], b[1], ph) + 0.9 * Math.sin(Math.PI * ph), X.lerp(a[2], b[2], ph)); c.rotation.set(Math.PI / 2, ph * 8, 0); });
      cam = { pos: [-3.0, 2.6, 7.4], look: [1.3, 1.9, -3.0], fov: 46 };
      reb = f < B ? 1 : 2; rebPop = B; cps = f < D2 ? 1 : f < B ? 2 : 1; cpsPop = f < B ? D2 : B;
      break; }
    case 6: { // WIDE later: Toast's factory has three floors; he climbs onto his roof, arms up; the roof button lights
      tst = { drops: 1, floors: 3, speed: 1.4, rate: 2.0, lit: f >= S(6) + 40, roofPed: true };
      const j = X.smooth(sp(S(6) + 4, S(6) + 26)), g0 = add3(OT, [-0.2, PY, 0.9]);
      const pos = [X.lerp(g0[0], RT[0], j), X.lerp(g0[1], RT[1], j) + 2.2 * Math.sin(Math.PI * j), X.lerp(g0[2], RT[2], j)];
      const arms = X.smooth(sp(S(6) + 26, S(6) + 34));
      T.pose({ pos, yaw: 0.35, armL: [X.lerp(-0.6, -2.9, arms), X.lerp(0.3, 0.35, arms)], armR: [X.lerp(-0.6, -2.9, arms), X.lerp(0.3, 0.35, arms)], legL: j > 0 && j < 1 ? -0.6 : 0, kneeL: j > 0 && j < 1 ? 0.9 : 0, face: "grin" });
      cam = { pos: [-4.5, 5.0, 14.5], look: [1.0, 4.4, -3.5], fov: 50 };
      reb = 2; cps = Math.round(X.lerp(1, 380, X.easeIn(sp(S(6), Eo(6))))); cpsPop = f - (f % 6);
      break; }
    case 7: { // CRASH: his finger over the button; eyes pop with joy
      tst = { drops: 1, floors: 3, speed: 1.4, rate: 2.0, lit: true, roofPed: true };
      const z = X.back(sp(S(7) + 3, S(7) + 9)), ep = X.spring(sp(S(7) + 7, S(7) + 19));
      T.pose({ pos: RT, yaw: 0.55, armR: [-1.0, -0.05], elbowR: 0.3, lean: 0.08, armL: [0.05, 0.12], face: f >= S(7) + 5 ? "grin" : "happy", eyePop: ep, headScale: 1 + 0.1 * ep });
      const hy = RT[1] + T.dims.H - T.dims.HH / 2;
      cam = { pos: [X.lerp(RT[0] - 2.0, RT[0] - 0.2, z), X.lerp(hy + 0.6, hy + 0.05, z), X.lerp(RT[2] + 6.0, RT[2] + 3.8, z)], look: [X.lerp(RT[0] + 0.4, RT[0] + 0.1, z), X.lerp(hy - 0.4, hy - 0.05, z), RT[2]], fov: X.lerp(50, 44, z) };
      if (f >= S(7) + 4) shk = [S(7) + 4, 0.05, 6];
      reb = 2; cps = 380;
      break; }
    case FAIL: { // LOW: he presses; the factory vanishes from the bottom up; he drops onto the bare plot. Fail screen
      const q = f - S(FAIL) + (LP - 16);
      fall(q);
      const ci = f < IMP ? 0 : 1;
      const k = X.smooth(sp(S(FAIL) + 20, S(FAIL) + 34)); cam = { pos: [LOOPCAM.pos[0], LOOPCAM.pos[1], LOOPCAM.pos[2]], look: [LOOPCAM.look[0], X.lerp(LOOPCAM.look[1], 2.2, k), LOOPCAM.look[2]], fov: LOOPCAM.fov };
      reb = f < S(FAIL) + 7 ? 2 : 3; rebPop = S(FAIL) + 7; cps = f < S(FAIL) + 7 ? 380 : 1;
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; OV.push(...failScreen(X, f, IMP, 5)); }
      pinned.push(T);
      break; }
    case PRO: { // MED: Pixi rolls in from her plot. PRO TIP
      tst = { drops: 1, floors: 0, speed: 0.5, rate: 0.6, lit: false };
      const sit = add3(OT, [-0.9, PY - 0.38, 0.9]);
      T.pose({ pos: sit, yaw: 0.3, legL: -2.0, legR: -2.0, kneeL: 2.2, kneeR: 2.2, armL: [-0.3, 1.25], armR: [-0.5, 1.15], elbowR: 0.5, elbowL: 0.3, face: "sad" });
      const rk = X.smooth(sp(S(PRO), S(PRO) + 20)), px = X.lerp(4.2, 1.55, rk), pz = X.lerp(-2.2, 0.75, rk);
      P.boardAt([px, PY, pz], -Math.PI / 2 + 0.6, 0, 0, true);
      P.pose({ pos: [px, PY + 0.2, pz], yaw: -0.5, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [0.2, 2.0, 7.6], look: [0.5, 1.3, 0.6], fov: 50 };
      OV.push(proTip(X, f, wordF(4, "pro") - 2));
      reb = 3; cps = 1; skip.push(P); pinned.push(T);
      break; }
    case STEP1: { // Step 1: Pixi steps on DROPPER 2, then FASTER BELT: a second tap, the belt speeds up, donuts pour into the collector
      const A = S(STEP1) + 14, B2 = S(STEP1) + 44;
      tst = { drops: f < A + 4 ? 1 : 2, floors: 0, speed: f < B2 + 4 ? 0.7 : 2.4, rate: f < B2 + 4 ? 0.9 : 2.6, lit: false, dropPop: [1, X.back(sp(A + 4, A + 12))] };
      const wk = X.smooth(sp(S(STEP1), A)), wk2 = X.smooth(sp(A + 8, B2));
      const p0 = add3(OT, [0.6, PY, 2.3]), p1 = add3(OT, [PADS[0][0], PY, PADS[0][1]]), p2 = add3(OT, [PADS[1][0], PY, PADS[1][1]]);
      const pos = f < A + 8 ? [X.lerp(p0[0], p1[0], wk), PY, X.lerp(p0[2], p1[2], wk)] : [X.lerp(p1[0], p2[0], wk2), PY, X.lerp(p1[2], p2[2], wk2)];
      const walking = (wk > 0 && wk < 1) || (wk2 > 0 && wk2 < 1);
      P.pose({ pos, yaw: 0.15, legL: walking ? Math.sin(f * 0.6) * 0.35 : 0, legR: walking ? -Math.sin(f * 0.6) * 0.35 : 0, armL: [-0.2, 0.15], armR: f > B2 ? [-1.3, -0.3] : [-0.2, 0.15], elbowR: f > B2 ? 0.2 : 0, face: say("pixi", "deadpan") });
      T.pose({ pos: add3(OT, [1.7, PY, 0.9]), yaw: -0.35, armL: [0.05, 0.12], armR: [0.05, 0.12], head: [0.1, -0.3, 0], face: f > B2 + 8 ? "shock" : "deadpan" });
      cam = { pos: [0.3, 3.2, 7.6], look: [-0.1, 1.2, -0.3], fov: 48 };
      reb = 3; cps = f < A + 4 ? 1 : f < B2 + 4 ? 2 : 6; cpsPop = f < B2 + 4 ? A + 4 : B2 + 4;
      break; }
    case 11: { // INSERT: the pedestal sign; Pixi's finger under each half in turn
      tst = { drops: 2, floors: 0, speed: 2.4, rate: 2.6, lit: false };
      const ped = add3(OT, [PED[0], PY, PED[1]]);
      const w2 = wordF(6, "for"), mv = X.smooth(sp(S(11) + 4, S(11) + 14)), mv2 = X.smooth(sp(w2 - 4, w2 + 4));
      const y1 = ped[1] + 0.44, y2 = ped[1] - 0.04, tipX = ped[0] + X.lerp(0.25, -0.05, mv2), hy = X.lerp(y1, y2, mv2);
      R.fhand.position.set(tipX + 0.3 + (1 - mv) * 1.2, hy, ped[2] + 0.42); R.fhand.rotation.set(0, 0, -Math.PI / 2); R.fhand.scale.setScalar(0.72);
      cam = { pos: [ped[0] + 0.1, ped[1] + 0.5, ped[2] + 6.4], look: [ped[0] + 0.1, ped[1] + 0.42, ped[2]], fov: 40 };
      reb = 3; cps = 6;
      break; }
    case 12: { // Step 3: bar graph above Pixi's factory rises steeply, then goes flat. On the flat bars she presses her button; the flat bars turn green
      const g0 = S(12) + 4, gk = X.span(f, g0, g0 + 54), PR = S(12) + 66;
      pst.lit = f < PR + 3; pst.press = X.smooth(sp(PR - 6, PR)) * (1 - X.smooth(sp(PR + 4, PR + 10)));
      const pp = add3(OP, [PED[0] - 1.0, PY, PED[1] + 0.15]);
      P.pose({ pos: pp, yaw: 0.6, armL: [0.05, 0.12], armR: [X.lerp(0.05, -1.05, X.smooth(sp(PR - 8, PR))), -0.05], elbowR: 0.35, head: [f < PR - 10 ? -0.35 : 0, 0, 0], face: say("pixi", "deadpan") });
      cam = { pos: [OP[0] - 2.4, 2.6, OP[2] + 8.2], look: [OP[0] + 0.3, 3.2, OP[2] - 0.5], fov: 50 };
      OV.push(graph(540, 830, gk, f >= PR, 1));
      R.coins.forEach((c, i) => { const ph = ((t * 1.4 + i / 8) % 1), a = add3(OP, [1.1, PY + 2.6 + (i % 3) * 1.6, BZ]), b = add3(OP, [COLX, PY + 1.0, BZ]); c.position.set(X.lerp(a[0], b[0], ph), X.lerp(a[1], b[1], ph) + 0.9 * Math.sin(Math.PI * ph), X.lerp(a[2], b[2], ph)); c.rotation.set(Math.PI / 2, ph * 8, 0); });
      reb = 3; cps = 6; skip.push(P);
      break; }
    case REC: { // recap: Pixi points at the cards
      const pp = add3(OP, [PED[0] - 1.0, PY, PED[1] + 0.15]), pt = X.smooth(sp(S(REC) + 4, S(REC) + 14));
      P.pose({ pos: pp, yaw: 0.35, armL: [X.lerp(-0.1, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.2, 0.2], face: say("pixi", "smug") });
      cam = { pos: [pp[0] - 0.6, 1.5, OP[2] + 7.4], look: [pp[0] + 0.1, 3.4, OP[2] + 1.0], fov: 50 };
      OV.push(commentAsk("REBIRTH", 540, 1070, pop(wordF(8, "comment") - 2, 8)));
      reb = 3; cps = 6;
      break; }
    case LAST: { // Toast's plot: one dropper again, the button lit; one donut rolls down the belt slowly; his hand moves to the button
      const D0 = S(LAST) + 6, mv = X.smooth(sp(segE(9) - 14, segE(9) - 2));
      tst = { drops: 1, floors: 0, speed: 0.38, rate: 1, lit: true, single: (f - D0) / FPS, press: 0 };
      standPed(say("toast", f > wordF(9, "that") ? "smug" : "deadpan"), { head: [0.08, X.lerp(-0.45, 0.25, X.smooth(sp(wordF(9, "that") + 10, wordF(9, "that") + 22))), 0], ...pressPose(mv * 0.85) });
      cam = { pos: [1.4, 2.1, 6.6], look: [0.2, 1.3, -0.5], fov: 48 };
      reb = 3; cps = 1;
      break; }
  }
  setPlot(E, R.PT, tst, t); setPlot(E, R.PP, pst, t);
  unclip([T, P], { gap: 0.2, skip, pinned });
  // ---- counter (top strip) ----
  const showCounter = n >= 2 && n <= LAST && !(n === FAIL && f >= IMP) && n !== 11;
  if (showCounter) { OV.push(label(`REBIRTHS: ${reb}`, 82, 76, 1, reb ? "#ff7a5a" : "#ffe14a", 0.75 + 0.25 * (f - rebPop < 6 ? pop(rebPop, 5) : 1)));
    OV.push(label(`CASH/SEC: ${cps}`, 150, 46, 1, "#ffffff", 0.8 + 0.2 * (f - cpsPop < 6 ? pop(cpsPop, 5) : 1))); }
  OV.push(...stepCards(X, f, n, S, CARDS, STEP1));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
