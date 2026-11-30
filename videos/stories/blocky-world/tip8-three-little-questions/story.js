// Toast & Pixi · TIP 8 "Three Little Questions" (Don't Be Toast) — built from scripts/TIPS-2_series.md (15 shots)
import { makeToast, makePixi, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, F, fit, card, label, nameTag, failScreen, proTip, stepCards, hook, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["NEVER SHARE NAME,", "ADDRESS OR PHONE"], ['"ANOTHER APP"?', "DON'T GO. DON'T CLICK.", 1], ["BLOCK. REPORT.", "TELL A GROWN-UP."]];
const TAGS = ["REAL NAME", "PHONE NUMBER", "ADDRESS"];
const H = 4.8, DOORX = 0.2;
const TP = [-0.35, 0, -1.9], FBP = [1.15, 0, -2.0], DP = [0.1, 0, -1.55], DY = 0.5, DN = [Math.sin(0.5), Math.cos(0.5)];
const POST = [2.55, 0, -2.9];

function liveTex(E, w, h) { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, g: c.getContext("2d"), t, key: "" }; }
const drawClip = (L2, n, empty) => { const key = n + "|" + empty; if (L2.key === key) return; L2.key = key; const g = L2.g, w = L2.c.width, h = L2.c.height;
  g.fillStyle = "#fffdf2"; g.fillRect(0, 0, w, h); g.fillStyle = INK; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "ALL ABOUT TOAST", 70, w - 40); g.fillText(empty ? "ALL ABOUT ..." : "ALL ABOUT TOAST", w / 2, 70);
  TAGS.forEach((t, i) => { const y = 190 + i * 150; g.strokeStyle = INK; g.lineWidth = 8; g.strokeRect(36, y - 45, 90, 90); g.fillStyle = INK; g.textAlign = "left"; fit(g, t, 58, w - 180); g.fillText(t, 150, y + 4);
    if (!empty && i < n) { g.strokeStyle = "#e0262b"; g.lineWidth = 16; g.beginPath(); g.moveTo(46, y); g.lineTo(76, y + 32); g.lineTo(130, y - 50); g.stroke(); } }); L2.t.needsUpdate = true; };
function tagObj(E, txt) { const t = card(E, 512, 230, (g, w, h) => { g.fillStyle = "#c8975a"; g.beginPath(); g.moveTo(60, 8); g.lineTo(w - 8, 8); g.lineTo(w - 8, h - 8); g.lineTo(60, h - 8); g.lineTo(8, h / 2); g.closePath(); g.fill(); g.lineWidth = 8; g.strokeStyle = "#7a5228"; g.stroke();
    g.fillStyle = "#fff"; g.beginPath(); g.arc(52, h / 2, 16, 0, 7); g.fill(); g.fillStyle = "rgba(255,255,255,0.55)"; g.fillRect(w / 2 - 50, 0, 100, 34); g.fillStyle = INK; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 92, w - 130); g.fillText(txt, w / 2 + 28, h / 2 + 6); });
  const g = E.group(null, [0, -50, 0]); E.plane(0.42, 0.19, E.flat("#ffffff", { map: t, side: E.THREE.DoubleSide }), [0, 0, 0], { parent: g, noink: true }); return g; }
function mkHand(E) { const g = E.group(null, [0, -50, 0]), skin = E.mat("#d8d4e8"); const w = E.group(g, [0, 0, 0]);
  E.box(1.2, 3.2, 1.0, E.mat("#3a3550"), [0, 0, -2.0], { parent: w, rot: [Math.PI / 2, 0, 0] }); E.box(1.3, 0.3, 1.1, E.mat("#ffffff"), [0, -0.15, -0.35], { parent: w, rot: [Math.PI / 2, 0, 0] });
  E.box(1.5, 0.6, 1.5, skin, [0, -0.3, 0.45], { parent: w }); [-0.54, -0.18, 0.18, 0.54].forEach((x, i) => E.box(0.32, 0.45, 0.95, skin, [x, -0.2, 1.6 - (i === 3 ? 0.15 : 0)], { parent: w })); E.box(0.36, 0.4, 0.7, skin, [0.92, -0.1, 0.5], { parent: w, rot: [0, 0.5, 0] });
  return g; }
