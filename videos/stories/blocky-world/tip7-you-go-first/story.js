// Toast & Pixi · TIP 7 "You Go First" (Don't Be Toast) — built from scripts/TIPS-2_series.md (14 shots)
import { makeToast, makePixi, makeDonutsaurus, blocky, drawFace } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, fit, card, label, chip, nameTag, failScreen, proTip, stepCards, hook, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 14, FAIL = 7;
const CARDS = [["ONLY USE THE", "OFFICIAL TRADE FEATURE"], ['"YOU GO FIRST" =', "SAY NO", 1], ["OUTSIDE DEALS", "CAN'T BE ENFORCED"]];
// ---------- layout (back wall z = -5) ----------
const H = 4.8;
const LKP = [-1.55, 0, -4.35], LKY = 0.12, LW = 1.6, LH = 2.5, LD = 1.05;   // locker TOAST'S ACCOUNT
const DOORX = 0.2;
const TBL = [1.6, 0, -1.5];                                           // trade table
const TP = [-0.55, 0, -2.45], FBP = [0.75, 0, -2.6];                    // trade spot, far from the table
const BIN = [-2.4, 0, -1.2];

const GOLD = (E) => E.mat("#ffc21a", { emissive: "#6a4a00" });
function cap(E, gold) { const g = E.group(null, [0, -50, 0]), r = gold ? GOLD(E) : E.mat("#e8313a"); E.box(1.06, 0.3, 0.98, r, [0, 0, -0.02], { parent: g }); E.box(0.98, 0.05, 0.5, gold ? E.mat("#e0a000") : E.mat("#b81f28"), [0, 0.01, 0.66], { parent: g }); E.box(0.16, 0.08, 0.16, E.mat("#ffffff"), [0, 0.3, -0.02], { parent: g }); return g; }
function rideBoard(E) { const g = E.group(null, [0, -50, 0]); E.box(0.62, 0.07, 1.5, GOLD(E), [0, 0.12, 0], { parent: g, center: true }); for (const z of [-0.5, 0.5]) for (const x of [-0.24, 0.24]) E.cyl(0.08, 0.08, 0.07, E.mat("#23232e"), [x, 0.05, z], { parent: g, seg: 12, rot: [0, 0, Math.PI / 2] }); return g; }
function crown(E) { const g = E.group(null, [0, 0, 0]), m = GOLD(E); E.box(0.5, 0.12, 0.5, m, [0, 0, 0], { parent: g }); for (const [x, z] of [[-0.2, 0], [0.2, 0], [0, -0.2], [0, 0.2]]) E.box(0.1, 0.18, 0.1, m, [x, 0.12, z], { parent: g }); return g; }
function paper(E, l1, l2, w = 0.5, h = 0.36) { const t = card(E, 512, 368, (g, W, Hh) => { g.fillStyle = "#fffdf2"; g.fillRect(0, 0, W, Hh); g.strokeStyle = "#9fc3e8"; g.lineWidth = 4; for (let y = 90; y < Hh; y += 60) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
    g.fillStyle = "#1d2a8a"; g.textAlign = "center"; g.textBaseline = "middle"; g.save(); g.translate(W / 2, Hh / 2); g.rotate(-0.06); fit(g, l1, 150, W - 50); g.fillText(l1, 0, -70); g.fillStyle = "#d61f1f"; fit(g, l2, 96, W - 50); g.fillText(l2, 0, 70); g.restore(); });
  const g = E.group(null, [0, -50, 0]); E.plane(w, h, E.flat("#ffffff", { map: t, side: E.THREE.DoubleSide }), [0, 0, 0], { parent: g, noink: true }); return g; }
function dragonBox(E, txt, s = 1) { const g = E.group(null, [0, -50, 0]), cb = E.mat("#c8975a"), cbD = E.mat("#a87a44");
  const side = card(E, 512, 512, (c, w, h) => { c.fillStyle = "#c8975a"; c.fillRect(0, 0, w, h); c.fillStyle = "#2a1a0e"; for (const [x, y] of [[90, 80], [180, 70], [330, 80], [420, 70]]) { c.beginPath(); c.arc(x, y, 18, 0, 7); c.fill(); }
    c.fillStyle = "#d61f1f"; c.textAlign = "center"; c.textBaseline = "middle"; c.save(); c.translate(w / 2, 300); c.rotate(-0.05); const lines = txt.split("|"); lines.forEach((l, i) => { fit(c, l, 120, w - 50); c.fillText(l, 0, (i - (lines.length - 1) / 2) * 120); }); c.restore(); });
  const fm = E.mat("#ffffff", { map: side });
  E.box(0.7 * s, 0.6 * s, 0.6 * s, [cb, cb, cbD, cb, fm, cb], [0, 0, 0], { parent: g, center: true });
  g.lid = E.group(g, [0, 0.3 * s, -0.3 * s]); E.box(0.72 * s, 0.05 * s, 0.62 * s, cbD, [0, 0.02 * s, 0.31 * s], { parent: g.lid, center: true });
  E.box(0.64 * s, 0.02, 0.54 * s, E.mat("#3a2412"), [0, 0.28 * s, 0], { parent: g, center: true, noShadow: true });    // dark empty inside
  return g; }
