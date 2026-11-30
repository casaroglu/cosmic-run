// FLING-A-SNACK — our parody throw-food-for-animals map (TIP 9), the SNATCH-A-YOLK field re-dressed.
// The field runs up the frame: the two bases near the camera (z = 0), the RARE strip far away (z = -20).
import * as THREE from "three";
import { INK, F, fit, card } from "./tipsui.js";

export const BASE = { blue: [-1.6, 0, 0], pink: [1.6, 0, 0] };
export const BAR = { blue: [-3.65, 0, 0.1], pink: [3.65, 0, 0.1] }, BAR_Y = 2.75;
export const STAND = [0, 0, -1.75], SPOT = [0, 0, -6.6], LINE_Z = -6.1;
export const COMMON_Z = -10.2, RARE_Z = -21.5;

const sgn = (E, txt, bg, fg, wv = 1024, hv = 260, edge = INK) => card(E, wv, hv, (g, w, h) => { g.fillStyle = bg; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 36); g.fill(); g.lineWidth = 12; g.strokeStyle = edge; g.stroke(); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, hv * 0.58, w - 80); g.fillText(txt, w / 2, h / 2 + 8); });

export function flingMap(E) {
  const M = {};
  // ground: grass checker
  const gT = card(E, 512, 512, (g, w) => { const n = 8, s = w / n; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? "#6cc94e" : "#79d65a"; g.fillRect(x * s, y * s, s, s); } });
  gT.wrapS = gT.wrapT = THREE.RepeatWrapping; gT.repeat.set(10, 18); gT.magFilter = THREE.NearestFilter;
  E.plane(40, 72, E.mat("#ffffff", { map: gT }), [0, 0, -14], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  const fm = E.mat("#f2f2f2"), fd = E.mat("#c9c9c9");
  for (let z = 4; z > -26; z -= 1.6) for (const x of [-6.4, 6.4]) E.box(0.35, 0.55, 1.3, (Math.round(z / 1.6) % 2) ? fm : fd, [x, 0, z]);
  for (let x = -6.4; x <= 6.4; x += 1.6) E.box(1.3, 0.55, 0.35, fm, [x, 0, -25.5]);
  for (let i = 0; i < 7; i++) E.box(9 + (i % 3) * 3, 3 + (i % 4) * 1.5, 6, E.mat(i % 2 ? "#4fae4a" : "#5fbf55"), [-27 + i * 9, 0, -44 - (i % 2) * 6]);
  for (let i = 0; i < 6; i++) E.cloud(-24 + i * 10, 13 + (i % 3) * 2.5, -60 - (i % 2) * 10, 1.1, i + 2);
  // painted zone strips (flat, words painted on the grass)
  const strip = (txt, z, col, txtCol, depth) => { const t = card(E, 1024, 256, (g, w, h) => { g.fillStyle = col; g.fillRect(0, 0, w, h); g.fillStyle = "rgba(255,255,255,0.35)"; for (let x = 0; x < w; x += 64) g.fillRect(x, 0, 24, 10); g.fillStyle = txtCol; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 170, w - 100); g.fillText(txt, w / 2, h / 2 + 10); });
    const m = E.plane(12.4, depth, E.mat("#ffffff", { map: t }), [0, 0.02, z], { rot: [-Math.PI / 2, 0, 0], noink: true }); m.castShadow = false; return m; };
  strip("COMMON", COMMON_Z, "#bfe6a8", "#3d7a2a", 3.0); strip("RARE", RARE_Z, "#ffd84a", "#8a5a00", 3.4);
  // throw line
  E.box(9.6, 0.02, 0.18, E.flat("#ffffff"), [0, 0.01, LINE_Z]).castShadow = false;
  E.box(0.9, 0.02, 0.9, E.flat("#ffffff", { transparent: true, opacity: 0.35 }), [SPOT[0], 0.012, SPOT[2]]).castShadow = false;
  // ---- bases with a low fenced pen ----
  M.pen = {};
  for (const [k, pos] of Object.entries(BASE)) {
    const col = k === "blue" ? "#3f7bff" : "#ff5fa8", dk = k === "blue" ? "#2a55c0" : "#d23d82", g = E.group(null, pos);
    E.box(2.7, 0.14, 2.7, E.mat(col), [0, 0, 0], { parent: g }); E.box(2.8, 0.06, 2.8, E.mat(dk), [0, 0, 0], { parent: g });
    const wood = E.mat("#fff4dc"), woodD = E.mat("#d9c49a");
    for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) { const a = -1.0 + j * 0.5, sx = [[a, -1.0], [1.0, a], [-a, 1.0], [-1.0, -a]][i]; if (i === 2 && Math.abs(a) < 0.3) continue; E.box(0.12, 0.55, 0.12, wood, [sx[0], 0.14, sx[1]], { parent: g }); }
    for (const [x, z, w2, d2] of [[0, -1.0, 2.1, 0.08], [1.0, 0, 0.08, 2.1], [-1.0, 0, 0.08, 2.1], [-0.65, 1.0, 0.75, 0.08], [0.65, 1.0, 0.75, 0.08]]) for (const y of [0.32, 0.55]) E.box(w2, 0.07, d2, woodD, [x, 0.14 + y, z], { parent: g });
    M.pen[k] = { g, spot: [pos[0], 0.14, pos[2] - 0.1] };
  }
  { const b = BASE.blue, g = E.group(null, [b[0], 0, b[2] + 1.55]); for (const x of [-0.8, 0.8]) E.box(0.1, 0.7, 0.1, E.mat("#8a6a46"), [x, 0, 0], { parent: g }); const t = sgn(E, "TOAST'S PEN", "#2a55c0", "#ffffff", 1024, 300, "#ffffff"); E.box(2.0, 0.58, 0.05, [E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#ffffff", { map: t }), E.mat("#2a55c0")], [0, 0.55, 0], { parent: g }); g.rotation.x = -0.3; M.penSign = g; }
  // ---- pull-up bars (red frame) ----
  const red = E.mat("#e8343a"), steel = E.mat("#d8dde6");
  const barSign = sgn(E, "PULL-UP BAR: FREE", "#ffffff", "#c81e24", 1024, 220, "#c81e24");
  M.bar = {};
  for (const [k, p] of Object.entries(BAR)) { const g = E.group(null, p, k === "pink" ? Math.PI / 2 : -Math.PI / 2);
    for (const x of [-0.75, 0.75]) { E.box(0.16, BAR_Y + 0.1, 0.16, red, [x, 0, 0], { parent: g }); E.box(0.5, 0.08, 0.5, red, [x, 0, 0], { parent: g }); }
    E.cyl(0.05, 0.05, 1.5, steel, [0, BAR_Y, 0], { parent: g, center: true, rot: [0, 0, Math.PI / 2] });
    E.box(1.3, 0.3, 0.04, [red, red, red, red, E.mat("#ffffff", { map: barSign }), red], [0, 1.0, 0.1], { parent: g });
    M.bar[k] = g; }
  // ---- food stand (blue-and-white stripes) ----
  const stripes = card(E, 512, 256, (g, w, h) => { for (let x = 0; x < w; x += 64) { g.fillStyle = (x / 64) % 2 ? "#ffffff" : "#2f6bff"; g.fillRect(x, 0, 64, h); } });
  const sg = E.group(null, STAND); M.stand = sg;
  E.box(1.5, 0.85, 0.6, [E.mat("#2f6bff"), E.mat("#2f6bff"), E.mat("#ffffff"), E.mat("#ffffff"), E.mat("#ffffff", { map: stripes }), E.mat("#ffffff", { map: stripes })], [0, 0, 0], { parent: sg });
  E.box(1.62, 0.07, 0.7, E.mat("#ffffff"), [0, 0.85, 0], { parent: sg });
  for (const x of [-0.72, 0.72]) E.box(0.07, 1.25, 0.07, E.mat("#ffffff"), [x, 0.9, -0.25], { parent: sg });
  E.box(1.8, 0.1, 0.9, [E.mat("#2f6bff"), E.mat("#2f6bff"), E.mat("#ffffff", { map: stripes }), E.mat("#2f6bff"), E.mat("#ffffff", { map: stripes }), E.mat("#ffffff", { map: stripes })], [0, 2.15, -0.1], { parent: sg, rot: [0.18, 0, 0] });
  // carrot basket + FREE sign (left), gold cushion + dome + price tag (right)
  E.cyl(0.26, 0.2, 0.22, E.mat("#b07a3a"), [0.42, 0.92, 0.02], { parent: sg, seg: 12 });
  M.carrotMesh = () => { const g = E.group(null, [0, -50, 0]); const c = new THREE.Mesh(new THREE.ConeGeometry(0.075, 0.38, 8), E.mat("#ff8a1f")); c.rotation.x = Math.PI; c.position.y = 0.19; E.add(c, g); E.box(0.05, 0.12, 0.05, E.mat("#3fbf3f"), [0, 0.38, 0], { parent: g }); E.box(0.12, 0.06, 0.03, E.mat("#3fbf3f"), [0, 0.44, 0], { parent: g, rot: [0, 0, 0.5] }); return g; };
  for (let i = 0; i < 5; i++) { const c = M.carrotMesh(); c.position.set(0.42 + Math.cos(i * 1.3) * 0.12, 1.0, 0.02 + Math.sin(i * 1.3) * 0.1); c.rotation.set(0.4 * Math.sin(i), 0, 0.5 * Math.cos(i)); sg.add(c); }
  const freeT = sgn(E, "FREE", "#2fbf4a", "#ffffff", 512, 220, "#ffffff");
  E.plane(0.42, 0.18, E.flat("#ffffff", { map: freeT }), [0.42, 0.62, 0.305], { parent: sg, noink: true }); E.plane(0.42, 0.18, E.flat("#ffffff", { map: freeT }), [0.42, 0.62, -0.305], { parent: sg, noink: true, rot: [0, Math.PI, 0] });
  M.cushion = E.group(sg, [-0.38, 0.92, 0.02]);
  E.box(0.62, 0.1, 0.62, E.mat("#ffc21a", { emissive: "#5a3a00" }), [0, 0, 0], { parent: M.cushion });
  for (const [x, z] of [[-0.31, -0.31], [0.31, -0.31], [-0.31, 0.31], [0.31, 0.31]]) E.sphere(0.04, E.mat("#ff3b6b"), [x, 0.05, z], { parent: M.cushion });
  M.dome = new THREE.Mesh(new THREE.SphereGeometry(0.4, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: new THREE.Color("#cdeeff"), transparent: true, opacity: 0.32, depthWrite: false, toneMapped: false }));
  M.dome.userData.noink = true; M.dome.position.set(-0.38, 0.97, 0.02); sg.add(M.dome);
  M.tag = (txt) => { const t = card(E, 512, 220, (g, w, h) => { g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(50, 8); g.lineTo(w - 8, 8); g.lineTo(w - 8, h - 8); g.lineTo(50, h - 8); g.lineTo(8, h / 2); g.closePath(); g.fill(); g.lineWidth = 10; g.strokeStyle = INK; g.stroke(); g.fillStyle = "#1f9a3a"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 150, w - 110); g.fillText(txt, w / 2 + 20, h / 2 + 8); });
    const g2 = E.group(sg, [0, 0, 0]); E.plane(0.46, 0.2, E.flat("#ffffff", { map: t }), [-0.38, 0.62, 0.305], { parent: g2, noink: true }); E.plane(0.46, 0.2, E.flat("#ffffff", { map: t }), [-0.38, 0.62, -0.305], { parent: g2, noink: true, rot: [0, Math.PI, 0] }); return g2; };
  M.tag4 = M.tag("$$$$"); M.tag6 = M.tag("$$$$$$"); M.tag6.visible = false;
  return M;
}

