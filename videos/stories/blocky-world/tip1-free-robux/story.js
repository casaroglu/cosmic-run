// Toast & Pixi · TIP 1 "Free Robux" (Don't Be Toast) — built from scripts/TIPS-1_series.md (14 shots)
import { makeToast, makePixi, makeDonutsaurus, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
export const meta = { fps: 30 };   // frames set in build() = end of shot 14 (timeline.json)
let R = {}, SH = [], L = [];
const INK = "#221a26", FPS = 30, GREEN = "#2fbf4a", RED = "#ff3b3b";
const card = (E, w, h, draw) => { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const F = (px, k = 1, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
const fit = (g, txt, size, maxW, w = 900) => { let s = size; g.font = F(s, 1, w); while (g.measureText(txt).width > maxW && s > 10) { s -= 2; g.font = F(s, 1, w); } return s; };
// ---------- layout (back wall z = -5; the camera looks mostly down -z) ----------
const H = 4.8;
const LKP = [-1.9, 0, -4.55], LKY = 0.12;          // locker (left of the back wall), faces +z
const DOORX = 0.75;                                 // doorway in the back wall
const CNT = [2.75, -3.4];                           // counter (right)
const TP = [0.7, 0, -1.7];                        // Toast's spot
const PP = [2.05, 0, -2.1];                        // Pixi by the counter
const BOXP = [-0.75, 0, -2.75], BOXY = 0.25;        // trolley parked here
const GW = 1.2, GH = 0.9, GD = 0.85, DECK = 0.34;   // generator box + trolley deck height
// shared loop composition: shot 1 == shot 14 (and the fail-screen frame of shot 7)
const LOOP = { cam: { pos: [2.35, 1.7, 3.4], look: [-0.3, 1.3, -2.8], fov: 50 }, yaw: 0.35, boxY: 0.52 };
const SIT = (face, o = {}) => ({ pos: [TP[0], -0.38, TP[2]], yaw: LOOP.yaw, legL: -2.0, legR: -2.0, kneeL: 2.2, kneeR: 2.2, armL: [-0.3, 1.25], armR: [-0.5, 1.15], elbowR: 0.5, elbowL: 0.3, face, ...o });

function genBox(E, s, two) {
  const { THREE } = E, g = E.group(null, [0, -50, 0]), W = GW * s, Hh = GH * s, D = GD * s, t = 0.035 * s;
  const gold = E.mat("#ffc21a", { emissive: "#4a3000" }), inner = E.mat("#b98a4a");
  const face = card(E, 1200, 900, (c, w, h) => { c.fillStyle = "#ffc21a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e9a400"; c.lineWidth = 26; for (let i = -4; i < 14; i++) { c.beginPath(); c.moveTo(i * 110, 0); c.lineTo(i * 110 + 260, h); c.stroke(); }
    c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#2a1a10";
    c.save(); c.translate(w / 2, 165); c.rotate(-0.035); fit(c, "FREE BUX", 230, w - 120); c.fillText("FREE BUX", 0, 0); c.restore();
    c.save(); c.translate(w / 2, 345); c.rotate(0.02); const l2 = two ? "GENERATOR 2" : "GENERATOR"; fit(c, l2, 160, w - 120);
    if (two) { const a = c.measureText("GENERATOR ").width, b = c.measureText("2").width, x0 = -(a + b) / 2; c.textAlign = "left"; c.fillText("GENERATOR ", x0, 0); c.fillStyle = "#e02020"; c.font = F(230); c.fillText("2", x0 + a, -8); }
    else c.fillText(l2, 0, 0); c.restore();
    c.textAlign = "center"; c.fillStyle = "#d61f1f"; c.font = F(66); c.fillText("INSERT PASSWORD", w / 2, 475);
    c.fillStyle = "#14101c"; c.beginPath(); c.roundRect(380, 515, 440, 50, 14); c.fill();
    c.fillStyle = "#14101c"; c.fillRect(320, 772, 560, 36); });
  const front = E.mat("#ffffff", { map: face });
  E.box(W, Hh, t, [gold, gold, gold, gold, front, inner], [0, 0, D / 2 - t / 2], { parent: g, center: true });
  E.box(W, Hh, t, [gold, gold, gold, gold, inner, gold], [0, 0, -D / 2 + t / 2], { parent: g, center: true });
  E.box(t, Hh, D, [inner, gold, gold, gold, gold, gold], [-W / 2 + t / 2, 0, 0], { parent: g, center: true });
  E.box(t, Hh, D, [gold, inner, gold, gold, gold, gold], [W / 2 - t / 2, 0, 0], { parent: g, center: true });
  E.box(W, t, D, [gold, gold, inner, gold, gold, gold], [0, -Hh / 2 + t / 2, 0], { parent: g, center: true });
  // flaps (open top)
  const flap = (pos, rot, w, d) => { const f = E.group(g, pos); f.rotation.set(...rot); E.box(w, 0.26 * s, t, [gold, gold, gold, gold, gold, inner], [0, 0.13 * s, 0], { parent: f, center: true }); };
  flap([0, Hh / 2, D / 2 - t / 2], [0.55, 0, 0], W * 0.98); flap([0, Hh / 2, -D / 2 + t / 2], [-0.55, Math.PI, 0], W * 0.98);
  // crank on the right side
  const cr = E.group(g, [W / 2 + 0.02, 0.12 * s, 0]); E.cyl(0.035 * s, 0.035 * s, 0.14 * s, E.mat("#8a8f99"), [0.07 * s, 0, 0], { parent: cr, center: true, rot: [0, 0, Math.PI / 2], seg: 8 });
  E.box(0.05 * s, 0.32 * s, 0.05 * s, E.mat("#d61f1f"), [0.15 * s, -0.13 * s, 0], { parent: cr, center: true }); E.cyl(0.04 * s, 0.04 * s, 0.14 * s, E.mat("#23232e"), [0.24 * s, -0.27 * s, 0], { parent: cr, center: true, rot: [0, 0, Math.PI / 2], seg: 8 });
  // receipt (grows out of the mouth)
  const rt = card(E, 320, 560, (c, w, h) => { c.fillStyle = "#fbfbf4"; c.fillRect(0, 0, w, h); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle"; c.font = F(52); c.fillText("YOU GOT:", w / 2, 120); c.fillStyle = "#d61f1f"; c.font = F(120); c.fillText("0", w / 2, 270); c.fillStyle = INK; c.font = F(96); c.fillText("BUX", w / 2, 400);
    c.strokeStyle = "#c9c9c0"; c.setLineDash([12, 10]); c.lineWidth = 4; c.beginPath(); c.moveTo(20, 480); c.lineTo(w - 20, 480); c.stroke(); });
  const RL = 0.56 * s, rg = E.group(g, [0, Hh / 2 - (790 / 900) * Hh, D / 2 + 0.012]);
  const rp = E.plane(0.32 * s, RL, E.flat("#ffffff", { map: rt }), [0, -RL / 2, 0], { parent: rg, noShadow: true }); rp.userData.noink = true; rp.rotation.x = -0.12;
  g.userData = { crank: cr, rc: rp, rt, RL, slot: [0, Hh / 2 - (540 / 900) * Hh, D / 2], W, Hh, D, rtex: rt };
  g.userData.print = (k) => { rp.visible = k > 0.01; k = Math.max(0.01, k); rp.scale.y = k; rp.position.y = -k * RL / 2; rt.repeat.set(1, k); rt.offset.set(0, 1 - k); };
  g.userData.print(0);
  return g;
}
function trolley(E, s = 1) {
  const g = E.group(null, [0, -50, 0]), m = E.mat("#5a6070"), k = E.mat("#23232e");
  E.box(1.35 * s, 0.07, 1.0 * s, E.mat("#8a93a6"), [0, DECK - 0.07, 0], { parent: g });
  for (const x of [-0.55, 0.55]) for (const z of [-0.38, 0.38]) { E.cyl(0.02, 0.02, DECK - 0.1, m, [x * s, 0.1, z * s], { parent: g, seg: 6 }); E.cyl(0.1, 0.1, 0.08, k, [x * s, 0.1, z * s], { parent: g, center: true, rot: [0, 0, Math.PI / 2], seg: 12 }); }
  for (const x of [-0.5, 0.5]) E.box(0.05, 0.85, 0.05, m, [x * s, DECK, -0.5 * s], { parent: g });
  E.box(1.1 * s, 0.06, 0.06, E.mat("#ff4d4d"), [0, DECK + 0.82, -0.5 * s], { parent: g });
  return g;
}
function keyObj(E, tag, tagCol, s = 1) {
  const { THREE } = E, g = E.group(null, [0, -50, 0]), gold = E.mat("#ffc21a", { emissive: "#6a4a00" });
  const bow = new THREE.Mesh(new THREE.TorusGeometry(0.075 * s, 0.03 * s, 8, 18), gold); bow.position.set(0, -0.07 * s, 0); E.add(bow, g);
  E.box(0.05 * s, 0.3 * s, 0.05 * s, gold, [0, -0.29 * s, 0], { parent: g, center: true });
  E.box(0.08 * s, 0.05 * s, 0.05 * s, gold, [0.05 * s, -0.4 * s, 0], { parent: g, center: true }); E.box(0.06 * s, 0.05 * s, 0.05 * s, gold, [0.04 * s, -0.33 * s, 0], { parent: g, center: true });
  if (tag) { const tw = tag.length > 9 ? 0.56 : 0.42, tt = card(E, 512, 170, (c, w, h) => { c.fillStyle = "#ffffff"; c.beginPath(); c.roundRect(4, 4, w - 8, h - 8, 26); c.fill(); c.lineWidth = 10; c.strokeStyle = tagCol; c.stroke(); c.fillStyle = tagCol; c.beginPath(); c.arc(40, h / 2, 14, 0, 7); c.fill(); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, tag, 96, w - 110); c.fillText(tag, w / 2 + 24, h / 2 + 4); });
    const tp = E.plane(tw * s, tw * s * 170 / 512, E.mat("#ffffff", { map: tt, side: THREE.DoubleSide }), [(tw / 2 + 0.07) * s, -0.13 * s, 0.012], { parent: g, noShadow: true }); tp.rotation.z = -0.12; }
  return g;
}
function lanyard(E, parent, TH, col) { const m = E.mat(col); for (const sx of [-1, 1]) E.box(0.05, 0.5, 0.03, m, [sx * 0.13, TH - 0.2, 0.245], { parent, center: true, noShadow: true, rot: [0, 0, sx * 0.42] }); }
function cap(E) { const g = E.group(null, [0, -50, 0]), r = E.mat("#e8313a"); E.box(1.06, 0.3, 0.98, r, [0, 0, -0.02], { parent: g }); E.box(0.98, 0.05, 0.5, E.mat("#b81f28"), [0, 0.01, 0.66], { parent: g }); E.box(0.16, 0.08, 0.16, E.mat("#ffffff"), [0, 0.3, -0.02], { parent: g }); E.box(0.3, 0.22, 0.02, E.mat("#ffe14a"), [0, 0.04, 0.48], { parent: g }); return g; }
function coins(E, n) { const g = E.group(null, [0, -50, 0]), m = E.mat("#ffc21a", { emissive: "#6a4a00" }), d = E.mat("#e0a000"); for (let i = 0; i < n; i++) E.cyl(0.12, 0.12, 0.045, i % 2 ? d : m, [((i * 37) % 5 - 2) * 0.006, i * 0.05, 0], { parent: g, seg: 16 }); return g; }
function board(E) { const g = E.group(null, [0, -50, 0]); E.box(0.26, 0.64, 0.045, E.mat("#19e0c6"), [0, 0.0, 0], { parent: g }); E.box(0.26, 0.08, 0.05, E.mat("#ffe14a"), [0, 0.28, 0], { parent: g }); for (const y of [0.1, 0.54]) for (const s of [-1, 1]) E.cyl(0.04, 0.04, 0.05, E.mat("#f4f4f4"), [s * 0.1, y, 0.06], { parent: g, center: true, rot: [Math.PI / 2, 0, 0], seg: 10 }); return g; }

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  // Freebie: the Toast rig recoloured — grey hoodie, hood up, square sunglasses, fixed grin, thumb up
  R.F = solid(blocky(E, { skin: "#efc9a4", shirt: "#8d929c", sleeve: "#8d929c", cuff: "#6f747e", pants: "#3a3d48", shoe: "#23232e",
    face: { skin: "#efc9a4", iris: "#222", brow: "#3a3a3a" },
    build: (P, E, M) => { const { HW, HH, HD, TH } = P.dims, hood = M("#8d929c"), dark = M("#6f747e"), blk = M("#111116");
      E.box(HW + 0.16, 0.14, HD + 0.14, hood, [0, HH - 0.02, -0.03], { parent: P.head }); E.box(HW + 0.16, HH + 0.06, 0.14, hood, [0, 0, -HD / 2 - 0.03], { parent: P.head });
      for (const s of [-1, 1]) E.box(0.1, HH + 0.04, HD * 0.82, hood, [s * (HW / 2 + 0.03), 0, -0.1], { parent: P.head });
      E.box(0.5, 0.24, 0.05, dark, [0, 0.1, 0.24], { parent: P.torso }); E.box(0.84, 0.1, 0.5, dark, [0, 0, 0], { parent: P.torso });
      for (const s of [-1, 1]) E.box(0.36, 0.28, 0.05, blk, [s * 0.22, 0.47, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.2, 0.05, 0.04, blk, [0, 0.55, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.1, 0.18, 0.11, M("#efc9a4"), [0, -0.58, 0.04], { parent: P.elbows[1], center: true }); } }));
  R.F.cap = cap(E); R.F.head.add(R.F.cap); R.F.cap.position.set(0, R.F.dims.HH + 0.06, 0); R.F.cap.visible = false;
  // room: Donut Planet front area
  S.room({ w: 10, d: 10, h: H, wall: T.wallpaper("#ffd1e3", "#ffc2da", "stripe"), floor: T.tiles("#fff6fb", "#ffb3d4", 10), floorRep: 0.3, window: false, door: false, ceiling: true });
  E.box(10, 0.5, 0.1, E.mat("#ff7fb8"), [0, 0, -4.94]);
  const sign = card(E, 1024, 256, (g, w, h) => { g.fillStyle = "#3a1240"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 60); g.fill(); g.lineWidth = 14; g.strokeStyle = "#ff4fa3"; g.stroke(); g.font = F(118); g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = "#ff7fd0"; g.shadowBlur = 30; g.fillStyle = "#fff0fa"; g.fillText("DONUT PLANET", w / 2 + 50, h / 2 + 6); g.shadowBlur = 0; g.lineWidth = 16; g.strokeStyle = "#ffe14a"; g.beginPath(); g.arc(120, h / 2, 52, 0, 7); g.stroke(); g.strokeStyle = "#19e0c6"; g.beginPath(); g.ellipse(120, h / 2, 92, 26, -0.3, 0, 7); g.stroke(); });
  E.plane(3.4, 0.85, E.flat("#ffffff", { map: sign, fog: false }), [0.2, 3.95, -4.93], { noink: true });
  // doorway + door leaf (hinge on its left edge, swings into the shop)
  E.plane(1.3, 2.6, E.flat("#1a1630"), [DOORX, 1.3, -4.97], { noink: true }); for (const x of [DOORX - 0.72, DOORX + 0.72]) E.box(0.14, 2.75, 0.14, E.mat("#ffffff"), [x, 0, -4.92]); E.box(1.58, 0.16, 0.14, E.mat("#ffffff"), [DOORX, 2.68, -4.92]);
  R.door = E.group(null, [DOORX - 0.65, 0, -4.9]); E.box(1.28, 2.56, 0.06, E.mat("#ff7fb8"), [0.64, 0, 0], { parent: R.door }); E.box(0.5, 0.7, 0.02, E.mat("#ffd1e3"), [0.64, 1.5, 0.035], { parent: R.door }); E.sphere(0.06, E.mat("#ffe14a"), [1.12, 1.2, 0.07], { parent: R.door });
  // counter + a small donut shelf behind it
  S.counter(CNT[0], CNT[1], { w: 1.7, col: "#ff7fb8", top: "#fff6fb" });
  const ic = ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"];
  for (const y of [1.6, 2.3]) { E.box(1.9, 0.08, 0.5, E.mat("#ffffff"), [CNT[0], y, -4.7]); for (let i = 0; i < 4; i++) { const d = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.07, 6, 12), E.mat(ic[(i + Math.round(y * 3)) % 6])); d.rotation.x = -Math.PI / 2 + 0.3; d.position.set(CNT[0] - 0.65 + i * 0.43, y + 0.12, -4.62); E.add(d); } }
  // ---- the locker: TOAST'S ACCOUNT ----
  const LW = 1.5, LH = 2.4, LD = 0.75, metal = E.mat("#5b8fd0"), inn = E.mat("#e6eef7");
  R.LK = E.group(null, LKP, LKY);
  E.box(LW, LH, 0.06, inn, [0, 0, -LD / 2 + 0.03], { parent: R.LK });
  for (const s of [-1, 1]) E.box(0.08, LH, LD, metal, [s * (LW / 2 - 0.04), 0, 0], { parent: R.LK });
  E.box(LW, 0.1, LD, metal, [0, LH - 0.1, 0], { parent: R.LK }); E.box(LW, 0.12, LD, metal, [0, 0, 0], { parent: R.LK });
  R.SHELVES = [0.12, 0.86, 1.6];
  for (const y of R.SHELVES.slice(1)) E.box(LW - 0.16, 0.05, LD - 0.06, E.mat("#ffffff"), [0, y - 0.05, 0], { parent: R.LK });
  const plate = card(E, 1024, 320, (g, w, h) => { g.fillStyle = "#1d2a52"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffe14a"; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffe14a"; fit(g, "TOAST'S", 140, w - 80); g.fillText("TOAST'S", w / 2, 95); g.fillStyle = "#ffffff"; fit(g, "ACCOUNT", 140, w - 80); g.fillText("ACCOUNT", w / 2, 225); });
  E.box(LW + 0.16, 0.5, 0.06, [metal, metal, metal, metal, E.mat("#ffffff", { map: plate }), metal], [0, LH, LD / 2 - 0.03], { parent: R.LK });
  R.lkDoor = E.group(R.LK, [-LW / 2, 0, LD / 2 + 0.02]);
  for (const [w, h, x, y] of [[0.07, LH - 0.12, 0.035, 0.06], [0.07, LH - 0.12, LW - 0.035, 0.06], [LW, 0.07, LW / 2, 0.06], [LW, 0.07, LW / 2, LH - 0.13]]) E.box(w, h, 0.05, E.mat("#cfd8e6"), [x, y, 0], { parent: R.lkDoor });
  E.box(0.06, 0.4, 0.08, E.mat("#23232e"), [LW - 0.14, 1.0, 0.05], { parent: R.lkDoor });
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(LW - 0.1, LH - 0.24), new THREE.MeshPhysicalMaterial({ color: "#dff4ff", transparent: true, opacity: 0.2, roughness: 0.05, metalness: 0, side: THREE.DoubleSide, depthWrite: false }));
  gl.position.set(LW / 2, LH / 2 - 0.03, 0); gl.userData.noink = true; R.lkDoor.add(gl);
  for (const [x, y, r] of [[0.4, 1.8, 0.6], [1.0, 0.7, 0.6]]) E.box(0.05, 0.7, 0.01, E.flat("#ffffff", { transparent: true, opacity: 0.35 }), [x, y, 0.01], { parent: R.lkDoor, center: true, noShadow: true, rot: [0, 0, r] });
  // the twelve items (scene-level so they can fly); home positions in locker space
  R.items = [];
  R.plush = makeDonutsaurus(E);
  const shelfItems = [[cap(E), 2, -0.38, 0.55], [coins(E, 6), 2, 0.05], [coins(E, 4), 2, 0.3], [coins(E, 5), 2, 0.52],
                      [R.plush.root, 1, -0.4, 0.17], [coins(E, 5), 1, 0.05], [coins(E, 6), 1, 0.3], [coins(E, 3), 1, 0.52],
                      [board(E), 0, -0.4], [coins(E, 4), 0, 0.05], [coins(E, 6), 0, 0.3], [coins(E, 5), 0, 0.52]];
  R.LK.updateMatrixWorld(true);
  shelfItems.forEach(([o, sh, x, sc], i) => { const yb = R.SHELVES[sh] + 0.01; const v = R.LK.localToWorld(new THREE.Vector3(x, yb, 0.02)); R.items.push({ o, home: [v.x, v.y, v.z], sc: sc || 1, i }); });
  R.plush.pose({ pos: R.items[4].home, scale: 0.17, yaw: LKY });
  // generator boxes + trolleys
  R.gen = genBox(E, 1, false); R.trol = trolley(E);
  R.gen2 = genBox(E, 1.3, true); R.trol2 = trolley(E, 1.3);
  // Toast's keys and the receipt in his hand
  const TH = R.T.dims.TH;
  R.neck = E.group(R.T.torso, [0, 0, 0]); lanyard(E, R.neck, TH, "#d61f1f"); const k1 = keyObj(E, "PASSWORD", "#d61f1f", 0.9); R.neck.add(k1); k1.position.set(0, TH - 0.36, 0.27);
  R.neckNew = E.group(R.T.torso, [0, 0, 0]); lanyard(E, R.neckNew, TH, GREEN); const k2 = keyObj(E, "NEW PASSWORD", GREEN, 0.95); R.neckNew.add(k2); k2.position.set(0, TH - 0.36, 0.27);
  R.handKey = keyObj(E, "PASSWORD", "#d61f1f", 0.9); R.T.elbows[1].add(R.handKey); R.handKey.position.set(0, -0.46, 0.17); R.handKey.rotation.set(0, 0, 0);
  R.handKey2 = keyObj(E, "NEW PASSWORD", GREEN, 0.95); R.T.elbows[1].add(R.handKey2); R.handKey2.position.set(0, -0.46, 0.17);
  R.freeKey = keyObj(E, "PASSWORD", "#d61f1f", 0.9);      // Freebie's hand / the INSERT
  R.pixiKey = keyObj(E, "NEW PASSWORD", GREEN, 0.95);     // Pixi carries the new key
  const rt = card(E, 320, 560, (c, w, h) => { c.fillStyle = "#fbfbf4"; c.fillRect(0, 0, w, h); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle"; c.font = F(52); c.fillText("YOU GOT:", w / 2, 120); c.fillStyle = "#d61f1f"; c.font = F(120); c.fillText("0", w / 2, 270); c.fillStyle = INK; c.font = F(96); c.fillText("BUX", w / 2, 400); });
  R.rcpt = E.plane(0.3, 0.52, E.mat("#ffffff", { map: rt, side: THREE.DoubleSide }), [0, -0.62, 0.12], { parent: R.T.elbows[1], noShadow: true }); R.rcpt.rotation.set(-0.2, 0.25, 0.1);
  // fake Toast hand for the INSERT (orange sleeve)
  R.fhand = E.group(null, [0, -50, 0]); E.box(0.27, 0.55, 0.3, E.mat("#ff8a1f"), [0, 0.18, 0], { parent: R.fhand, center: true }); E.box(0.29, 0.07, 0.32, E.mat("#e06a10"), [0, -0.12, 0], { parent: R.fhand, center: true }); E.box(0.25, 0.2, 0.27, E.mat("#ffcf9e"), [0, -0.25, 0], { parent: R.fhand, center: true });
  R.fkey = keyObj(E, null, null, 1.0);
  // cardboard pop-up on a stick (rises out of the counter)
  const pop = card(E, 1040, 680, (c, w, h) => { c.fillStyle = "#c8975a"; c.fillRect(0, 0, w, h); c.fillStyle = "#fffdf6"; c.fillRect(26, 26, w - 52, h - 52); c.fillStyle = "#8d929c"; c.fillRect(26, 26, w - 52, 110);
    c.fillStyle = "#e02020"; c.beginPath(); c.roundRect(46, 38, 104, 86, 14); c.fill(); c.strokeStyle = "#ffffff"; c.lineWidth = 16; c.lineCap = "round"; c.beginPath(); c.moveTo(74, 58); c.lineTo(122, 104); c.moveTo(122, 58); c.lineTo(74, 104); c.stroke();
    c.fillStyle = "#ffffff"; c.textAlign = "left"; c.textBaseline = "middle"; c.font = F(46); c.fillText("POP-UP", 180, 82);
    c.textAlign = "center"; c.fillStyle = INK; fit(c, "INSTALL", 120, w - 160); c.fillText("INSTALL", w / 2, 250); c.fillStyle = "#d61f1f"; fit(c, "FREE BUX", 130, w - 160); c.fillText("FREE BUX", w / 2, 390); c.fillStyle = INK; fit(c, "EXTENSION", 120, w - 160); c.fillText("EXTENSION", w / 2, 530); });
  R.pop = E.group(null, [2.85, -5, -3.15]); R.pop.scale.setScalar(1.15); const pw = E.group(R.pop, [0, 0, 0]); R.popW = pw;
  E.box(1.3, 0.85, 0.04, [E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#c8975a"), E.mat("#ffffff", { map: pop }), E.mat("#b58450")], [0, 0, 0], { parent: pw });
  E.box(0.06, 1.2, 0.06, E.mat("#8a6a46"), [0, -1.2, -0.06], { parent: R.pop });
  R.popX = new THREE.Vector3(0.56, 0.75, 0.03);
}

// ---------- overlays ----------
const banner = (txt, s, a = 1, col = "#ffe14a", y = 560) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(w / 2, y * k); g.rotate(-0.07); g.scale(s, s);
  g.fillStyle = "#ff4d1f"; g.strokeStyle = INK; g.lineWidth = 18 * k; g.lineJoin = "round"; g.beginPath(); const n = 22; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? 0.8 : 1, an = (i / (n * 2)) * Math.PI * 2, px = Math.cos(an) * 640 * k * r, py = Math.sin(an) * 250 * k * r; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.closePath(); g.stroke(); g.fill();
  g.font = F(178, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 34 * k; g.strokeText(txt, 0, 8 * k); g.fillStyle = "#b8320a"; g.fillText(txt, 8 * k, 20 * k); g.fillStyle = col; g.fillText(txt, 0, 8 * k); g.restore(); };
const label = (txt, y, size, a = 1, col = "#ffe14a", s = 1, x = 540, maxW = 1000) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(x * k, y * k); g.scale(s, s); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; const sz = fit(g, txt, size * k, maxW * k); g.lineWidth = sz * 0.2; g.strokeStyle = INK; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
// rounded stamp (PRO TIP green / MISTAKE red)
const stamp = (txt, y, wid, hgt, size, col, rot, s, a = 1) => (g, w) => { if (a <= 0 || s <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(w / 2, y * k); g.rotate(rot); g.scale(s, s);
  g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 14 * k; g.beginPath(); g.roundRect(-wid / 2 * k, -hgt / 2 * k, wid * k, hgt * k, 34 * k); g.fill(); g.stroke();
  g.strokeStyle = "#ffffff"; g.lineWidth = 7 * k; g.beginPath(); g.roundRect((-wid / 2 + 16) * k, (-hgt / 2 + 16) * k, (wid - 32) * k, (hgt - 32) * k, 22 * k); g.stroke();
  g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, size * k, (wid - 70) * k); g.fillText(txt, 0, 6 * k); g.restore(); };
// step card: green tab with the number + white card with one line of dark text (wraps to two)
const CARDS = [['"FREE ROBUX" =', "ALWAYS A SCAM"], ["STAFF NEVER ASK", "FOR YOUR PASSWORD"], ["NO SITE. NO EXTENSION.", "CLOSE IT."]];
const stepCard = (i, cx, cy, s, a = 1) => (g, w) => { if (a <= 0 || s <= 0.01) return; const k = w / 1080, W = 940, Hc = 210, tab = 170; g.save(); g.globalAlpha = a; g.translate(cx * k, cy * k); g.scale(s, s);
  g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.roundRect((-W / 2 + 8) * k, (-Hc / 2 + 12) * k, W * k, Hc * k, 30 * k); g.fill();
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, W * k, Hc * k, 30 * k); g.fill(); g.stroke();
  g.fillStyle = GREEN; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, tab * k, Hc * k, [30 * k, 0, 0, 30 * k]); g.fill(); g.beginPath(); g.moveTo((-W / 2 + tab) * k, -Hc / 2 * k); g.lineTo((-W / 2 + tab) * k, Hc / 2 * k); g.stroke();
  g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(150, k); g.fillText(String(i + 1), (-W / 2 + tab / 2) * k, 8 * k);
  const [l1, l2] = CARDS[i], tw = (W - tab - 60) * k, sz = Math.min(fit(g, l1, 78 * k, tw), fit(g, l2, 78 * k, tw)); g.font = F(sz / k, k); g.fillStyle = INK; const cxT = (tab / 2) * k;
  const red = (txt) => i === 0 && txt.startsWith('"FREE'); g.fillStyle = red(l1) ? "#d61f1f" : INK; g.fillText(l1, cxT, -sz * 0.55); g.fillStyle = INK; g.fillText(l2, cxT, sz * 0.62); g.restore(); };
const chip = (txt, cx, cy, s, col = RED) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(cx * k, cy * k); g.scale(s, s); g.font = F(64, k); const tw = g.measureText(txt).width + 120 * k; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 9 * k; g.beginPath(); g.roundRect(-tw / 2, -50 * k, tw, 100 * k, 50 * k); g.fill(); g.stroke();
  g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(-tw / 2 + 38 * k, -20 * k); g.lineTo(-tw / 2 + 38 * k, 20 * k); g.lineTo(-tw / 2 + 72 * k, 0); g.closePath(); g.fill(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 20 * k, 4 * k); g.restore(); };