function robot(E) { const g = E.group(null, [0, -50, 0]), m = E.mat("#9aa7b8"), d = E.mat("#5b6b80"); E.box(0.22, 0.24, 0.16, m, [0, 0.12, 0], { parent: g }); E.box(0.16, 0.14, 0.14, m, [0, 0.36, 0], { parent: g }); E.box(0.03, 0.1, 0.03, d, [0, 0.5, 0], { parent: g }); E.sphere(0.03, E.mat("#ff3b3b"), [0, 0.56, 0], { parent: g }); for (const x of [-0.04, 0.04]) E.box(0.03, 0.03, 0.02, E.mat("#7fe0ff"), [x, 0.39, 0.075], { parent: g, center: true }); return g; }
function donut(E) { const { THREE } = E, g = E.group(null, [0, -50, 0]); const d = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.055, 8, 16), E.mat("#ff7fb8")); d.rotation.x = -Math.PI / 2; d.position.y = 0.06; g.add(d); return g; }
function mkHand(E) { const g = E.group(null, [0, -50, 0]), skin = E.mat("#d8d4e8"); const w = E.group(g, [0, 0, 0]);
  E.box(1.2, 3.2, 1.0, E.mat("#3a3550"), [0, 0, -2.0], { parent: w, rot: [Math.PI / 2, 0, 0] }); E.box(1.3, 0.3, 1.1, E.mat("#ffffff"), [0, -0.15, -0.35], { parent: w, rot: [Math.PI / 2, 0, 0] });
  E.box(1.5, 0.6, 1.5, skin, [0, -0.3, 0.45], { parent: w }); [-0.54, -0.18, 0.18, 0.54].forEach((x, i) => E.box(0.32, 0.45, 0.95, skin, [x, -0.2, 1.6 - (i === 3 ? 0.15 : 0)], { parent: w })); E.box(0.36, 0.4, 0.7, skin, [0.92, -0.1, 0.5], { parent: w, rot: [0, 0.5, 0] });
  return g; }

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  // Freebie (TIP 1 rig)
  R.F = solid(blocky(E, { skin: "#efc9a4", shirt: "#8d929c", sleeve: "#8d929c", cuff: "#6f747e", pants: "#3a3d48", shoe: "#23232e",
    face: { skin: "#efc9a4", iris: "#222", brow: "#3a3a3a" },
    build: (P, E, M) => { const { HW, HH, HD, TH } = P.dims, hood = M("#8d929c"), dark = M("#6f747e"), blk = M("#111116");
      E.box(HW + 0.16, 0.14, HD + 0.14, hood, [0, HH - 0.02, -0.03], { parent: P.head }); E.box(HW + 0.16, HH + 0.06, 0.14, hood, [0, 0, -HD / 2 - 0.03], { parent: P.head });
      for (const s of [-1, 1]) E.box(0.1, HH + 0.04, HD * 0.82, hood, [s * (HW / 2 + 0.03), 0, -0.1], { parent: P.head });
      E.box(0.5, 0.24, 0.05, dark, [0, 0.1, 0.24], { parent: P.torso }); E.box(0.84, 0.1, 0.5, dark, [0, 0, 0], { parent: P.torso });
      for (const s of [-1, 1]) E.box(0.36, 0.28, 0.05, blk, [s * 0.22, 0.47, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.2, 0.05, 0.04, blk, [0, 0.55, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.1, 0.18, 0.11, M("#efc9a4"), [0, -0.58, 0.04], { parent: P.elbows[1], center: true }); } }));
  R.F.cap = cap(E, true); R.F.head.add(R.F.cap); R.F.cap.position.set(0, R.F.dims.HH + 0.06, 0); R.F.cap.visible = false;
  // the kid (step 1)
  R.K = solid(blocky(E, { skin: "#c98d62", shirt: "#3f8ad8", sleeve: "#3f8ad8", pants: "#2c3042", shoe: "#f4f4f4", face: { skin: "#c98d62", iris: "#3a2a22", brow: "#4a3020" },
    build: (P, E, M) => { const { HW, HH, HD } = P.dims; E.box(HW + 0.1, 0.16, HD + 0.06, M("#3f8ad8"), [0, HH - 0.06, -0.02], { parent: P.head }); } }));
  // room
  S.room({ w: 10, d: 10, h: H, wall: T.wallpaper("#ffd1e3", "#ffc2da", "stripe"), floor: T.tiles("#fff6fb", "#ffb3d4", 10), floorRep: 0.3, window: false, door: false, ceiling: true });
  E.box(10, 0.5, 0.1, E.mat("#ff7fb8"), [0, 0, -4.94]);
  const sign = card(E, 1024, 256, (g, w, h) => { g.fillStyle = "#3a1240"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 60); g.fill(); g.lineWidth = 14; g.strokeStyle = "#ff4fa3"; g.stroke(); g.font = F(118); g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = "#ff7fd0"; g.shadowBlur = 30; g.fillStyle = "#fff0fa"; g.fillText("DONUT PLANET", w / 2 + 50, h / 2 + 6); g.shadowBlur = 0; g.lineWidth = 16; g.strokeStyle = "#ffe14a"; g.beginPath(); g.arc(120, h / 2, 52, 0, 7); g.stroke(); g.strokeStyle = "#19e0c6"; g.beginPath(); g.ellipse(120, h / 2, 92, 26, -0.3, 0, 7); g.stroke(); });
  E.plane(3.4, 0.85, E.flat("#ffffff", { map: sign, fog: false }), [0.2, 3.95, -4.93], { noink: true });
  E.plane(1.3, 2.6, E.flat("#1a1630"), [DOORX, 1.3, -4.97], { noink: true }); for (const x of [DOORX - 0.72, DOORX + 0.72]) E.box(0.14, 2.75, 0.14, E.mat("#ffffff"), [x, 0, -4.92]); E.box(1.58, 0.16, 0.14, E.mat("#ffffff"), [DOORX, 2.68, -4.92]);
  R.door = E.group(null, [DOORX - 0.65, 0, -4.9]); E.box(1.28, 2.56, 0.06, E.mat("#ff7fb8"), [0.64, 0, 0], { parent: R.door }); E.box(0.5, 0.7, 0.02, E.mat("#ffd1e3"), [0.64, 1.5, 0.035], { parent: R.door }); E.sphere(0.06, E.mat("#ffe14a"), [1.12, 1.2, 0.07], { parent: R.door });
  const ic = ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"];
  for (const y of [1.6, 2.3]) { E.box(1.9, 0.08, 0.5, E.mat("#ffffff"), [3.6, y, -4.7]); for (let i = 0; i < 4; i++) { const d = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.07, 6, 12), E.mat(ic[(i + Math.round(y * 3)) % 6])); d.rotation.x = -Math.PI / 2 + 0.3; d.position.set(3.6 - 0.65 + i * 0.43, y + 0.12, -4.62); E.add(d); } }
  S.counter(4.0, -2.6, { w: 1.5, col: "#ff7fb8", top: "#fff6fb" });
  // ---- the locker: TOAST'S ACCOUNT, three RARE things under glass domes ----
  const metal = E.mat("#5b8fd0"), inn = E.mat("#e6eef7");
  R.LK = E.group(null, LKP, LKY);
  E.box(LW, LH, 0.06, inn, [0, 0, -LD / 2 + 0.03], { parent: R.LK });
  for (const s of [-1, 1]) E.box(0.08, LH, LD, metal, [s * (LW / 2 - 0.04), 0, 0], { parent: R.LK });
  E.box(LW, 0.1, LD, metal, [0, LH - 0.1, 0], { parent: R.LK }); E.box(LW, 0.12, LD, metal, [0, 0, 0], { parent: R.LK });
  const SHELVES = [0.12, 0.92, 1.68];
  for (const y of SHELVES.slice(1)) E.box(LW - 0.16, 0.05, LD - 0.06, E.mat("#ffffff"), [0, y - 0.05, 0], { parent: R.LK });
  const plateT = card(E, 1024, 320, (g, w, h) => { g.fillStyle = "#1d2a52"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffe14a"; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffe14a"; fit(g, "TOAST'S", 140, w - 80); g.fillText("TOAST'S", w / 2, 95); g.fillStyle = "#ffffff"; fit(g, "ACCOUNT", 140, w - 80); g.fillText("ACCOUNT", w / 2, 225); });
  E.box(LW + 0.16, 0.5, 0.06, [metal, metal, metal, metal, E.mat("#ffffff", { map: plateT }), metal], [0, LH, LD / 2 - 0.03], { parent: R.LK });
  R.lkDoor = E.group(R.LK, [-LW / 2, 0, LD / 2 + 0.02]);
  for (const [w, h, x, y] of [[0.07, LH - 0.12, 0.035, 0.06], [0.07, LH - 0.12, LW - 0.035, 0.06], [LW, 0.07, LW / 2, 0.06], [LW, 0.07, LW / 2, LH - 0.13]]) E.box(w, h, 0.05, E.mat("#cfd8e6"), [x, y, 0], { parent: R.lkDoor });
  E.box(0.06, 0.4, 0.08, E.mat("#23232e"), [LW - 0.14, 1.0, 0.05], { parent: R.lkDoor });
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(LW - 0.1, LH - 0.24), new THREE.MeshPhysicalMaterial({ color: "#dff4ff", transparent: true, opacity: 0.2, roughness: 0.05, metalness: 0, side: THREE.DoubleSide, depthWrite: false }));
  gl.position.set(LW / 2, LH / 2 - 0.03, 0); gl.userData.noink = true; R.lkDoor.add(gl);
  const rareT = card(E, 256, 110, (g, w, h) => { g.fillStyle = "#e0262b"; g.beginPath(); g.roundRect(4, 4, w - 8, h - 8, 24); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "RARE", 80, w - 30); g.fillText("RARE", w / 2, h / 2 + 4); });
  const domeM = new THREE.MeshPhysicalMaterial({ color: "#e8f8ff", transparent: true, opacity: 0.25, roughness: 0.05, side: THREE.DoubleSide, depthWrite: false });
  R.slots = [];
  const mkSlot = (sh, obj) => { const g = E.group(R.LK, [0, SHELVES[sh] + 0.01, -0.02]); E.cyl(0.36, 0.38, 0.06, E.mat("#ffffff"), [0, 0, 0], { parent: g, seg: 20 });
    const d = new THREE.Mesh(new THREE.SphereGeometry(0.34, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), domeM); d.position.y = 0.06; d.scale.y = 1.35; d.userData.noink = true; g.add(d);
    E.plane(0.3, 0.13, E.flat("#ffffff", { map: rareT }), [0, 0.035, 0.38], { parent: g, noink: true });
    g.add(obj); g.item = obj; R.slots.push(g); return g; };
  const capS = cap(E, true); capS.scale.setScalar(0.45); capS.position.set(0, 0.08, 0); mkSlot(2, capS);
  R.plush = makeDonutsaurus(E); const plushG = E.group(null, [0, 0, 0]); mkSlot(1, plushG);
  const bS = rideBoard(E); bS.scale.setScalar(0.3); bS.position.set(0, 0.06, 0); bS.rotation.set(0, 0.6, 0); mkSlot(0, bS);
  R.plushCrown = crown(E); R.plush.head.add(R.plushCrown); R.plushCrown.position.set(0, 0.3, 0); R.plushCrown.scale.setScalar(0.9);
  // props
  R.capHand = cap(E, true); R.capHand.scale.setScalar(0.55);
  R.ride = rideBoard(E); R.boardHand = rideBoard(E); R.boardHand.scale.setScalar(0.55);
  R.box = dragonBox(E, "DRAGON|INSIDE"); R.box2 = dragonBox(E, "2 DRAGONS|INSIDE", 1.35);
  R.iou1 = paper(E, "IOU", "1 DRAGON"); R.iou2 = paper(E, "IOU", "1 DRAGON");
  R.ball = E.sphere(0.11, E.mat("#fffdf2"), [0, -50, 0]);
  R.robot = robot(E); R.donut = donut(E);
  R.hand = mkHand(E);
  // bin
  E.cyl(0.32, 0.27, 0.62, E.mat("#5b6b80"), BIN, { seg: 18 }); E.cyl(0.29, 0.29, 0.02, E.mat("#23232e"), [BIN[0], 0.62, BIN[2]], { seg: 18 });
  // ---- the trade table ----
  R.TB = E.group(null, TBL, 0);
  E.cyl(0.12, 0.2, 0.8, E.mat("#ffffff"), [0, 0, 0], { parent: R.TB, seg: 16 }); E.cyl(0.42, 0.45, 0.06, E.mat("#ffffff"), [0, 0, 0], { parent: R.TB, seg: 20 });
  R.top = E.group(R.TB, [0, 0.8, 0]);
  E.cyl(0.85, 0.85, 0.08, E.mat("#19e0c6"), [0, 0, 0], { parent: R.top, seg: 32 });
  for (const s of [-1, 1]) { E.box(0.62, 0.05, 0.5, E.mat("#ffffff"), [s * 0.42, 0.08, 0], { parent: R.top, center: true }); E.box(0.64, 0.08, 0.04, E.mat("#ff7fb8"), [s * 0.42, 0.1, 0.25], { parent: R.top, center: true }); E.box(0.64, 0.08, 0.04, E.mat("#ff7fb8"), [s * 0.42, 0.1, -0.25], { parent: R.top, center: true }); }
  E.box(0.04, 0.14, 0.9, E.mat("#ffffff"), [0, 0.08, 0], { parent: R.top, center: true });
  const accT = card(E, 256, 120, (g, w, h) => { g.fillStyle = "#ffffff"; g.fillRect(0, 0, w, h); g.fillStyle = "#1f8a36"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "ACCEPT", 86, w - 20); g.fillText("ACCEPT", w / 2, h / 2 + 4); });
  R.btn = [];
  for (const s of [-1, 1]) { const g = E.group(R.TB, [s * 1.12, 0, 0.32]); E.box(0.12, 0.9, 0.12, E.mat("#ffffff"), [0, 0, 0], { parent: g }); E.box(0.36, 0.08, 0.3, E.mat("#ffffff"), [0, 0.9, 0], { parent: g });
    const b = E.cyl(0.1, 0.1, 0.07, E.mat(GREEN, { emissive: "#0a4a18" }), [0, 0.98, 0], { parent: g, seg: 16 }); E.plane(0.3, 0.14, E.flat("#ffffff", { map: accT }), [0, 0.93, 0.16], { parent: g, noink: true }); R.btn.push(b); }
  const tsT = card(E, 1024, 360, (g, w, h) => { g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 14; g.strokeStyle = GREEN; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#1f8a36"; fit(g, "TRADE TABLE", 150, w - 80); g.fillText("TRADE TABLE", w / 2, 120); g.fillStyle = INK; fit(g, "BOTH SIDES ON THE TABLE", 90, w - 80); g.fillText("BOTH SIDES ON THE TABLE", w / 2, 255); });
  const sg = E.group(R.TB, [0, 0, -0.75]); E.box(0.07, 2.05, 0.07, E.mat("#8a6a46"), [0, 0, 0], { parent: sg }); E.box(1.5, 0.53, 0.04, [E.mat("#ffffff"), E.mat("#ffffff"), E.mat("#ffffff"), E.mat("#ffffff"), E.mat("#ffffff", { map: tsT }), E.mat("#ffffff")], [0, 1.85, 0.05], { parent: sg });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, F: FB, K } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 30; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, light = ["interior", "night", 0.3], grade = null, caption = true, skip = [], pinned = [];
  // ---- reset ----
  [T, P, FB, K].forEach((q) => q.pose({ visible: false })); P.boardAt([3.8, 0.0, -0.4], 0.3, 0, 0, false);
  FB.cap.visible = false; R.plushCrown.visible = true;
  [R.capHand, R.ride, R.boardHand, R.box, R.box2, R.iou1, R.iou2, R.ball, R.robot, R.donut, R.hand].forEach((o) => { o.position.set(0, -50, 0); o.rotation.set(0, 0, 0); }); R.iou1.scale.setScalar(1);
  R.box.lid.rotation.x = 0; R.box2.lid.rotation.x = 0; R.top.rotation.y = 0; R.btn.forEach((b) => (b.position.y = 0.98));
  R.door.rotation.y = 0; R.lkDoor.rotation.y = 0; R.LK.position.set(...LKP);
  let left = 3;                                       // RARE items still in the locker
  const V = () => new THREE.Vector3();
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const torsoPt = (rig, y, z) => { rig.root.updateMatrixWorld(true); return rig.torso.localToWorld(V().set(0, y, z)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const at = (o, v, yaw = 0, rx = 0, rz = 0) => { o.position.copy(v); o.rotation.set(rx, yaw, rz, "YXZ"); };
  const lkLocal = (x, y, z) => { R.LK.updateMatrixWorld(true); return R.LK.localToWorld(new THREE.Vector3(x, y, z)); };
  const lockerOpen = (k) => (R.lkDoor.rotation.y = -1.95 * k);
  const setLeft = (k) => { left = k; R.slots[2].item.visible = k >= 3; R.slots[1].item.visible = k >= 2; R.slots[0].item.visible = k >= 1; if (k >= 2) { R.LK.updateMatrixWorld(true); const v = R.slots[1].localToWorld(V().set(0, 0.07, 0)); R.plush.pose({ pos: [v.x, v.y, v.z], scale: 0.17, yaw: LKY }); R.plush.root.visible = true; } else R.plush.root.visible = false; };
  const plushAt = (pos, yaw = 0, s = 0.17) => { R.plush.pose({ pos, scale: s, yaw }); R.plush.root.visible = true; };
  let tagFB = false;
  // Freebie holds the box in front of his chest (left arm hugs it), right thumb up
  const fbBox = (pos, yaw, face, o = {}) => { FB.pose({ pos, yaw, armL: [-1.15, -0.45], elbowL: 1.3, armR: [-0.55, 0.25], elbowR: 1.95, face, ...o }); const v = torsoPt(FB, 0.42, 0.62); at(R.box, v, yaw); };
  // the loop picture: CU of Toast's face, IOU beside his cheek, open empty locker behind his head
  const LPOS = () => lkLocal(0.25, 0, LD / 2 + 1.35);
  const loopPic = (face) => { setLeft(0); lockerOpen(1); const p = LPOS(); T.pose({ pos: [p.x, 0, p.z], yaw: LKY + 0.2, armR: [-1.2, -0.25], elbowR: 1.3, armL: [0.05, 0.15], head: [0.05, -0.1, 0.06], face });
    R.plush.root.visible = false;
    const hd = headPt(T, 0.2); const yw = LKY + 0.45; cam = { pos: [hd.x + Math.sin(yw) * 2.75, hd.y + 0.3, hd.z + Math.cos(yw) * 2.75], look: [hd.x - 0.3, hd.y - 0.3, hd.z], fov: 52 };
    const cp = V().set(...cam.pos), fw = V().set(...cam.look).sub(cp).normalize(), rt = V().crossVectors(fw, V().set(0, 1, 0)).normalize(), upv = V().crossVectors(rt, fw); at(R.iou1, cp.clone().add(fw.multiplyScalar(1.6)).add(rt.multiplyScalar(0.27)).add(upv.multiplyScalar(-0.2)), yw, -0.1, -0.15); R.iou1.scale.setScalar(0.75); pinned.push(T); };
  const toastAt = (face, o = {}) => T.pose({ pos: TP, yaw: 1.0, armL: [0.05, 0.12], armR: [0.05, 0.12], face, ...o });
  const fbAt = (face, o = {}) => FB.pose({ pos: FBP, yaw: -1.0, armL: [0.1, 0.1], armR: [-0.55, 0.25], elbowR: 1.95, face, ...o });
  const tradeCam = { pos: [0.1, 2.0, 2.4], look: [0.1, 1.45, -2.55], fov: 54 };
  setLeft(3);

  switch (n) {
    case 1: case 14: {
      loopPic(n === 1 ? say("toast", "scared") : "scared");
      caption = false; if (n === 1) hook(OV, "HE WENT", "FIRST", f);
      else if (fs < 6) shk = [S(14), 0.12, 6];
      break; }
    case 2: { // WIDE: full locker, trade table; Pixi pats a tray; Freebie in the doorway hugging the box, shakes his head
      const pat = segF(1), pk = Math.max(0, Math.sin(X.clamp((f - pat) / 10) * Math.PI)) * (f < pat + 30 ? 1 : 0);
      P.boardAt([TBL[0] + 1.3, 0, TBL[2] + 0.9], 0.4, 0, 0, true);
      P.pose({ pos: [TBL[0] + 0.8, 0, TBL[2] + 0.3], yaw: -0.9, armL: [-0.1, 0.1], armR: [-1.05 - 0.15 * pk, 0.1], elbowR: 0.4, head: [0.1, -0.35, 0], face: say("pixi", "deadpan") });
      const fl = segF(2), shake = f >= fl ? Math.sin((f - fl) * 0.45) * 0.35 * (f < fl + 50 ? 1 : 0) : 0;
      R.door.rotation.y = -1.25 * X.smooth(sp(S(2), S(2) + 10));
      fbBox([DOORX, 0, -4.15], 0.15, say("freebie", "grin"), { head: [0, shake, 0] }); tagFB = true;
      toastAt("happy", { pos: [-0.85, 0, -2.0], yaw: 0.5, head: [0, 0.3, 0] });
      cam = { pos: [0.55, 3.0, X.lerp(4.8, 4.5, Math.min(1, fs / 110))], look: [0.55, 1.4, -2.6], fov: 64 };
      break; }
    case 3: { // CU: Toast, smug, already holding the gold cap
      toastAt(say("toast", "smug"), { yaw: 0.35, armR: [-0.85, -0.1], elbowR: 0.7, head: [-0.06, 0.1, 0.05] }); setLeft(2); left = 3;
      at(R.capHand, handPt(T, 1, 0.58, 0.2), 0.35);
      const hp = headPt(T, 0.35); cam = { pos: [hp.x + 0.6, hp.y + 0.05, hp.z + 2.9], look: [hp.x + 0.2, hp.y - 0.55, hp.z], fov: 50 };
      break; }
    case 4: { // MED: Toast hands the cap across, far from the table; Freebie puts it on, hands him a note
      const a = S(4), give = X.smooth(sp(a + 2, a + 16)), on = X.smooth(sp(a + 18, a + 30)), note = X.smooth(sp(a + 34, a + 50));
      setLeft(2);
      toastAt("happy", { armR: [X.lerp(-1.1, -1.5, give) + 0.4 * note, -0.1], elbowR: X.lerp(0.9, 0.2, give) });
      fbAt("grin", { armL: [X.lerp(0.1, -1.4, give) - 1.3 * on * (1 - note) + 1.3 * note * 0, 0.1], elbowL: X.lerp(0, 0.3, give) + 1.4 * on, armR: f < a + 34 ? [-0.55, 0.25] : [X.lerp(-0.55, -1.45, note), 0.1], elbowR: f < a + 34 ? 1.95 : X.lerp(1.95, 0.25, note) });
      fbBoxGround();
      if (f < a + 18) at(R.capHand, give < 1 ? handPt(T, 1, 0.58, 0.2).lerp(handPt(FB, 0, 0.58, 0.2), give) : handPt(FB, 0, 0.58, 0.2), 1.0);
      else if (on < 1) at(R.capHand, handPt(FB, 0, 0.58, 0.2).lerp(headPt(FB, 0.62), on), -1.0);
      FB.cap.visible = on >= 1;
      if (f >= a + 34) at(R.iou1, handPt(FB, 1, 0.6, 0.15).lerp(handPt(T, 1, 0.6, 0.15), X.smooth(sp(a + 48, a + 60))), 0.4, -0.3);
      tagFB = true; cam = tradeCam;
      break; }
    case 5: { // MED: the skateboard goes the same way; Freebie stands on it; second note. The box has not moved
      const a = S(5), give = X.smooth(sp(a + 2, a + 16)), drop = X.smooth(sp(a + 18, a + 28)), note = X.smooth(sp(a + 46, a + 60));
      setLeft(1); FB.cap.visible = true; fbBoxGround();
      at(R.iou1, handPt(T, 0, 0.58, 0.15), 1.0, -0.4);
      toastAt("happy", { armR: [X.lerp(-1.1, -1.5, give), -0.1], elbowR: X.lerp(0.9, 0.2, give), armL: [-0.7, 0.1], elbowL: 0.6 });
      const up = 0.19 * drop;
      fbAt(say("freebie", "grin"), { pos: [FBP[0], up, FBP[2]], armL: [X.lerp(0.1, -1.4, give) * (1 - drop), 0.1], elbowL: 0.3 * (1 - drop), armR: f < a + 46 ? [-0.55, 0.25] : [X.lerp(-0.55, -1.45, note), 0.1], elbowR: f < a + 46 ? 1.95 : X.lerp(1.95, 0.25, note) });
      if (f < a + 18) { const p = give < 1 ? handPt(T, 1, 0.58, 0.2).lerp(handPt(FB, 0, 0.58, 0.2), give) : handPt(FB, 0, 0.58, 0.2); at(R.boardHand, p, 1.0, 0.3); }
      else at(R.ride, V().set(FBP[0], 0.0 + 0.4 * (1 - drop), FBP[2]), -1.0);
      if (f >= a + 46) at(R.iou2, handPt(FB, 1, 0.6, 0.15).lerp(handPt(T, 1, 0.6, 0.15), X.smooth(sp(a + 58, a + 70))), 0.4, -0.3);
      tagFB = true; cam = tradeCam;
      break; }
    case 6: { // CRASH: Toast has handed over the plush and holds the box; lifts the lid: empty. Eyes pop
      setLeft(0); const a = S(6), lid = X.smooth(sp(a + 2, a + 10)), ep = X.spring(sp(a + 12, a + 24)), z = X.back(sp(a + 2, a + 10));
      T.pose({ pos: TP, yaw: 0.3, armL: [-1.25, -0.35], elbowL: 0.9, armR: [-1.25 - 0.9 * lid, 0.35], elbowR: 0.9 - 0.4 * lid, head: [0.4 * (1 - ep * 0.8), 0, 0], face: f >= a + 11 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.1 * ep });
      const bp = torsoPt(T, 0.35, 0.72); at(R.box, bp, 0.3); R.box.lid.rotation.x = -1.9 * lid;
      const hy = T.dims.H - T.dims.HH / 2;
      cam = { pos: [TP[0] + X.lerp(1.5, 0.9, z), X.lerp(3.2, hy + 0.2, z), TP[2] + X.lerp(3.6, 3.0, z)], look: [TP[0] + 0.15, X.lerp(1.2, hy - 0.5, z), TP[2]], fov: X.lerp(52, 46, z) };
      if (f >= a + 11) shk = [a + 11, 0.05, 6];
      break; }
    case 7: { // Freebie rolls out of the door on the board, cap on, plush under his arm, thumb up. Fail screen
      setLeft(0); FB.cap.visible = true; const a = S(7), HIT = IMP - 2, roll = X.easeIn(sp(a + 2, a + 26));
      const p0 = [FBP[0], 0, FBP[2]], p1 = [DOORX, 0, -5.3], pos = [X.lerp(p0[0], p1[0], roll), 0.19, X.lerp(p0[2], p1[2], roll)], yw = Math.PI - 0.5 * (1 - roll);
      R.door.rotation.y = -1.25;
      FB.pose({ pos, yaw: yw, armL: [-0.5, -0.2], elbowL: 1.2, armR: [-0.55, 0.25], elbowR: 1.95, head: [0, Math.PI * 0.85, 0], face: "grin" });
      at(R.ride, V().set(pos[0], 0, pos[2]), yw); plushAt(torsoPt(FB, 0.3, 0.35).add(V().set(0, -0.1, 0)), yw, 0.15);
      T.pose({ pos: TP, yaw: 0.6, armL: [-1.25, -0.35], elbowL: 0.9, armR: [-0.9, 0.3], elbowR: 0.9, face: f >= IMP ? "dizzy" : "sad" });
      at(R.box, torsoPt(T, 0.35, 0.72), 0.6); R.box.lid.rotation.x = -1.9; at(R.iou1, handPt(T, 1, 0.58, 0.2), 0.6, -0.2); at(R.iou2, handPt(T, 1, 0.58, 0.26).add(V().set(0.06, 0.05, 0.03)), 0.7, -0.3, 0.2);
      tagFB = f < a + 18; skip.push(FB);
      cam = { pos: [0.6, 2.2, 2.0], look: [-0.1, 1.4, -3.2], fov: 56 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 7); }
      break; }
    case 8: { // Pixi rolls in and stops at the trade table. PRO TIP
      setLeft(0); lockerOpen(1);
      T.pose({ pos: TP, yaw: 0.6, armL: [-1.25, -0.35], elbowL: 0.9, armR: [-0.9, 0.3], elbowR: 0.9, face: "sad" }); at(R.box, torsoPt(T, 0.35, 0.72), 0.6); R.box.lid.rotation.x = -1.9; at(R.iou1, handPt(T, 1, 0.58, 0.2), 0.6, -0.2);
      const a = S(8), rk = X.smooth(sp(a, a + 22)), px = X.lerp(4.6, TBL[0] + 0.95, rk), pz = X.lerp(0.2, TBL[2] + 0.45, rk);
      P.boardAt([px, 0, pz], Math.PI / 2 + 0.15, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: -0.5, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [0.9, 2.1, 3.6], look: [0.9, 1.6, -2.0], fov: 58 };
      proTip(OV, X, f, wordF(5, "pro") - 2); skip.push(P);
      break; }
    case 9: { // Step 1: Pixi a donut, the kid a toy robot; both press ACCEPT; the table top turns half a circle; each takes the other's thing
      setLeft(0); const a = S(9), put = X.smooth(sp(a + 4, a + 18)), press = f >= a + 28 && f < a + 36, turn = X.smooth(sp(a + 38, a + 62)), take = X.smooth(sp(a + 70, a + 86));
      const pS = [TBL[0] + 0.95, 0, TBL[2] + 0.2], kS = [TBL[0] - 0.95, 0, TBL[2] + 0.2];
      P.boardAt([TBL[0] + 1.6, 0, TBL[2] + 1.0], 0.4, 0, 0, true);
      const pArm = f < a + 22 ? X.lerp(-0.6, -1.25, put) : f < a + 40 ? -1.1 : -1.25 * take - 0.3 * (1 - take);
      P.pose({ pos: pS, yaw: -1.4, armR: [pArm, 0.1], elbowR: 0.3, armL: [press ? -1.0 : -0.2, 0.1], elbowL: 0.3, head: [0.15, 0, 0], face: say("pixi", "deadpan") });
      K.pose({ pos: kS, yaw: 1.4, scale: 0.6, armL: [pArm, -0.1], elbowL: 0.3, armR: [press ? -1.0 : -0.2, -0.1], elbowR: 0.3, head: [0.2, 0, 0], face: take > 0.5 ? "grin" : "happy" });
      R.top.rotation.y = Math.PI * turn; R.btn.forEach((b) => (b.position.y = press ? 0.95 : 0.98));
      R.TB.updateMatrixWorld(true); const tray = (s) => R.top.localToWorld(V().set(s * 0.42, 0.11, 0));
      if (f < a + 18) { at(R.donut, handPt(P, 1).lerp(tray(1), put)); at(R.robot, handPt(K, 0, 0.35).lerp(tray(-1), put), 1.4); }
      else if (take <= 0) { at(R.donut, tray(1)); at(R.robot, tray(-1), 1.4 + Math.PI * turn); }
      else { at(R.donut, tray(-1).lerp(handPt(K, 0, 0.35), take)); at(R.robot, tray(1).lerp(handPt(P, 1), take), 1.4 + Math.PI); }
      if (press) FXS.push({ kind: "puff", pos: [TBL[0], 1.05, TBL[2] + 0.32], size: 0.35, t: (f - a - 28) / 8 });
      cam = { pos: [TBL[0], 2.7, TBL[2] + 4.6], look: [TBL[0], 1.25, TBL[2]], fov: 54 }; skip.push(P, K);
      break; }
    case 10: { // Step 2: Freebie leans in through the door with a new box and beckons; Pixi takes the IOU, crumples it, drops it in the bin
      setLeft(0); const a = S(10), lean = X.smooth(sp(a + 2, a + 14)), bk = Math.max(0, Math.sin((f - a) * 0.35)) * (f > a + 14 ? 1 : 0);
      R.door.rotation.y = -1.25 * lean;
      FB.pose({ pos: [DOORX + 0.3, 0, -4.75 + 0.35 * lean], yaw: 0.25, lean: 0.35 * lean, roll: -0.15 * lean, armL: [-1.15, -0.45], elbowL: 1.3, armR: [-1.4 - 0.4 * bk, 0.2], elbowR: 0.4 + 1.2 * bk, face: "grin" });
      at(R.box, torsoPt(FB, 0.42, 0.62), 0.25); tagFB = true;
      const take = X.smooth(sp(a + 20, a + 34)), crum = X.smooth(sp(a + 36, a + 46)), drop = X.easeIn(sp(a + 54, a + 68));
      T.pose({ pos: [BIN[0] + 0.25, 0, BIN[2] - 0.95], yaw: 0.2, armR: [-1.0 * (1 - take), 0.1], elbowR: 0.8 * (1 - take), armL: [-0.9, 0.2], elbowL: 0.8, head: [0, -0.6 * lean * (1 - take), 0], face: take > 0.5 ? "sad" : "happy" });
      at(R.iou2, handPt(T, 0, 0.58, 0.2), 0.2, -0.3);
      const pp = [BIN[0] + 1.0, 0, BIN[2] - 0.35]; P.boardAt([pp[0] + 0.8, 0, pp[2] + 0.6], 0.4, 0, 0, true);
      P.pose({ pos: pp, yaw: -1.2 - 0.6 * drop, armR: [-1.3 + 0.2 * crum, -0.1], elbowR: 0.4 + 0.6 * crum, armL: crum > 0 ? [-1.1, 0.25] : [-0.2, 0.2], elbowL: crum > 0 ? 1.0 : 0.2, face: say("pixi", "deadpan") });
      const ph = handPt(P, 1);
      if (take < 1) at(R.iou1, handPt(T, 1, 0.58, 0.2).lerp(ph, take), 0.2, -0.3);
      else if (crum < 1) { R.iou1.position.copy(ph); R.iou1.scale.set(1 - crum * 0.85, 1 - crum * 0.85, 1); R.iou1.rotation.set(crum * 2, crum * 3, 0); R.ball.position.set(0, -50, 0); }
      else { R.iou1.position.set(0, -50, 0); const bin = V().set(BIN[0], 0.6, BIN[2]); R.ball.position.copy(drop > 0 ? ph.clone().lerp(bin, drop) : ph); }
      if (crum < 1 || take < 1) R.iou1.scale.set(1 - crum * 0.85, 1 - crum * 0.85, 1);
      cam = { pos: [-0.9, 2.7, 3.6], look: [-1.3, 1.4, -2.8], fov: 60 }; skip.push(P);
      break; }
    case 11: { // Step 3: Toast holds the second IOU up to the ceiling. The Admin's hand comes down, reads it, shrugs palm-up, goes back up
      setLeft(0); const a = S(11), down = X.smooth(sp(a + 6, a + 26)), turn = X.smooth(sp(a + 52, a + 66)), up = X.easeIn(sp(a + 96, a + 116));
      T.pose({ pos: [TP[0] + 0.4, 0, TP[2] + 0.6], yaw: 0.25, armL: [-3.05, 0.35], elbowL: 0, armR: [0.05, 0.12], head: [-0.55, 0, 0], face: turn > 0.5 ? "sad" : "happy" });
      at(R.iou2, handPt(T, 0, 0.62, 0.05).add(V().set(0, 0.22, 0.12)), 0.1, -0.1);
      const hp = handPt(T, 0, 0.62, 0.05); const y = X.lerp(H + 2.5, hp.y + 1.25, down) + (H + 2.5 - hp.y) * up;
      R.hand.position.set(hp.x + 0.2, y, hp.z - 0.6); R.hand.rotation.set(0.2, 0, Math.PI * (1 - turn) + (turn > 0.99 ? Math.sin((f - a - 66) * 0.25) * 0.08 : 0));
      R.hand.scale.setScalar(0.55);
      cam = { pos: [TP[0] + 0.6, 1.5, TP[2] + 5.6], look: [TP[0] + 0.4, 2.7, TP[2] + 0.6], fov: 62 };
      break; }
    case 12: { // Recap: the three cards; Pixi points
      setLeft(0); const pt = X.smooth(sp(S(12) + 4, S(12) + 14));
      P.boardAt([TBL[0] + 0.6, 0, TBL[2] + 1.2], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [TBL[0] - 0.6, 0, TBL[2] + 0.6], yaw: -0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      T.pose({ pos: [TBL[0] - 1.9, 0, TBL[2] + 0.4], yaw: 0.2, armL: [0.05, 0.12], armR: [0.05, 0.12], face: "happy", head: [-0.25, 0.25, 0] });
      cam = { pos: [TBL[0] - 1.25, 1.5, TBL[2] + 5.0], look: [TBL[0] - 1.25, 2.55, TBL[2]], fov: 56 };
      break; }
    case 13: { // Toast nods at the table. The door opens: Freebie's thumb, then a bigger box. Toast shoulders the empty locker towards the door
      setLeft(0); lockerOpen(1); const a = S(13), dr = X.smooth(sp(a + 18, a + 28)), push = X.smooth(sp(wordF(10, "ill") - 6, Eo(13)));
      R.door.rotation.y = -1.25 * dr;
      if (f >= a + 22) { FB.pose({ pos: [DOORX, 0, -4.55 + 0.3 * dr], yaw: 0.0, armL: [-1.4, -0.35], elbowL: 1.3, armR: [-0.55, 0.25], elbowR: 1.95, face: "grin" }); at(R.box2, torsoPt(FB, 0.42, 0.85), 0); tagFB = true; }
      R.LK.position.x = LKP[0] + 0.55 * push;
      const lp = lkLocal(LW / 2 + 0.45, 0, 0.1);
      const nod = f < segF(10) + 20 ? Math.max(0, Math.sin((f - a) * 0.4)) * 0.25 : 0;
      T.pose({ pos: push > 0 ? [lp.x, 0, lp.z] : [-0.95, 0, -2.0], yaw: push > 0 ? -Math.PI / 2 + 0.3 : (f < a + 22 ? 0.35 : 0.55), lean: 0.3 * push, armL: push > 0 ? [-1.5, 0.2] : [0.05, 0.12], elbowL: push > 0 ? 0.8 : 0, armR: push > 0 ? [-1.5, -0.2] : [0.05, 0.12], legL: push > 0 ? Math.sin(f * 0.35) * 0.3 : 0, legR: push > 0 ? -Math.sin(f * 0.35) * 0.3 : 0, head: [nod, 0, 0], face: say("toast", f < a + 26 ? "happy" : "grin") });
      cam = { pos: [0.4, 2.5, 3.0], look: [-0.45, 1.4, -3.6], fov: 60 }; skip.push(FB);
      break; }
  }
  unclip([T, P, FB, K], { gap: 0.15, skip, pinned });
  if (tagFB && FB.root.visible) { const hp = headPt(FB, 1.25); OV.push(nameTag((w, h) => proj(hp, w, h), "REAL_STAFF_100")); }
  // counter
  const showCounter = n >= 2 && n <= 13 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`TOAST'S RARE ITEMS: ${left}`, 92, 70, 1, left === 0 ? "#ff6a5a" : "#ffe14a", 1));
  stepCards(OV, X, f, CARDS, [S(9), S(10), S(11), S(12), S(13)]);
  if (n === 12) OV.push(commentAsk("TRADE", pop(wordF(9, "trade") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };

  function fbBoxGround() { at(R.box, V().set(FBP[0] + 0.55, 0.3, FBP[2] - 0.35), -0.6); }
}