// slice of toast: crust frame + soft middle (flat, lies on its face)
export function toastSlice(E, s = 1) { const g = E.group(null, [0, -50, 0]);
  E.box(0.62, 0.08, 0.62, E.mat("#b8732e"), [0, 0, 0], { parent: g }); E.box(0.5, 0.085, 0.5, E.mat("#f3d48a"), [0, 0.002, 0], { parent: g });
  E.box(0.38, 0.087, 0.12, E.mat("#ffe9a8"), [0.02, 0.004, -0.06], { parent: g, rot: [0, 0.3, 0] });
  g.scale.setScalar(s); return g; }

// cube chick (yellow / gold with a crown), as in SNATCH-A-YOLK
export function chick(E, gold = false) { const g = E.group(null, [0, -50, 0]), y = E.mat(gold ? "#ffc21a" : "#ffe14a", gold ? { emissive: "#5a3a00" } : {}), o = E.mat("#ff8a1f");
  const b = E.group(g, [0, 0.3, 0]); g.userData.body = b;
  E.box(0.6, 0.6, 0.6, y, [0, -0.3, 0], { parent: b }); E.box(0.2, 0.12, 0.16, o, [0, 0.0, 0.36], { parent: b });
  for (const s of [-1, 1]) { E.box(0.1, 0.12, 0.04, E.mat("#221a26"), [s * 0.14, 0.1, 0.3], { parent: b, noShadow: true }); E.box(0.08, 0.24, 0.3, y, [s * 0.33, -0.1, 0], { parent: b }); E.box(0.08, 0.14, 0.08, o, [s * 0.14, -0.42, 0.05], { parent: b }); }
  if (gold) { const cr = E.mat("#ffe14a", { emissive: "#6a4a00" }); E.box(0.44, 0.1, 0.44, cr, [0, 0.3, 0], { parent: b }); for (const [x, z] of [[-0.17, -0.17], [0.17, -0.17], [-0.17, 0.17], [0.17, 0.17]]) E.box(0.09, 0.16, 0.09, cr, [x, 0.4, z], { parent: b }); E.box(0.1, 0.1, 0.04, E.mat("#ff3b6b"), [0, 0.38, 0.23], { parent: b, center: true }); }
  return g; }

