// Toast & Pixi · TIP 2 "Lock It Twice" (Don't Be Toast) — built from scripts/TIPS-1_series.md (14 shots)
import { makeToast, makePixi, makeDonutsaurus, blocky, drawFace } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, fit, card, label, stamp, chip, nameTag, failScreen, proTip, stepCards, hook, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 14, FAIL = 7;
const CARDS = [["SETTINGS > SECURITY >", "2-STEP VERIFICATION: ON"], ["AUTHENTICATOR APP +", "AN EMAIL YOU CONTROL"], ["OFFICIAL SITE ONLY.", "NEVER A LINK."]];
// ---------- layout (back wall z = -5) ----------
const H = 4.8;
const LKP = [-1.55, 0, -4.35], LKY = 0.12, LW = 1.6, LH = 2.5, LD = 1.05;   // real locker
const DOORX = 0.2;
const CPP = [1.75, 0, -4.45], CPY = -0.16;                               // cardboard copy
const SGP = [0.95, 0, -3.55];                                            // arrow sign
const TP = [0.55, 0, -1.95], PP = [-0.75, 0, -1.75];
const GLASS = () => { const z = LKP[2] + LD / 2 + 0.02; return [LKP[0] + Math.sin(LKY) * 0, z]; };
// loop picture (shot 1 == 14 == fail frame of 7)
const LOOP = { cam: null };   // set in build (locker space)
// digits: same within a shot, different between shots 9, 10, 13 (never read aloud)
const CODES = { 9: "481 207", 10: "735 914", 11: "290 846", 12: "517 063", 13: "062 358" };

