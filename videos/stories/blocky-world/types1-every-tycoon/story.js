// Toast & Pixi · TYPES 1 "Every Tycoon Has These Five" — built from scripts/TYPES-1_series.md (15 shots)
import { makeToast, makePixi, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, F, fit, card, label, stamp, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15;
const TYPES = ["THE AFK", "THE REBIRTH SPAMMER", "THE DECORATOR", 'THE "BUX PLEASE"', 'THE "I\'M LEAVING"'];
const TYPE_START = [3, 5, 7, 9, 11];             // first shot of each type
const DROP = [-1.7, 0, -1.7], BELT_Y = 0.62, BELT = [-1.5, 1.5], BZ = -1.7, COLL = [2.05, 0, -1.7];
const PAD = [1.1, 0, 0.35], REB = [-1.2, 0, 0.55], TP = [0.1, 0, 0.5];
const PIX = [7.0, 0, -0.6], KIDS = [0, 0, -9.0];
const XDROP = [[-0.6, 0, -2.75], [0.6, 0, -2.75]];
const NIGHT = { sun: "#c8d4ff", sunI: 1.05, az: -30, el: 45, sky: "#4a5ca6", ground: "#3a3a5e", hemiI: 1.0, amb: 0.32, top: "#0c1a48", bot: "#3a4f8a", fog: "#24326a", fogNear: 30, fogFar: 140, card: "#d0d8ff", sat: 1.05, warm: -0.04, con: 1.05, vig: 0.36 };
const ICING = ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"];

function donut(E, s = 1, icing = "#ff7fb8") { const { THREE } = E, g = E.group(null, [0, -60, 0]);
  const d = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.075, 8, 16), E.mat("#e7b06a")); d.rotation.x = Math.PI / 2; E.add(d, g);
  const i = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.066, 8, 16), E.mat(icing)); i.rotation.x = Math.PI / 2; i.position.y = 0.035; i.scale.set(1, 1, 0.7); E.add(i, g);
  g.scale.setScalar(s); return g; }
function dropper(E, parent, at, col) { const g = E.group(parent, at); E.box(1.0, 2.6, 1.0, E.mat("#8e97a8"), [0, 0.12, 0], { parent: g }); E.box(1.1, 0.25, 1.1, E.mat(col), [0, 2.72, 0], { parent: g }); E.box(0.5, 0.5, 0.3, E.mat("#5a6070"), [0.45, 0.9, 0], { parent: g }); return g; }
function plot(E, at, col, sign) { const g = E.group(null, at), m = E.group(g, [0, 0, 0]);
  E.box(6.2, 0.12, 5.0, E.mat("#b9c0cc"), [0, 0, -0.6], { parent: g }); E.box(6.3, 0.06, 5.1, E.mat(col), [0, 0, -0.6], { parent: g });
  dropper(E, m, DROP, col); const dk = E.mat("#5a6070");
  E.box(BELT[1] - BELT[0] + 0.4, 0.5, 0.8, dk, [(BELT[0] + BELT[1]) / 2, 0.12, BZ], { parent: m }); E.box(BELT[1] - BELT[0] + 0.4, 0.04, 0.7, E.mat("#2a2a33"), [(BELT[0] + BELT[1]) / 2, 0.6, BZ], { parent: m });
  for (let x = BELT[0]; x <= BELT[1]; x += 0.35) E.box(0.05, 0.045, 0.7, E.mat("#4a4a58"), [x, 0.6, BZ], { parent: m });
  E.box(1.0, 1.3, 1.2, E.mat("#ffc21a"), [COLL[0], 0.12, COLL[2]], { parent: m }); E.box(0.7, 0.1, 0.9, E.mat("#7a5a00"), [COLL[0] - 0.1, 1.36, COLL[2]], { parent: m });
  if (sign) { const sgT = card(E, 1024, 260, (c, w, h) => { c.fillStyle = col; c.beginPath(); c.roundRect(6, 6, w - 12, h - 12, 40); c.fill(); c.lineWidth = 12; c.strokeStyle = "#ffffff"; c.stroke(); c.fillStyle = "#ffffff"; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, sign, 150, w - 80); c.fillText(sign, w / 2, h / 2 + 8); });
    const s = E.group(g, [0.2, 0, -3.25]); for (const x of [-1.3, 1.3]) E.box(0.14, 3.2, 0.14, E.mat("#8a6a46"), [x, 0, 0], { parent: s }); const cm = E.mat(col); E.box(3.2, 0.8, 0.08, [cm, cm, cm, cm, E.mat("#ffffff", { map: sgT }), cm], [0, 2.9, 0], { parent: s }); }
  return { g, m }; }