// 2D: throw meter card (no numbers): tall narrow card, top fifth green, marker at v (0..1)
export const meter = (x, y, v, s = 1, tapped = false) => (g, w) => { if (s <= 0.01) return; const k = w / 1080, W = 92, H = 430; g.save(); g.translate(x * k, y * k); g.scale(s, s);
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -H / 2 * k, W * k, H * k, 22 * k); g.fill(); g.stroke();
  const ih = H - 40, top = -H / 2 + 20; const grd = g.createLinearGradient(0, (top + ih) * k, 0, top * k); grd.addColorStop(0, "#ff4545"); grd.addColorStop(0.55, "#ffd23a"); grd.addColorStop(0.79, "#ffd23a"); grd.addColorStop(0.8, "#2fbf4a"); grd.addColorStop(1, "#2fbf4a");
  g.fillStyle = grd; g.beginPath(); g.roundRect((-W / 2 + 18) * k, top * k, (W - 36) * k, ih * k, 12 * k); g.fill();
  const my = top + ih * (1 - v); g.fillStyle = tapped ? "#ffffff" : INK; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.moveTo((-W / 2 - 26) * k, (my - 22) * k); g.lineTo((-W / 2 + 6) * k, my * k); g.lineTo((-W / 2 - 26) * k, (my + 22) * k); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = INK; g.fillRect((-W / 2 + 10) * k, (my - 5) * k, (W - 20) * k, 10 * k); g.restore(); };
// 2D: small stat chip (THROW POWER: n), anchored at a screen point
export const statChip = (txt, x, y, s = 1, col = "#ff8a1f") => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.font = F(44, k); const tw = g.measureText(txt).width + 46 * k; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 7 * k; g.beginPath(); g.roundRect(-tw / 2, -33 * k, tw, 66 * k, 20 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 3 * k); g.restore(); };
export const cashPop = (x, y, t) => (g, w) => { if (t < 0 || t > 1) return; const k = w / 1080, a = t < 0.7 ? 1 : 1 - (t - 0.7) / 0.3, s = t < 0.15 ? t / 0.15 * 1.1 : 1; g.save(); g.globalAlpha = a; g.translate(x * k, (y - 110 * t) * k); g.scale(s, s); g.font = F(84, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = 16 * k; g.strokeStyle = INK; g.strokeText("+$", 0, 0); g.fillStyle = "#4dff6a"; g.fillText("+$", 0, 0); g.restore(); };