const nameTag = (getPos, txt) => (g, w, h) => { const p = getPos(w, h); if (!p) return; const [x, y] = p, k = w / 1080; g.save(); g.font = F(40, k); const tw = g.measureText(txt).width + 44 * k; g.fillStyle = "rgba(20,16,28,0.78)"; g.beginPath(); g.roundRect(x - tw / 2, y - 30 * k, tw, 60 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, x, y + 2 * k); g.restore(); };

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, F: FB } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(7) + 26; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;      // fail-screen freeze
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < 14 && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0), segE = (i) => (L[i] ? Math.round(L[i].e * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, light = ["interior", "night", 0.3], grade = null, caption = true, skip = [], pinned = [];
  // ---- reset ----
  [T, P, FB].forEach((q) => q.pose({ visible: false })); P.boardAt([3.8, 0.0, -0.4], 0.3, 0, 0, true);
  R.neck.visible = true; R.neckNew.visible = false; R.handKey.visible = false; R.handKey2.visible = false; R.rcpt.visible = false; FB.cap.visible = false;
  [R.freeKey, R.pixiKey, R.fhand, R.fkey, R.gen2, R.trol2].forEach((o) => o.position.set(0, -50, 0));
  R.door.rotation.y = 0; R.lkDoor.rotation.y = 0; R.gen.userData.crank.rotation.x = 0; R.gen.userData.print(0); R.gen2.userData.print(0);
  R.pop.position.y = -5; R.popW.rotation.x = 0;
  // ---- items: count + where each one is ----
  const S5 = S(5), CAPF = S5 + 22, ITEM0 = S5 + 30;
  const flyStart = (i) => (i === 0 ? CAPF : ITEM0 + (i - 1) * 3), FLY = 10;
  const loopEnd = n === 1 || n === 14;
  const gone = (i) => loopEnd || n > 5 || (n === 5 && f >= flyStart(i) + FLY);
  const items = R.items.filter((it, i) => !gone(i)).length;
  // trolley + generator helpers
  const rotV = (v, yaw) => [v[0] * Math.cos(yaw) + v[2] * Math.sin(yaw), v[1], -v[0] * Math.sin(yaw) + v[2] * Math.cos(yaw)];
  const placeTrolley = (tr, gb, pos, yaw, s = 1, withBox = true) => { tr.position.set(...pos); tr.rotation.set(0, yaw, 0); if (withBox && gb) { gb.position.set(pos[0], DECK + GH * s / 2, pos[2]); gb.rotation.set(0, yaw, 0, "YXZ"); } };
  const behindTrolley = (pos, yaw, s = 1) => { const o = rotV([0, 0, -0.98 * s], yaw); return [pos[0] + o[0], 0, pos[2] + o[2]]; };
  const pushPose = (pos, yaw, face, o = {}) => FB.pose({ pos, yaw, armL: [-1.25, 0.1], armR: [-1.25, -0.1], elbowL: 0.3, elbowR: 0.3, face, ...o });
  const thumb = { armR: [-0.55, 0.25], elbowR: 1.95 };
  const fbFace = () => say("freebie", "grin");
  placeTrolley(R.trol, R.gen, BOXP, BOXY);
  // items at home (or flying)
  const boxTop = () => { const v = new THREE.Vector3(); R.gen.getWorldPosition(v); return [v.x, v.y + GH / 2 + 0.05, v.z]; };
  R.items.forEach((it, i) => { const o = it.o; o.visible = true; o.rotation.set(0, LKY, 0); o.scale.setScalar(it.sc);
    if (!gone(i) && !(n === 5 && f >= flyStart(i))) { o.position.set(...it.home); return; }
    if (gone(i)) { o.position.set(0, -50, 0); return; }
    const k = sp(flyStart(i), flyStart(i) + FLY);
    if (i === 0) { o.position.set(0, -50, 0); return; }                 // the cap goes onto Freebie's head (below)
    const p1 = boxTop(); o.position.set(X.lerp(it.home[0], p1[0], k), X.lerp(it.home[1], p1[1], k) + 0.9 * Math.sin(Math.PI * k), X.lerp(it.home[2], p1[2], k)); o.rotation.set(k * 5, LKY + k * 3, k * 2); });
  R.plush.root.scale.setScalar(R.plush.root.position.y < -10 ? 0.17 : 0.17);
  const lockerOpen = (k) => (R.lkDoor.rotation.y = -1.95 * k);
  if (loopEnd || n >= 6) lockerOpen(1);
  // Toast standing default
  const stand = (face, o = {}) => T.pose({ pos: TP, yaw: -0.35, armL: [0.05, 0.12], armR: [0.05, 0.12], face, ...o });
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = new THREE.Vector3(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  let tagFB = false;
  // loop picture: Toast under the upside-down box, receipt in hand, empty open locker
  const loopPic = (face) => {
    T.pose(SIT(face)); R.rcpt.visible = true;
    R.gen.position.set(TP[0], LOOP.boxY, TP[2]); R.gen.rotation.set(0, LOOP.yaw, Math.PI, "YXZ");
    R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
    pinned.push(T);
  };

  switch (n) {
    case 1: case 14: { // flash-forward / loop
      loopPic(n === 1 ? say("toast", "scared") : "shock");
      cam = { ...LOOP.cam };
      if (n === 1) { const q = pop(2, 8); OV.push(label("HE WANTED", 250, 120, q, "#ffffff", 0.9 + 0.1 * q), label("FREE ROBUX", 385, 150, pop(6, 8), "#ffe14a", 0.9 + 0.1 * pop(6, 8))); }
      else { caption = false; if (fs < 6) shk = [S(14), 0.12, 6]; }
      break; }
    case 2: { // WIDE: the shop; Freebie wheels the gold box in through the door; Pixi does not look up
      const dk = X.smooth(sp(S(2), S(2) + 9)); R.door.rotation.y = -1.45 * dk;
      const wk = X.smooth(sp(S(2) + 6, S(2) + 40)), p0 = [DOORX, 0, -3.75], pos = [X.lerp(p0[0], BOXP[0], wk), 0, X.lerp(p0[2], BOXP[2], wk)], yaw = X.lerp(0, BOXY, wk);
      placeTrolley(R.trol, R.gen, pos, yaw);
      const fp = behindTrolley(pos, yaw), stp = wk < 1 ? Math.sin(f * 0.7) * 0.3 * (1 - wk) : 0;
      if (f < S(2) + 42) pushPose(fp, yaw, fbFace(), { legL: stp, legR: -stp });
      else FB.pose({ pos: fp, yaw, armL: [-1.25, 0.1], elbowL: 0.3, ...thumb, face: fbFace() });
      tagFB = true;
      stand("happy", { yaw: X.lerp(0.1, -0.35, wk) });
      P.pose({ pos: PP, yaw: 0.25, head: [0.55, 0, 0], armL: [-0.75, 0.7], elbowL: 1.9, armR: [-0.75, 0.7], elbowR: 1.9, face: "deadpan" });
      cam = { pos: [0.3, 2.0, X.lerp(6.4, 6.0, Math.min(1, fs / 100))], look: [0.15, 1.35, -3.0], fov: 58 };
      skip.push(FB);
      break; }
    case 3: { // MED: Toast lifts the key off his neck, smug; Pixi points at the box
      const lk = X.smooth(sp(S(3) + 4, S(3) + 16)), seg3 = segF(3);
      R.neck.visible = lk < 0.5; R.handKey.visible = lk >= 0.5;
      T.pose({ pos: TP, yaw: -0.1, armL: [0.05, 0.12], armR: [X.lerp(-0.4, -1.75, lk), X.lerp(-0.6, 0.15, lk)], elbowR: X.lerp(1.6, 0.45, lk), head: [0, 0, 0.08 * lk], face: f >= seg3 - 4 ? say("toast", "smug") : "smug" });
      const pt = X.smooth(sp(segF(2) - 6, segF(2) + 4));
      P.pose({ pos: PP, yaw: X.lerp(0.25, -0.15, pt), head: [X.lerp(0.55, 0, pt), -0.25 * pt, 0], armL: [X.lerp(-0.75, -1.45, pt), X.lerp(0.7, 0.75, pt)], elbowL: X.lerp(1.9, 0.1, pt), armR: [-0.75, 0.7], elbowR: 1.9, face: say("pixi", "deadpan") });
      FB.pose({ pos: behindTrolley(BOXP, BOXY), yaw: BOXY, armL: [-1.25, 0.1], elbowL: 0.3, ...thumb, face: "grin" }); tagFB = true;
      cam = { pos: [0.75, 1.9, 5.2], look: [0.65, 1.4, -2.2], fov: 54 };
      skip.push(FB);
      break; }
    case 4: { // INSERT: the key goes into the slot; the crank turns by itself; a receipt prints
      const gp = new THREE.Vector3(); R.gen.updateMatrixWorld(true); const slot = R.gen.localToWorld(new THREE.Vector3(...R.gen.userData.slot));
      R.gen.getWorldPosition(gp);
      const nrm = rotV([0, 0, 1], BOXY), side = rotV([1, 0, 0], BOXY);
      const ik = X.smooth(sp(S(4), S(4) + 16)), suck = X.easeIn(sp(S(4) + 18, S(4) + 24)), back = X.smooth(sp(S(4) + 18, S(4) + 30));
      // key tip: approaches from the front-right, goes in along -normal
      const out = 0.9 * (1 - ik) + 0.12 - 0.5 * suck, lat = 0.55 * (1 - ik);
      const tip = [slot.x + nrm[0] * out + side[0] * lat, slot.y + 0.25 * (1 - ik), slot.z + nrm[2] * out + side[2] * lat];
      if (suck < 1) { R.fkey.position.set(tip[0] + nrm[0] * 0.42, tip[1], tip[2] + nrm[2] * 0.42); R.fkey.rotation.set(Math.PI / 2, BOXY, 0, "YXZ"); }
      if (back < 1) { const ho = 0.78 + 0.9 * back; R.fhand.position.set(tip[0] + nrm[0] * ho + side[0] * 0.25 * back, tip[1] - 0.04, tip[2] + nrm[2] * ho + side[2] * 0.25 * back); R.fhand.rotation.set(Math.PI / 2, BOXY, 0, "YXZ"); }
      const cr = sp(S(4) + 24, S(4) + 58); R.gen.userData.crank.rotation.x = -cr * Math.PI * 4;
      R.gen.userData.print(X.smooth(sp(S(4) + 30, S(4) + 60)));
      FB.pose({ pos: behindTrolley(BOXP, BOXY), yaw: BOXY, armL: [-1.25, 0.1], elbowL: 0.3, ...thumb, face: "grin" });
      const cd = rotV([Math.sin(0.45), 0, Math.cos(0.45)], BOXY);
      cam = { pos: [gp.x + cd[0] * 3.6, gp.y + 0.2, gp.z + cd[2] * 3.6], look: [gp.x, gp.y - 0.3, gp.z], fov: 48 };
      break; }
    case 5: { // WIDE: Freebie takes the key out of the back, opens the locker, sweeps every shelf into the box
      R.gen.userData.print(1);
      const b0 = behindTrolley(BOXP, BOXY), lkFront = [LKP[0] + 0.55, 0, LKP[2] + 1.15];
      const wk = X.smooth(sp(S5 + 8, S5 + 18)), op = X.smooth(sp(S5 + 14, S5 + 22)); lockerOpen(op);
      const pos = [X.lerp(b0[0], lkFront[0], wk), 0, X.lerp(b0[2], lkFront[2], wk)];
      const keyUp = f < S5 + 16;
      const sweep = f >= ITEM0 - 4 ? Math.sin((f - ITEM0) * 0.45) : 0;
      FB.pose({ pos, yaw: X.lerp(BOXY, -0.6, wk), legL: wk > 0 && wk < 1 ? Math.sin(f * 0.8) * 0.4 : 0, legR: wk > 0 && wk < 1 ? -Math.sin(f * 0.8) * 0.4 : 0,
        armR: keyUp ? [-2.3, 0.1] : f < ITEM0 - 4 ? [-1.4, -0.2] : [-1.2, -0.3 + 0.6 * sweep], elbowR: keyUp ? 0.2 : 0.3, armL: f < ITEM0 - 4 ? [-0.2, 0.1] : [-1.2, 0.3 - 0.6 * sweep], elbowL: 0.3, face: "grin", twist: f >= ITEM0 - 4 ? 0.35 * sweep : 0 });
      FB.cap.visible = f >= CAPF + FLY;
      if (f >= CAPF && f < CAPF + FLY) { const c = R.items[0].o, k = sp(CAPF, CAPF + FLY), hp = headPt(FB, 0.95); c.position.set(X.lerp(R.items[0].home[0], hp.x, k), X.lerp(R.items[0].home[1], hp.y, k) + 0.6 * Math.sin(Math.PI * k), X.lerp(R.items[0].home[2], hp.z, k)); c.rotation.set(0, k * 6, 0); c.scale.setScalar(X.lerp(0.55, 1, k)); }
      if (keyUp) { FB.root.updateMatrixWorld(true); const hv = new THREE.Vector3(); FB.elbows[1].localToWorld(hv.set(0, -0.55, 0.05)); R.freeKey.position.copy(hv); R.freeKey.rotation.set(0, 0, Math.PI); }
      tagFB = true;
      stand(f >= ITEM0 + 10 ? "shock" : "happy", { yaw: -0.55, head: [0, -0.2, 0] });
      P.pose({ pos: PP, yaw: 0.1, armL: [-0.75, 0.7], elbowL: 1.9, armR: [-0.75, 0.7], elbowR: 1.9, head: [0, -0.45, 0], face: "deadpan" });
      cam = { pos: [-0.3, 2.25, 5.3], look: [-0.85, 1.35, -3.0], fov: 50 };
      skip.push(FB);
      if (f >= ITEM0 && f < ITEM0 + 40) shk = [ITEM0, 0.02, 40];
      break; }
    case 6: { // CRASH: Toast sees the empty locker; eyes pop
      const z = X.back(sp(S(6) + 4, S(6) + 10)), ep = X.spring(sp(S(6) + 8, S(6) + 20));
      R.gen.userData.print(1);
      T.pose({ pos: TP, yaw: 0.25, head: [0, -0.35 * (1 - z * 0.6), 0], armL: [-0.3, 0.3], armR: [-0.3, 0.3], face: f >= S(6) + 6 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.1 * ep });
      const hy = T.dims.H - T.dims.HH / 2;
      cam = { pos: [X.lerp(2.1, TP[0] + 0.7, z), X.lerp(1.75, hy - 0.05, z), X.lerp(4.6, TP[2] + 4.0, z)], look: [X.lerp(-0.4, TP[0] - 0.05, z), X.lerp(1.45, hy - 0.05, z), X.lerp(-3.0, TP[2], z)], fov: X.lerp(50, 46, z) };
      if (f >= S(6) + 5) shk = [S(6) + 5, 0.05, 6];
      break; }
    case 7: { // MED: Freebie (in Toast's cap) tips the empty box over Toast's head on his way out — fail screen
      FB.cap.visible = true; R.gen.userData.print(0);
      const LAND = S(7) + 22, k = X.smooth(sp(S(7), LAND - 6)), drop = X.easeIn(sp(LAND - 6, LAND));
      const fbp0 = [-0.15, 0, -1.95];
      if (f < LAND) {
        const top = [fbp0[0] + 0.1, 2.75, fbp0[2] + 0.3], tgt = [TP[0], LOOP.boxY + 1.45, TP[2]];
        const p = [X.lerp(top[0], tgt[0], k), X.lerp(top[1], tgt[1], k) - 1.45 * drop, X.lerp(top[2], tgt[2], k)];
        R.gen.position.set(...p); R.gen.rotation.set(0, X.lerp(BOXY, LOOP.yaw, k), Math.PI * X.smooth(sp(S(7), LAND - 8)), "YXZ");
        FB.pose({ pos: [fbp0[0] + 0.15 * k, 0, fbp0[2] + 0.2 * k], yaw: 0.1, armL: [-2.7 + 1.0 * k, 0.25], armR: [-2.7 + 1.0 * k, -0.25], elbowL: 0.2, elbowR: 0.2, face: "grin" });
        stand(f < S(7) + 10 ? "shock" : "scared", { yaw: LOOP.yaw, armL: [-0.4, 0.5], armR: [-0.4, 0.5], head: [-0.3 * k, 0, 0] });
      } else {
        loopPic(f >= IMP ? "dizzy" : "shock");
        const sq = f < IMP ? 1 - 0.08 * Math.sin(Math.PI * sp(LAND, IMP)) : 1; T.root.scale.y = sq;
        const wk = X.smooth(sp(LAND, LAND + 40)), p = [X.lerp(fbp0[0] + 0.15, DOORX, wk), 0, X.lerp(fbp0[2] + 0.2, -4.4, wk)];
        FB.pose({ pos: p, yaw: X.lerp(0.4, 0.9, wk), armL: [0.1, 0.1], legL: Math.sin(f * 0.7) * 0.4, legR: -Math.sin(f * 0.7) * 0.4, ...thumb, face: "grin" });
      }
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
      tagFB = f < IMP;
      const ci = 1 - X.smooth(sp(LAND - 6, IMP)); cam = { pos: [LOOP.cam.pos[0] + 0.35 * ci, LOOP.cam.pos[1] + 0.45 * ci, LOOP.cam.pos[2] + 1.0 * ci], look: [LOOP.cam.look[0], LOOP.cam.look[1] + 0.4 * ci, LOOP.cam.look[2]], fov: 50 };
      if (f >= LAND && f < LAND + 6) FXS.push({ kind: "puff", pos: [TP[0], 0.25, TP[2] + 0.6], size: 1.0, t: (f - LAND) / 6 });
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false;
        const b0 = IMP + 1, sc = f < b0 + 5 ? X.lerp(3.2, 1, X.easeIn(sp(b0, b0 + 5))) : 1 + 0.06 * Math.sin((f - b0 - 5) * 1.2) * Math.max(0, 1 - (f - b0 - 5) / 10); OV.push(banner("TOASTED!", sc, 1, "#ffe14a", 420));
        const m0 = IMP + 6, ms = f < m0 ? 0 : f < m0 + 5 ? X.lerp(2.4, 1, X.easeIn(sp(m0, m0 + 5))) : 1; OV.push(stamp("MISTAKE #1", 705, 470, 120, 76, "#e0262b", -0.05, ms)); }
      skip.push(FB);
      break; }
    case 8: { // MED: Pixi rolls in on her board and stops beside the box. PRO TIP stamp
      loopPic("sad");
      const rk = X.smooth(sp(S(8), S(8) + 20)), px = X.lerp(4.2, 1.95, rk), pz = X.lerp(-0.9, -1.25, rk);
      P.boardAt([px, 0, pz], -Math.PI / 2 + 0.25, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: -0.35, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [2.7, 1.7, 3.8], look: [1.2, 1.3, -1.8], fov: 50 };
      const a = wordF(4, "pro") - 2, s = f < a ? 0 : f < a + 5 ? X.lerp(3.0, 1, X.easeIn(sp(a, a + 5))) : 1 + 0.05 * Math.sin((f - a - 5) * 1.2) * Math.max(0, 1 - (f - a - 5) / 10);
      OV.push(stamp("PRO TIP", 335, 594, 190, 130, GREEN, 0.105, s));
      skip.push(P);
      break; }
    case 9: { // Step 1: Pixi lifts the box off Toast and turns it to camera — empty cardboard
      const lift = X.smooth(sp(S(9) + 6, S(9) + 22)), turn = X.smooth(sp(S(9) + 18, S(9) + 32));
      const PX = [2.25, 0, -1.1];
      P.boardAt([PX[0] + 0.15, 0, PX[2] - 0.75], -Math.PI / 2 + 0.25, 0, 0, true);
      const hold = [PX[0] - 0.85, 0.8, PX[2] + 0.4];
      const p0 = [TP[0], LOOP.boxY, TP[2]], mid = [X.lerp(TP[0], hold[0], 0.5), 2.4, X.lerp(TP[2], hold[2], 0.5)];
      const bp = lift < 1 ? [X.lerp(p0[0], mid[0], lift), X.lerp(p0[1], mid[1], lift), X.lerp(p0[2], mid[2], lift)] : [X.lerp(mid[0], hold[0], turn), X.lerp(mid[1], hold[1], turn), X.lerp(mid[2], hold[2], turn)];
      R.gen.position.set(...bp); R.gen.rotation.set(Math.PI / 2 * 0.78 * turn, X.lerp(LOOP.yaw, -0.3, turn), Math.PI * (1 - turn), "YXZ");
      P.pose({ pos: PX, yaw: -0.25, armL: [-1.55, 0.25], armR: [-1.55, -0.25], elbowL: 0.25, elbowR: 0.25, lean: 0.05, face: say("pixi", "deadpan") });
      const up = X.smooth(sp(S(9) + 22, S(9) + 36));
      if (up < 1) { T.pose(SIT(up > 0 ? "dizzy" : "sad", { pos: [TP[0], X.lerp(-0.38, 0, up), TP[2]], legL: X.lerp(-2.0, 0, up), legR: X.lerp(-2.0, 0, up), kneeL: X.lerp(2.2, 0, up), kneeR: X.lerp(2.2, 0, up) })); R.rcpt.visible = true; }
      else { stand("sad", { yaw: 0.25, armR: [-0.5, 0.2], elbowR: 0.6 }); R.rcpt.visible = true; }
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
      cam = { pos: [1.75, 1.75, 4.1], look: [1.55, 1.3, -1.4], fov: 50 };
      pinned.push(T); skip.push(P);
      break; }
    case 10: { // Step 2: Pixi hangs a new key on Toast's neck and closes his hand around it
      const PX = [1.55, 0, -1.4];
      P.boardAt([PX[0] + 0.5, 0, PX[2] - 0.8], -Math.PI / 2 + 0.25, 0, 0, true);
      R.neck.visible = false;
      const hk = X.smooth(sp(S(10) + 6, S(10) + 26)), on = f >= S(10) + 26, cl = X.smooth(sp(S(10) + 30, S(10) + 42));
      R.neckNew.visible = on;
      T.pose({ pos: TP, yaw: 0.3, armL: [0.05, 0.12], armR: [X.lerp(0.05, -0.55, cl), X.lerp(0.12, -0.75, cl)], elbowR: X.lerp(0, 1.75, cl), head: [0.15 * cl, 0, 0], face: on ? "happy" : "deadpan" });
      if (!on) { T.root.updateMatrixWorld(true); const nk = new THREE.Vector3(); R.neckNew.children[R.neckNew.children.length - 1].getWorldPosition(nk);
        const h0 = headPt(P, -0.1), top = headPt(T, 0.75), q = hk < 0.5 ? [X.lerp(h0.x + 0.1, top.x, hk * 2), X.lerp(h0.y + 0.6, top.y, hk * 2), X.lerp(h0.z + 0.3, top.z, hk * 2)] : [X.lerp(top.x, nk.x, hk * 2 - 1), X.lerp(top.y, nk.y, hk * 2 - 1), X.lerp(top.z, nk.z, hk * 2 - 1)];
        R.pixiKey.position.set(...q); R.pixiKey.rotation.set(0, 0.3, 0); }
      P.pose({ pos: PX, yaw: -0.55, armL: [X.lerp(-2.2, -1.2, hk), 0.1], elbowL: 0.3, armR: [X.lerp(-2.2, -1.2, hk), -0.1], elbowR: 0.3, face: say("pixi", "deadpan") });
      const pk = X.smooth(sp(S(10) + 30, S(10) + 60));
      cam = { pos: [X.lerp(1.4, 1.05, pk), X.lerp(1.75, 1.5, pk), X.lerp(3.8, 2.5, pk)], look: [X.lerp(1.05, 0.75, pk), X.lerp(1.35, 1.25, pk), X.lerp(-1.6, -1.7, pk)], fov: 50 };
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
      pinned.push(T);
      break; }
    case 11: { // Step 3: a cardboard pop-up rises out of the counter; Pixi pushes its X and it folds flat
      R.neck.visible = false; R.neckNew.visible = true;
      const up = X.back(sp(S(11) + 2, S(11) + 14)), push = X.smooth(sp(S(11) + 40, S(11) + 50)), fold = X.easeIn(sp(S(11) + 50, S(11) + 60));
      R.pop.position.set(2.85, X.lerp(-0.2, 1.2, up), -3.15); R.popW.rotation.x = -Math.PI / 2 * 0.97 * fold;
      const PX = [1.2, 0, -2.45];
      P.boardAt([0.4, 0, -0.9], -Math.PI / 2 + 0.25, 0, 0, true);
      P.pose({ pos: PX, yaw: 0.2, armR: [X.lerp(0, -1.0, push), X.lerp(0.1, 2.5, push)], elbowR: X.lerp(0.3, 0.0, push), armL: [-0.4, 0.3], sway: -0.08 * push, head: [0, 0.35 * push, 0], face: say("pixi", "deadpan") });
      T.pose({ pos: [0.2, 0, -1.6], yaw: 0.5, armL: [0.05, 0.12], armR: [-0.55, -0.75], elbowR: 1.75, face: "happy", head: [0, 0.3, 0] });
      cam = { pos: [1.3, 1.9, 3.3], look: [2.1, 1.6, -3.0], fov: 50 };
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
      break; }
    case 12: { // Recap: three cards stacked full width; Pixi points up at them
      R.neck.visible = false; R.neckNew.visible = true;
      R.pop.position.set(2.85, 1.2, -3.15); R.popW.rotation.x = -Math.PI / 2 * 0.97;
      P.boardAt([0.4, 0, -0.9], -Math.PI / 2 + 0.25, 0, 0, true);
      const pt = X.smooth(sp(S(12) + 4, S(12) + 14));
      P.pose({ pos: [1.3, 0, -2.0], yaw: 0.25, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      T.pose({ pos: [0.05, 0, -1.6], yaw: 0.45, armL: [0.05, 0.12], armR: [-0.55, -0.75], elbowR: 1.75, face: "happy", head: [-0.25, 0.25, 0] });
      cam = { pos: [0.85, 1.3, 3.6], look: [0.85, 1.75, -2.0], fov: 50 };
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0);
      break; }
    case 13: { // Toast nods, hand on his new key; the door opens: Freebie's thumb, then a bigger gold box. Toast already lifting the key
      const TPX = [-0.45, 0, -1.55];
      const nod = fs < 14 ? 0.22 * Math.sin(fs / 14 * Math.PI) : 0, lift = X.smooth(sp(S(13) + 52, S(13) + 66));
      R.neck.visible = false; R.neckNew.visible = lift < 0.5; R.handKey2.visible = lift >= 0.5;
      T.pose({ pos: TPX, yaw: 0.35, armL: [0.05, 0.12], armR: [X.lerp(-0.55, -1.7, lift), X.lerp(-0.75, 0.1, lift)], elbowR: X.lerp(1.75, 0.45, lift), head: [nod, X.lerp(0, -0.35, X.smooth(sp(S(13) + 22, S(13) + 30))), 0], face: say("toast", f >= S(13) + 30 ? "grin" : "happy") });
      const dk = X.smooth(sp(S(13) + 14, S(13) + 22)); R.door.rotation.y = -1.45 * dk;
      const g2 = X.smooth(sp(S(13) + 34, S(13) + 62)), p0 = [DOORX, 0, -3.5], p1 = [0.75, 0, -2.85], pos = [X.lerp(p0[0], p1[0], g2), 0, X.lerp(p0[2], p1[2], g2)];
      if (f >= S(13) + 22 && f < S(13) + 34) { FB.pose({ pos: [DOORX - 0.15, 0, -4.75], yaw: 0, armL: [0, 0.1], ...thumb, armR: [-1.4, 0.25], elbowR: 1.9, face: "grin" }); }
      if (f >= S(13) + 34) { placeTrolley(R.trol2, R.gen2, pos, 0.1, 1.3); pushPose(behindTrolley(pos, 0.1, 1.3), 0.1, "grin", { legL: g2 < 1 ? Math.sin(f * 0.7) * 0.3 : 0, legR: g2 < 1 ? -Math.sin(f * 0.7) * 0.3 : 0, ...(g2 >= 1 ? thumb : {}) }); tagFB = true; }
      FB.cap.visible = true;
      R.trol.position.set(...BOXP); R.trol.rotation.set(0, BOXY, 0); R.gen.position.set(0, -50, 0);
      cam = { pos: [0.9, 1.8, 3.8], look: [0.05, 1.45, -3.0], fov: 54 };
      skip.push(FB);
      break; }
  }
  unclip([T, P, FB], { gap: 0.2, skip, pinned });
  if (tagFB && FB.root.visible) { const hp = headPt(FB, 1.25); OV.push(nameTag((w, h) => proj(hp, w, h), "REAL_STAFF_100")); }
  // ---- counter (top strip) ----
  const showCounter = n >= 2 && n <= 13 && !(n === 7 && f >= IMP);
  if (showCounter) { let lastChange = -99; if (n === 5) for (let i = 0; i < 12; i++) { const a = flyStart(i) + FLY; if (f >= a && f - a < 6) lastChange = a; }
    OV.push(label(`TOAST'S ITEMS: ${items}`, 92, 76, 1, items ? "#ffe14a" : "#ff4d4d", lastChange > 0 ? 0.75 + 0.25 * pop(lastChange, 5) : 1)); }
  // ---- step cards ----
  const STK = (i) => [40 + 470 * 0.3, 196 + i * 70], FULL = [540, 470];
  const cardAt = (i) => { const s0 = S(9 + i), s1 = S(10 + i); if (n < 9 + i || n > 12) return null;
    if (n === 12) { const k = X.smooth(sp(S(12) + 2, S(12) + 14)), from = i < 2 ? STK(i) : FULL, fs0 = i < 2 ? 0.3 : 1, to = [540, 330 + i * 235];
      return [X.lerp(from[0], to[0], k), X.lerp(from[1], to[1], k), X.lerp(fs0, 0.95, k)]; }
    if (f < s1 || i === 2) { const s = f < s0 + 6 ? X.back(sp(s0, s0 + 6)) : 1; return [FULL[0], FULL[1], s]; }
    const k = X.smooth(sp(s1, s1 + 8)); return [X.lerp(FULL[0], STK(i)[0], k), X.lerp(FULL[1], STK(i)[1], k), X.lerp(1, 0.3, k)]; };
  for (let i = 0; i < 3; i++) { const c = cardAt(i); if (c) { const [x, y, s] = c; OV.push((g, w) => { const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.translate(-x * k, -y * k); stepCard(i, x, y, 1)(g, w); g.restore(); }); } }
  if (n === 12) OV.push(chip("SUBSCRIBE", 540, 1030, pop(S(12) + 14, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