function floorBtn(E, at, txt, col, dark) { const t = card(E, 512, 512, (c, w, h) => { c.fillStyle = col; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 8, 0, 7); c.fill(); c.lineWidth = 16; c.strokeStyle = "#ffffff"; c.stroke(); c.fillStyle = "#ffffff"; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, txt, 120, w - 90); c.fillText(txt, w / 2, h / 2 + 6); });
  const g = E.group(null, at); E.cyl(0.6, 0.62, 0.08, E.mat(dark), [0, 0.12, 0], { parent: g, seg: 28 }); const top = E.group(g, [0, 0, 0]); E.plane(1.12, 1.12, E.flat("#ffffff", { map: t, transparent: true }), [0, 0.205, 0], { parent: top, rot: [-Math.PI / 2, 0, 0], noink: true }); g.userData.top = top; return g; }
function pot(E) { const g = E.group(null, [0, -60, 0]); E.cyl(0.16, 0.12, 0.26, E.mat("#c8653a"), [0, 0, 0], { parent: g, seg: 10 }); E.sphere(0.16, E.mat("#3fae4a"), [0, 0.34, 0], { parent: g, scale: [1, 0.8, 1] });
  E.sphere(0.07, E.mat(["#ff4f8a", "#ffe14a", "#ffffff", "#9b4dff"][Math.floor(Math.random() * 4)]), [0.05, 0.47, 0.05], { parent: g }); return g; }
