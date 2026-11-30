// Toast & Pixi · TIP 10 "Innocent Means Safe" (Don't Be Toast) — built from scripts/TIPS-2_series.md (15 shots)
import { makeToast, makePixi, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, F, fit, card, label, failScreen, proTip, stepCards, hook, commentAsk, timeChip } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["MOVE FIRST.", "THEN HIDE."], ["GRAB COINS", "EVERY ROUND"], ["SHERIFF DOWN?", "PICK IT UP."]];
const H = 4.8, MID = [0, 0, -0.4], CNT = [2.4, 0, -2.6];          // the exact middle; the counter
const CREW = [["#e8343a", "red"], ["#2f6bff", "sheriff"], ["#3fcf55", "g"], ["#ffc21a", "y"]];
const HOME = { red: [-2.3, 0, 0.9], sheriff: [1.5, 0, 0.9], g: [-2.2, 0, -2.6], y: [-0.6, 0, -3.6] };
const ROLE = { INNOCENT: ["#ffffff", INK], SHERIFF: ["#2f6bff", "#ffffff"], "PIE THROWER": ["#e0262b", "#ffffff"], HERO: ["#ffc21a", "#5a3a00"] };

function crowd(E, col, skin, pants) { return solid(blocky(E, { skin, shirt: col, sleeve: col, pants, shoe: "#f4f4f4", face: { skin, iris: "#3a2a22", brow: "#4a3020" },
  build: (P, E, M) => { const { HW, HH, HD } = P.dims; E.box(HW + 0.12, 0.18, HD + 0.1, M(col), [0, HH - 0.06, -0.02], { parent: P.head }); E.box(HW + 0.12, HH * 0.7, 0.12, M(col), [0, 0.2, -HD / 2 - 0.04], { parent: P.head }); E.box(0.5, 0.22, 0.05, M(col), [0, 0.1, 0.24], { parent: P.torso }); } })); }
function pie(E) { const { THREE } = E, g = E.group(null, [0, -60, 0]); E.cyl(0.3, 0.24, 0.1, E.mat("#c9d2e0"), [0, 0, 0], { parent: g, seg: 16 });
  const c = E.sphere(0.28, E.mat("#fffaf0"), [0, 0.1, 0], { parent: g, scale: [1, 0.45, 1] }); E.sphere(0.07, E.mat("#e0262b"), [0, 0.22, 0], { parent: g }); return g; }
// cream on a face: leaves the eye band clear
function cream(E, rig) { const { HW, HH, HD } = rig.dims, g = E.group(rig.head, [0, 0, HD / 2 + 0.03]), w = E.mat("#fffaf0");
  E.box(HW * 0.95, HH * 0.28, 0.07, w, [0, HH * 0.72, 0], { parent: g }); E.box(HW * 0.95, HH * 0.36, 0.07, w, [0, 0.02, 0], { parent: g });
  for (const s of [-1, 1]) E.box(0.14, HH * 0.4, 0.07, w, [s * HW * 0.42, HH * 0.38, 0], { parent: g });
  E.sphere(0.1, w, [0.0, HH * 0.42, 0.05], { parent: g }); for (const [x, l] of [[-0.25, 0.22], [0.1, 0.32], [0.33, 0.16]]) E.box(0.08, l, 0.06, w, [x, -l + 0.03, 0], { parent: g });
  g.visible = false; return g; }