function keyObj(E, tag, tagCol, s = 1) {
  const { THREE } = E, g = E.group(null, [0, -50, 0]), gold = E.mat("#ffc21a", { emissive: "#6a4a00" });
  const bow = new THREE.Mesh(new THREE.TorusGeometry(0.075 * s, 0.03 * s, 8, 18), gold); bow.position.set(0, -0.07 * s, 0); E.add(bow, g);
  E.box(0.05 * s, 0.3 * s, 0.05 * s, gold, [0, -0.29 * s, 0], { parent: g, center: true });
  E.box(0.08 * s, 0.05 * s, 0.05 * s, gold, [0.05 * s, -0.4 * s, 0], { parent: g, center: true }); E.box(0.06 * s, 0.05 * s, 0.05 * s, gold, [0.04 * s, -0.33 * s, 0], { parent: g, center: true });
  if (tag) { const tw = 0.42, tt = card(E, 512, 170, (c, w, h) => { c.fillStyle = "#ffffff"; c.beginPath(); c.roundRect(4, 4, w - 8, h - 8, 26); c.fill(); c.lineWidth = 10; c.strokeStyle = tagCol; c.stroke(); c.fillStyle = tagCol; c.beginPath(); c.arc(40, h / 2, 14, 0, 7); c.fill(); c.fillStyle = INK; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, tag, 96, w - 110); c.fillText(tag, w / 2 + 24, h / 2 + 4); });
    const tp = E.plane(tw * s, tw * s * 170 / 512, E.mat("#ffffff", { map: tt, side: THREE.DoubleSide }), [(tw / 2 + 0.07) * s, -0.13 * s, 0.012], { parent: g, noShadow: true }); tp.rotation.z = -0.12; }
  return g;
}
function lanyard(E, parent, TH, col) { const m = E.mat(col); for (const sx of [-1, 1]) E.box(0.05, 0.5, 0.03, m, [sx * 0.13, TH - 0.2, 0.245], { parent, center: true, noShadow: true, rot: [0, 0, sx * 0.42] }); }
function cap(E) { const g = E.group(null, [0, -50, 0]), r = E.mat("#e8313a"); E.box(1.06, 0.3, 0.98, r, [0, 0, -0.02], { parent: g }); E.box(0.98, 0.05, 0.5, E.mat("#b81f28"), [0, 0.01, 0.66], { parent: g }); E.box(0.16, 0.08, 0.16, E.mat("#ffffff"), [0, 0.3, -0.02], { parent: g }); E.box(0.3, 0.22, 0.02, E.mat("#ffe14a"), [0, 0.04, 0.48], { parent: g }); return g; }
function coins(E, n) { const g = E.group(null, [0, -50, 0]), m = E.mat("#ffc21a", { emissive: "#6a4a00" }), d = E.mat("#e0a000"); for (let i = 0; i < n; i++) E.cyl(0.12, 0.12, 0.045, i % 2 ? d : m, [((i * 37) % 5 - 2) * 0.006, i * 0.05, 0], { parent: g, seg: 16 }); return g; }
function board(E) { const g = E.group(null, [0, -50, 0]); E.box(0.26, 0.64, 0.045, E.mat("#19e0c6"), [0, 0.0, 0], { parent: g }); E.box(0.26, 0.08, 0.05, E.mat("#ffe14a"), [0, 0.28, 0], { parent: g }); return g; }
// a canvas texture we can redraw (phone / padlock window)
function liveTex(E, w, h) { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, g: c.getContext("2d"), t, key: "" }; }
const drawCode = (L, code, ring, lit) => { const key = code + "|" + Math.round(ring * 40) + "|" + lit; if (L.key === key) return; L.key = key; const g = L.g, w = L.c.width, h = L.c.height;
  g.fillStyle = lit ? "#0f1a2e" : "#1a1d26"; g.fillRect(0, 0, w, h); if (!lit) { L.t.needsUpdate = true; return; }
  g.fillStyle = "#7fe0ff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, code, h * 0.62, w * 0.86); g.fillText(code, w / 2, h / 2 + 4); L.t.needsUpdate = true; };

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  // Toast's own materials so his colours can drain to grey (GUEST)
  R.T.root.traverse((o) => { if (!o.isMesh || o === R.T.faceMesh) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; const cl = ms.map((m) => m.clone()); o.material = Array.isArray(o.material) ? cl : cl[0]; o.userData.c0 = cl.map((m) => m.color.clone()); });
  const greyFace = {}; const tF = R.T.face; R.T.drainK = 0;
  R.T.face = (e = "happy") => { if (R.T.drainK < 0.5) return tF(e); if (!greyFace[e]) greyFace[e] = E.mat("#ffffff", { map: card(E, 512, 450, (g, w, h) => { g.filter = "grayscale(1) brightness(1.05)"; drawFace(g, w, h, R.T.spec.face, e); }) }); R.T.faceMesh.material = greyFace[e]; };
  R.T.drain = (k) => { R.T.drainK = k; const gc = new THREE.Color(); R.T.root.traverse((o) => { if (!o.userData.c0) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; ms.forEach((m, i) => { const c0 = o.userData.c0[i], l = 0.3 * c0.r + 0.55 * c0.g + 0.15 * c0.b; gc.setRGB(l * 0.95 + 0.05, l * 0.95 + 0.05, l * 1.0 + 0.07); m.color.copy(c0).lerp(gc, k); }); }); };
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
  R.F.cap = cap(E); R.F.head.add(R.F.cap); R.F.cap.position.set(0, R.F.dims.HH + 0.06, 0); R.F.cap.visible = false;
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
  // ---- the real locker: TOAST'S ACCOUNT ----
  const metal = E.mat("#5b8fd0"), inn = E.mat("#e6eef7");
  R.LK = E.group(null, LKP, LKY);
  E.box(LW, LH, 0.06, inn, [0, 0, -LD / 2 + 0.03], { parent: R.LK });
  for (const s of [-1, 1]) E.box(0.08, LH, LD, metal, [s * (LW / 2 - 0.04), 0, 0], { parent: R.LK });
  E.box(LW, 0.1, LD, metal, [0, LH - 0.1, 0], { parent: R.LK }); E.box(LW, 0.12, LD, metal, [0, 0, 0], { parent: R.LK });
  R.SHELVES = [0.12, 0.92, 1.68]; R.shelfG = E.group(R.LK, [0, 0, 0]);
  for (const y of R.SHELVES.slice(1)) E.box(LW - 0.16, 0.05, LD - 0.06, E.mat("#ffffff"), [0, y - 0.05, 0], { parent: R.shelfG });
  const plateT = (zero) => card(E, 1024, 320, (g, w, h) => { g.fillStyle = zero ? "#5b8fd0" : "#1d2a52"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffe14a"; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffe14a"; fit(g, "TOAST'S", 140, w - 80); g.fillText("TOAST'S", w / 2, 95);
    g.fillStyle = "#ffffff"; const s = fit(g, "ACCOUNT", 140, w - 80); if (!zero) { g.fillText("ACCOUNT", w / 2, 225); return; }
    const a = g.measureText("ACC").width, b = g.measureText("0").width, c = g.measureText("UNT").width, x0 = w / 2 - (a + b + c) / 2; g.textAlign = "left"; g.fillText("ACC", x0, 225); g.fillStyle = "#ff2a2a"; g.lineWidth = 10; g.strokeStyle = "#ffffff"; g.strokeText("0", x0 + a, 225); g.fillText("0", x0 + a, 225); g.fillStyle = "#ffffff"; g.fillText("UNT", x0 + a + b, 225); });
  E.box(LW + 0.16, 0.5, 0.06, [metal, metal, metal, metal, E.mat("#ffffff", { map: plateT(false) }), metal], [0, LH, LD / 2 - 0.03], { parent: R.LK });
  R.lkDoor = E.group(R.LK, [-LW / 2, 0, LD / 2 + 0.02]);
  for (const [w, h, x, y] of [[0.07, LH - 0.12, 0.035, 0.06], [0.07, LH - 0.12, LW - 0.035, 0.06], [LW, 0.07, LW / 2, 0.06], [LW, 0.07, LW / 2, LH - 0.13]]) E.box(w, h, 0.05, E.mat("#cfd8e6"), [x, y, 0], { parent: R.lkDoor });
  E.box(0.06, 0.4, 0.08, E.mat("#23232e"), [LW - 0.14, 1.0, 0.05], { parent: R.lkDoor });
  E.box(0.16, 0.16, 0.04, E.mat("#ffc21a"), [LW - 0.14, 1.32, 0.04], { parent: R.lkDoor, center: true });   // keyhole plate
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(LW - 0.1, LH - 0.24), new THREE.MeshPhysicalMaterial({ color: "#dff4ff", transparent: true, opacity: 0.2, roughness: 0.05, metalness: 0, side: THREE.DoubleSide, depthWrite: false }));
  gl.position.set(LW / 2, LH / 2 - 0.03, 0); gl.userData.noink = true; R.lkDoor.add(gl);
  for (const [x, y, r] of [[0.4, 1.9, 0.6], [1.15, 0.7, 0.6]]) E.box(0.05, 0.7, 0.01, E.flat("#ffffff", { transparent: true, opacity: 0.35 }), [x, y, 0.01], { parent: R.lkDoor, center: true, noShadow: true, rot: [0, 0, r] });
  // things on the shelves (cap = the one Freebie wears)
  R.capShelf = cap(E); R.items = [];
  R.plush = makeDonutsaurus(E);
  const shelfItems = [[R.capShelf, 2, -0.4, 0.55], [coins(E, 6), 2, 0.1], [coins(E, 4), 2, 0.45], [R.plush.root, 1, -0.4, 0.17], [coins(E, 5), 1, 0.1], [coins(E, 6), 1, 0.45], [board(E), 0, -0.45], [coins(E, 4), 0, 0.1], [coins(E, 6), 0, 0.45]];
  R.LK.updateMatrixWorld(true);
  shelfItems.forEach(([o, sh, x, sc]) => { const v = R.LK.localToWorld(new THREE.Vector3(x, R.SHELVES[sh] + 0.01, -0.1)); R.items.push({ o, home: [v.x, v.y, v.z], sc: sc || 1, sh }); o.position.set(v.x, v.y, v.z); o.rotation.set(0, LKY, 0); o.scale.setScalar(sc || 1); });
  R.plush.pose({ pos: R.items[3].home, scale: 0.17, yaw: LKY });
  // padlock (2-STEP) on the door handle side + email envelope
  R.lockT = liveTex(E, 512, 200);
  R.lock = E.group(null, [0, -50, 0]);
  const blue = E.mat("#2f6bff"), shk = E.mat("#c9d2e0");
  E.box(0.5, 0.42, 0.16, blue, [0, -0.21, 0], { parent: R.lock, center: true });
  for (const s of [-1, 1]) E.box(0.07, 0.3, 0.07, shk, [s * 0.15, 0.13, 0], { parent: R.lock, center: true }); E.box(0.37, 0.07, 0.07, shk, [0, 0.28, 0], { parent: R.lock, center: true });
  const lockFace = card(E, 512, 160, (g, w, h) => { g.fillStyle = "#2f6bff"; g.fillRect(0, 0, w, h); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "2-STEP", 120, w - 40); g.fillText("2-STEP", w / 2, h / 2 + 6); });
  E.plane(0.46, 0.14, E.flat("#ffffff", { map: lockFace }), [0, -0.1, 0.082], { parent: R.lock, noink: true });
  E.plane(0.4, 0.15, E.flat("#ffffff", { map: R.lockT.t }), [0, -0.3, 0.082], { parent: R.lock, noink: true });
  R.env = E.group(null, [0, -50, 0]);
  const envT = card(E, 512, 340, (g, w, h) => { g.fillStyle = "#fff8e8"; g.fillRect(0, 0, w, h); g.strokeStyle = "#c9b48a"; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10); g.beginPath(); g.moveTo(5, 5); g.lineTo(w / 2, h * 0.5); g.lineTo(w - 5, 5); g.stroke(); g.fillStyle = INK; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "MY EMAIL", 96, w - 60); g.fillText("MY EMAIL", w / 2, h * 0.76); });
  E.box(0.56, 0.38, 0.02, [E.mat("#fff8e8"), E.mat("#fff8e8"), E.mat("#fff8e8"), E.mat("#fff8e8"), E.mat("#ffffff", { map: envT }), E.mat("#fff8e8")], [0, 0, 0], { parent: R.env, center: true });
  E.box(0.06, 0.14, 0.05, E.mat("#ff4fa3"), [0, 0.2, 0.02], { parent: R.env, center: true });
  // Toast's phone (in his right hand): code + ring
  R.phT = liveTex(E, 300, 560); R.phone = E.group(R.T.elbows[1], [0, -0.5, 0.2]);
  E.box(0.3, 0.52, 0.05, E.mat("#23232e"), [0, 0, 0], { parent: R.phone, center: true });
  E.plane(0.26, 0.47, E.flat("#ffffff", { map: R.phT.t }), [0, 0, 0.028], { parent: R.phone, noink: true });
  // ---- the cardboard copy, by the door ----
  const cb = E.mat("#c8975a"), cbD = E.mat("#a87a44");
  R.CP = E.group(null, CPP, CPY); R.cpTilt = E.group(R.CP, [0.8, 0, 0.05]);   // pivots on its front-right bottom edge
  const front = card(E, 640, 1000, (g, w, h) => { g.fillStyle = "#c8975a"; g.fillRect(0, 0, w, h); g.fillStyle = "#5f93d4"; g.fillRect(14, 120, w - 28, h - 140);
    g.fillStyle = "rgba(255,255,255,0.18)"; for (let i = 0; i < 9; i++) g.fillRect(14 + i * 70 + (i % 3) * 7, 120, 22, h - 140);
    g.fillStyle = "#cfe3f7"; g.fillRect(60, 170, w - 120, h - 260); g.fillStyle = "#5f93d4"; g.fillRect(60, 520, w - 120, 18);
    g.fillStyle = "#c8975a"; g.fillRect(410, 560, 150, 150); g.strokeStyle = "#8a6232"; g.lineWidth = 6; g.setLineDash([12, 8]); g.strokeRect(410, 560, 150, 150); g.setLineDash([]);
    g.fillStyle = "#e0b04a"; g.beginPath(); g.arc(370, 640, 32, 0, 7); g.fill(); g.fillStyle = "#1a1410"; g.beginPath(); g.arc(370, 632, 11, 0, 7); g.fill(); g.fillRect(364, 636, 12, 26); });
  E.box(1.6, 2.5, 0.06, [cb, cb, cb, cb, E.mat("#ffffff", { map: front }), cbD], [-0.8, 0, -0.03], { parent: R.cpTilt });
  E.box(1.76, 0.5, 0.06, [cb, cb, cb, cb, E.mat("#ffffff", { map: plateT(true) }), cbD], [-0.8, 2.5, -0.02], { parent: R.cpTilt, rot: [0, 0, 0.03] });
  R.cpStick = E.box(0.06, 2.0, 0.06, cbD, [-0.8, 0, -0.75], { parent: R.cpTilt, rot: [-0.33, 0, 0] });
  R.CP.updateMatrixWorld(true); R.cpHole = R.cpTilt.localToWorld(new THREE.Vector3(-0.8 + (370 / 640 - 0.5) * 1.6, (1 - 640 / 1000) * 2.5, 0.02)); R.cpFlap = R.cpTilt.localToWorld(new THREE.Vector3(-0.8 + (485 / 640 - 0.5) * 1.6, (1 - 635 / 1000) * 2.5, 0.0));
  // arrow sign on a stick
  const arrowT = card(E, 900, 420, (g, w, h) => { g.fillStyle = "#ffe14a"; g.strokeStyle = INK; g.lineWidth = 14; g.beginPath(); g.moveTo(20, 40); g.lineTo(w - 200, 40); g.lineTo(w - 200, 0 + 8); g.lineTo(w - 10, h / 2); g.lineTo(w - 200, h - 8); g.lineTo(w - 200, h - 40); g.lineTo(20, h - 40); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = "#d61f1f"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "FREE PET", 140, w - 300); g.fillText("FREE PET", (w - 180) / 2, 150); g.fillStyle = INK; fit(g, "— LOG IN HERE", 84, w - 300); g.fillText("— LOG IN HERE", (w - 180) / 2, 285); });
  R.SG = E.group(null, SGP, -0.35); E.box(0.07, 1.5, 0.07, E.mat("#8a6a46"), [0, 0, 0], { parent: R.SG });
  E.box(1.2, 0.56, 0.04, [cb, cb, cb, cb, E.mat("#ffffff", { map: arrowT }), cbD], [0, 1.35, 0.05], { parent: R.SG });
  // keys
  const TH = R.T.dims.TH;
  R.neck = E.group(R.T.torso, [0, 0, 0]); lanyard(E, R.neck, TH, "#d61f1f"); const k1 = keyObj(E, "PASSWORD", "#d61f1f", 0.9); R.neck.add(k1); k1.position.set(0, TH - 0.36, 0.27);
  R.handKey = keyObj(E, "PASSWORD", "#d61f1f", 0.9); R.T.elbows[1].add(R.handKey); R.handKey.position.set(0, -0.46, 0.17);
  R.fkey = keyObj(E, "PASSWORD", "#d61f1f", 1.0);           // INSERT key / Freebie's hand key
  R.fhand = E.group(null, [0, -50, 0]); E.box(0.27, 0.55, 0.3, E.mat("#ff8a1f"), [0, 0.18, 0], { parent: R.fhand, center: true }); E.box(0.29, 0.07, 0.32, E.mat("#e06a10"), [0, -0.12, 0], { parent: R.fhand, center: true }); E.box(0.25, 0.2, 0.27, E.mat("#ffcf9e"), [0, -0.25, 0], { parent: R.fhand, center: true });
  R.sleeve = E.group(null, [0, -50, 0]); E.box(0.24, 0.24, 0.6, E.mat("#8d929c"), [0, 0, -0.3], { parent: R.sleeve, center: true }); E.box(0.22, 0.2, 0.2, E.mat("#efc9a4"), [0, 0, 0.08], { parent: R.sleeve, center: true });
  R.copyKey = keyObj(E, null, null, 0.9);                    // shot 13: Freebie's copied key
  const cp = R.LK.localToWorld(new THREE.Vector3(2.9, 1.95, 4.4)), cl = R.LK.localToWorld(new THREE.Vector3(-0.1, 1.3, 0.3)); LOOP.cam = { pos: [cp.x, cp.y, cp.z], look: [cl.x, cl.y, cl.z], fov: 42 };
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, F: FB } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 24; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0), segE = (i) => (L[i] ? Math.round(L[i].e * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, light = ["interior", "night", 0.3], grade = null, caption = true, skip = [], pinned = [];
  // ---- reset ----
  [T, P, FB].forEach((q) => q.pose({ visible: false })); P.boardAt([3.8, 0.0, -0.4], 0.3, 0, 0, false);
  T.drain(0); if (R.phone.parent !== R.T.elbows[1]) R.T.elbows[1].add(R.phone); R.neck.visible = false; R.handKey.visible = false; R.phone.visible = false; FB.cap.visible = false; R.capShelf.visible = true;
  [R.fkey, R.fhand, R.sleeve, R.copyKey, R.lock, R.env].forEach((o) => o.position.set(0, -50, 0));
  R.door.rotation.y = 0; R.lkDoor.rotation.y = 0; R.cpTilt.rotation.set(0, 0, 0); R.shelfG.visible = true; R.items.forEach((it) => (it.o.visible = true));
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = new THREE.Vector3(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  let tagFB = false, guest = 0, locks = 1;
  const lockerOpen = (k) => (R.lkDoor.rotation.y = -1.95 * k);
  const lkLocal = (x, y, z) => { R.LK.updateMatrixWorld(true); return R.LK.localToWorld(new THREE.Vector3(x, y, z)); };
  // Freebie inside the locker (shelves out of his way, cap from the top shelf on his head)
  const inLocker = (face, o = {}) => { R.shelfG.visible = false; R.items.forEach((it) => (it.o.visible = it.sh === 0 && it.o !== R.items[6].o)); R.capShelf.visible = false; FB.cap.visible = true;
    const p = lkLocal(0.36, 0.12, -0.05); FB.pose({ pos: [p.x, 0.12, p.z], yaw: LKY, scale: 0.92, armL: [0.1, 0.1], armR: [-0.55, 0.25], elbowR: 1.95, face, ...o }); };
  const glassFace = (o = {}) => { const p = lkLocal(-0.38, 0, LD / 2 + 0.62); T.pose({ pos: [p.x, 0, p.z], yaw: Math.PI + LKY, armL: [-1.6, 0.55], armR: [-1.6, 0.55], elbowL: 0.35, elbowR: 0.35, lean: 0.12, head: [0.08, 0, 0], stretch: [1.0, 1.0], face: "shock", ...o }); };
  const loopPic = (face) => { inLocker("grin"); glassFace({ face }); T.drain(1); guest = 1; pinned.push(T, FB); };
  // keypad digits on lock + phone
  const showCode = (code, ring, lit = true) => { drawCode(R.lockT, code, ring, lit); const P2 = R.phT, key = code + Math.round(ring * 60); if (P2.key === key) return; P2.key = key;
    const g = P2.g, w = P2.c.width, h = P2.c.height; g.fillStyle = "#0f1a2e"; g.fillRect(0, 0, w, h); g.fillStyle = "#7fe0ff"; g.textAlign = "center"; g.textBaseline = "middle"; const [c1, c2] = code.split(" "); g.font = F(118); g.fillText(c1, w / 2, h * 0.2); g.fillText(c2, w / 2, h * 0.42);
    g.strokeStyle = "#3a4a66"; g.lineWidth = 22; g.beginPath(); g.arc(w / 2, h * 0.72, 80, 0, 7); g.stroke(); g.strokeStyle = "#7fe0ff"; g.beginPath(); g.arc(w / 2, h * 0.72, 80, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.max(0.001, ring)); g.stroke(); P2.t.needsUpdate = true; };
  const phoneOut = (armX, elbow) => { R.phone.visible = true; R.phone.rotation.set(-(armX - elbow), 0, 0); };
  const lockOn = (k = 1) => { const p = lkLocal(LW / 2 - 0.16, 1.28, LD / 2 + 0.16); R.lock.position.set(p.x, p.y + 0.35 * (1 - k), p.z + 0.25 * (1 - k)); R.lock.rotation.set(0, LKY, 0.3 * (1 - k)); };
  const envOn = () => { const p = lkLocal(-LW / 2 + 0.45, 1.9, LD / 2 + 0.1); R.env.position.set(p.x, p.y, p.z); R.env.rotation.set(0, LKY, -0.08); };
  const stand = (face, o = {}) => T.pose({ pos: TP, yaw: -0.25, armL: [0.05, 0.12], armR: [0.05, 0.12], face, ...o });
  const keyHold = { armR: [-1.0, -0.15], elbowR: 0.9 };

  switch (n) {
    case 1: case 14: {
      // opening / loop picture: close on Toast's face, cheek on the glass, Freebie in the locker behind
      loopPic(n === 1 ? say("toast", "scared") : "scared"); glassFace({ face: n === 1 ? say("toast", "scared") : "scared", yaw: Math.PI + LKY - 0.55, head: [0.05, -1.05, 0.08] });
      const hp = headPt(T, 0.42), dv = lkLocal(0, 0, 0), dir = R.LK.localToWorld(new THREE.Vector3(0.62, 0, 0.78)).sub(dv).normalize(), fd = new THREE.Vector3(); T.head.getWorldDirection(fd); fd.y = 0; fd.normalize().multiplyScalar(0.75).add(dir.multiplyScalar(0.25)).normalize();
      cam = { pos: [hp.x + fd.x * 3.5, hp.y + 0.15, hp.z + fd.z * 3.5], look: [hp.x, hp.y - 0.05, hp.z], fov: 50 };
      caption = false; if (n === 1) hook(OV, "HE CLICKED", "THE LINK", f);
      else { caption = false; if (fs < 6) shk = [S(14), 0.12, 6]; }
      break; }
    case 2: { // WIDE: real locker left, cardboard copy by the door; Pixi points at the zero; Toast has the key in hand
      const pt = X.smooth(sp(segF(1) - 8, segF(1) + 4));
      P.pose({ pos: [-0.75, 0, -1.6], yaw: X.lerp(0.2, 0.55, pt), armL: [-0.1, 0.1], armR: [X.lerp(-0.2, -1.75, pt), X.lerp(0.1, -0.35, pt)], elbowR: X.lerp(0.4, 0.05, pt), head: [-0.12 * pt, 0.35 * pt, 0], face: say("pixi", "deadpan") });
      R.handKey.visible = true; stand("happy", { pos: [0.45, 0, -1.5], yaw: X.lerp(-0.1, 0.35, X.smooth(sp(S(2), S(2) + 30))), ...keyHold, head: [-0.1, 0.25, 0] });
      cam = { pos: [0.2, 3.1, X.lerp(4.3, 4.0, Math.min(1, fs / 90))], look: [0.2, 1.55, -3.6], fov: 58 };
      break; }
    case 3: { // CU: Toast, smug, eyes on the arrow sign
      R.handKey.visible = true;
      T.pose({ pos: TP, yaw: 0.25, ...keyHold, armL: [-0.2, 0.2], elbowL: 0.4, head: [-0.08, 0.15, 0.06], face: say("toast", "smug") });
      const hp = headPt(T, 0.4); cam = { pos: [hp.x - 0.3, hp.y + 0.05, hp.z + 2.9], look: [hp.x + 0.25, hp.y - 0.55, hp.z], fov: 50 };
      break; }
    case 4: { // INSERT: the key into the cardboard lock; a grey sleeve comes through the flap and takes it
      const hole = R.cpHole, nrm = [Math.sin(CPY), 0, Math.cos(CPY)], side = [Math.cos(CPY), 0, -Math.sin(CPY)];
      const ik = X.smooth(sp(S(4), S(4) + 18)), grab = X.smooth(sp(S(4) + 26, S(4) + 36)), pull = X.easeIn(sp(S(4) + 40, S(4) + 52)), back = X.smooth(sp(S(4) + 24, S(4) + 40));
      const out = 0.8 * (1 - ik) + 0.12;
      const kp = [hole.x + nrm[0] * out, hole.y + 0.2 * (1 - ik), hole.z + nrm[2] * out];
      // sleeve reaches from the flap to the key, then pulls it back through the flap
      const fl = R.cpFlap, sl = [X.lerp(fl.x, kp[0] + side[0] * 0.12, grab), fl.y, X.lerp(fl.z, kp[2] + side[2] * 0.12, grab) + 0.1 * grab];
      if (pull < 1) { R.sleeve.position.set(sl[0] + (fl.x - sl[0]) * pull, sl[1], sl[2] + (fl.z - sl[2]) * pull); R.sleeve.rotation.set(0, CPY - Math.PI / 2 + 0.2, 0); R.sleeve.visible = grab > 0.02; }
      const kk = f < S(4) + 36 ? kp : [R.sleeve.position.x, R.sleeve.position.y, R.sleeve.position.z];
      if (pull < 0.95) { R.fkey.position.set(kk[0] + nrm[0] * 0.42, kk[1] + 0.05, kk[2] + nrm[2] * 0.42); R.fkey.rotation.set(Math.PI / 2, CPY, 0, "YXZ"); }
      if (back < 1) { const ho = 0.78 + 0.9 * back; R.fhand.position.set(kp[0] + nrm[0] * ho, kp[1] - 0.04, kp[2] + nrm[2] * ho); R.fhand.rotation.set(Math.PI / 2, CPY, 0, "YXZ"); }
      cam = { pos: [hole.x + nrm[0] * 3.4 + 0.75, hole.y + 0.55, hole.z + nrm[2] * 3.4], look: [hole.x - 0.15, hole.y + 0.75, hole.z], fov: 50 };
      break; }
    case 5: { // WIDE: Freebie steps out from behind the copy, walks to the real locker, opens it with the key, steps in, cap on. Toast drains to GUEST
      const a = S(5), wk = X.smooth(sp(a + 2, a + 40)), op = X.smooth(sp(a + 38, a + 46)), inK = X.smooth(sp(a + 46, a + 60)), cl = X.smooth(sp(a + 62, a + 70));
      const p0 = [CPP[0] - 0.4, 0, CPP[2] - 0.1], p1 = (() => { const v = lkLocal(0.25, 0, LD / 2 + 0.75); return [v.x, 0, v.z]; })(), pin = lkLocal(0, 0.12, -0.05);
      lockerOpen(op * (1 - cl));
      if (inK < 1) { const pos = [X.lerp(p0[0], p1[0], wk), 0, X.lerp(p0[2] + 0.9 * Math.sin(Math.PI * wk), p1[2], wk)];
        const walk = wk > 0 && wk < 1; const pp = inK > 0 ? [X.lerp(pos[0], pin.x, inK), 0.12 * inK, X.lerp(pos[2], pin.z, inK)] : pos;
        FB.pose({ pos: pp, yaw: inK > 0 ? X.lerp(Math.PI + LKY, Math.PI * 2 + LKY, inK) : wk < 0.95 ? -1.7 : X.lerp(-1.7, Math.PI + LKY - Math.PI * 2, X.smooth(sp(a + 36, a + 42))), legL: walk ? Math.sin(f * 0.8) * 0.45 : 0, legR: walk ? -Math.sin(f * 0.8) * 0.45 : 0, armR: f < a + 44 ? [-1.4, 0.1] : [0.1, 0.1], elbowR: 0.3, armL: [0.1, 0.1], scale: X.lerp(1, 0.92, inK), face: "grin" });
        if (f < a + 44) { FB.root.updateMatrixWorld(true); const hv = new THREE.Vector3(); FB.elbows[1].localToWorld(hv.set(0, -0.55, 0.12)); R.fkey.position.copy(hv); R.fkey.rotation.set(0, 0, Math.PI); }
      } else { inLocker("grin"); }
      if (f >= a + 56) { R.capShelf.visible = false; FB.cap.visible = true; } if (inK > 0.3) R.shelfG.visible = false;
      tagFB = true;
      const dr = X.smooth(sp(a + 48, a + 58)); T.drain(dr); guest = pop(a + 57, 7);
      stand(dr > 0.5 ? "shock" : "happy", { pos: [0.45, 0, -1.5], yaw: X.lerp(0.35, -0.45, wk), head: [0, 0, 0] });
      cam = { pos: [0.2, 3.0, 4.2], look: [0.1, 1.5, -3.6], fov: 58 };
      skip.push(FB);
      break; }
    case 6: { // CRASH: Toast looks at his grey hands; eyes pop
      T.drain(1); guest = 1;
      const z = X.back(sp(S(6) + 2, S(6) + 9)), ep = X.spring(sp(S(6) + 8, S(6) + 20));
      T.pose({ pos: TP, yaw: 0.2, head: [0.35 * (1 - ep * 0.7), 0, 0], armL: [-1.3, 0.25], armR: [-1.3, 0.25], elbowL: 1.1, elbowR: 1.1, face: f >= S(6) + 6 ? "shock" : "sad", eyePop: ep, headScale: 1 + 0.1 * ep });
      inLocker("grin");
      const hy = T.dims.H - T.dims.HH / 2;
      cam = { pos: [X.lerp(TP[0] + 1.2, TP[0] + 0.4, z), X.lerp(2.0, hy - 0.2, z), X.lerp(TP[2] + 5.0, TP[2] + 3.9, z)], look: [TP[0] - 0.05, X.lerp(1.4, hy - 0.75, z), TP[2]], fov: X.lerp(52, 46, z) };
      if (f >= S(6) + 5) shk = [S(6) + 5, 0.05, 6];
      break; }
    case 7: { // Toast runs at the locker; Freebie pulls the glass door shut; Toast hits it flat. Fail screen
      T.drain(1); guest = f < IMP ? 1 : 1;
      const a = S(7), HIT = IMP - 2, rk = X.easeIn(sp(a + 2, HIT));
      inLocker("grin", { armR: f < a + 12 ? [-1.5, -0.4] : [-0.55, 0.25], elbowR: f < a + 12 ? 0.2 : 1.95 });
      lockerOpen(0.55 * (1 - X.smooth(sp(a + 2, a + 12))));
      if (f < HIT) { const g0 = lkLocal(-0.3, 0, LD / 2 + 0.62), s0 = lkLocal(-1.9, 0, 2.6); const p = [X.lerp(s0.x, g0.x, rk), 0, X.lerp(s0.z, g0.z, rk)]; T.pose({ pos: p, yaw: Math.PI + LKY + 0.6 * (1 - rk), lean: 0.3, armL: [-1.6, 0.2], armR: [-1.6, 0.2], legL: Math.sin(f * 1.1) * 0.7, legR: -Math.sin(f * 1.1) * 0.7, face: "angry" }); }
      else { glassFace({ face: f >= IMP ? "dizzy" : "shock" }); const sq = f < IMP + 6 ? 1 - 0.1 * Math.sin(Math.PI * sp(HIT, IMP + 6)) : 1; T.root.scale.z = sq; pinned.push(T); }
      tagFB = f < IMP; pinned.push(FB);
      const ci = 1 - X.smooth(sp(a, HIT)); cam = { pos: [LOOP.cam.pos[0] - 0.3 * ci, LOOP.cam.pos[1] + 0.2 * ci, LOOP.cam.pos[2] + 0.8 * ci], look: [...LOOP.cam.look], fov: 44 + 6 * ci };
      if (f >= HIT && f < HIT + 5) FXS.push({ kind: "puff", pos: [LKP[0] + 0.3, 1.6, LKP[2] + LD / 2 + 0.3], size: 0.9, t: (f - HIT) / 5 });
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 2); guest = 0; }
      break; }
    case 8: { // Pixi rolls in; snap back to shot 2's layout (before it happens). PRO TIP + DO THIS FIRST
      const a = S(8), snap = a + 6;
      if (f < snap) { loopPic("sad"); cam = { ...LOOP.cam }; }
      else { R.neck.visible = true; stand("happy", { yaw: 0.2 });
        FB.pose({ pos: [CPP[0] + 0.25, 0, CPP[2] + 0.75], yaw: -0.3, armL: [0.1, 0.1], armR: [-0.55, 0.25], elbowR: 1.95, face: "grin" }); tagFB = true;
        cam = { pos: [0.2, 2.1, 4.1], look: [0.15, 1.7, -3.4], fov: 58 }; }
      flash = f0 >= snap && f0 < snap + 3 ? 0.55 : 0;
      const rk = X.smooth(sp(a, a + 22)), px = X.lerp(-3.6, -0.8, rk), pz = X.lerp(-0.4, -1.4, rk);
      P.boardAt([px, 0, pz], Math.PI / 2 + 0.15, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: 0.45, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      proTip(OV, X, f, wordF(3, "pro") - 2);
      OV.push(chip("DO THIS FIRST", 540, 540, pop(wordF(3, "before"), 8), GREEN, false, 60));
      skip.push(P, FB);
      break; }
    case 9: { // Step 1: Pixi snaps the blue padlock onto the locker door; its code window lights up. LOCKS: 2
      R.neck.visible = true; const a = S(9), snapF = a + 26, lit = f >= snapF + 6;
      const lk = X.smooth(sp(a + 6, snapF)); if (f >= snapF) locks = 2;
      const lp = lkLocal(LW / 2 + 0.55, 0, LD / 2 + 0.75);
      P.boardAt([lp.x + 1.2, 0, lp.z + 0.6], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [lp.x, 0, lp.z], yaw: LKY - 1.25, armR: [X.lerp(-1.2, -1.7, lk), -0.2], elbowR: 0.25, armL: [-0.3, 0.2], face: say("pixi", "deadpan") });
      if (f < snapF) { P.root.updateMatrixWorld(true); const hv = new THREE.Vector3(); P.elbows[1].localToWorld(hv.set(0, -0.6, 0.1)); const tgt = lkLocal(LW / 2 - 0.16, 1.28, LD / 2 + 0.16); R.lock.position.set(X.lerp(hv.x, tgt.x, lk), X.lerp(hv.y, tgt.y, lk), X.lerp(hv.z, tgt.z, lk)); R.lock.rotation.set(0, LKY, 0.4 * (1 - lk)); }
      else lockOn(1 - 0.12 * Math.exp(-(f - snapF) / 3) * Math.cos((f - snapF) * 1.6) + 0.12 * 0);
      showCode(CODES[9], 1, lit);
      const pk = X.smooth(sp(a, a + 60)), c0 = lkLocal(0.35, 1.75, X.lerp(4.2, 3.6, pk)), c1 = lkLocal(0.45, 1.25, 0); cam = { pos: [c0.x, c0.y, c0.z], look: [c1.x, c1.y, c1.z], fov: 52 };
      break; }
    case 10: { // Step 2: Toast's phone shows the same digits as the padlock, ring runs down; Pixi clips MY EMAIL to the locker
      R.neck.visible = true; locks = 2; lockOn(); const a = S(10), ring = 1 - sp(a, Eo(10));
      showCode(CODES[10], ring, true); R.T.elbows[0].add(R.phone); phoneOut(-1.25, 0.6);
      const tp10 = lkLocal(1.55, 0, LD / 2 + 1.1); T.pose({ pos: [tp10.x, 0, tp10.z], yaw: LKY + 0.1, armL: [-1.25, -0.2], elbowL: 0.6, armR: [0.05, 0.12], head: [0.25, 0.3, 0], face: "happy" });
      const ek = X.smooth(sp(a + 40, a + 62)), ep = (() => { const v = lkLocal(-LW / 2 + 0.45, 1.9, LD / 2 + 0.1); return v; })();
      const lp = lkLocal(-1.1, 0, LD / 2 + 0.85);
      P.boardAt([lp.x - 0.9, 0, lp.z + 0.6], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [lp.x, 0, lp.z], yaw: LKY + 1.2, armL: [X.lerp(-1.2, -2.1, ek), 0.1], elbowL: 0.25, armR: [-0.2, 0.2], face: say("pixi", "deadpan") });
      if (ek < 1) { P.root.updateMatrixWorld(true); const hv = new THREE.Vector3(); P.elbows[0].localToWorld(hv.set(0, -0.62, 0.12)); R.env.position.set(X.lerp(hv.x, ep.x, ek), X.lerp(hv.y, ep.y, ek), X.lerp(hv.z, ep.z, ek)); R.env.rotation.set(0, LKY, -0.08); } else envOn();
      // phone first (close on the phone + padlock), then pull back to see the envelope go on
      const pb = X.smooth(sp(a + 26, a + 44)); R.T.root.updateMatrixWorld(true); const phv = new THREE.Vector3(); R.phone.getWorldPosition(phv);
      const lkp = R.lock.position, w0 = lkLocal(0, 1.5, 4.3), w1 = lkLocal(-0.1, 1.35, 0);
      cam = { pos: [X.lerp((phv.x + lkp.x) / 2 + 0.25, w0.x, pb), X.lerp(phv.y + 0.25, w0.y, pb), X.lerp(phv.z + 3.0, w0.z, pb)], look: [X.lerp((phv.x + lkp.x) / 2, w1.x, pb), X.lerp((phv.y + lkp.y) / 2, w1.y, pb), X.lerp((phv.z + lkp.z) / 2, w1.z, pb)], fov: 50 };
      break; }
    case 11: { // Step 3: Pixi tips the cardboard copy over with one foot: nothing behind it. She taps the real locker's name plate
      R.neck.visible = true; locks = 2; lockOn(); envOn(); showCode(CODES[11], 0.6, true);
      const a = S(11), kick = X.smooth(sp(a + 8, a + 16)), fall = X.easeIn(sp(a + 14, a + 30)), go = X.smooth(sp(a + 62, a + 100)), tap = f >= a + 104 ? Math.max(0, Math.sin((f - a - 104) * 0.5)) : 0;
      R.cpTilt.rotation.x = 1.5 * fall + (f >= a + 30 ? 0.06 * Math.exp(-(f - a - 30) / 4) * Math.sin((f - a - 30) * 1.5) : 0);
      const pA = [CPP[0] - 1.05, 0, CPP[2] + 1.0], pB = (() => { const v = lkLocal(0.25, 0, LD / 2 + 0.85); return [v.x, 0, v.z]; })();
      const pos = [X.lerp(pA[0], pB[0], go), 0, X.lerp(pA[2], pB[2], go)];
      P.boardAt([0.4, 0, -0.4], Math.PI / 2, 0, 0, false);
      P.pose({ pos, yaw: go > 0 && go < 1 ? -1.6 : go >= 1 ? Math.PI + LKY : 0.9, legR: -1.0 * kick * (1 - fall), legL: 0, legRz: 0, armL: go >= 1 ? [-2.5 - 0.15 * tap, 0.15] : [-0.2, 0.3], elbowL: 0.15, armR: [-0.2, 0.3], legL2: 0,
        ...(go > 0 && go < 1 ? { legL: Math.sin(f * 0.8) * 0.4, legR: -Math.sin(f * 0.8) * 0.4 } : {}), face: say("pixi", "deadpan") });
      const ck = X.smooth(sp(a + 56, a + 92));
      cam = { pos: [X.lerp(1.3, -0.5, ck), X.lerp(2.6, 2.5, ck), X.lerp(2.6, 2.7, ck)], look: [X.lerp(1.2, -1.4, ck), X.lerp(1.2, 1.9, ck), -4.0], fov: 54 };
      if (f >= a + 28 && f < a + 34) FXS.push({ kind: "puff", pos: [CPP[0] - 0.6, 0.2, CPP[2] + 1.6], size: 1.3, t: (f - a - 28) / 6 });
      skip.push(P);
      break; }
    case 12: { // Recap
      R.neck.visible = true; locks = 2; lockOn(); envOn(); R.cpTilt.rotation.x = 1.5; showCode(CODES[12], 0.8, true);
      const pt = X.smooth(sp(S(12) + 4, S(12) + 14));
      P.boardAt([1.3, 0, -0.9], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [0.55, 0, -2.0], yaw: 0.0, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      T.pose({ pos: [-0.65, 0, -1.9], yaw: 0.1, armL: [0.05, 0.12], armR: [0.05, 0.12], face: "happy", head: [-0.25, 0.25, 0] });
      cam = { pos: [0.0, 1.3, 2.4], look: [0.0, 1.75, -2.0], fov: 50 };
      break; }
    case 13: { // Freebie tries a copied key: it turns, the padlock holds. Thumb up. Toast holds his phone out, screen first
      locks = 2; lockOn(); envOn(); R.cpTilt.rotation.x = 1.5; R.neck.visible = true;
      const a = S(13), seg = segF(8), tr = X.smooth(sp(a + 4, a + 12)), turnK = f >= a + 14 && f < a + 26 ? Math.sin((f - a - 14) / 12 * Math.PI) : 0, rattle = f >= a + 16 && f < a + 26 ? Math.sin((f - a) * 2.2) * 0.05 : 0;
      const fpK = X.smooth(sp(seg - 6, seg + 4));
      const fp = lkLocal(0.0, 0, LD / 2 + 0.68);
      FB.pose({ pos: [fp.x, 0, fp.z], yaw: X.lerp(Math.PI + LKY, LKY + 0.65, fpK), armR: fpK > 0.5 ? [-0.55, 0.25] : [-1.45, 0.05], elbowR: fpK > 0.5 ? 1.95 : 0.25, armL: [0.1, 0.1], face: say("freebie", "grin") });
      if (fpK < 0.5) { FB.root.updateMatrixWorld(true); const hv = new THREE.Vector3(); FB.elbows[1].localToWorld(hv.set(0, -0.6, 0.1)); R.copyKey.position.copy(hv); R.copyKey.rotation.set(-Math.PI / 2, FB.root.rotation.y, turnK * 1.4, "YXZ"); }
      lockOn(); R.lock.rotation.z = rattle;
      showCode(CODES[13], 1 - sp(a, Eo(13)), true);
      const tg = segF(9), hold = X.smooth(sp(tg + 2, tg + 16));
      const aX = X.lerp(-0.6, -1.5, hold), eR = X.lerp(0.9, 0.15, hold); phoneOut(aX, eR);
      T.pose({ pos: [0.75, 0, -2.2], yaw: X.lerp(-0.2, -0.75, hold), armR: [aX, X.lerp(0.1, -0.15, hold)], elbowR: eR, armL: [0.05, 0.12], face: say("toast", "grin") });
      tagFB = true;
      cam = { pos: [1.9, 2.2, 2.0], look: [-0.6, 1.35, -3.4], fov: 50 };
      const c0 = tg + 4; OV.push(chip("STAFF NEVER ASK FOR YOUR CODE", 540, 1450, pop(c0, 8), "#e0262b", false, 50));
      skip.push(FB);
      break; }
  }
  unclip([T, P, FB], { gap: 0.15, skip, pinned });
  if (tagFB && FB.root.visible) { const hp = headPt(FB, 1.25); OV.push(nameTag((w, h) => proj(hp, w, h), "REAL_STAFF_100")); }
  if (guest > 0 && T.root.visible) { const hp = headPt(T, n === 6 ? 1.0 : (n === 1 || n === 14) ? 0.98 : 1.2); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; g.save(); g.translate(p[0], p[1]); g.scale(guest, guest); g.font = F(50, k); const tw = g.measureText("GUEST").width + 50 * k; g.fillStyle = "rgba(70,72,84,0.9)"; g.strokeStyle = "#e8e8ee"; g.lineWidth = 5 * k; g.beginPath(); g.roundRect(-tw / 2, -38 * k, tw, 76 * k, 18 * k); g.fill(); g.stroke(); g.fillStyle = "#e8e8ee"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("GUEST", 0, 3 * k); g.restore(); }); }
  // counter
  const showCounter = n >= 2 && n <= 13 && !(n === FAIL && f >= IMP) && !(n === 8 && f < S(8) + 6);
  if (showCounter) OV.push(label(`LOCKS ON ACCOUNT: ${locks}`, 92, 70, 1, locks > 1 ? "#7dff8a" : "#ffe14a", n === 9 && f >= S(9) + 26 ? 0.8 + 0.2 * pop(S(9) + 26, 6) : 1));
  stepCards(OV, X, f, CARDS, [S(9), S(10), S(11), S(12), S(13)]);
  if (n === 12) OV.push(commentAsk("LOCKED", pop(wordF(7, "locked") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