// 2D speech bubble with an icon (badge / phone / house), tail to (tx,ty)
const iconBubble = (kind, tx, ty, s) => (g, w) => { if (s <= 0.01) return; const k = w / 1080, x = tx + 170, y = ty - 210; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 12 * k; g.lineJoin = "round";
  g.beginPath(); g.moveTo(-60 * k, 90 * k); g.lineTo((tx - x) * k, (ty - y) * k); g.lineTo(10 * k, 100 * k); g.closePath(); g.fill(); g.stroke(); g.beginPath(); g.roundRect(-150 * k, -120 * k, 300 * k, 240 * k, 70 * k); g.fill(); g.stroke(); g.fillRect(-56 * k, 84 * k, 64 * k, 20 * k);
  g.lineWidth = 12 * k; g.strokeStyle = INK;
  if (kind === 0) { g.fillStyle = "#4aa3ff"; g.beginPath(); g.roundRect(-90 * k, -65 * k, 180 * k, 130 * k, 16 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.beginPath(); g.arc(-40 * k, -10 * k, 22 * k, 0, 7); g.fill(); g.fillRect(-72 * k, 20 * k, 64 * k, 28 * k); g.fillRect(10 * k, -25 * k, 60 * k, 12 * k); g.fillRect(10 * k, 5 * k, 50 * k, 12 * k); }
  if (kind === 1) { g.fillStyle = "#23232e"; g.beginPath(); g.roundRect(-50 * k, -90 * k, 100 * k, 180 * k, 18 * k); g.fill(); g.stroke(); g.fillStyle = "#7fe0ff"; g.fillRect(-36 * k, -70 * k, 72 * k, 120 * k); g.fillStyle = "#ffffff"; g.beginPath(); g.arc(0, 70 * k, 9 * k, 0, 7); g.fill(); }
  if (kind === 2) { g.fillStyle = "#ffb347"; g.beginPath(); g.moveTo(-80 * k, -5 * k); g.lineTo(0, -85 * k); g.lineTo(80 * k, -5 * k); g.lineTo(80 * k, 80 * k); g.lineTo(-80 * k, 80 * k); g.closePath(); g.fill(); g.stroke(); g.fillStyle = "#d61f1f"; g.beginPath(); g.moveTo(-95 * k, 0); g.lineTo(0, -95 * k); g.lineTo(95 * k, 0); g.lineTo(80 * k, 8 * k); g.lineTo(0, -72 * k); g.lineTo(-80 * k, 8 * k); g.closePath(); g.fill(); g.fillStyle = "#7a4a2a"; g.fillRect(-18 * k, 25 * k, 36 * k, 55 * k); }
  g.restore(); };

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  R.F = solid(blocky(E, { skin: "#efc9a4", shirt: "#8d929c", sleeve: "#8d929c", cuff: "#6f747e", pants: "#3a3d48", shoe: "#23232e",
    face: { skin: "#efc9a4", iris: "#222", brow: "#3a3a3a" },
    build: (P, E, M) => { const { HW, HH, HD } = P.dims, hood = M("#8d929c"), dark = M("#6f747e"), blk = M("#111116");
      E.box(HW + 0.16, 0.14, HD + 0.14, hood, [0, HH - 0.02, -0.03], { parent: P.head }); E.box(HW + 0.16, HH + 0.06, 0.14, hood, [0, 0, -HD / 2 - 0.03], { parent: P.head });
      for (const s of [-1, 1]) E.box(0.1, HH + 0.04, HD * 0.82, hood, [s * (HW / 2 + 0.03), 0, -0.1], { parent: P.head });
      E.box(0.5, 0.24, 0.05, dark, [0, 0.1, 0.24], { parent: P.torso }); E.box(0.84, 0.1, 0.5, dark, [0, 0, 0], { parent: P.torso });
      for (const s of [-1, 1]) E.box(0.36, 0.28, 0.05, blk, [s * 0.22, 0.47, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.2, 0.05, 0.04, blk, [0, 0.55, HD / 2 + 0.03], { parent: P.head, center: true, noShadow: true });
      E.box(0.1, 0.18, 0.11, M("#efc9a4"), [0, -0.58, 0.04], { parent: P.elbows[1], center: true }); } }));
  const { HH: FHH, HD: FHD } = R.F.dims;
  // party hat / moustache (two disguises)
  R.hat = E.group(R.F.head, [0.1, FHH + 0.06, 0]); const cone = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.6, 12), E.mat("#ff4fa3")); cone.position.y = 0.3; R.hat.add(cone); R.hat.rotation.z = -0.2;
  for (let i = 0; i < 3; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.22 - i * 0.07, 0.025, 6, 16), E.mat("#ffe14a")); r.rotation.x = Math.PI / 2; r.position.y = 0.1 + i * 0.16; R.hat.add(r); }
  E.sphere(0.07, E.mat("#19e0c6"), [0, 0.62, 0], { parent: R.hat });
  R.stache = E.group(R.F.head, [0, 0.3, FHD / 2 + 0.04]); for (const s of [-1, 1]) E.box(0.26, 0.09, 0.05, E.mat("#3a2412"), [s * 0.13, 0, 0], { parent: R.stache, center: true, rot: [0, 0, s * 0.18] });
  // clipboard on Freebie's left hand
  R.clipT = liveTex(E, 512, 640); R.clip = E.group(R.F.elbows[0], [0, -0.6, 0.22]);
  E.box(0.5, 0.64, 0.03, E.mat("#8a5a2a"), [0, 0, 0], { parent: R.clip, center: true }); E.box(0.2, 0.06, 0.05, E.mat("#c9d2e0"), [0, 0.31, 0.02], { parent: R.clip, center: true });
  E.plane(0.44, 0.55, E.flat("#ffffff", { map: R.clipT.t }), [0, -0.02, 0.018], { parent: R.clip, noink: true }); R.clip.rotation.x = -0.6;
  // Toast's forehead tags + badge
  const { HW: THW, HH: THH, HD: THD, TH } = R.T.dims;
  R.ftags = TAGS.map((t, i) => { const o = tagObj(E, t); R.T.head.add(o); o.position.set((i - 1) * 0.36, THH - 0.2 + (i === 1 ? 0.03 : 0), THD / 2 + 0.02); o.rotation.z = [0.12, -0.04, -0.14][i]; o.scale.setScalar(0.85); return o; });
  R.htags = TAGS.map((t) => tagObj(E, t));                                    // tags in hands (Freebie's / Pixi's / Toast's fan)
  const badgeT = card(E, 512, 200, (g, w, h) => { g.fillStyle = "#2f6bff"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 30); g.fill(); g.lineWidth = 10; g.strokeStyle = "#ffffff"; g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "TOAST", 130, w - 60); g.fillText("TOAST", w / 2, h / 2 + 6); });
  R.badge = E.plane(0.36, 0.14, E.flat("#ffffff", { map: badgeT }), [0.2, TH - 0.42, 0.262], { parent: R.T.torso, noink: true });
  R.badgeH = E.group(null, [0, -50, 0]); E.plane(0.36, 0.14, E.flat("#ffffff", { map: badgeT, side: THREE.DoubleSide }), [0, 0, 0], { parent: R.badgeH, noink: true });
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
  // ---- the purple cardboard door (frame on a base, on wheels) ----
  const pur = E.mat("#8a3cff"), purD = E.mat("#6a22d8"), cb = E.mat("#c8975a"), cbD = E.mat("#a87a44");
  R.PD = E.group(null, DP, 0); R.pdFold = E.group(R.PD, [0, 0, 0]);
  E.box(1.5, 0.1, 0.5, cbD, [0, 0, 0], { parent: R.pdFold }); for (const x of [-0.65, 0.65]) for (const z of [-0.18, 0.18]) E.sphere(0.06, E.mat("#23232e"), [x, -0.02, z], { parent: R.pdFold });
  for (const x of [-0.65, 0.65]) E.box(0.12, 2.3, 0.14, cb, [x, 0.1, 0], { parent: R.pdFold }); E.box(1.42, 0.14, 0.14, cb, [0, 2.36, 0], { parent: R.pdFold });
  const sgT = card(E, 1024, 300, (g, w, h) => { g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 40); g.fill(); g.lineWidth = 12; g.strokeStyle = "#8a3cff"; g.stroke(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#6a22d8"; fit(g, "ANOTHER APP", 140, w - 80); g.fillText("ANOTHER APP", w / 2, 105); g.fillStyle = INK; fit(g, "— CHAT HERE", 96, w - 80); g.fillText("— CHAT HERE", w / 2, 220); });
  E.box(1.5, 0.44, 0.05, [cb, cb, cb, cb, E.mat("#ffffff", { map: sgT }), cb], [0, 2.5, 0.02], { parent: R.pdFold });
  R.pdLeaf = E.group(R.pdFold, [-0.59, 0.12, 0.04]);
  const leafF = card(E, 512, 1000, (g, w, h) => { g.fillStyle = "#8a3cff"; g.fillRect(0, 0, w, h); g.strokeStyle = "#6a22d8"; g.lineWidth = 18; g.strokeRect(50, 60, w - 100, 380); g.strokeRect(50, 520, w - 100, 400); g.fillStyle = "#ffe14a"; g.beginPath(); g.arc(w - 70, h * 0.52, 26, 0, 7); g.fill(); });
  E.box(1.18, 2.22, 0.04, [pur, pur, pur, pur, E.mat("#ffffff", { map: leafF }), cb], [0.59, 0, 0], { parent: R.pdLeaf });
  // ---- post with BLOCK / REPORT buttons ----
  R.PO = E.group(null, POST, -0.35); E.box(0.14, 1.1, 0.14, E.mat("#ffffff"), [0, 0, 0], { parent: R.PO }); E.box(0.9, 0.5, 0.18, E.mat("#ffffff"), [0, 1.1, 0], { parent: R.PO });
  const btnL = (txt, col) => card(E, 256, 90, (g, w, h) => { g.fillStyle = "#ffffff"; g.fillRect(0, 0, w, h); g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 70, w - 20); g.fillText(txt, w / 2, h / 2 + 4); });
  R.btns = [["BLOCK", "#e0262b", -0.22], ["REPORT", "#e0a000", 0.22]].map(([t, c, x]) => { const b = E.cyl(0.13, 0.13, 0.08, E.mat(c, { emissive: c === "#e0262b" ? "#4a0808" : "#4a3600" }), [x, 1.42, 0.0], { parent: R.PO, seg: 18, rot: [Math.PI / 2, 0, 0] }); b.position.z = 0.12; E.plane(0.3, 0.1, E.flat("#ffffff", { map: btnL(t, c) }), [x, 1.17, 0.095], { parent: R.PO, noink: true }); return b; });
  // BLOCKED box + a thumb on top
  const blT = card(E, 512, 300, (g, w, h) => { g.fillStyle = "#9aa0aa"; g.fillRect(0, 0, w, h); g.fillStyle = "#e0262b"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "BLOCKED", 150, w - 40); g.fillText("BLOCKED", w / 2, h / 2 + 6); });
  const gm = E.mat("#9aa0aa"); R.blk = E.group(null, [0, -50, 0]); E.box(1.2, 2.5, 1.0, [gm, gm, gm, gm, E.mat("#ffffff", { map: blT }), gm], [0, 0, 0], { parent: R.blk });
  R.thumb = E.group(R.blk, [0.3, 2.5, 0.1]); E.box(0.16, 0.2, 0.16, E.mat("#efc9a4"), [0, 0, 0], { parent: R.thumb }); E.box(0.07, 0.16, 0.07, E.mat("#efc9a4"), [0.02, 0.2, 0], { parent: R.thumb });
  R.hand = mkHand(E); R.clip2 = E.group(null, [0, -50, 0]); E.box(0.5, 0.64, 0.03, E.mat("#8a5a2a"), [0, 0, 0], { parent: R.clip2, center: true }); E.plane(0.44, 0.55, E.flat("#ffffff", { map: R.clipT.t }), [0, -0.02, 0.018], { parent: R.clip2, noink: true });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, F: FB } = R;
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
  [T, P, FB].forEach((q) => q.pose({ visible: false })); P.boardAt([3.8, 0.0, -0.4], 0.3, 0, 0, false);
  R.hat.visible = true; R.stache.visible = false; R.clip.visible = true; R.badge.visible = false;
  [R.blk, R.hand, R.clip2, R.badgeH, ...R.htags].forEach((o) => { o.position.set(0, -50, 0); o.rotation.set(0, 0, 0); });
  R.PD.position.set(...DP); R.PD.rotation.set(0, DY, 0); R.pdFold.rotation.set(0, 0, 0); R.pdLeaf.rotation.y = 0; R.PD.visible = false; R.ftags.forEach((o, i) => { o.visible = false; o.rotation.z = [0.12, -0.04, -0.14][i]; });
  R.door.rotation.y = 0; R.btns.forEach((b) => (b.position.z = 0.12));
  let known = 0, ticks = 0, tagName = "BESTFRIEND_4EVER", tagFB = false, clipEmpty = false;
  const setTags = (k) => R.ftags.forEach((o, i) => (o.visible = i < k));
  const V = () => new THREE.Vector3();
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const at = (o, v, yaw = 0, rx = 0, rz = 0) => { o.position.copy(v); o.rotation.set(rx, yaw, rz, "YXZ"); };
  const toastAt = (face, o = {}) => T.pose({ pos: TP, yaw: 0.9, armL: [0.05, 0.12], armR: [0.05, 0.12], face, ...o });
  const fbAt = (face, o = {}) => FB.pose({ pos: FBP, yaw: -1.0, armL: [-1.1, 0.1], elbowL: 0.9, armR: [-0.55, 0.25], elbowR: 1.95, face, ...o });
  const tradeCam = { pos: [0.45, 2.05, 2.5], look: [0.4, 1.5, -1.95], fov: 54 };
  let bubble = null;   // [kind, scale]
  // the loop picture: CU of Toast's face, three tags across his forehead, the purple door behind him
  const loopPic = (face) => { setTags(3); R.PD.visible = true; R.PD.rotation.y = 0; R.PD.position.set(DP[0], 0, DP[2] - 0.6); R.pdLeaf.rotation.y = -0.5;
    T.pose({ pos: [DP[0], 0, DP[2] + 0.2], yaw: 0.25, armL: [-0.6, 0.5], armR: [-0.6, -0.5], elbowL: 1.0, elbowR: 1.0, head: [0.05, -0.1, 0.05], face });
    const hd = headPt(T, 0.2), yw = 0.3; cam = { pos: [hd.x + Math.sin(yw) * 2.9, hd.y + 0.1, hd.z + Math.cos(yw) * 2.9], look: [hd.x - 0.2, hd.y + 0.05, hd.z], fov: 54 }; pinned.push(T); };

  switch (n) {
    case 1: case 15: {
      loopPic(n === 1 ? say("toast", "scared") : "scared"); caption = false;
      if (n === 1) hook(OV, "HE TOLD", "A STRANGER", f); else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: Freebie in the party hat comes in waving; Pixi at the counter points at him without looking up
      const a = S(2), walk = X.smooth(sp(a + 4, a + 40)), wave = Math.sin(f * 0.5);
      R.door.rotation.y = -1.25 * X.smooth(sp(a, a + 10));
      const p0 = [DOORX, 0, -4.6], pos = [X.lerp(p0[0], FBP[0], walk), 0, X.lerp(p0[2], FBP[2], walk)];
      FB.pose({ pos, yaw: walk < 1 ? 0.3 : -0.6, armL: [-1.1, 0.1], elbowL: 0.9, armR: [-2.8, 0.3 + 0.25 * wave], elbowR: 0.2, legL: walk > 0 && walk < 1 ? Math.sin(f * 0.8) * 0.45 : 0, legR: walk > 0 && walk < 1 ? -Math.sin(f * 0.8) * 0.45 : 0, face: say("freebie", "grin") }); tagFB = true;
      const pt = X.smooth(sp(segF(1) - 6, segF(1) + 4));
      P.pose({ pos: [3.0, 0, -2.1], yaw: -0.4, armR: [X.lerp(-0.2, -1.6, pt), X.lerp(0.1, -0.5, pt)], elbowR: 0.1, armL: [-0.9, 0.2], elbowL: 1.2, head: [0.45, 0, 0], face: say("pixi", "deadpan") });
      toastAt("happy", { yaw: 0.2 + 0.4 * walk });
      cam = { pos: [0.9, 3.0, X.lerp(4.7, 4.4, Math.min(1, fs / 100))], look: [0.9, 1.4, -2.6], fov: 64 };
      break; }
    case 3: { // CU: Toast, smug, a hand on his heart
      toastAt(say("toast", "smug"), { yaw: 0.35, armR: [-0.9, 0.55], elbowR: 1.8, head: [-0.06, 0.1, 0.05] });
      const hp = headPt(T, 0.35); cam = { pos: [hp.x + 0.6, hp.y + 0.05, hp.z + 2.9], look: [hp.x + 0.2, hp.y - 0.55, hp.z], fov: 50 };
      break; }
    case 4: case 5: case 6: { // answers: icon bubble; Freebie ticks a box and sticks a tag on Toast's forehead
      const i = n - 4, a = S(n), tick = a + 18, stick = X.smooth(sp(a + 24, a + 40));
      known = i + (f >= a + 40 ? 1 : 0); ticks = i + (f >= tick ? 1 : 0); setTags(i);
      bubble = [i, f < a + 22 ? pop(a + 2, 8) : 1 - X.smooth(sp(a + 22, a + 28))];
      const reach = Math.sin(Math.PI * stick);
      fbAt(n === 4 ? "grin" : say("freebie", "grin"), { armR: [-1.3 - 0.4 * reach, 0.1], elbowR: 0.3 + 1.3 * (1 - reach) * (f < a + 24 ? 1 : 0) });
      toastAt(f < a + 22 ? "grin" : "happy", { yaw: 0.9, head: [-0.1 * reach, 0, 0] });
      if (stick > 0 && stick < 1) { R.ftags[i].visible = false; R.htags[i].position.copy(handPt(FB, 1, 0.6, 0.15).lerp(R.T.head.localToWorld(R.ftags[i].position.clone()), stick)); R.htags[i].rotation.set(0, 0.9, 0); R.htags[i].scale.setScalar(0.85); }
      else if (f >= a + 40) setTags(i + 1);
      if (n === 6) { // the purple door wheels in between them and opens
        const wk = X.smooth(sp(a + 44, a + 62)), op = X.smooth(sp(a + 62, a + 72)); R.PD.visible = true; R.PD.position.set(X.lerp(2.8, DP[0], wk), 0, X.lerp(-3.4, DP[2], wk)); R.pdLeaf.rotation.y = 1.4 * op;
        if (f >= a + 44) fbAt(say("freebie", "grin"), { pos: [DP[0] - 1.05, 0, DP[2] + 0.75], yaw: 1.2, armR: [-1.3, 0.2], elbowR: 0.3 }); toastAt("happy", { pos: [DP[0] - DN[0] * 0.9, 0, DP[2] - DN[1] * 0.9], yaw: DY }); }
      tagFB = true; cam = tradeCam;
      break; }
    case 7: { // CRASH: one leg through the frame, Toast looks at its back: bare cardboard; the clipboard has three ticks. Eyes pop
      setTags(3); known = 3; ticks = 3; R.PD.visible = true; R.pdLeaf.rotation.y = 1.4;
      const a = S(7), ep = X.spring(sp(a + 8, a + 20)), z = X.back(sp(a + 1, a + 8));
      T.pose({ pos: [DP[0] - DN[0] * 0.15, 0, DP[2] - DN[1] * 0.15], yaw: DY, legR: -0.9, legL: 0.1, armL: [-0.4, 0.4], armR: [-0.4, -0.4], head: [0.1, 0.9 - 0.4 * ep, 0], face: f >= a + 7 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.08 * ep });
      fbAt("grin", { pos: [DP[0] + 1.25, 0, DP[2] - 0.75], yaw: -0.6, armL: [-1.4, 0.1], elbowL: 0.3 });
      const hp = headPt(T, -0.1); cam = { pos: [hp.x + DN[0] * X.lerp(4.6, 3.6, z) + 0.3, hp.y + 0.2, hp.z + DN[1] * X.lerp(4.6, 3.6, z)], look: [hp.x - 0.15, hp.y - 0.1, hp.z], fov: 52 };
      if (f >= a + 7) shk = [a + 7, 0.05, 6]; skip.push(T);
      break; }
    case 8: { // Freebie shuts the cardboard door on him: Toast stuck in the frame, tags swinging. Thumb up. Fail screen
      setTags(3); known = 3; ticks = 3; R.PD.visible = true; const a = S(8), HIT = IMP - 2, cl = X.easeIn(sp(a + 6, HIT));
      R.pdLeaf.rotation.y = (f < HIT ? 1.4 * (1 - cl) + 0.35 * cl : 0.35 + 0.08 * Math.exp(-(f - HIT) / 4) * Math.sin((f - HIT) * 1.4));
      T.pose({ pos: [DP[0] + 0.12, 0, DP[2]], yaw: DY, stretch: f >= HIT ? [0.82, 1.05] : [1, 1], armL: [-0.2, 0.3], armR: [-0.2, -0.3], legR: f >= HIT ? -0.5 : -0.9, face: f >= IMP ? "dizzy" : f >= HIT ? "shock" : "happy" });
      R.ftags.forEach((o, i) => (o.rotation.z = [0.12, -0.04, -0.14][i] + (f >= HIT ? 0.3 * Math.exp(-(f - HIT) / 8) * Math.sin((f - HIT) * 0.9 + i) : 0)));
      fbAt("grin", { pos: [DP[0] + 1.25, 0, DP[2] - 0.75], yaw: -0.1, armL: [-0.5, -0.2], elbowL: 1.3, armR: f < a + 20 ? [-1.4, 0.1] : [-0.55, 0.25], elbowR: f < a + 20 ? 0.3 : 1.95 });
      tagFB = f < IMP; skip.push(T); pinned.push(T);
      cam = { pos: [DP[0] + DN[0] * 4.0 + 0.2, 2.2, DP[2] + DN[1] * 4.0], look: [DP[0] + 0.45, 1.45, DP[2]], fov: 56 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 8); }
      break; }
    case 9: { // Pixi rolls in. PRO TIP
      setTags(3); known = 3; ticks = 3; R.PD.visible = true; R.pdLeaf.rotation.y = 0.35;
      T.pose({ pos: [DP[0] + 0.12, 0, DP[2]], yaw: DY, stretch: [0.82, 1.05], armL: [-0.2, 0.3], armR: [-0.2, -0.3], legR: -0.5, face: "sad" }); pinned.push(T);
      const a = S(9), rk = X.smooth(sp(a, a + 22)), px = X.lerp(-3.6, DP[0] - 1.25, rk), pz = X.lerp(-0.4, DP[2] + 0.3, rk);
      P.boardAt([px, 0, pz], Math.PI / 2 + 0.15, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: 0.5, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [DP[0] - 0.2, 2.2, DP[2] + 4.8], look: [DP[0] - 0.2, 1.55, DP[2]], fov: 58 };
      proTip(OV, X, f, wordF(6, "pro") - 2); skip.push(P);
      break; }
    case 10: { // Step 1: Pixi peels the three tags off into his pocket; clips the blue TOAST badge on him
      known = 3; ticks = 3; const a = S(10), offs = [a + 8, a + 20, a + 32], bd = X.smooth(sp(a + 56, a + 70));
      const k = offs.filter((o) => f >= o + 6).length; setTags(3); R.ftags.forEach((o, i) => (o.visible = f < offs[i]));
      T.pose({ pos: TP, yaw: 0.6, face: k === 3 ? "happy" : "deadpan", head: [-0.05, 0, 0] });
      const pp = [TP[0] + 1.0, 0, TP[2] - 0.15]; P.boardAt([pp[0] + 0.8, 0, pp[2] + 0.6], 0.4, 0, 0, true);
      const cur = offs.findIndex((o) => f >= o && f < o + 6), arm = cur >= 0 || (f >= a + 50 && bd < 1);
      P.pose({ pos: pp, yaw: -1.9, armR: [arm ? -1.6 : -0.3, 0.1], elbowR: arm ? 0.3 : 0.2, armL: [-0.2, 0.2], face: say("pixi", "deadpan") });
      if (cur >= 0) { const u = (f - offs[cur]) / 6; R.htags[cur].position.copy(R.T.head.localToWorld(R.ftags[cur].position.clone()).lerp(R.T.torso.localToWorld(V().set(-0.25, 0.3, 0.3)), u)); R.htags[cur].rotation.set(0, 0.6, u * 1.5); R.htags[cur].scale.setScalar(0.85); }
      if (f >= a + 50 && bd < 1) { at(R.badgeH, handPt(P, 1).lerp(R.T.torso.localToWorld(R.badge.position.clone()), bd), 0.6); }
      R.badge.visible = bd >= 1;
      cam = { pos: [TP[0] + 0.55, 2.1, TP[2] + 3.9], look: [TP[0] + 0.5, 1.75, TP[2]], fov: 54 };
      break; }
    case 11: { // Step 2: Freebie holds the purple door open again and beckons; Pixi folds it flat to the floor with one foot
      known = 3; ticks = 3; R.badge.visible = true; const a = S(11), kick = X.smooth(sp(a + 40, a + 48)), fall = X.easeIn(sp(a + 46, a + 62)), bk = Math.max(0, Math.sin((f - a) * 0.35));
      R.PD.visible = true; R.pdLeaf.rotation.y = 1.4 * (1 - fall); R.pdFold.rotation.x = -1.52 * fall;
      fbAt("grin", { pos: [DP[0] - 0.3, 0, DP[2] - 1.0], yaw: 0.4, armR: [-1.4 - 0.4 * bk, 0.2], elbowR: 0.4 + 1.2 * bk });
      T.pose({ pos: [TP[0] - 0.75, 0, TP[2] + 0.2], yaw: 0.5, face: "happy", head: [0, 0.2, 0] });
      const pp = [DP[0] + 0.95, 0, DP[2] + 0.55]; P.boardAt([pp[0] + 0.8, 0, pp[2] + 0.6], 0.4, 0, 0, true);
      P.pose({ pos: pp, yaw: -1.6, legR: -1.0 * kick * (1 - fall), face: say("pixi", "deadpan") });
      if (f >= a + 60 && f < a + 66) FXS.push({ kind: "puff", pos: [DP[0] + 1.0, 0.1, DP[2]], size: 1.2, t: (f - a - 60) / 6 });
      tagFB = true; cam = { pos: [0.1, 2.6, 4.0], look: [0.1, 1.3, -2.0], fov: 60 }; skip.push(P);
      break; }
    case 12: { // Step 3: red button: BLOCKED box over Freebie (thumb out). Yellow: the Admin's hand takes the clipboard up through the ceiling
      known = 3; ticks = 3; R.badge.visible = true; R.PD.visible = true; R.pdFold.rotation.x = -1.52;
      const a = S(12), p1 = a + 10, drop = X.easeIn(sp(p1 + 2, p1 + 12)), p2 = wordF(9, "report"), down = X.smooth(sp(p2 + 2, p2 + 20)), up = X.easeIn(sp(p2 + 34, p2 + 56));
      R.btns[0].position.z = f >= p1 && f < p1 + 6 ? 0.08 : 0.12; R.btns[1].position.z = f >= p2 && f < p2 + 6 ? 0.08 : 0.12;
      const fp = [FBP[0] + 0.2, 0, FBP[2] - 0.2];
      if (drop < 1) { fbAt("grin", { pos: fp, yaw: 0.2 }); tagFB = true; }
      R.blk.position.set(fp[0], X.lerp(H, 0, drop), fp[2]); R.blk.rotation.y = 0.2; R.thumb.visible = drop >= 1;
      if (drop >= 1) { if (f >= p1 + 12 && f < p1 + 18) FXS.push({ kind: "puff", pos: [fp[0], 0.1, fp[2] + 0.6], size: 1.3, t: (f - p1 - 12) / 6 });
        const cpos = V().set(fp[0] + 0.85, 0.75, fp[2] + 0.3); const hy = X.lerp(H + 2.5, cpos.y + 1.0, down) + (H + 2 - cpos.y) * up;
        R.hand.position.set(cpos.x, hy, cpos.z - 0.2); R.hand.rotation.set(0.2, 0, Math.PI); R.hand.scale.setScalar(0.5);
        at(R.clip2, f < p2 + 22 ? cpos : V().set(cpos.x, hy - 0.45, cpos.z + 0.3), -0.2, f < p2 + 22 ? -1.2 : 0); }
      const pp = [POST[0] - 0.15, 0, POST[2] + 0.85]; P.boardAt([pp[0] + 0.8, 0, pp[2] + 0.6], 0.4, 0, 0, true);
      const press = (f >= p1 - 6 && f < p1 + 8) || (f >= p2 - 6 && f < p2 + 8);
      P.pose({ pos: pp, yaw: Math.PI - 0.5, armR: [press ? -1.5 : -0.3, 0.1], elbowR: 0.3, face: say("pixi", "deadpan") });
      T.pose({ pos: [TP[0] + 0.2, 0, TP[2] + 0.3], yaw: 0.7, face: drop >= 1 ? "grin" : "happy" });
      cam = { pos: [1.2, 2.6, 4.2], look: [1.3, 1.5, -2.4], fov: 62 }; skip.push(P);
      break; }
    case 13: { // Recap; Pixi points
      known = 3; R.badge.visible = true; const pt = X.smooth(sp(S(13) + 4, S(13) + 14));
      P.boardAt([0.9, 0, -1.4], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [0.35, 0, -1.9], yaw: -0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      T.pose({ pos: [-0.95, 0, -2.0], yaw: 0.2, face: "happy", head: [-0.25, 0.25, 0] });
      cam = { pos: [-0.3, 1.5, 3.1], look: [-0.3, 2.55, -1.9], fov: 56 };
      break; }
    case 14: { // Toast taps his clean badge; a new stranger in the doorway (moustache, TOTALLY_A_KID, empty clipboard). Toast holds the three tags out in a fan
      known = 3; R.badge.visible = true; R.hat.visible = false; R.stache.visible = true; clipEmpty = true; tagName = "TOTALLY_A_KID";
      const a = S(14), dr = X.smooth(sp(a + 20, a + 30)), tap = f < a + 20 ? Math.max(0, Math.sin((f - a) * 0.6)) : 0, fan = X.smooth(sp(wordF(11, "here") - 4, wordF(11, "here") + 10));
      R.door.rotation.y = -1.25 * dr;
      if (f >= a + 22) { FB.pose({ pos: [DOORX, 0, -4.45 + 0.4 * dr], yaw: 0.15, armL: [-1.1, 0.1], elbowL: 0.9, armR: [-0.55, 0.25], elbowR: 1.95, face: "grin" }); tagFB = true; }
      T.pose({ pos: [-1.0, 0, -2.0], yaw: f < a + 24 ? 0.4 : 0.6, armR: [-1.1 - 0.2 * tap + (-0.4) * fan, 0.5 * (1 - fan)], elbowR: 1.6 * (1 - fan), armL: [0.05, 0.12], face: say("toast", "grin") });
      if (fan > 0) { const hp = handPt(T, 1, 0.6, 0.2); R.htags.forEach((o, i) => { at(o, hp.clone().add(V().set((i - 1) * 0.12 * fan, 0.1 + 0.05 * (1 - Math.abs(i - 1)), 0.02 * i)), -0.5, 0, (1 - i) * 0.4 * fan); o.scale.setScalar(0.85); }); }
      cam = { pos: [0.5, 2.3, 2.6], look: [-0.15, 1.45, -3.4], fov: 58 };
      break; }
  }
  drawClip(R.clipT, ticks, clipEmpty);
  unclip([T, P, FB], { gap: 0.15, skip, pinned });
  if (tagFB && FB.root.visible) { const hp = headPt(FB, 1.25); OV.push(nameTag((w, h) => proj(hp, w, h), tagName)); }
  if (bubble && bubble[1] > 0.01) { const hp = headPt(T, 0.9); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; iconBubble(bubble[0], p[0] / k, p[1] / k, bubble[1])(g, w); }); }
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`THINGS A STRANGER KNOWS: ${known}`, 92, 64, 1, known > 0 ? "#ff6a5a" : "#ffe14a", known > 0 && (n >= 4 && n <= 6) && fs >= 40 ? 0.85 + 0.15 * pop(S(n) + 40, 6) : 1));
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("BLOCK", pop(wordF(10, "block") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
