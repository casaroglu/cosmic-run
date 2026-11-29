// SNATCH-A-YOLK — our parody steal-an-egg map, shared by TIP 3 and TIP 4 ("Don't Be Toast").
// The field runs up the frame: Toast's base near the camera (z = 0), the gold egg far away (z = -21).
import * as THREE from "three";
import { blocky, drawFace } from "../blocky/rig.js";
import { INK, F, fit, card } from "./tipsui.js";

export const BASES = {
  blue: { pos: [-1.9, 0, 0], col: "#3f7bff", dark: "#2a55c0" },     // Toast
  pink: { pos: [1.9, 0, 0.2], col: "#ff5fa8", dark: "#d23d82" },    // Pixi
  red: { pos: [3.6, 0, -6.5], col: "#ff4545", dark: "#c22a2a" },
  green: { pos: [-3.6, 0, -11.5], col: "#3fcf55", dark: "#279a38" },
  purple: { pos: [3.6, 0, -16.2], col: "#9b4dff", dark: "#6c2fc0" },
};
export const GOLD = [0, 0, -21.5], COMMON = [0.2, 0, -3.2], RULE = [-4.3, 0, -4.6];
export const NAMES = { red: "xX_Yolk_Xx", green: "eggboi", purple: "NotABot" };

export function yolkMap(E) {
  const M = {}, S = E.S;
  // ground: grass with a checker of two greens + a sand path up the middle
  const gT = card(E, 512, 512, (g, w, h) => { const n = 8, s = w / n; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = (x + y) % 2 ? "#6cc94e" : "#79d65a"; g.fillRect(x * s, y * s, s, s); } });
  gT.wrapS = gT.wrapT = THREE.RepeatWrapping; gT.repeat.set(10, 18); gT.magFilter = THREE.NearestFilter;
  E.plane(40, 72, E.mat("#ffffff", { map: gT }), [0, 0, -14], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  // field fence (low blocks) both sides + far end
  const fm = E.mat("#f2f2f2"), fd = E.mat("#c9c9c9");
  for (let z = 4; z > -26; z -= 1.6) for (const x of [-6.4, 6.4]) E.box(0.35, 0.55, 1.3, (Math.round(z / 1.6) % 2) ? fm : fd, [x, 0, z]);
  for (let x = -6.4; x <= 6.4; x += 1.6) E.box(1.3, 0.55, 0.35, fm, [x, 0, -25.5]);
  // distant hills + clouds
  for (let i = 0; i < 7; i++) E.box(9 + (i % 3) * 3, 3 + (i % 4) * 1.5, 6, E.mat(i % 2 ? "#4fae4a" : "#5fbf55"), [-27 + i * 9, 0, -44 - (i % 2) * 6]);
  for (let i = 0; i < 6; i++) E.cloud(-24 + i * 10, 13 + (i % 3) * 2.5, -60 - (i % 2) * 10, 1.1, i + 2);
  // ---- bases ----
  M.base = {};
  for (const [k, b] of Object.entries(BASES)) {
    const g = E.group(null, b.pos), c = E.mat(b.col), d = E.mat(b.dark);
    E.box(3.0, 0.14, 3.0, c, [0, 0, 0], { parent: g });
    E.box(3.1, 0.06, 3.1, d, [0, 0, 0], { parent: g });
    // gate (faces the field centre)
    const gx = b.pos[0] < 0 ? 1.55 : -1.55, gate = E.group(g, [gx, 0, 0]);
    for (const z of [-0.75, 0.75]) E.box(0.22, 1.9, 0.22, d, [0, 0, z], { parent: gate });
    E.box(0.26, 0.24, 1.75, c, [0, 1.85, 0], { parent: gate });
    // nest: straw ring
    const nx = b.pos[0] < 0 ? -0.55 : 0.55, nest = E.group(g, [nx, 0.14, -0.4]);
    const straw = E.mat("#d9a84a"), straw2 = E.mat("#b98432");
    for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; E.box(0.32, 0.2, 0.14, i % 2 ? straw : straw2, [Math.cos(a) * 0.48, 0, Math.sin(a) * 0.48], { parent: nest, rot: [0, -a, 0] }); }
    E.cyl(0.46, 0.4, 0.08, straw2, [0, 0, 0], { parent: nest, seg: 12 });
    M.base[k] = { g, nest, nestPos: [b.pos[0] + nx, 0.22, b.pos[2] - 0.4], gate: [b.pos[0] + gx, 0, b.pos[2]], col: b.col };
  }
  // sign TOAST'S BASE (blue), on two posts behind the pad
  const bsT = card(E, 1024, 300, (g, w, h) => { g.fillStyle = "#2a55c0"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffffff"; g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "TOAST'S BASE", 150, w - 80); g.fillText("TOAST'S BASE", w / 2, h / 2 + 8); });
  { const b = BASES.blue.pos, g = E.group(null, [b[0] - 0.1, 0, b[2] - 1.75]); for (const x of [-0.9, 0.9]) E.box(0.12, 1.3, 0.12, E.mat("#8a6a46"), [x, 0, 0], { parent: g }); E.box(2.2, 0.66, 0.06, [E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#2a55c0"), E.mat("#ffffff", { map: bsT }), E.mat("#2a55c0")], [0, 1.2, 0], { parent: g }); g.rotation.x = -0.35; M.baseSign = g; }
  // treadmills (blue + pink): belt texture scrolls
  const beltT = card(E, 128, 512, (g, w, h) => { g.fillStyle = "#2a2a33"; g.fillRect(0, 0, w, h); g.fillStyle = "#4a4a58"; for (let y = 0; y < h; y += 64) g.fillRect(0, y, w, 24); }); beltT.wrapS = beltT.wrapT = THREE.RepeatWrapping;
  M.tread = {};
  for (const k of ["blue", "pink"]) { const b = BASES[k].pos, tx = b[0] + (b[0] < 0 ? 0.75 : -0.75), tz = b[2] + 0.7, g = E.group(null, [tx, 0.14, tz]);
    E.box(1.0, 0.18, 1.6, E.mat("#8d97a6"), [0, 0, 0], { parent: g }); const bt = beltT.clone(); bt.needsUpdate = true; bt.repeat.set(1, 2);
    E.plane(0.8, 1.5, E.mat("#ffffff", { map: bt }), [0, 0.185, 0], { parent: g, rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
    for (const x of [-0.48, 0.48]) { E.box(0.06, 1.1, 0.06, E.mat("#cfd8e6"), [x, 0.18, -0.62], { parent: g }); E.box(0.06, 0.06, 0.6, E.mat("#cfd8e6"), [x, 1.25, -0.35], { parent: g }); }
    E.box(1.02, 0.25, 0.1, E.mat(BASES[k].col), [0, 1.1, -0.66], { parent: g });
    M.tread[k] = { g, belt: bt, top: [tx, 0.33, tz] }; }
  M.runBelt = (k, f, speed = 1) => { M.tread[k].belt.offset.y = (f * 0.06 * speed) % 1; };
  // ---- eggs ----
  M.egg = (kind = "white", s = 1) => { const g = E.group(null, [0, -50, 0]); const gold = kind === "gold";
    const m = gold ? E.mat("#ffc21a", { emissive: "#7a5200" }) : E.mat("#fbf7ee");
    const e = E.sphere(0.5, m, [0, 0.62, 0], { parent: g, scale: [1, 1.28, 1] }); if (gold) { e.scale.set(1, 1.28, 1); E.box(0.2, 0.2, 0.06, E.mat("#ffffff"), [-0.22, 0.95, 0.42], { parent: g, center: true, noShadow: true, rot: [0, 0, 0.4] }); }
    else { for (const [x, y] of [[0.2, 0.5], [-0.15, 0.85], [0.05, 0.35]]) E.box(0.1, 0.1, 0.04, E.mat("#e8dcc2"), [x, y, 0.45], { parent: g, center: true, noShadow: true }); }
    g.scale.setScalar(s); g.userData.egg = e; return g; };
  // white eggs patch + COMMON sign
  M.common = [];
  for (let i = 0; i < 6; i++) { const o = M.egg("white", 0.45); o.position.set(COMMON[0] - 0.9 + (i % 3) * 0.9 + (i > 2 ? 0.45 : 0), 0, COMMON[2] - (i > 2 ? 0.8 : 0)); o.rotation.y = i; M.common.push(o); }
  const sgn = (txt, bg, fg, wv = 1024) => card(E, wv, 260, (g, w, h) => { g.fillStyle = bg; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 36); g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 150, w - 80); g.fillText(txt, w / 2, h / 2 + 8); });
  { const g = E.group(null, [COMMON[0] + 1.9, 0, COMMON[2] + 0.2]); E.box(0.1, 1.0, 0.1, E.mat("#8a6a46"), [0, 0, 0], { parent: g }); E.box(1.5, 0.4, 0.05, [E.mat("#fff"), E.mat("#fff"), E.mat("#fff"), E.mat("#fff"), E.mat("#ffffff", { map: sgn("COMMON", "#ffffff", INK) }), E.mat("#fff")], [0, 0.95, 0.04], { parent: g }); g.rotation.x = -0.45; }
  // gold egg on a stone pedestal + LEGENDARY sign
  const st = E.mat("#a9a9b4"), stD = E.mat("#8a8a96");
  E.box(2.0, 0.5, 2.0, stD, [GOLD[0], 0, GOLD[2]]); E.box(1.6, 0.5, 1.6, st, [GOLD[0], 0.5, GOLD[2]]);
  M.PED_TOP = 1.0;
  M.gold = M.egg("gold", 1.3); M.gold.position.set(GOLD[0], M.PED_TOP, GOLD[2]);
  { const g = E.group(null, [GOLD[0], 0, GOLD[2] + 1.15]); E.box(2.6, 0.7, 0.06, [st, st, st, st, E.mat("#ffffff", { map: sgn("LEGENDARY", "#ffc21a", "#7a2a00") }), st], [0, 0.85, 0], { parent: g }); g.rotation.x = -0.5; M.legSign = g; }
  // rule board at the field's edge (tilted back so it reads from above)
  const ruleT = card(E, 1024, 900, (g, w, h) => { g.fillStyle = "#fff6d8"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 40); g.fill(); g.lineWidth = 16; g.strokeStyle = "#8a5a2a"; g.stroke();
    g.fillStyle = "#d61f1f"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "SNATCH-A-YOLK", 130, w - 100); g.fillText("SNATCH-A-YOLK", w / 2, 120); g.fillStyle = INK;
    const L2 = ["GRAB AN EGG.", "GET IT HOME.", "ANYONE CAN SNATCH", "IT ON THE WAY."]; L2.forEach((t, i) => { fit(g, t, 112, w - 100); g.fillText(t, w / 2, 300 + i * 150); }); });
  { const g = E.group(null, RULE); for (const x of [-1.1, 1.1]) E.box(0.14, 1.4, 0.14, E.mat("#8a6a46"), [x, 0, 0], { parent: g }); const p = E.box(2.8, 2.46, 0.08, [E.mat("#8a5a2a"), E.mat("#8a5a2a"), E.mat("#8a5a2a"), E.mat("#8a5a2a"), E.mat("#ffffff", { map: ruleT }), E.mat("#8a5a2a")], [0, 1.2, 0], { parent: g }); g.rotation.set(-0.55, 0.45, 0); M.rule = g; }
  // ---- dotted route lines on the ground ----
  M.route = (col, pts, n = 60) => { const curve = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(p[0], 0.04, p[2])), false, "catmullrom", 0.2);
    const mt = new THREE.MeshBasicMaterial({ color: new THREE.Color(col), transparent: true, opacity: 1, toneMapped: false });
    const dots = []; for (let i = 0; i < n; i++) { const p = curve.getPoint(i / (n - 1)); const m = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.03, 0.26), mt); m.position.copy(p); m.userData.noink = true; E.scene.add(m); dots.push(m); }
    return { dots, mt, set: (k, a = 1) => { const c = Math.round(k * n); dots.forEach((d, i) => (d.visible = i < c && a > 0.01)); mt.opacity = a; } }; };
  // ---- pink trail (behind Pixi) ----
  M.trail = []; const tm = new THREE.MeshBasicMaterial({ color: new THREE.Color("#ff6fb8"), transparent: true, opacity: 0.75, toneMapped: false, depthWrite: false });
  for (let i = 0; i < 14; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.34, 0.34), tm); m.userData.noink = true; m.visible = false; E.scene.add(m); M.trail.push(m); }
  M.trailAt = (pts) => { M.trail.forEach((m, i) => { const p = pts[i]; m.visible = !!p; if (p) { m.position.set(p[0], p[1], p[2]); const s = p[3] ?? 1; m.scale.setScalar(s); m.rotation.y = i * 0.6; } }); };
  // ---- chicks (hatched): cube chick, gold one wears a crown ----
  M.chick = (gold = false) => { const g = E.group(null, [0, -50, 0]), y = E.mat(gold ? "#ffc21a" : "#ffe14a", gold ? { emissive: "#5a3a00" } : {}), o = E.mat("#ff8a1f");
    E.box(0.6, 0.6, 0.6, y, [0, 0.0, 0], { parent: g }); E.box(0.2, 0.12, 0.16, o, [0, 0.3, 0.36], { parent: g });
    for (const s of [-1, 1]) { E.box(0.1, 0.12, 0.04, E.mat("#221a26"), [s * 0.14, 0.4, 0.3], { parent: g, noShadow: true }); E.box(0.08, 0.24, 0.3, y, [s * 0.33, 0.2, 0], { parent: g }); E.box(0.08, 0.14, 0.08, o, [s * 0.14, -0.12, 0.05], { parent: g }); }
    if (gold) { const cr = E.mat("#ffe14a", { emissive: "#6a4a00" }); E.box(0.44, 0.1, 0.44, cr, [0, 0.6, 0], { parent: g }); for (const [x, z] of [[-0.17, -0.17], [0.17, -0.17], [-0.17, 0.17], [0.17, 0.17]]) E.box(0.09, 0.16, 0.09, cr, [x, 0.7, z], { parent: g }); E.box(0.1, 0.1, 0.04, E.mat("#ff3b6b"), [0, 0.68, 0.23], { parent: g, center: true }); }
    return g; };
  // ---- crack shell halves ----
  M.shell = (kind = "white", s = 1) => { const g = E.group(null, [0, -50, 0]), m = kind === "gold" ? E.mat("#ffc21a", { emissive: "#7a5200" }) : E.mat("#fbf7ee");
    const lo = E.group(g, [0, 0, 0]), hi = E.group(g, [0, 0.62, 0]);
    E.sphere(0.5, m, [0, 0.62, 0], { parent: lo, scale: [1, 0.7, 1] }); E.box(1.04, 0.5, 1.04, E.mat("#79d65a"), [0, 0.7, 0], { parent: lo, center: true }).visible = false;
    E.sphere(0.5, m, [0, 0.3, 0], { parent: hi, scale: [1, 0.75, 1] });
    g.scale.setScalar(s); g.userData = { lo, hi }; return g; };
  // ---- players: Toast-height blocky rig, one hoodie colour each ----
  const skins = ["#ffcf9e", "#c98d62", "#8a5a3a", "#f1c7a6"], FM = {};
  M.player = (col, si = 0, seed = 1) => { const sk = skins[si % 4];
    const P = blocky(E, { skin: sk, shirt: col, sleeve: col, pants: ["#2c3042", "#3f6fd8", "#5a5a66"][seed % 3], shoe: "#f4f4f4", face: { skin: sk, iris: "#3a2a22", brow: "#4a3020" },
      build: (P, E, Mm) => { const { HW, HH, HD } = P.dims; E.box(HW + 0.12, 0.18, HD + 0.1, Mm(col), [0, HH - 0.06, -0.02], { parent: P.head }); E.box(HW + 0.12, HH * 0.7, 0.12, Mm(col), [0, 0.2, -HD / 2 - 0.04], { parent: P.head }); E.box(0.5, 0.22, 0.05, Mm(col), [0, 0.1, 0.24], { parent: P.torso }); } });
    P.face = (e = "happy") => { const k = si + e; if (!FM[k]) FM[k] = E.mat("#ffffff", { map: card(E, 512, 450, (g, w, h) => drawFace(g, w, h, { skin: sk, iris: "#3a2a22", brow: "#4a3020" }, e)) }); P.faceMesh.material = FM[k]; };
    return P; };
  return M;
}
// 2D overlays for the map
export const speedChip = (v, x, y, s = 1, col = "#19a0e0") => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.font = F(46, k); const txt = `SPEED: ${v}`, tw = g.measureText(txt).width + 50 * k; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 7 * k; g.beginPath(); g.roundRect(-tw / 2, -34 * k, tw, 68 * k, 20 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 3 * k); g.restore(); };
export const cashPop = (x, y, t) => (g, w) => { if (t < 0 || t > 1) return; const k = w / 1080, a = t < 0.7 ? 1 : 1 - (t - 0.7) / 0.3, s = t < 0.15 ? t / 0.15 * 1.1 : 1; g.save(); g.globalAlpha = a; g.translate(x * k, (y - 110 * t) * k); g.scale(s, s); g.font = F(84, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = 16 * k; g.strokeStyle = INK; g.strokeText("+$", 0, 0); g.fillStyle = "#4dff6a"; g.fillText("+$", 0, 0); g.restore(); };
export const bang = (x, y, s) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.font = F(86, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = 16 * k; g.strokeStyle = INK; g.strokeText("!", 0, 0); g.fillStyle = "#ff3b3b"; g.fillText("!", 0, 0); g.restore(); };
