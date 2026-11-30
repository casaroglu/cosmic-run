// Toast & Pixi · TIP 12 "Max Graphics" (Don't Be Toast) — built from scripts/TIPS-2_series.md (15 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, F, fit, card, label, failScreen, proTip, stepCards, hook, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["SETTINGS: GRAPHICS", "MODE TO MANUAL"], ["SLIDE GRAPHICS", "QUALITY DOWN"], ["CLOSE APPS", "YOU DON'T NEED"]];
const DROP = [-1.7, 0, -1.7], BELT_Y = 0.62, BELT = [-1.5, 1.5], BZ = -1.7, COLL = [2.05, 0, -1.7];
const PAD = [1.1, 0, 0.35], STAND = [-2.5, 0, 0.3], TP = [0.1, 0, 0.5];
const PIX = [3.6, 0, -7.0];                                  // Pixi's plot (behind, right)
const WIN = [[-1.3, 3.3, -1.0, "VIDEO", "#ff5f5f"], [0.15, 3.9, -1.3, "MUSIC", "#3fbf6a"], [1.55, 3.3, -1.0, "40 TABS", "#4a8cff"]];
const RAIN = ["#ff3b3b", "#ff9a1f", "#ffe14a", "#3fdc5a", "#2fa8ff", "#9b4dff"];

function donut(E, s = 1, icing = "#ff7fb8") { const { THREE } = E, g = E.group(null, [0, -60, 0]);
  const d = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.075, 8, 18), E.mat("#e7b06a")); d.rotation.x = Math.PI / 2; E.add(d, g);
  const i = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.066, 8, 18), E.mat(icing)); i.rotation.x = Math.PI / 2; i.position.y = 0.035; i.scale.set(1, 1, 0.7); E.add(i, g);
  for (let k = 0; k < 6; k++) { const a = k * 1.05; E.box(0.05, 0.02, 0.02, E.mat(RAIN[k]), [Math.cos(a) * 0.16, 0.085, Math.sin(a) * 0.16], { parent: g, center: true, noShadow: true, rot: [0, a, 0] }); }
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.022, 6, 24), new THREE.MeshBasicMaterial({ color: new THREE.Color("#ff3b3b"), toneMapped: false })); rim.rotation.x = Math.PI / 2; rim.position.y = 0.04; rim.userData.noink = true; g.add(rim); g.userData.rim = rim;
  const sp = []; for (let k = 0; k < 3; k++) { const m = new THREE.Mesh(new THREE.OctahedronGeometry(0.07), new THREE.MeshBasicMaterial({ color: new THREE.Color(k ? "#ffffff" : "#fff27a"), toneMapped: false })); m.userData.noink = true; g.add(m); sp.push(m); } g.userData.sp = sp;
  g.scale.setScalar(s); return g; }