function kid(E, col, skin) { return solid(blocky(E, { skin, shirt: col, sleeve: col, pants: "#2c3042", shoe: "#f4f4f4", face: { skin, iris: "#3a2a22", brow: "#4a3020" },
  build: (P, E, M) => { const { HW, HH, HD } = P.dims; E.box(HW + 0.12, 0.18, HD + 0.1, M(col), [0, HH - 0.06, -0.02], { parent: P.head }); E.box(HW + 0.12, HH * 0.7, 0.12, M(col), [0, 0.2, -HD / 2 - 0.04], { parent: P.head }); } })); }

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E)); R.K = [kid(E, "#3fcf55", "#c98d62"), kid(E, "#ffc21a", "#ffcf9e")];
  const gT = card(E, 512, 512, (g, w) => { const n = 8, s = w / n; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? "#6cc94e" : "#79d65a"; g.fillRect(x * s, y * s, s, s); } });
  gT.wrapS = gT.wrapT = THREE.RepeatWrapping; gT.repeat.set(16, 16); gT.magFilter = THREE.NearestFilter;
  E.plane(80, 80, E.mat("#ffffff", { map: gT }), [0, 0, -20], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  R.clouds = []; for (let i = 0; i < 6; i++) R.clouds.push(E.cloud(-24 + i * 10, 13 + (i % 3) * 2.5, -50 - (i % 2) * 10, 1.1, i + 2));
  R.moon = E.sphere(2.2, E.flat("#fff6cf", { fog: false }), [-9, 19, -55]); R.moon.userData.noink = true;
  R.tp = plot(E, [0, 0, 0], "#ff8a1f", "DONUT TYCOON"); R.pp = plot(E, PIX, "#9b4dff"); R.kp = plot(E, KIDS, "#3fcf55");
  R.xd = XDROP.map((p) => dropper(E, null, p, "#ff8a1f"));
  R.reb = floorBtn(E, REB, "REBIRTH", "#e0262b", "#9a1418"); R.col = floorBtn(E, PAD, "COLLECT", "#2fbf4a", "#1f9a3a");
  // donuts: belt (6), tower (7), pile (44), coins (collector overflow)
  R.belt = ICING.map((c) => donut(E, 1.6, c)); R.tower = [0, 1, 2, 3, 4, 5, 6].map((i) => donut(E, 1.7, ICING[i % 6])); R.hat = donut(E, 2.0, "#ff7fb8");
  R.pile = []; for (let i = 0; i < 44; i++) R.pile.push(donut(E, 1.8, ICING[i % 6]));
  R.coins = []; const cm = E.mat("#ffc21a", { emissive: "#5a3a00" }); for (let i = 0; i < 22; i++) { const c = E.cyl(0.14, 0.14, 0.05, cm, [0, -60, 0], { seg: 12 }); R.coins.push(c); }
  R.pots = []; for (let i = 0; i < 43; i++) R.pots.push(pot(E));
  R.fence = E.group(null, [0, -60, 0]); for (let i = 0; i < 18; i++) { const x = -2.9 + i * 0.34; E.box(0.08, 0.5, 0.06, E.mat("#ffffff"), [x, 0.12, 1.75], { parent: R.fence }); } E.box(6.0, 0.06, 0.05, E.mat("#ffffff"), [0, 0.45, 1.76], { parent: R.fence });
  // costume: sweatband, ear flower, watering can, BUX PLS sign, backpack
  const { HW, HH, HD } = R.T.dims;
  R.band = E.group(R.T.head, [0, HH * 0.72, 0]); E.box(HW + 0.06, 0.13, HD + 0.06, E.mat("#e0262b"), [0, 0, 0], { parent: R.band });
  R.flower = E.group(R.T.head, [HW / 2 + 0.06, HH * 0.6, 0.15]); E.sphere(0.09, E.mat("#ff4f8a"), [0, 0, 0], { parent: R.flower }); E.sphere(0.05, E.mat("#ffe14a"), [0.06, 0, 0], { parent: R.flower });
  R.can = E.group(R.T.elbows[1], [0, -0.6, 0.12]); E.box(0.26, 0.24, 0.18, E.mat("#2fa8ff"), [0, -0.1, 0], { parent: R.can }); E.cyl(0.03, 0.04, 0.3, E.mat("#2fa8ff"), [0, 0, 0.2], { parent: R.can, center: true, rot: [0.9, 0, 0] });
  const sT = card(E, 512, 300, (c, w, h) => { c.fillStyle = "#c8975a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#9a6e3c"; c.lineWidth = 14; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, "BUX PLS", 140, w - 60); c.fillText("BUX PLS", w / 2, h / 2 + 8); });
  R.sign = E.plane(0.62, 0.36, E.flat("#ffffff", { map: sT }), [0, 0.32, 0.27], { parent: R.T.torso, noink: true });
  R.bp = E.group(R.T.torso, [0, 0.1, -0.4]); E.box(0.6, 0.58, 0.32, E.mat("#2f6bff"), [0, 0, 0], { parent: R.bp }); E.box(0.62, 0.14, 0.34, E.mat("#ffe14a"), [0, 0.48, 0], { parent: R.bp });
  // Pixi's five cards (shot 2)
  R.fan = E.group(null, [0, -60, 0]); for (let i = 0; i < 5; i++) E.box(0.34, 0.48, 0.02, E.mat("#ffffff"), [0, 0, 0.01 * i], { parent: R.fan, center: true, rot: [0, 0, (i - 2) * 0.22] });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P } = R, K = R.K, f = f0;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk", sleep: "sleep" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, caption = true, skip = [], pinned = [];
  const V = () => new THREE.Vector3();
  const hide = (o) => { o.position.set(0, -60, 0); o.rotation.set(0, 0, 0); };
  [T, P, ...K].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  [...R.belt, ...R.tower, R.hat, ...R.pile, ...R.coins, ...R.pots, R.fence, R.fan].forEach(hide); R.xd.forEach((d) => { d.visible = false; d.scale.setScalar(1); });
  R.tp.m.visible = true; R.reb.visible = false; R.col.visible = true; R.col.userData.top.position.y = 0; R.reb.userData.top.position.y = 0;
  [R.band, R.flower, R.can, R.sign, R.bp].forEach((o) => (o.visible = false));
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const walk = (k = 1, a = 0.5, ph = 0) => ({ legL: Math.sin(f * 0.8 + ph) * a * k, legR: -Math.sin(f * 0.8 + ph) * a * k, armL: [-Math.sin(f * 0.8 + ph) * a * 0.8 * k, 0.1], armR: [Math.sin(f * 0.8 + ph) * a * 0.8 * k, -0.1] });
  const beltRun = (on = true, ff = f) => R.belt.forEach((d, i) => { if (!on) return; const u = ((ff * 0.012 + i / 6) % 1); d.position.set(X.lerp(BELT[0], BELT[1], u), BELT_Y + 0.08, BZ); d.rotation.set(0, i, 0); });
  const kidsWork = (on = true) => K.forEach((k, i) => { if (!on) return; const a = f * 0.03 + i * 3, p = [KIDS[0] + Math.cos(a) * 1.4 - 0.5 + i, 0, KIDS[2] + 0.8 + Math.sin(a) * 0.6]; k.pose({ pos: p, yaw: a + Math.PI / 2, ...walk(1, 0.4, i) }); });
  let light = "day", afk = null, zzz = false, ctr = null, typeN = TYPE_START.filter((s) => n >= s).length, cash = "$0", ready = false, recap = false;
  const sky = (mode) => { light = mode === "night" ? NIGHT : mode; R.moon.visible = mode === "night"; R.clouds.forEach((c) => (c.visible = mode !== "night")); };
  sky("day");
  const sleeper = (o = {}) => T.pose({ pos: TP, yaw: 0.15, head: [0.15, 0, 0.32 + 0.05 * Math.sin(f * 0.1)], armL: [0.05, 0.15], armR: [0.05, -0.15], face: "sleep", ...o });
  // the loop picture: CU of Toast's face buried to the chin in donuts, donut hat, AFK tag, night sky
  const loopPic = (face) => { sky("night"); T.pose({ pos: [PAD[0] - 0.5, 0, PAD[2] + 0.2], yaw: 0.1, armL: [-0.3, 0.4], armR: [-0.3, -0.4], face, head: [-0.05, 0, 0.04] }); R.bp.visible = true;
    const hp = headPt(T, 0), c = [PAD[0] - 0.5, 0, PAD[2] + 0.2];
    R.pile.forEach((d, i) => { const ring = Math.floor(i / 11), a = (i % 11) / 11 * Math.PI * 2 + ring * 0.4, r = 0.55 + 0.25 * ring - 0.1 * (i % 3), y = 0.2 + ring * 0.35 + (i % 2) * 0.2; d.position.set(c[0] + Math.cos(a) * r, Math.min(y, hp.y - 0.15), c[2] + Math.sin(a) * r * 0.8); d.rotation.set(0.5 * Math.sin(i), i, 0.4 * Math.cos(i)); });
    R.hat.position.set(hp.x, hp.y + T.dims.HH + 0.2, hp.z); R.hat.rotation.set(0.1, 0.3, -0.12);
    afk = ["AFK", false]; const hd = headPt(T, 0.45); cam = { pos: [hd.x + 0.2, hd.y + 0.3, hd.z + 3.3], look: [hd.x, hd.y + 0.3, hd.z], fov: 54 }; pinned.push(T); };

  switch (n) {
    case 1: case 15: {
      loopPic(n === 1 ? say("toast", "shock") : "shock"); caption = n === 1; typeN = 0;
      if (n === 1) { OV.push(label("WHICH ONE", 250, 150, 1, "#ffffff", 1 + 0.015 * Math.sin(f * 0.35))); OV.push(label("ARE YOU?", 410, 150, 1, "#ffe14a", 1 + 0.015 * Math.sin(f * 0.35))); const k = sp(S(1) + 20, S(1) + 34); if (k > 0 && k < 1) { const d = R.belt[0], hp = headPt(T, 0); d.position.set(hp.x + 0.5, X.lerp(5, hp.y - 0.2, X.easeIn(k)), hp.z + 0.3); } }
      else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: the three plots; Toast asleep on his feet under AFK; Pixi rolls to the front, five cards fanned
      beltRun(); kidsWork(); sleeper(); afk = ["AFK 71:14:0" + Math.min(9, Math.floor(fs / 30) + 5), true];
      const rk = X.smooth(sp(S(2), S(2) + 30)), px = X.lerp(4.6, 2.9, rk), pz = 2.4;
      P.boardAt([px, 0, pz], Math.PI / 2, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: -0.3, armR: [-2.0, -0.3], elbowR: 0.2, face: say("pixi", "deadpan") });
      const hp = handPt(P, 1, 0.65, 0.15); R.fan.position.copy(hp).add(V().set(0, 0.25, 0)); R.fan.rotation.set(0, -0.3, 0);
      cam = { pos: [2.2, 5.2, 9.6], look: [1.6, 0.8, -2.5], fov: 60 };
      break; }
    case 3: { // Type 1: asleep on his feet; Zzz; timer; Pixi waves a hand in front of his face
      beltRun(); sleeper(); zzz = true; afk = ["AFK 71:14:0" + (9 + Math.floor(fs / 30)).toString().slice(-1), true];
      const wv = Math.sin(f * 0.6); P.boardAt([0, -60, 0], 0, 0, 0, false);
      P.pose({ pos: [TP[0] + 1.0, 0, TP[2] + 0.4], yaw: -1.4, armR: [-1.6, -0.3 + 0.3 * wv], elbowR: 0.2, face: say("pixi", "deadpan") });
      const hp = headPt(T, 0.3); cam = { pos: [hp.x + 0.6, hp.y + 0.1, hp.z + 5.6], look: [hp.x + 0.45, hp.y - 0.2, hp.z], fov: 54 };
      break; }
    case 4: { // a kid stacks donuts on his head (6, then a seventh); the tower leans with every snore
      beltRun(); sleeper(); zzz = true; afk = ["AFK 71:14:12", true];
      const n7 = f >= S(4) + 34 ? 7 : 6, lean = 0.08 * Math.sin(f * 0.1); const hp = headPt(T, 0);
      R.tower.forEach((d, i) => { if (i >= n7) return; d.position.set(hp.x + Math.sin(lean) * i * 0.18 * 1.5, hp.y + T.dims.HH + 0.15 + i * 0.2, hp.z); d.rotation.set(0, i, lean * i * 0.6); });
      if (f < S(4) + 34) { const d = R.tower[6], hk = handPt(K[0], 1, 0.6, 0.2); d.position.copy(hk); }
      K[0].pose({ pos: [TP[0] + 0.95, 0, TP[2] - 0.2], yaw: -1.6, armR: [f < S(4) + 36 ? -2.6 : -0.4, -0.2], elbowR: 0.2, face: "grin" });
      const hc = headPt(T, 0.6); cam = { pos: [hc.x + 0.4, hc.y + 0.4, hc.z + 4.8], look: [hc.x + 0.3, hc.y + 0.2, hc.z], fov: 56 };
      break; }
    case 5: case 6: { // Type 2: three droppers; he slams REBIRTH; extras and donuts pop away. Then again, three times
      R.band.visible = true; R.reb.visible = true; const a = S(n);
      const hits = n === 5 ? [wordF(3, "spammer") + 4] : [a + 26, a + 42, a + 58];
      const last = hits.filter((h) => f >= h).length, pressing = hits.some((h) => f >= h - 4 && f < h + 4);
      ctr = `REBIRTHS: ${(n === 5 ? 41 : 42) + last}`; cash = "$0";
      R.reb.userData.top.position.y = pressing ? -0.05 : 0;
      if (n === 5) { const pk = X.back(sp(hits[0], hits[0] + 8)); R.xd.forEach((d) => { d.visible = f < hits[0] + 6; d.scale.setScalar(f < hits[0] ? 1 : 1 - pk); }); if (f < hits[0]) beltRun(); else if (f < hits[0] + 6) FXS.push({ kind: "puff", pos: [0, 1.2, -2.2], size: 2.4, t: (f - hits[0]) / 6 }); }
      else { const lastHit = hits.filter((h) => f >= h).pop() ?? a - 30, u = Math.min(0.5, (f - lastHit) / 40); const d = R.belt[0]; d.position.set(X.lerp(BELT[0], BELT[1], u), BELT_Y + 0.08, BZ); if (f >= lastHit && f < lastHit + 5) FXS.push({ kind: "puff", pos: [d.position.x, 0.8, BZ], size: 0.8, t: (f - lastHit) / 5 }); }
      T.pose({ pos: [REB[0] + 0.1, 0, REB[2] + 0.55], yaw: 0.25, lean: pressing ? 0.35 : 0.15, armR: [pressing ? -0.6 : -1.1, -0.2], elbowR: pressing ? 0.2 : 1.0, legR: pressing ? -0.5 : 0, face: say("toast", "grin") });
      cam = { pos: [REB[0] + 1.6, 3.2, REB[2] + 5.4], look: [REB[0] + 0.9, 1.0, REB[2] - 1.6], fov: 60 };
      break; }
    case 7: case 8: { // Type 3: no machines, flower pots in rows, picket fence; one more pot; then a pot on Pixi's head
      R.tp.m.visible = false; R.col.visible = false; R.flower.visible = true; R.can.visible = n === 7;
      const a = S(n), extra = n === 7 ? (f >= a + 40 ? 1 : 0) : 1;
      R.pots.forEach((p, i) => { if (i >= 41 + extra) return; const cx = i % 7, cz = Math.floor(i / 7); p.position.set(-2.4 + cx * 0.8, 0.12, -2.7 + cz * 0.75); p.rotation.set(0, i, 0); });
      R.fence.position.set(0, 0, 0); ctr = `FLOWER POTS: ${41 + extra + (n === 8 && f >= a + 40 ? 1 : 0)}`;
      if (n === 7) { const put = X.smooth(sp(a + 20, a + 40)); T.pose({ pos: [1.2, 0, 1.0], yaw: 0.6, lean: 0.4 * Math.sin(Math.PI * put), armL: [-1.0 - 0.3 * put, 0.2], elbowL: 0.3, armR: [-0.8, -0.3], face: say("toast", "smug") });
        if (f < a + 40) { const p = R.pots[41]; p.position.copy(handPt(T, 0, 0.62, 0.2)).add(V().set(0, -0.15, 0)); } else R.pots[41].position.set(1.6 + 0.4, 0.12, 1.3);
        cam = { pos: [0.6, 5.0, 6.8], look: [0.2, 0.4, -0.8], fov: 60 }; }
      else { const fr = X.smooth(sp(a + 4, a + 18)), give = X.smooth(sp(a + 34, a + 46));
        R.pots[41].position.set(2.0, 0.12, 1.3);
        P.boardAt([0, -60, 0], 0, 0, 0, false); P.pose({ pos: [2.3, 0, 2.3], yaw: 0.2, face: "deadpan", armL: [-0.2, 0.2], armR: [-0.2, -0.2] });
        T.pose({ pos: [1.2, 0, 2.1], yaw: give > 0 ? 1.2 : 0.3, armL: [give > 0 ? -1.4 - 0.9 * give : -1.6 * fr, 0.2], armR: [give > 0 ? -0.3 : -1.6 * fr, -0.2], elbowL: give > 0 ? 0.3 : 1.5 * fr, elbowR: 1.5 * fr * (give > 0 ? 0 : 1), face: say("toast", "smug") });
        const pp = R.pots[42]; if (give < 1) pp.position.copy(handPt(T, 0, 0.62, 0.2)).add(V().set(0, -0.1, 0)); else { const hp = headPt(P, 0); pp.position.set(hp.x, hp.y + P.dims.HH + 0.12, hp.z); }
        const hc = headPt(T, 0.1); cam = { pos: [1.8, hc.y + 0.4, 6.6], look: [1.8, hc.y - 0.3, 1.8], fov: 56 }; }
      break; }
    case 9: case 10: { // Type 4: Pixi rolls along her plot; Toast one step behind, cupped hands, BUX PLS sign. Then she points at his full collector
      R.sign.visible = true; ready = true;
      R.coins.forEach((c, i) => { const a = i * 2.4, r = 0.3 + (i % 5) * 0.14; c.position.set(COLL[0] + Math.cos(a) * r * (i > 10 ? 1.6 : 0.8), i > 10 ? 0.15 : 1.42 + (i % 3) * 0.06, COLL[2] + Math.sin(a) * r); c.rotation.set(0.3 * Math.sin(i), i, 0.3 * Math.cos(i)); });
      if (n === 9) { const a = S(9), stopA = a + 30, go = sp(a, stopA) + sp(a + 56, a + 100), u = Math.min(1, go / 2), px = X.lerp(PIX[0] - 2.6, PIX[0] + 1.6, u), moving = (f < stopA || f > a + 56);
        P.boardAt([px, 0, PIX[2] + 1.3], Math.PI / 2, 0, 0, true); P.pose({ pos: [px, 0.2, PIX[2] + 1.3], yaw: Math.PI / 2, lean: moving ? 0.12 : 0, face: say("pixi", "deadpan") });
        const tx = px - 1.1; T.pose({ pos: [tx, 0, PIX[2] + 1.3], yaw: Math.PI / 2, ...(moving ? walk(1, 0.4) : {}), armL: [-1.2, 0.35], armR: [-1.2, -0.35], elbowL: 1.0, elbowR: 1.0, face: say("toast", "sad") });
        cam = { pos: [PIX[0] - 0.4, 2.4, PIX[2] + 6.4], look: [PIX[0] - 0.4, 1.3, PIX[2] + 1.0], fov: 60 }; }
      else { const a = S(10), pt = X.smooth(sp(segF(9) - 6, segF(9) + 4)), lift = X.smooth(sp(a + 40, a + 52));
        P.boardAt([4.6, 0, 1.2], Math.PI / 2, 0, 0, true); P.pose({ pos: [4.6, 0.2, 1.2], yaw: -1.5, armR: [X.lerp(-0.3, -1.6, pt), -0.2], elbowR: 0.1, face: say("pixi", "deadpan") });
        T.pose({ pos: [3.5, 0, 1.2], yaw: 1.5, armL: [-1.2 - 1.2 * lift, 0.35], armR: [-1.2 - 1.2 * lift, -0.35], elbowL: 1.0 - 0.6 * lift, elbowR: 1.0 - 0.6 * lift, face: "sad" });
        R.col.userData.top.position.y = Math.floor(f / 8) % 2 ? 0.03 : 0;
        cam = { pos: [3.0, 4.2, 7.4], look: [2.2, 0.8, -0.8], fov: 60 }; }
      beltRun();
      break; }
    case 11: case 12: { // Type 5: backpack, goodbye wave, walk backwards, run back, stamp COLLECT. Dusk, then night x14
      R.bp.visible = true; sky(n === 11 ? "golden" : "night"); const a = S(n), dur = Eo(n) - a;
      const ph = (f - a) / dur, out = ph < 0.55 ? X.smooth(ph / 0.55) : 1 - X.smooth((ph - 0.55) / 0.3), stampF = a + Math.round(dur * 0.88);
      const pos = [PAD[0] - 0.2 * out, 0, PAD[2] + 0.1 + 2.4 * out], back = ph < 0.55;
      T.pose({ pos, yaw: back ? 0.05 : Math.PI, armL: back ? [-2.6, 0.3 + 0.3 * Math.sin(f * 0.6)] : [-0.4, 0.2], armR: back ? [-2.6, -0.3 - 0.3 * Math.sin(f * 0.6)] : [-0.4, -0.2], ...(back ? {} : walk(1, 0.6)), legR: f >= stampF && f < stampF + 6 ? -0.6 : undefined, face: say("toast", "grin") });
      R.col.userData.top.position.y = f >= stampF + 3 && f < stampF + 8 ? -0.05 : 0;
      ctr = `GOODBYES: ${n === 11 ? 1 : 14}`; beltRun(); kidsWork(n === 11);
      if (n === 11) { P.boardAt([3.6, 0, 1.8], Math.PI / 2, 0, 0, true); P.pose({ pos: [3.6, 0.2, 1.8], yaw: -1.2, face: say("pixi", "deadpan") }); cam = { pos: [PAD[0] + 1.2, 3.6, PAD[2] + 9.6], look: [PAD[0], 1.2, PAD[2] + 0.6], fov: 58 }; }
      else { P.boardAt([3.4, 0, 2.2], 0.3, 0, 0, true); P.pose({ pos: [3.4, -0.35, 2.2], yaw: -1.0, legL: -1.4, legR: -1.4, armL: [-0.3, 0.4], armR: [-0.3, -0.4], face: "deadpan" }); cam = { pos: [1.4, 5.0, 10.0], look: [0.6, 1.2, -2.0], fov: 60 }; }
      break; }
    case 13: { // Recap; night; Pixi lower right pointing up; Toast behind at COLLECT waving
      sky("night"); recap = true; R.bp.visible = true; beltRun(); const pt = X.smooth(sp(S(13) + 4, S(13) + 14));
      P.boardAt([0, -60, 0], 0, 0, 0, false); P.pose({ pos: [PAD[0] + 0.9, 0, PAD[2] + 2.0], yaw: -0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      T.pose({ pos: [PAD[0] - 0.4, 0, PAD[2]], yaw: 0.1, armR: [-2.6, -0.3 - 0.3 * Math.sin(f * 0.6)], face: "grin" });
      cam = { pos: [PAD[0] + 0.3, 1.7, PAD[2] + 6.2], look: [PAD[0] + 0.3, 2.5, PAD[2] + 0.5], fov: 58 };
      break; }
    case 14: { // At COLLECT, waving; falls asleep on his feet; AFK tag pops on; the belt backs up and donuts drop on him; one lands on his head
      sky("night"); R.bp.visible = true; const a = S(14), sl = wordF(14, "definitely") + 6, asleep = f >= sl;
      const tp = [PAD[0] - 0.5, 0, PAD[2] + 0.2];
      T.pose({ pos: tp, yaw: 0.1, armR: asleep ? [-1.8 * (1 - X.smooth(sp(sl, sl + 10))), -0.2] : [-2.6, -0.3 - 0.3 * Math.sin(f * 0.6)], head: asleep ? [0.15 * X.smooth(sp(sl, sl + 10)), 0, 0.3 * X.smooth(sp(sl, sl + 10))] : [0, 0, 0], face: asleep ? "sleep" : say("toast", "grin") });
      if (asleep) afk = ["AFK", false];
      R.belt.forEach((d, i) => { d.position.set(BELT[1] - i * 0.42, BELT_Y + 0.08, BZ); d.rotation.set(0, i, 0); });
      const hp = headPt(T, 0), drops = [sl + 4, sl + 12, sl + 20, sl + 26];
      drops.forEach((d0, i) => { const d = R.pile[i], u = X.easeIn(sp(d0, d0 + 8)); if (f < d0) return; const tgt = i === 3 ? [hp.x, hp.y + T.dims.HH + 0.2, hp.z] : [tp[0] + [-0.5, 0.45, 0.1][i], 0.2 + 0.1 * i, tp[2] + [0.4, 0.3, -0.5][i]]; d.position.set(X.lerp(COLL[0] - 0.4, tgt[0], u), X.lerp(2.2, tgt[1], u) + 0.6 * Math.sin(Math.PI * u), X.lerp(BZ, tgt[2], u)); d.rotation.set(0.3 * i, i, 0); });
      if (f >= sl + 34) { R.hat.position.set(hp.x, hp.y + T.dims.HH + 0.2, hp.z); R.hat.rotation.set(0.1, 0.3, -0.12); R.pile[3].position.set(0, -60, 0); }
      const hc = headPt(T, 0.3); cam = { pos: [hc.x + 0.6, hc.y + 0.6, hc.z + 4.6], look: [hc.x + 0.3, hc.y - 0.2, hc.z - 0.4], fov: 56 }; pinned.push(T);
      break; }
  }
  unclip([T, P, ...K], { gap: 0.15, skip, pinned });
  // HUD: type card (top), counters, AFK tag, Zzz, READY chip, recap
  const typeCard = (i, y, s, small = false) => (g, w) => { const k = w / 1080, W = small ? 650 : 870, Hh = small ? 96 : 150; g.save(); g.translate(540 * k, y * k); g.scale(s, s); g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.roundRect((-W / 2 + 8) * k, (-Hh / 2 + 10) * k, W * k, Hh * k, 28 * k); g.fill();
    g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -Hh / 2 * k, W * k, Hh * k, 28 * k); g.fill(); g.stroke();
    const cw = small ? 90 : 120; g.fillStyle = "#ff5fa8"; g.beginPath(); g.roundRect((-W / 2 + 14) * k, (-Hh / 2 + 14) * k, cw * k, (Hh - 28) * k, 18 * k); g.fill(); g.fillStyle = "#ffffff"; g.font = F(small ? 40 : 52, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(`${i + 1}/5`, (-W / 2 + 14 + cw / 2) * k, 4 * k);
    g.fillStyle = INK; const tw = (W - cw - 60) * k; fit(g, TYPES[i], (small ? 54 : 78) * k, tw); g.fillText(TYPES[i], (cw / 2 + 10) * k, 5 * k); g.restore(); };
  if (recap) { TYPES.forEach((_, i) => OV.push(typeCard(i, 150 + i * 120, pop(S(13) + 2 + i * 3, 6), true))); OV.push(commentAsk("AFK", pop(wordF(13, "comment") - 2, 8), 900)); }
  else if (typeN > 0) { const s0 = S(TYPE_START[typeN - 1]); OV.push(typeCard(typeN - 1, 290, f < s0 + 5 ? X.lerp(2.4, 1, X.easeIn(sp(s0, s0 + 5))) : 1)); }
  if (n >= 2 && n <= 14 && !recap) { const items = [`CASH: ${cash}`]; if (ctr) items.push(ctr); OV.push(label(items.join("   "), 455, 50, 1, ready ? "#4dff6a" : "#ffe14a")); }
  if (afk) { const hp = headPt(T, T === null ? 0 : 1.35); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; g.save(); g.font = F(44, k); const tw = g.measureText(afk[0]).width + 44 * k; g.fillStyle = "rgba(90,92,104,0.92)"; g.beginPath(); g.roundRect(p[0] - tw / 2, p[1] - 34 * k, tw, 68 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(afk[0], p[0], p[1] + 3 * k); g.restore(); }); }
  if (zzz) { const hp = headPt(T, 0.9); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; g.save(); g.font = F(60, k); g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.lineJoin = "round"; for (let i = 0; i < 3; i++) { const u = ((f * 0.02) + i / 3) % 1, x = p[0] + (120 + 50 * u) * k, y = p[1] - (60 + 140 * u) * k; g.globalAlpha = u < 0.8 ? 1 : (1 - u) / 0.2; g.font = F(40 + 30 * u, k); g.strokeText("Z", x, y); g.fillText("Z", x, y); } g.restore(); }); }
  if (ready && n === 10) { const v = V().set(COLL[0], 2.6, COLL[2]); OV.push((g, w, h) => { const p = proj(v, w, h); if (!p) return; const k = w / 1080; g.save(); g.font = F(48, k); const txt = "$9,999 READY", tw = g.measureText(txt).width + 50 * k; g.fillStyle = "#2fbf4a"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(p[0] - tw / 2, p[1] - 38 * k, tw, 76 * k, 20 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, p[0], p[1] + 3 * k); g.restore(); }); }
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade: null, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