function squirter(E) { const { THREE } = E, g = E.group(null, [0, -60, 0]), gl = E.mat("#3aa0ff", { emissive: "#0a3a8a" });
  E.cyl(0.17, 0.17, 0.42, gl, [0, 0, 0], { parent: g, seg: 16 }); E.sphere(0.17, gl, [0, 0.42, 0], { parent: g }); E.box(0.1, 0.16, 0.1, E.mat("#c9d2e0"), [0, 0.55, 0], { parent: g });
  E.box(0.06, 0.06, 0.3, E.mat("#c9d2e0"), [0, 0.66, 0.12], { parent: g }); E.box(0.05, 0.22, 0.05, E.mat("#c9d2e0"), [0, 0.5, -0.12], { parent: g, rot: [0.4, 0, 0] });
  const halo = new THREE.Mesh(new THREE.RingGeometry(0.35, 0.6, 32), new THREE.MeshBasicMaterial({ color: new THREE.Color("#8fd0ff"), transparent: true, opacity: 0.5, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  halo.rotation.x = -Math.PI / 2; halo.position.y = 0.03; halo.userData.noink = true; g.add(halo); g.userData.halo = halo; return g; }

export async function build(E) {
  const { S, T, THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  R.C = {}; CREW.forEach(([c, k], i) => { R.C[k] = crowd(E, c, ["#c98d62", "#ffcf9e", "#8a5a3a", "#f1c7a6"][i], ["#2c3042", "#3f6fd8", "#5a5a66", "#2c3042"][i]); });
  R.creamT = cream(E, R.T); R.creamC = {}; for (const k of ["sheriff", "g", "y"]) R.creamC[k] = cream(E, R.C[k]);
  R.tin = E.group(null, [0, -60, 0]); E.cyl(0.3, 0.24, 0.1, E.mat("#c9d2e0"), [0, 0, 0], { parent: R.tin, seg: 16 });
  R.pies = [0, 1].map(() => pie(E)); R.sq = squirter(E); R.drops = [0, 1, 2, 3, 4, 5].map(() => E.sphere(0.07, E.flat("#7fd0ff"), [0, -60, 0]));
  // Donut Planet shop, closed for the night
  S.room({ w: 10, d: 10, h: H, wall: T.wallpaper("#ffd1e3", "#ffc2da", "stripe"), floor: T.tiles("#fff6fb", "#ffb3d4", 10), floorRep: 0.3, window: false, door: false, ceiling: true });
  E.box(10, 0.5, 0.1, E.mat("#ff7fb8"), [0, 0, -4.94]);
  const sign = card(E, 1024, 256, (g, w, h) => { g.fillStyle = "#3a1240"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 60); g.fill(); g.lineWidth = 14; g.strokeStyle = "#ff4fa3"; g.stroke(); g.font = F(118); g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = "#ff7fd0"; g.shadowBlur = 30; g.fillStyle = "#fff0fa"; g.fillText("DONUT PLANET", w / 2 + 50, h / 2 + 6); g.shadowBlur = 0; g.lineWidth = 16; g.strokeStyle = "#ffe14a"; g.beginPath(); g.arc(120, h / 2, 52, 0, 7); g.stroke(); });
  E.plane(3.4, 0.85, E.flat("#ffffff", { map: sign, fog: false }), [-1.0, 3.95, -4.93], { noink: true });
  const clT = card(E, 512, 200, (g, w, h) => { g.fillStyle = "#e0262b"; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 30); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, "CLOSED", 120, w - 60); g.fillText("CLOSED", w / 2, h / 2 + 6); });
  E.plane(1.1, 0.43, E.flat("#ffffff", { map: clT }), [-3.4, 2.2, -4.93], { noink: true });
  // counter (Pixi hides behind it) + shelves
  E.box(2.6, 1.15, 0.8, E.mat("#ff7fb8"), [CNT[0], 0, CNT[2]]); E.box(2.8, 0.08, 0.95, E.mat("#fff6fb"), [CNT[0], 1.15, CNT[2]]);
  const ic = ["#ff7fb8", "#7a4a2a", "#ffe14a", "#19e0c6", "#ffffff", "#9b4dff"];
  for (const y of [1.6, 2.3]) { E.box(2.4, 0.08, 0.5, E.mat("#ffffff"), [2.6, y, -4.7]); for (let i = 0; i < 5; i++) { const d = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.07, 6, 12), E.mat(ic[(i + Math.round(y * 3)) % 6])); d.rotation.x = -Math.PI / 2 + 0.3; d.position.set(1.7 + i * 0.45, y + 0.12, -4.62); E.add(d); } }
  for (const [x, z] of [[-3.4, -1.2], [-3.6, 2.2]]) { E.cyl(0.5, 0.5, 0.06, E.mat("#ffffff"), [x, 0.75, z], { seg: 20 }); E.cyl(0.06, 0.06, 0.75, E.mat("#c9d2e0"), [x, 0, z], { seg: 8 }); }
  // donut coins: a line behind the counter + a few in the room
  const cm = E.mat("#ffc21a", { emissive: "#5a3a00" });
  R.coins = []; for (let i = 0; i < 5; i++) { const c = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.05, 6, 14), cm); c.position.set(1.5 + i * 0.42, 0.14, -3.45); E.add(c); R.coins.push(c); }
  R.roomCoins = [[-1.2, 1.6], [0.9, -1.8], [-3.0, -3.4], [3.6, 1.8], [0.4, 2.4]].map(([x, z]) => { const c = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.05, 6, 14), cm); c.position.set(x, 0.14, z); E.add(c); return c; });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, C } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 22; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, grade = null, caption = true, skip = [], pinned = [];
  const V = () => new THREE.Vector3();
  const hide = (o) => { o.position.set(0, -60, 0); o.rotation.set(0, 0, 0); };
  [T, P, ...Object.values(C)].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  [...R.pies, R.sq, R.tin, ...R.drops].forEach(hide); R.creamT.visible = false; Object.values(R.creamC).forEach((c) => (c.visible = false));
  R.coins.forEach((c, i) => { c.position.set(1.5 + i * 0.42, 0.14, -3.45); c.rotation.set(-Math.PI / 2, 0, 0); c.visible = true; }); R.roomCoins.forEach((c) => (c.rotation.x = -Math.PI / 2));
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const at = (o, v, yaw = 0, rx = 0, rz = 0) => { o.position.copy(v); o.rotation.set(rx, yaw, rz, "YXZ"); };
  const arc = (a, b, h, u) => V().set(X.lerp(a.x, b.x, u), X.lerp(a.y, b.y, u) + 4 * h * u * (1 - u), X.lerp(a.z, b.z, u));
  const face2 = (rig, tgt) => Math.atan2(tgt[0] - rig[0], tgt[2] - rig[2]);
  let round = 1, outFirst = 0, cards = null, outs = [], coinsTxt = 0, glow = 0;
  // crew at home, facing the middle; sit(k) for OUT
  const crewAt = (skipK = [], o = {}) => { for (const [, k] of CREW) { if (skipK.includes(k)) continue; const p = HOME[k]; C[k].pose({ pos: p, yaw: face2(p, MID), face: "happy", armL: k === "red" ? [0.4, 0.2] : [-0.1, 0.1], armR: k === "red" ? [0.5, -0.2] : [-0.1, -0.1], elbowR: k === "red" ? 1.2 : 0, ...(o[k] || {}) }); } };
  const sitPose = (rig, p, yaw, face = "dizzy", extra = {}) => rig.pose({ pos: [p[0], -0.48, p[2]], yaw, legL: -1.45, legR: -1.45, kneeL: 0, kneeR: 0, armL: [-0.3, 0.5], armR: [-0.3, -0.5], face, ...extra });
  const pieAt = (i, v, rx = 0) => { R.pies[i].position.copy(v); R.pies[i].rotation.set(rx, 0, 0); };
  // the loop picture: CU of Toast's face covered in cream, the tin sliding off one cheek, INNOCENT card over his head
  const loopPic = (face) => { T.pose({ pos: MID, yaw: 0.1, armL: [-0.4, 0.7], armR: [-0.4, -0.7], elbowL: 0.6, elbowR: 0.6, face }); R.creamT.visible = true;
    const hp = headPt(T, 0); R.tin.position.set(hp.x + 0.55, hp.y + 0.3, hp.z + 0.42); R.tin.rotation.set(Math.PI / 2 - 0.2, 0, -0.5);
    cards = [[T, "INNOCENT", 1]]; crewAt(); const hd = headPt(T, 0.42); cam = { pos: [hd.x + 0.3, hd.y + 0.35, hd.z + 2.8], look: [hd.x + 0.05, hd.y + 0.45, hd.z], fov: 54 }; pinned.push(T); };
  // role-card flip over a head: k = 0..1 flip in, then hold, then flip out
  const flipK = (a, hold = 26) => { const fi = X.smooth(sp(a, a + 6)), fo = X.smooth(sp(a + hold, a + hold + 6)); return fi * (1 - fo); };

  switch (n) {
    case 1: case 15: {
      loopPic(n === 1 ? say("toast", "shock") : "shock"); caption = false; round = 3; outFirst = 3;
      if (n === 1) hook(OV, "INNOCENT.", "FIRST OUT.", f); else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: the shop at night; role cards flip over six heads and hide; Pixi already rolling behind the counter; Toast in the exact middle
      const a = S(2), k = flipK(a + 4, 30), rk = X.smooth(sp(a, a + 30));
      crewAt(); T.pose({ pos: MID, yaw: 0.0, face: "happy", armL: [-0.2, 0.3], armR: [-0.2, -0.3] });
      const px = X.lerp(0.8, CNT[0] - 0.2, rk), pz = X.lerp(-1.6, CNT[2] - 1.0, rk); P.boardAt([px, 0, pz], 1.2, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: 1.0, lean: 0.4 * rk, face: say("pixi", "deadpan") });
      cards = [[T, "INNOCENT", k], [P, "INNOCENT", k], [C.red, "PIE THROWER", k], [C.sheriff, "SHERIFF", k], [C.g, "INNOCENT", k], [C.y, "INNOCENT", k]];
      cam = { pos: [0.2, 4.2, 5.2], look: [0.0, 0.8, -1.6], fov: 66 };
      break; }
    case 3: { // CU: Toast, smug, arms wide, not moving
      crewAt(); T.pose({ pos: MID, yaw: 0.05, armL: [-0.2, 1.3], armR: [-0.2, -1.3], face: say("toast", "smug"), head: [-0.05, 0, 0.06] });
      const hp = headPt(T, 0.3); cam = { pos: [hp.x + 0.4, hp.y + 0.1, hp.z + 3.6], look: [hp.x, hp.y - 0.3, hp.z], fov: 54 };
      break; }
    case 4: { // Round 1: he waves at everyone; a pie comes in from the side; he sits down
      const a = S(4), thr = a + 18, hit = a + 30; round = 1; outFirst = f >= hit + 4 ? 1 : 0;
      crewAt(["red"]); const rp = [MID[0] - 2.0, 0, MID[2] + 0.5]; C.red.pose({ pos: rp, yaw: face2(rp, MID), armR: f < thr ? [0.6, -0.2] : [-1.8, -0.2], elbowR: f < thr ? 1.2 : 0.1, face: "grin" });
      if (f < hit) { T.pose({ pos: MID, yaw: 0.3, armR: [-2.7, -0.3 + 0.3 * Math.sin(f * 0.6)], elbowR: 0.2, face: "grin" }); if (f >= thr) pieAt(0, arc(handPt(C.red, 1), headPt(T, 0.5).add(V().set(0, 0, 0.4)), 0.4, X.span(f, thr, hit)), Math.PI / 2); }
      else { sitPose(T, MID, 0.3); R.creamT.visible = true; outs.push(T); }
      cam = { pos: [MID[0] - 0.4, 2.4, MID[2] + 4.6], look: [MID[0] - 0.6, 1.3, MID[2]], fov: 58 };
      break; }
    case 5: { // Round 2: he walks behind the red hoodie and taps a shoulder; the player turns round with the pie
      const a = S(5), wk = X.smooth(sp(a, a + 24)), turn = X.smooth(sp(wordF(3, "pie") + 4, wordF(3, "pie") + 10)), hit = wordF(3, "guy") + 14; round = 2; outFirst = f >= hit + 4 ? 2 : 1;
      crewAt(["red"]); const rp = [MID[0] - 1.6, 0, MID[2] + 0.2]; const tp = [X.lerp(MID[0], rp[0] - 0.1, wk), 0, X.lerp(MID[2], rp[2] - 0.95, wk)];
      C.red.pose({ pos: rp, yaw: X.lerp(Math.PI - 0.2, -0.1, turn), armR: [X.lerp(0.6, -1.7, turn), -0.2], elbowR: X.lerp(1.2, 0.3, turn), face: turn > 0.5 ? "grin" : "happy" });
      if (turn > 0 && f < hit) pieAt(0, handPt(C.red, 1, 0.6, 0.25), Math.PI / 2 * turn);
      if (f < hit) T.pose({ pos: tp, yaw: face2(tp, rp), armR: [f >= a + 26 && f < a + 34 ? -1.6 : -0.1, -0.1], elbowR: 0.2, face: say("toast", "happy"), ...(wk > 0 && wk < 1 ? { legL: Math.sin(f * 0.8) * 0.4, legR: -Math.sin(f * 0.8) * 0.4 } : {}) });
      else { sitPose(T, tp, 0.2); R.creamT.visible = true; outs.push(T); }
      cam = { pos: [rp[0] + 1.6, 2.3, rp[2] + 3.6], look: [rp[0] + 0.1, 1.4, rp[2] - 0.4], fov: 58 };
      break; }
    case 6: { // Round 3: the Sheriff gets a pie and sits; the squirter spins to Toast's feet and glows; he shrugs and steps over it
      const a = S(6), hit = a + 12, slide = X.smooth(sp(a + 14, a + 40)), step = X.smooth(sp(a + 52, a + 70)); round = 3; outFirst = 2;
      crewAt(["sheriff"]); const sp0 = HOME.sheriff; sitPose(C.sheriff, sp0, face2(sp0, MID)); if (f >= hit) { R.creamC.sheriff.visible = true; outs.push(C.sheriff); } else C.sheriff.pose({ pos: sp0, yaw: face2(sp0, MID), armR: [-1.5, -0.2], face: "happy" });
      const feet = [MID[0] + 0.45, 0, MID[2] + 0.55]; R.sq.position.set(X.lerp(sp0[0] - 0.4, feet[0], slide), 0.0, X.lerp(sp0[2] - 0.2, feet[2], slide)); R.sq.rotation.set(slide < 1 ? Math.PI / 2 : 0, slide * 12, 0); glow = slide >= 1 ? 1 : 0;
      const tp = [X.lerp(MID[0], MID[0] + 0.9, step), 0, X.lerp(MID[2], MID[2] + 1.2, step)], shrug = f >= a + 42 && f < a + 52 ? 1 : 0;
      T.pose({ pos: tp, yaw: 0.6, armL: [-0.3, 0.6 * shrug + 0.1], armR: [-0.3, -0.6 * shrug - 0.1], elbowL: 1.2 * shrug, elbowR: 1.2 * shrug, legR: step > 0 && step < 1 ? -0.9 * Math.sin(Math.PI * step) : 0, head: [0.35 * (1 - step), 0, 0], face: shrug ? "deadpan" : "happy" });
      cam = { pos: [0.6, 3.6, 4.8], look: [0.6, 0.8, -0.4], fov: 64 };
      break; }
    case 7: { // CRASH: Toast sees the red hoodie winding up. Eyes pop
      const a = S(7), ep = X.spring(sp(a + 6, a + 18)), z = X.back(sp(a + 1, a + 8)); round = 3; outFirst = 2; glow = 1;
      const tp = [MID[0] + 0.9, 0, MID[2] + 1.2]; T.pose({ pos: tp, yaw: 0.4, head: [0, -0.5, 0], face: f >= a + 5 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.08 * ep });
      R.sq.position.set(MID[0] + 0.45, 0, MID[2] + 0.55);
      const hp = headPt(T, 0.1); cam = { pos: [hp.x + 0.2, hp.y + 0.15, hp.z + X.lerp(3.3, 2.5, z)], look: [hp.x - 0.1, hp.y + 0.1, hp.z], fov: 52 };
      if (f >= a + 5) shk = [a + 5, 0.05, 6]; skip.push(T);
      break; }
    case 8: { // Pie. He sits down next to the squirter. Fail screen
      const a = S(8), thr = a + 2, hit = a + 12; round = 3; outFirst = f >= hit ? 3 : 2; glow = 1;
      const tp = [MID[0] + 0.9, 0, MID[2] + 1.2], rp = [tp[0] - 1.7, 0, tp[2] - 0.9]; R.sq.position.set(MID[0] + 0.45, 0, MID[2] + 0.55);
      C.red.pose({ pos: rp, yaw: face2(rp, tp), armR: f < thr ? [0.6, -0.2] : [-1.8, -0.2], elbowR: f < thr ? 1.2 : 0.1, face: "grin" });
      if (f < hit) { T.pose({ pos: tp, yaw: 0.4, face: "shock", head: [0, -0.5, 0] }); if (f >= thr) pieAt(0, arc(handPt(C.red, 1), headPt(T, 0.5).add(V().set(0, 0, 0.4)), 0.3, X.span(f, thr, hit)), Math.PI / 2); }
      else { sitPose(T, tp, 0.3, f >= IMP ? "dizzy" : "shock"); R.creamT.visible = true; outs.push(T); }
      pinned.push(T); skip.push(T);
      cam = { pos: [tp[0] - 0.2, 2.1, tp[2] + 3.8], look: [tp[0] - 0.4, 0.9, tp[2]], fov: 58 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 10); }
      break; }
    case 9: { // Pixi's head and one finger come up from behind the counter. PRO TIP
      round = 3; outFirst = 3; const a = S(9), up = X.smooth(sp(a, a + 14));
      P.pose({ pos: [CNT[0] - 0.3, X.lerp(-1.4, -0.3, up), CNT[2] - 0.75], yaw: 0, armR: [-2.7, -0.15], elbowR: 0.1, face: say("pixi", "smug") });
      cam = { pos: [CNT[0] - 0.6, 2.1, CNT[2] + 3.4], look: [CNT[0] - 0.3, 1.6, CNT[2]], fov: 56 };
      proTip(OV, X, f, wordF(4, "pro") - 2); skip.push(P); pinned.push(P);
      break; }
    case 10: { // Step 1: new round; Pixi rolls off her start spot at once and ducks behind the counter; a pie flies across where she was and hits the wall
      round = 4; outFirst = 3; const a = S(10), k = flipK(a, 20), rk = X.smooth(sp(a + 18, a + 44)), thr = a + 44, hit = a + 62;
      const start = [CNT[0] - 2.6, 0, CNT[2] + 1.8], hidden = [CNT[0] - 0.2, 0, CNT[2] - 0.95];
      const px = X.lerp(start[0], hidden[0], rk), pz = X.lerp(start[2], hidden[2], rk), duck = X.smooth(sp(a + 44, a + 52));
      P.boardAt([px, 0, pz], 0.9, 0, 0, rk > 0); P.pose({ pos: [px, rk > 0 ? 0.2 - 0.9 * duck : 0, pz], yaw: 0.9, lean: 0.3 * rk + 0.4 * duck, face: say("pixi", "deadpan") });
      cards = [[P, "INNOCENT", k]];
      const rp = [start[0] - 2.4, 0, start[2] + 0.3]; C.red.pose({ pos: rp, yaw: face2(rp, start), armR: f < thr ? [0.6, -0.2] : [-1.8, -0.2], elbowR: f < thr ? 1.2 : 0.1, face: "grin" });
      if (f >= thr && f < hit) pieAt(0, arc(handPt(C.red, 1), V().set(start[0] + 2.0, 1.4, start[2] - 3.2), 0.3, X.span(f, thr, hit)), Math.PI / 2);
      if (f >= hit) { R.tin.position.set(start[0] + 2.0, 1.4 - 0.02 * (f - hit), -4.9); R.tin.rotation.set(Math.PI / 2, 0, 0); if (f < hit + 8) FXS.push({ kind: "puff", pos: [start[0] + 2.0, 1.4, -4.6], size: 1.4, t: (f - hit) / 8 }); }
      cam = { pos: [start[0] + 0.4, 2.8, start[2] + 4.6], look: [start[0] + 0.9, 1.0, start[2] - 1.6], fov: 64 };
      break; }
    case 11: { // Step 2: behind the counter she rolls along a line of donut coins; each hops into her pocket
      round = 4; outFirst = 3; const a = S(11), u = X.smooth(sp(a + 6, a + 70)), px = X.lerp(3.9, 1.1, u), pz = -3.45;
      P.boardAt([px, 0, pz], Math.PI / 2, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: -Math.PI / 2, lean: 0.25, face: say("pixi", "deadpan") });
      let got = 0; R.coins.forEach((c, i) => { const cx = 1.5 + i * 0.42, hit = px <= cx + 0.1; if (hit) { const d = Math.min(1, (cx + 0.1 - px) / 0.3); if (d >= 1) { c.visible = false; got++; } else { const hp = handPt(P, 0, 0.3, 0.2); c.position.copy(arc(V().set(cx, 0.14, pz), hp, 0.4, d)); } } }); coinsTxt = got;
      cam = { pos: [2.5, 4.5, -1.7], look: [2.4, 0.2, -3.55], fov: 66 };
      break; }
    case 12: { // Step 3: the Sheriff sits with a pie; the squirter slides out and glows; Pixi picks it up: gold HERO card; she squirts the red hoodie, who sits
      round = 4; outFirst = 3; const a = S(12), hitS = a + 6, slide = X.smooth(sp(a + 8, a + 28)), grab = a + 44, squirt = wordF(7, "hero") - 4, rdown = squirt + 14;
      const sp0 = [0.2, 0, -2.4]; sitPose(C.sheriff, sp0, 0.3); R.creamC.sheriff.visible = f >= hitS; if (f >= hitS) outs.push(C.sheriff);
      const pp = [1.3, 0, -0.9], rp = [-1.3, 0, -0.5];
      P.pose({ pos: pp, yaw: face2(pp, f < grab + 6 ? sp0 : rp), lean: f >= grab - 8 && f < grab ? 0.5 : 0, armR: f >= grab ? [-1.6, -0.1] : [-0.4, -0.1], elbowR: 0.1, face: say("pixi", f >= grab ? "smug" : "deadpan") });
      if (f < grab) { R.sq.position.set(X.lerp(sp0[0], pp[0] - 0.6, slide), 0, X.lerp(sp0[2], pp[2] + 0.4, slide)); R.sq.rotation.set(slide < 1 ? Math.PI / 2 : 0, slide * 10, 0); glow = slide >= 1 ? 1 : 0; }
      else { const hp = handPt(P, 1, 0.55, 0.1); R.sq.position.set(hp.x, hp.y - 0.3, hp.z); R.sq.rotation.set(0, face2(pp, rp), 0); }
      if (f >= squirt && f < rdown) { const hp = handPt(P, 1, 0.6, 0.2), tgt = headPt(C.red, 0.4); R.drops.forEach((d, i) => { const u = ((f - squirt) / 6 + i / 6) % 1; d.position.copy(arc(hp, tgt, 0.25, u)); }); }
      if (f < rdown) C.red.pose({ pos: rp, yaw: face2(rp, pp), armR: [0.6, -0.2], elbowR: 1.2, face: f >= squirt ? "shock" : "grin" }); else { sitPose(C.red, rp, face2(rp, pp)); outs.push(C.red); }
      cards = f >= grab + 2 ? [[P, "HERO", flipK(grab + 2, 60)]] : null;
      cam = { pos: [0.3, 2.6, 4.6], look: [0.1, 1.5, -1.2], fov: 64 };
      break; }
    case 13: { // Recap; Pixi points (squirter in her other hand)
      round = 4; outFirst = 3; const pt = X.smooth(sp(S(13) + 4, S(13) + 14));
      P.pose({ pos: [0.3, 0, -0.6], yaw: -0.15, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.9, -0.2], elbowR: 0.6, face: say("pixi", "smug") });
      const hp = handPt(P, 1, 0.55, 0.1); R.sq.position.set(hp.x, hp.y - 0.3, hp.z); glow = 0;
      cam = { pos: [0.3, 1.5, 3.4], look: [0.3, 2.55, -0.6], fov: 56 };
      break; }
    case 14: { // New round: his card INNOCENT; the squirter glows beside him; he counts, steps over it into the middle and spreads his arms. Red hoodie winds up behind him
      round = 5; outFirst = 3; glow = 1; const a = S(14), k = flipK(a, 24), cnt = Math.max(0, Math.min(3, Math.floor((f - segF(9)) / 12))), step = X.smooth(sp(wordF(9, "ill") - 6, wordF(9, "ill") + 10)), spread = X.smooth(sp(wordF(9, "next") - 4, wordF(9, "next") + 6));
      cards = [[T, "INNOCENT", k]];
      R.sq.position.set(MID[0] + 0.45, 0, MID[2] + 0.95);
      const tp = [X.lerp(MID[0] + 0.9, MID[0], step), 0, X.lerp(MID[2] + 1.4, MID[2], step)];
      T.pose({ pos: tp, yaw: 0.1, armL: spread > 0 ? [-0.2, 1.3 * spread] : [-1.2, 0.2], armR: spread > 0 ? [-0.2, -1.3 * spread] : [-1.2, -0.2], elbowL: spread > 0 ? 0 : 1.2 + 0.2 * cnt, elbowR: spread > 0 ? 0 : 1.2, legR: step > 0 && step < 1 ? -0.9 * Math.sin(Math.PI * step) : 0, face: say("toast", "grin") });
      const rp = [MID[0] - 1.2, 0, MID[2] - 1.6], wind = X.smooth(sp(wordF(9, "next"), wordF(9, "next") + 12));
      C.red.pose({ pos: rp, yaw: face2(rp, tp), armR: [X.lerp(0.6, 0.9, wind), -0.2], elbowR: X.lerp(1.2, 2.0, wind), face: "grin" });
      if (wind > 0) pieAt(1, handPt(C.red, 1, 0.6, 0.2), Math.PI / 2);
      crewAt(["red", "sheriff"]);
      cam = { pos: [0.5, 2.3, 4.6], look: [-0.2, 1.4, -0.8], fov: 62 };
      break; }
  }
  if (glow) { R.sq.userData.halo.material.opacity = 0.35 + 0.25 * Math.sin(f * 0.4); R.sq.userData.halo.scale.setScalar(1 + 0.15 * Math.sin(f * 0.4)); R.sq.userData.halo.visible = true; } else R.sq.userData.halo.visible = false;
  unclip([T, P, ...Object.values(C)], { gap: 0.12, skip, pinned });
  // HUD
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) { OV.push(label(`TOAST OUT FIRST: ${outFirst}`, 92, 60, 1, outFirst > 0 ? "#ff6a5a" : "#ffe14a"));
    OV.push((g, w) => { const k = w / 1080, txt = `ROUND ${round}`; g.save(); g.font = F(40, k); const tw = g.measureText(txt).width + 40 * k; g.fillStyle = "rgba(40,30,60,0.85)"; g.beginPath(); g.roundRect(28 * k, 170 * k, tw, 62 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(txt, 48 * k, 203 * k); g.restore(); });
    OV.push(timeChip(1)); }
  if (cards) cards.forEach(([rig, role, k]) => { if (k <= 0.01 || !rig.root.visible) return; const hp = headPt(rig, role === "HERO" ? 1.0 : 1.55); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const sc = w / 1080, [bg, fg] = ROLE[role]; g.save(); g.translate(p[0], p[1]); g.scale(Math.max(0.02, k), 1); g.font = F(40, sc); const tw = g.measureText(role).width + 50 * sc; g.fillStyle = bg; g.strokeStyle = INK; g.lineWidth = 7 * sc; g.beginPath(); g.roundRect(-tw / 2, -36 * sc, tw, 72 * sc, 16 * sc); g.fill(); g.stroke(); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(role, 0, 3 * sc); g.restore(); }); });
  outs.forEach((rig) => { const hp = headPt(rig, 1.25); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; g.save(); g.font = F(40, k); const tw = g.measureText("OUT").width + 40 * k; g.fillStyle = "rgba(90,92,104,0.92)"; g.beginPath(); g.roundRect(p[0] - tw / 2, p[1] - 30 * k, tw, 60 * k, 14 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("OUT", p[0], p[1] + 2 * k); g.restore(); }); });
  if (n === 11 && coinsTxt > 0) OV.push(label(`COINS +${coinsTxt}`, 1450, 70, 1, "#ffc21a", 0.9 + 0.1 * pop(S(11) + 10, 6)));
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("HERO", pop(wordF(8, "comment") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light: ["interior", "night", 0.3], grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