function plot(E, at, col) { const g = E.group(null, at);
  E.box(6.2, 0.12, 5.0, E.mat("#b9c0cc"), [0, 0, -0.6], { parent: g }); E.box(6.3, 0.06, 5.1, E.mat(col), [0, 0, -0.6], { parent: g });
  // dropper: tall box + chute
  const dk = E.mat("#5a6070"), mt = E.mat("#8e97a8");
  E.box(1.0, 2.6, 1.0, mt, [DROP[0], 0.12, DROP[2]], { parent: g }); E.box(1.1, 0.25, 1.1, E.mat(col), [DROP[0], 2.72, DROP[2]], { parent: g }); E.box(0.5, 0.5, 0.3, dk, [DROP[0] + 0.45, 0.9, DROP[2]], { parent: g });
  // belt
  E.box(BELT[1] - BELT[0] + 0.4, 0.5, 0.8, dk, [(BELT[0] + BELT[1]) / 2, 0.12, BZ], { parent: g }); E.box(BELT[1] - BELT[0] + 0.4, 0.04, 0.7, E.mat("#2a2a33"), [(BELT[0] + BELT[1]) / 2, 0.6, BZ], { parent: g });
  for (let x = BELT[0]; x <= BELT[1]; x += 0.35) E.box(0.05, 0.045, 0.7, E.mat("#4a4a58"), [x, 0.6, BZ], { parent: g });
  // collector
  E.box(1.0, 1.3, 1.2, E.mat("#ffc21a"), [COLL[0], 0.12, COLL[2]], { parent: g }); E.box(0.7, 0.1, 0.9, E.mat("#7a5a00"), [COLL[0] - 0.1, 1.36, COLL[2]], { parent: g });
  return g; }

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  const gT = card(E, 512, 512, (g, w) => { const n = 8, s = w / n; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? "#6cc94e" : "#79d65a"; g.fillRect(x * s, y * s, s, s); } });
  gT.wrapS = gT.wrapT = THREE.RepeatWrapping; gT.repeat.set(16, 16); gT.magFilter = THREE.NearestFilter;
  E.plane(80, 80, E.mat("#ffffff", { map: gT }), [0, 0, -20], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  for (let i = 0; i < 6; i++) E.cloud(-24 + i * 10, 13 + (i % 3) * 2.5, -50 - (i % 2) * 10, 1.1, i + 2);
  plot(E, [0, 0, 0], "#ff8a1f"); R.pplot = plot(E, PIX, "#9b4dff");
  // DONUT TYCOON sign behind Toast's plot
  const sgT = card(E, 1024, 260, (g, w, h) => { g.fillStyle = "#ff8a1f"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffffff"; g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "DONUT TYCOON", 150, w - 80); g.fillText("DONUT TYCOON", w / 2, h / 2 + 8); });
  { const g = E.group(null, [0.2, 0, -3.25]); for (const x of [-1.3, 1.3]) E.box(0.14, 3.2, 0.14, E.mat("#8a6a46"), [x, 0, 0], { parent: g }); E.box(3.2, 0.8, 0.08, [E.mat("#ff8a1f"), E.mat("#ff8a1f"), E.mat("#ff8a1f"), E.mat("#ff8a1f"), E.mat("#ffffff", { map: sgT }), E.mat("#ff8a1f")], [0, 2.9, 0], { parent: g }); }
  // COLLECT floor button
  const cT = card(E, 512, 512, (g, w, h) => { g.fillStyle = "#2fbf4a"; g.beginPath(); g.arc(w / 2, h / 2, w / 2 - 8, 0, 7); g.fill(); g.lineWidth = 16; g.strokeStyle = "#ffffff"; g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "COLLECT", 120, w - 90); g.fillText("COLLECT", w / 2, h / 2 + 6); });
  E.cyl(0.6, 0.62, 0.08, E.mat("#1f9a3a"), [PAD[0], 0.12, PAD[2]], { seg: 28 }); E.plane(1.12, 1.12, E.flat("#ffffff", { map: cT, transparent: true }), [PAD[0], 0.205, PAD[2]], { rot: [-Math.PI / 2, 0, 0], noink: true });
  // settings stand: switch AUTO / MANUAL + tall slider GRAPHICS QUALITY
  const brd = card(E, 512, 1024, (g, w, h) => { g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); g.fillStyle = INK; g.textAlign = "center"; g.textBaseline = "middle";
    fit(g, "GRAPHICS MODE", 64, w - 60); g.fillText("GRAPHICS MODE", w / 2, 70); g.font = F(46); g.fillText("AUTO", 140, 215); g.fillText("MANUAL", 372, 215);
    fit(g, "GRAPHICS", 64, w - 60); g.fillText("GRAPHICS", w / 2, 300); fit(g, "QUALITY", 64, w - 60); g.fillText("QUALITY", w / 2, 360);
    g.fillStyle = "#d9dde6"; g.beginPath(); g.roundRect(w / 2 - 26, 410, 52, 560, 26); g.fill(); g.font = F(46); g.fillStyle = INK; g.fillText("+", w / 2 + 90, 440); g.fillText("−", w / 2 + 90, 940); });
  R.stand = E.group(null, STAND, 0.5); E.box(0.14, 0.6, 0.14, E.mat("#5a6070"), [0, 0, 0], { parent: R.stand });
  E.box(1.1, 2.2, 0.12, [E.mat("#fff"), E.mat("#fff"), E.mat("#fff"), E.mat("#fff"), E.mat("#ffffff", { map: brd }), E.mat("#fff")], [0, 0.6, 0], { parent: R.stand });
  R.sw = E.group(R.stand, [0, 2.4, 0.08]); E.box(0.36, 0.12, 0.06, E.mat("#2f6bff"), [0, 0, 0], { parent: R.sw, center: true }); R.swKnob = E.box(0.16, 0.16, 0.1, E.mat("#ffffff"), [-0.1, 0, 0.04], { parent: R.sw, center: true });
  R.knob = E.sphere(0.13, E.mat("#9aa0aa"), [0, 0.9, 0.12], { parent: R.stand }); R.knobOn = E.mat("#ffd21a", { emissive: "#7a5a00" }); R.knobOff = R.knob.material;
  // three cardboard windows on sticks
  R.win = WIN.map(([x, y, z, txt, col]) => { const t = card(E, 512, 360, (g, w, h) => { g.fillStyle = "#c8975a"; g.fillRect(0, 0, w, h); g.fillStyle = "#ffffff"; g.fillRect(24, 70, w - 48, h - 94); g.fillStyle = col; g.fillRect(24, 20, w - 48, 50); g.fillStyle = "#ffffff"; g.font = F(34); g.textAlign = "right"; g.textBaseline = "middle"; g.fillText("✕", w - 40, 46); g.fillStyle = INK; g.textAlign = "center"; fit(g, txt, 120, w - 90); g.fillText(txt, w / 2, 220); });
    const g = E.group(null, [x, y, z]), fold = E.group(g, [0, -0.62, 0]); E.box(0.06, 1.2, 0.06, E.mat("#a87a44"), [0, -1.2, 0], { parent: g });
    E.box(1.15, 0.82, 0.04, [E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#ffffff", { map: t }), E.mat("#c8975a")], [0, 0, 0], { parent: fold }); g.userData.fold = fold; g.userData.home = [x, y, z]; return g; });
  // donuts: Toast's belt (6), Pixi's belt (6), the giant one, coins
  R.dt = [0, 1, 2, 3, 4, 5].map((i) => donut(E, 1.6, ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"][i]));
  R.dp = [0, 1, 2, 3, 4, 5].map((i) => donut(E, 1.6, ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"][i]));
  R.giant = donut(E, 7.5, "#ff7fb8");
  // fireworks: 7 bursts x 10 sparks
  R.fw = [0, 1, 2, 3, 4, 5, 6].map((b) => { const g = E.group(null, [0, -60, 0]); const m = new THREE.MeshBasicMaterial({ color: new THREE.Color(RAIN[b % 6]), toneMapped: false });
    for (let i = 0; i < 12; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.2, 0.2), m); s.userData.noink = true; s.userData.dir = [Math.cos(i * 0.52) * (0.8 + 0.2 * (i % 2)), Math.sin(i * 0.52) * (0.8 + 0.2 * (i % 2)), 0.3 * Math.sin(i)]; g.add(s); } return g; });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 14; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, grade = null, caption = true, skip = [], pinned = [];
  const V = () => new THREE.Vector3();
  const hide = (o) => { o.position.set(0, -60, 0); o.rotation.set(0, 0, 0); };
  [T, P].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  [...R.dt, ...R.dp, R.giant, ...R.fw].forEach(hide); R.win.forEach((w) => { w.position.set(0, -60, 0); w.userData.fold.rotation.x = 0; });
  // ---- per-shot state: quality q (0..1), fps, which windows are up ----
  let q = 1, fps = 3, winsUp = 0, swOn = false, knobLit = false, ring = false;
  if (n === 2) { const sh = X.smooth(sp(S(2) + 8, S(2) + 22)); q = sh; fps = Math.round(X.lerp(60, 12, sh)); winsUp = f >= S(2) + 24 ? 3 : 0; }
  else if (n === 3) { fps = 12; winsUp = 3; } else if (n === 4) { fps = 6; winsUp = 3; } else if (n >= 5 && n <= 10) { fps = 3; winsUp = 3; }
  // ---- stepped clock: Toast and everything on his plot ----
  const stepFr = fps >= 40 ? 1 : fps >= 12 ? 10 : fps >= 6 ? 12 : 15;
  const fq = Math.floor(f / stepFr) * stepFr;
  const sayQ = (base) => { const tt = fq / FPS; for (const w of E.words) if (w.sp === "toast" && tt >= w.s && tt <= w.e) return OPEN[base] || "talk"; return base; };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const qq = v.clone().project(E.camera); return qq.z > 1 ? null : [((qq.x + 1) / 2) * w, ((1 - qq.y) / 2) * h]; };
  const walk = (ff, k = 1, a = 0.5) => ({ legL: Math.sin(ff * 0.8) * a * k, legR: -Math.sin(ff * 0.8) * a * k, armL: [-Math.sin(ff * 0.8) * a * 0.8 * k, 0.1], armR: [Math.sin(ff * 0.8) * a * 0.8 * k, -0.1] });
  // belts: donuts slide along; Toast's on the stepped clock
  const belts = (ff1 = fq, ff2 = f) => { const run = (arr, base, ff) => arr.forEach((d, i) => { const u = ((ff * 0.012 + i / arr.length) % 1); d.position.set(base[0] + X.lerp(BELT[0], BELT[1], u), BELT_Y + 0.08, base[2] + BZ); d.rotation.set(0, i, 0); });
    run(R.dt, [0, 0, 0], ff1); run(R.dp, PIX, ff2); };
  // graphics layers scale with q: rainbow rims, sparkles, fireworks
  const fancy = (qq, ff) => { [...R.dt, R.giant].forEach((d, i) => { d.userData.rim.visible = qq > 0.15; d.userData.rim.material.color.set(RAIN[Math.floor(ff / 4 + i) % 6]); d.userData.rim.scale.setScalar(0.6 + 0.4 * qq);
      d.userData.sp.forEach((s, k) => { s.visible = qq > 0.3; const a = ff * 0.15 + k * 2.1 + i; s.position.set(Math.cos(a) * 0.3, 0.22 + 0.08 * Math.sin(a * 1.7), Math.sin(a) * 0.3); s.scale.setScalar((0.6 + 0.6 * Math.abs(Math.sin(ff * 0.3 + k))) * qq); }); });
    R.dp.forEach((d) => { d.userData.rim.visible = false; d.userData.sp.forEach((s) => (s.visible = false)); });
    const nb = Math.round(7 * qq); R.fw.forEach((g, b) => { if (b >= nb) return hide(g); const per = 34 + b * 5, ph = (ff + b * 13) % per, u = ph / per; g.position.set(-3 + b * 1.1, 6.5 + (b % 3) * 1.2, -4.5 - (b % 2) * 2); g.children.forEach((s) => { const d = s.userData.dir; s.position.set(d[0] * 2.2 * u, d[1] * 2.2 * u - 1.2 * u * u, d[2] * 2.2 * u); s.scale.setScalar(Math.max(0.01, 1 - u)); }); }); };
  const wins = (k, ff) => R.win.forEach((w, i) => { if (i >= k) return; const h = w.userData.home; w.position.set(h[0], h[1] + 0.08 * Math.sin(ff * 0.1 + i), h[2]); w.rotation.set(0, 0, 0); });
  // the giant donut lying on Toast (shots 8-11)
  const onToast = () => { R.giant.position.set(TP[0] + 0.3, 2.05, TP[2] - 0.1); R.giant.rotation.set(0.15, 0.3, -0.1); };
  const squashed = (face, o = {}) => T.pose({ pos: TP, yaw: 0.2, stretch: [1.25, 0.6], armL: [-0.3, 1.3], armR: [-0.3, -1.3], face, ...o });
  const loopPic = (face) => { T.pose({ pos: TP, yaw: 0.15, armL: [-1.0, 1.0], armR: [-1.0, -1.0], elbowL: 0.2, elbowR: 0.2, head: [-0.08, 0.05, 0.04], face }); belts(0, 0); fancy(1, 0);
    R.giant.position.set(TP[0] - 0.2, 2.3, BZ + 0.2); R.giant.rotation.set(Math.PI / 2 - 0.1, 0, 0.1);
    const hd = headPt(T, 0.42); cam = { pos: [hd.x + 0.35, hd.y + 0.3, hd.z + 2.9], look: [hd.x + 0.05, hd.y + 0.2, hd.z], fov: 52 }; ring = true; pinned.push(T); };

  switch (n) {
    case 1: case 15: {
      q = 1; fps = 3; loopPic("shock"); caption = false;
      if (n === 1) hook(OV, "MAX GRAPHICS.", "3 FPS.", f); else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: both plots; Toast shoves the slider knob to the top: sparkles, rims, fireworks, three windows pop up. Pixi points down
      const a = S(2), sh = X.smooth(sp(a + 8, a + 22));
      belts(); fancy(q, fq); wins(winsUp, fq); R.knob.position.y = 0.9 + 1.0 * sh;
      R.win.forEach((w, i) => { if (f < a + 24) return; const s = X.back(X.span(f, a + 24 + i * 5, a + 30 + i * 5)); w.scale.setScalar(Math.max(0.01, s)); });
      T.pose({ pos: [STAND[0] + 0.6, 0, STAND[2] + 0.75], yaw: -2.2, armL: [-1.3 - 1.0 * sh, 0.1], armR: [-1.3 - 1.0 * sh, -0.1], elbowL: 0.3, elbowR: 0.3, face: sh > 0.5 ? "grin" : "happy" });
      const pt = X.smooth(sp(segF(1) - 6, segF(1) + 4));
      P.pose({ pos: [PIX[0] - 1.0, 0, PIX[2] + 1.4], yaw: -0.4, armR: [X.lerp(-0.2, -0.8, pt), -0.2], elbowR: 0.1, armL: [-0.2, 0.2], face: say("pixi", "deadpan"), head: [0.25 * pt, 0, 0] });
      cam = { pos: [0.6, 6.4, 8.6], look: [0.4, 1.4, -3.2], fov: 62 };
      break; }
    case 3: { // CU: Toast, smug, in jumps
      belts(); fancy(1, fq); wins(3, fq);
      const jx = [0, 0.25, -0.15][Math.floor(fq / stepFr) % 3];
      T.pose({ pos: [TP[0] + jx, 0, TP[2]], yaw: 0.25 + jx, armR: [-1.2, -0.4], elbowR: 1.6, face: sayQ("smug"), head: [0.05, 0.12, 0.08] });
      const hp = headPt(T, 0.35); cam = { pos: [TP[0] + 0.7, hp.y + 0.15, TP[2] + 3.4], look: [TP[0] + 0.1, hp.y + 0.15, TP[2]], fov: 50 };
      break; }
    case 4: case 5: { // MED: four jumps to COLLECT, lands one step past; then back: one step past on the other side; a donut jumps past
      belts(); fancy(1, fq); wins(3, fq);
      const a = S(n), u = Math.min(1, (fq - a) / (stepFr * 4)), from = n === 4 ? [TP[0] - 1.4, 0, TP[2] + 0.2] : [PAD[0] + 0.9, 0, PAD[2] + 0.1], to = n === 4 ? [PAD[0] + 0.9, 0, PAD[2] + 0.1] : [PAD[0] - 0.95, 0, PAD[2] + 0.1];
      const done = u >= 1, pos = [X.lerp(from[0], to[0], u), 0, X.lerp(from[2], to[2], u)];
      T.pose({ pos, yaw: n === 4 ? 1.3 : -1.3, ...walk(fq, done ? 0 : 1), legR: done && n === 4 ? -0.7 * Math.abs(Math.sin(fq * 0.3)) : undefined, face: n === 5 ? sayQ("angry") : done ? "angry" : "happy" });
      if (n === 5) { const d = R.dt[0]; d.position.set(X.lerp(PAD[0] - 1.6, PAD[0] + 1.6, Math.min(1, Math.floor((f - a) / stepFr) / 3)), 0.25, PAD[2] + 0.1); }
      cam = { pos: [PAD[0] - 0.2, 2.6, PAD[2] + 5.6], look: [PAD[0] - 0.2, 1.3, PAD[2] - 0.6], fov: 58 };
      break; }
    case 6: { // WIDE: the dropper lets go of one giant sparkling donut; it is at the top of the belt, then half-way
      belts(); fancy(1, fq); wins(3, fq); const a = S(6);
      if (fq >= a + 15) { const half = fq >= a + 45; R.giant.position.set(half ? 0.0 : BELT[0] + 0.2, BELT_Y + 0.3, BZ); R.giant.rotation.set(0, 0.3, 0); }
      T.pose({ pos: [PAD[0] - 0.95, 0, PAD[2] + 0.1], yaw: -1.3, face: "angry" });
      cam = { pos: [0.3, 3.4, 7.0], look: [0.0, 1.4, -1.5], fov: 60 };
      break; }
    case 7: { // CRASH: Toast's face, turning to look, one position late. Eyes pop
      belts(); fancy(1, fq); wins(3, fq); const a = S(7), ep = X.spring(sp(a + 15, a + 22)), turn = fq >= a + 15 ? 1 : 0;
      R.giant.position.set(0.0, BELT_Y + 0.3, BZ); R.giant.rotation.set(0, 0.3, 0);
      T.pose({ pos: [PAD[0] - 0.95, 0, PAD[2] + 0.1], yaw: -1.3 + 0.9 * turn, head: [0, -0.6 * turn, 0], face: turn ? "shock" : "angry", eyePop: ep, headScale: 1 + 0.08 * ep });
      const hp = headPt(T, 0.1); cam = { pos: [hp.x - 1.0, hp.y + 0.2, hp.z + 2.5], look: [hp.x - 0.1, hp.y + 0.1, hp.z], fov: 52 };
      if (f >= a + 15) shk = [a + 15, 0.05, 6]; skip.push(T);
      break; }
    case 8: { // the donut is on top of him: no frame in between. Fail screen
      belts(); fancy(1, fq); wins(3, fq); const a = S(8), HIT = a + 10;
      if (f < HIT) { R.giant.position.set(0.0, BELT_Y + 0.3, BZ); R.giant.rotation.set(0, 0.3, 0); T.pose({ pos: TP, yaw: 0.2, face: "shock", head: [0, -0.4, 0] }); }
      else { onToast(); squashed(f >= IMP ? "dizzy" : "shock"); }
      pinned.push(T); skip.push(T);
      cam = { pos: [TP[0] + 0.6, 2.6, TP[2] + 5.4], look: [TP[0] + 0.2, 1.5, TP[2] - 0.4], fov: 58 };
      if (f >= HIT && f < HIT + 6) shk = [HIT, 0.1, 6];
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 12); }
      break; }
    case 9: { // Pixi rolls in, smooth, and stops at the settings stand. PRO TIP
      belts(); fancy(1, fq); wins(3, fq); onToast(); squashed("dizzy"); pinned.push(T);
      const rk = X.smooth(sp(S(9), S(9) + 22)), px = X.lerp(STAND[0] - 3.0, STAND[0] + 0.3, rk), pz = STAND[2] + 1.0;
      P.boardAt([px, 0, pz], Math.PI / 2, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: 0.4, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [-1.0, 2.5, 5.6], look: [-1.0, 1.6, 0.0], fov: 60 };
      proTip(OV, X, f, wordF(4, "pro") - 2); skip.push(P);
      break; }
    case 10: { // Step 1: Pixi flips the switch AUTO -> MANUAL; the knob lights up
      belts(); fancy(1, fq); wins(3, fq); onToast(); squashed("dizzy"); R.knob.position.y = 1.9;
      const a = S(10), flip = wordF(5, "manual"); swOn = f >= flip; knobLit = f >= flip + 4;
      const reach = f >= flip - 8 && f < flip + 6;
      P.boardAt([0, -60, 0], 0, 0, 0, false);
      P.pose({ pos: [STAND[0] + 0.98, 0, STAND[2] - 0.08], yaw: -1.07, armR: [reach ? -2.4 : -0.3, -0.2], elbowR: 0.3, face: say("pixi", "deadpan") });
      cam = { pos: [STAND[0] + 1.5, 2.3, STAND[2] + 3.4], look: [STAND[0] + 0.3, 1.7, STAND[2]], fov: 56 };
      break; }
    case 11: { // Step 2: she pulls the knob down; fireworks stop, rims and sparkles go; Toast moves smoothly and crawls out
      const a = S(11), dn = X.smooth(sp(a + 10, a + 60)); q = 1 - dn; fps = Math.round(X.lerp(3, 40, dn)); swOn = true; knobLit = true; winsUp = 3;
      const fq2 = fps >= 40 ? f : Math.floor(f / (fps >= 12 ? 10 : 15)) * (fps >= 12 ? 10 : 15);
      belts(); fancy(q, fq2); wins(3, f); R.knob.position.y = 0.9 + 1.0 * q;
      const crawl = X.smooth(sp(a + 62, a + 100));
      R.giant.position.set(TP[0] + 0.3, 2.05 - 0.4 * crawl, TP[2] - 0.1); R.giant.rotation.set(0.15, 0.3, -0.1);
      if (crawl <= 0) squashed("dizzy"); else T.pose({ pos: [TP[0] + 1.4 * crawl, 0, TP[2] + 0.9 * crawl], yaw: 1.0, lean: 0.9 * (1 - crawl), armL: [-1.4 * (1 - crawl), 0.2], armR: [-1.4 * (1 - crawl) * Math.abs(Math.sin(f * 0.4)), -0.2], legL: 0.6 * Math.sin(f * 0.4) * (1 - crawl), face: "happy" });
      P.pose({ pos: [STAND[0] + 0.98, 0, STAND[2] - 0.08], yaw: -1.07, armR: [dn > 0 && dn < 1 ? -1.9 : -0.3, -0.2], elbowR: 0.3, face: say("pixi", "deadpan") });
      cam = { pos: [STAND[0] + 2.6, 3.0, STAND[2] + 5.0], look: [STAND[0] + 1.6, 1.6, STAND[2] - 0.6], fov: 60 };
      break; }
    case 12: { // Step 3: she pokes the three windows; each folds flat and drops
      q = 0; swOn = true; knobLit = true; R.knob.position.y = 0.9; belts(); fancy(0, f); const a = S(12), pk = [a + 16, a + 40, a + 64];
      R.win.forEach((w, i) => { const h = w.userData.home, fl = X.easeIn(sp(pk[i], pk[i] + 8)), dr = X.easeIn(sp(pk[i] + 8, pk[i] + 20)); w.position.set(h[0], h[1] - (h[1] + 0.4) * dr, h[2]); w.userData.fold.rotation.x = -1.5 * fl; w.scale.setScalar(dr >= 1 ? 0.01 : 1); });
      fps = f >= pk[2] + 20 ? 60 : f >= pk[1] + 20 ? 52 : f >= pk[0] + 20 ? 46 : 40;
      const cur = pk.findIndex((p) => f >= p - 10 && f < p + 10), tgt = cur >= 0 ? WIN[cur] : WIN[Math.max(0, pk.filter((p) => f >= p).length - 1)];
      const px = X.lerp(WIN[0][0], WIN[2][0], X.smooth(sp(a + 6, a + 66)));
      P.pose({ pos: [px, 0, WIN[0][2] + 1.3], yaw: Math.PI - 0.1, armR: [cur >= 0 ? -2.6 : -0.4, -0.1], elbowR: 0.1, face: say("pixi", "deadpan") });
      T.pose({ pos: [TP[0] + 1.6, 0, TP[2] + 0.9], yaw: 0.3, face: "happy", head: [-0.3, 0, 0] });
      cam = { pos: [0.3, 3.4, 6.2], look: [0.2, 2.6, -1.0], fov: 60 }; skip.push(P);
      break; }
    case 13: { // Recap; Pixi points
      q = 0; fps = 60; belts(); fancy(0, f); swOn = true; knobLit = true; R.knob.position.y = 0.9;
      const pt = X.smooth(sp(S(13) + 4, S(13) + 14)); P.boardAt([STAND[0] + 1.4, 0, STAND[2] + 1.8], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [STAND[0] + 1.0, 0, STAND[2] + 1.4], yaw: -0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      cam = { pos: [STAND[0] + 0.7, 1.5, STAND[2] + 5.2], look: [STAND[0] + 0.7, 2.55, STAND[2] + 1.4], fov: 56 };
      break; }
    case 14: { // Toast, smooth, steps on COLLECT first time: coins; looks at a plain donut, pulls a face; slams the knob to the top
      const a = S(14), slam = wordF(9, "all") + 2, sl = X.easeIn(sp(slam, slam + 5)); swOn = true; knobLit = true;
      q = sl; fps = 60; belts(); fancy(q, f); R.knob.position.y = 0.9 + 1.0 * sl;
      const wk = X.smooth(sp(a, a + 16)), go = X.smooth(sp(wordF(9, "one") - 10, slam - 2));
      const p1 = [PAD[0], 0, PAD[2] + 0.1], p2 = [STAND[0] + 0.6, 0, STAND[2] + 0.75];
      const pos = go > 0 ? [X.lerp(p1[0], p2[0], go), 0, X.lerp(p1[2], p2[2], go)] : [X.lerp(PAD[0] + 1.0, p1[0], wk), 0, p1[2]];
      T.pose({ pos, yaw: go > 0 ? -1.6 - 0.6 * go : -0.2, ...(go > 0 && go < 1 ? walk(f) : {}), armR: go >= 1 ? [-1.3 - 1.0 * sl, -0.1] : [-0.2, -0.1], face: say("toast", go > 0 ? "angry" : f > a + 30 ? "sad" : "grin") });
      const cp = [[PAD[0] - 0.3, 1.6, PAD[2]], f - (a + 16)], cp2 = [[PAD[0] + 0.3, 1.8, PAD[2]], f - (a + 22)];
      [cp, cp2].forEach(([p, d]) => { if (d < 0 || d > 24) return; const v = V().set(...p); OV.push((g, w, h) => { const pp = proj(v, w, h); if (!pp) return; const k = w / 1080, tt = d / 24; g.save(); g.globalAlpha = tt < 0.7 ? 1 : 1 - (tt - 0.7) / 0.3; g.font = F(84, k); g.textAlign = "center"; g.lineJoin = "round"; g.lineWidth = 16 * k; g.strokeStyle = INK; g.strokeText("+$", pp[0], pp[1] - 110 * tt * k); g.fillStyle = "#4dff6a"; g.fillText("+$", pp[0], pp[1] - 110 * tt * k); g.restore(); }); });
      cam = { pos: [-0.4, 2.9, 5.8], look: [-0.6, 1.5, -0.4], fov: 62 };
      break; }
  }
  R.swKnob.position.x = swOn ? 0.1 : -0.1; R.knob.material = knobLit ? R.knobOn : R.knobOff;
  unclip([T, P], { gap: 0.15, skip, pinned });
  // HUD
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`FPS: ${fps}`, 92, 70, 1, fps >= 60 ? "#4dff6a" : fps < 15 ? "#ff6a5a" : "#ffe14a"));
  if (ring) { const hp = headPt(T, 0.55); OV.push((g, w, h) => { const p = proj(V().set(hp.x, hp.y + 0.15, hp.z + 0.46), w, h); if (!p) return; const k = w / 1080; g.save(); g.translate(p[0], p[1]); g.rotate(f * 0.35); g.lineCap = "round"; g.lineWidth = 16 * k; g.strokeStyle = "rgba(255,255,255,0.35)"; g.beginPath(); g.arc(0, 0, 46 * k, 0, 7); g.stroke(); g.strokeStyle = "#ffffff"; g.beginPath(); g.arc(0, 0, 46 * k, 0, 1.9); g.stroke(); g.restore(); }); }
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("LAG", pop(wordF(8, "comment") - 2, 8)));
  if (shk) { const qq = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + qq[i]); }
  return { cam, light: "day", grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
