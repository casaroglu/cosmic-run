// Toast & Pixi · TIP 11 "Floating Things Don't Fall" (Don't Be Toast) — built from scripts/TIPS-2_series.md (15 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, F, fit, card, label, failScreen, proTip, stepCards, hook, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["NOT ANCHORED", "= IT FALLS"], ["SELECT YOUR PARTS.", "TURN ON ANCHOR."], ["PLAYTEST. ANCHORED", "PARTS STAY PUT."]];
const LIGHT = { sun: "#fff4e6", sunI: 1.35, az: -35, el: 55, sky: "#eef3f8", ground: "#8a8f96", hemiI: 1.0, amb: 0.28, top: "#cfdcea", bot: "#f6f8fa", fog: "#eef2f6", fogNear: 35, fogFar: 140, card: "#ffffff", sat: 1.1, warm: 0.0, con: 1.05, vig: 0.26 };
const COLS = ["#ff4545", "#ff8a1f", "#ffd23a", "#3fcf55", "#19a0e0", "#9b4dff"];
const BLK = COLS.map((c, i) => [-0.7 + 0.12 * i, 2.45 + 0.6 * i, -2.1 - 1.15 * i]);   // bottom-centre of each floating block
const POST = [0.95, 0, -1.25], PIXB = [1.9, 1.5, -3.1];
const TP = [-1.25, 0, -0.3];

function anchorTex(E) { return card(E, 256, 256, (g, w, h) => { g.fillStyle = "#2f6bff"; g.beginPath(); g.roundRect(8, 8, w - 16, h - 16, 50); g.fill(); g.lineWidth = 12; g.strokeStyle = "#ffffff"; g.stroke();
  g.strokeStyle = "#ffffff"; g.lineWidth = 22; g.lineCap = "round"; g.beginPath(); g.arc(128, 62, 22, 0, 7); g.stroke(); g.beginPath(); g.moveTo(128, 86); g.lineTo(128, 200); g.stroke(); g.beginPath(); g.moveTo(84, 118); g.lineTo(172, 118); g.stroke();
  g.beginPath(); g.arc(128, 150, 62, 0.25 * Math.PI, 0.75 * Math.PI); g.stroke(); g.beginPath(); g.moveTo(58, 160); g.lineTo(72, 180); g.lineTo(92, 168); g.stroke(); g.beginPath(); g.moveTo(198, 160); g.lineTo(184, 180); g.lineTo(164, 168); g.stroke(); }); }
function block(E, col, s, aT) { const g = E.group(null, [0, -60, 0]); E.box(s, s, s, E.mat(col), [0, 0, 0], { parent: g }); E.box(s + 0.04, 0.07, s + 0.04, E.mat("#ffffff"), [0, s - 0.035, 0], { parent: g });
  g.userData.mark = E.plane(0.42 * Math.min(1, s), 0.42 * Math.min(1, s), E.flat("#ffffff", { map: aT }), [0, s * 0.5, s / 2 + 0.012], { parent: g, noink: true }); g.userData.s = s; return g; }
function flag(E) { const g = E.group(null, [0, -60, 0]); E.cyl(0.05, 0.05, 1.6, E.mat("#e8e8ee"), [0, 0, 0], { parent: g, seg: 8 });
  const t = card(E, 160, 110, (c, w, h) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 6; x++) { c.fillStyle = (x + y) % 2 ? "#111" : "#fff"; c.fillRect(x * w / 6, y * h / 4, w / 6 + 1, h / 4 + 1); } });
  E.plane(0.7, 0.48, E.mat("#ffffff", { map: t, side: E.THREE.DoubleSide }), [0.37, 1.35, 0], { parent: g, noShadow: true }); return g; }

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  const gt = card(E, 128, 128, (g) => { g.fillStyle = "#c4c8ce"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#9aa0a8"; g.lineWidth = 4; g.strokeRect(0, 0, 128, 128); g.strokeStyle = "#b3b8bf"; g.lineWidth = 2; g.beginPath(); g.moveTo(64, 0); g.lineTo(64, 128); g.moveTo(0, 64); g.lineTo(128, 64); g.stroke(); });
  gt.wrapS = gt.wrapT = THREE.RepeatWrapping; gt.repeat.set(200, 200); gt.anisotropy = 8;
  E.plane(400, 400, E.mat("#ffffff", { map: gt }), [0, 0, -60], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  // hard hat (squashable)
  const { HH, HD, HW } = R.T.dims, hat = E.mat("#ffd21a");
  R.hat = E.group(R.T.head, [0, HH + 0.02, 0]); E.box(HW + 0.26, 0.34, HD + 0.24, hat, [0, 0, -0.02], { parent: R.hat }); E.box(HW + 0.5, 0.06, HD + 0.5, hat, [0, 0, 0.08], { parent: R.hat }); E.box(0.16, 0.1, HD + 0.3, E.mat("#e6b800"), [0, 0.34, -0.02], { parent: R.hat });
  const aT = anchorTex(E);
  R.b = COLS.map((c) => block(E, c, 1.0, aT)); R.flag = flag(E);
  R.pb = block(E, "#ff5fa8", 0.9, aT);                     // Pixi's own block
  R.demo = [block(E, "#3fcf55", 1.0, aT), block(E, "#ffd23a", 1.0, aT)];
  R.big = block(E, "#ff4545", 1.9, aT);                    // twice his head
  R.tape = [0, 1, 2, 3, 4].map(() => E.box(0.32, 0.05, 1, E.mat("#efe7cf"), [0, -60, 0], { center: true }));
  // post: PLAY button + ANCHOR switch
  R.post = E.group(null, POST, -0.35); const pw = E.mat("#ffffff"), pg = E.mat("#5a6070");
  E.box(0.16, 1.05, 0.16, pg, [0, 0, 0], { parent: R.post }); E.box(1.0, 0.85, 0.2, pw, [0, 1.0, 0], { parent: R.post });
  const lab = (txt, col) => card(E, 512, 150, (g, w, h) => { g.fillStyle = "#ffffff"; g.fillRect(0, 0, w, h); g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, 110, w - 30); g.fillText(txt, w / 2, h / 2 + 6); });
  R.play = E.cyl(0.24, 0.26, 0.1, E.mat("#2fbf4a", { emissive: "#0a3a10" }), [-0.18, 1.62, 0.1], { parent: R.post, seg: 24, center: true, rot: [Math.PI / 2, 0, 0] });
  E.plane(0.42, 0.13, E.flat("#ffffff", { map: lab("PLAY", "#1f9a3a") }), [-0.18, 1.3, 0.105], { parent: R.post, noink: true });
  R.swOff = E.plane(0.42, 0.13, E.flat("#ffffff", { map: lab("ANCHOR: OFF", "#2f6bff") }), [0.26, 1.13, 0.105], { parent: R.post, noink: true });
  R.swOn = E.plane(0.42, 0.13, E.flat("#ffffff", { map: lab("ANCHOR: ON", "#2f6bff") }), [0.26, 1.13, 0.106], { parent: R.post, noink: true });
  E.box(0.34, 0.16, 0.06, E.mat("#2f6bff"), [0.26, 1.42, 0.12], { parent: R.post, center: true });
  R.lever = E.group(R.post, [0.26, 1.42, 0.16]); E.box(0.07, 0.24, 0.07, E.mat("#ffffff"), [0, 0, 0], { parent: R.lever }); E.sphere(0.07, E.mat("#2f6bff"), [0, 0.26, 0], { parent: R.lever });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P } = R;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 40; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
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
  [T, P].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  [...R.b, R.flag, R.pb, ...R.demo, R.big, ...R.tape].forEach(hide);
  [...R.b, R.pb, ...R.demo, R.big].forEach((b) => (b.userData.mark.visible = false));
  R.hat.position.y = T.dims.HH + 0.02; R.hat.scale.set(1, 1, 1); R.play.position.z = 0.1; R.lever.rotation.z = 0.6; R.swOn.visible = false; R.swOff.visible = true;
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const place = (o, p, rot = [0, 0, 0]) => { o.position.set(p[0], p[1], p[2]); o.rotation.set(rot[0], rot[1], rot[2]); };
  // the obby: floating staircase; fall(i) 0..1 brings block i to the ground with a small heap tilt
  const HEAP = BLK.map((b, i) => [b[0] + [0.2, -0.4, 0.5, -0.2, 0.3, -0.5][i], 0, b[2] * 0.55 - 0.6, [0.3, -0.5, 0.2, 0.6, -0.3, 0.4][i]]);
  const obby = (fall = 0, marks = false, flagOn = true) => { R.b.forEach((b, i) => { const k = Array.isArray(fall) ? fall[i] : fall, h = BLK[i], e = HEAP[i];
      place(b, [X.lerp(h[0], e[0], k), X.lerp(h[1], 0, X.easeIn(k)) + (k >= 1 ? 0 : 0), X.lerp(h[2], e[2], k)], [0, e[3] * k, 0.25 * e[3] * k]); b.userData.mark.visible = marks === true || (Array.isArray(marks) && marks[i]); });
    if (flagOn) { const top = R.b[5].position, k = Array.isArray(fall) ? fall[5] : fall; place(R.flag, [top.x - 0.25, top.y + 1.0 * (1 - k), top.z], [0, 0, k * 1.45]); } };
  const tapes = () => R.tape.forEach((tp, i) => { const a = R.b[i].position.clone().add(V().set(0.32, 0.5, 0.5)), b = R.b[i + 1].position.clone().add(V().set(0.32, 0.5, 0.5)); tp.position.copy(a).add(b).multiplyScalar(0.5); tp.scale.set(1, 1, a.distanceTo(b)); tp.lookAt(b); });
  let parts = 6, mode = "BUILD MODE", partsCol = null, selBox = 0;
  const press = (fr) => { if (f >= fr && f < fr + 6) R.play.position.z = 0.05; };
  const toastHat = (face, o = {}) => T.pose({ pos: TP, yaw: 0.3, face, ...o });
  // the loop picture: CU of Toast's face, the big red block sitting on his hat, hat pushed down over the eyebrows
  const loopPic = (face) => { T.pose({ pos: [TP[0] + 0.6, 0, TP[2] + 0.6], yaw: 0.45, armL: [-0.5, 0.5], armR: [-0.5, -0.5], elbowL: 1.0, elbowR: 1.0, head: [0.06, 0, -0.06], stretch: [1.04, 0.97], face });
    R.hat.position.y = T.dims.HH - 0.1; R.hat.scale.set(1.08, 0.7, 1.08); const hp = headPt(T, 0); R.big.position.set(hp.x - 0.15, hp.y + T.dims.HH + 0.15, hp.z - 0.05); R.big.rotation.set(0.05, 0.45, -0.08);
    obby(0, true); const hd = headPt(T, 0.45), yw = 0.55; cam = { pos: [hd.x + Math.sin(yw) * 4.0, hd.y + 0.7, hd.z + Math.cos(yw) * 4.0], look: [hd.x, hd.y + 0.45, hd.z], fov: 54 }; pinned.push(T); };

  switch (n) {
    case 1: case 15: {
      loopPic(n === 1 ? say("toast", "scared") : "scared"); caption = false; mode = null;
      if (n === 1) hook(OV, "HIS OBBY", "FELL DOWN", f); else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: six blocks float to the flag; Pixi taps her own block: an anchor mark appears
      obby(0); const a = S(2), tap = segF(1) + 6;
      place(R.pb, PIXB, [0, 0.3, 0]); R.pb.userData.mark.visible = f >= tap + 3;
      const reach = Math.sin(Math.PI * X.span(f, tap - 6, tap + 8));
      P.pose({ pos: [PIXB[0] + 1.05, 0, PIXB[2] + 0.5], yaw: -1.9, armR: [-1.7 - 0.6 * reach, -0.2], elbowR: 0.2, face: say("pixi", "deadpan") });
      toastHat("happy", { yaw: 0.0, head: [-0.3, -0.2, 0] });
      cam = { pos: [0.8, 3.1, 6.6], look: [0.4, 3.0, -4.5], fov: 64 };
      break; }
    case 3: { // CU: Toast waves a hand under a floating block, smug
      obby(0); const wv = Math.sin(f * 0.35);
      T.pose({ pos: [BLK[0][0] + 0.2, 0, BLK[0][2] + 0.75], yaw: 0.35, armR: [-2.4, -0.25 + 0.3 * wv], elbowR: 0.3, armL: [-0.2, 0.3], face: say("toast", "smug"), head: [-0.1, 0.1, 0.05] });
      const hp = headPt(T, 0.6); cam = { pos: [hp.x + 1.0, hp.y + 0.25, hp.z + 3.4], look: [hp.x + 0.1, hp.y + 0.55, hp.z - 0.4], fov: 52 };
      break; }
    case 4: { // MED: he presses PLAY; chip PLAYING; all six drop at once; the flag flops; Pixi's marked block has not moved
      const a = S(4), pr = a + 12, fall = X.span(f, pr + 4, pr + 16); press(pr);
      obby(fall); if (f >= pr) mode = "PLAYING"; parts = f >= pr + 16 ? 0 : 6;
      place(R.pb, PIXB, [0, 0.3, 0]); R.pb.userData.mark.visible = true;
      T.pose({ pos: [POST[0] - 0.55, 0, POST[2] + 0.75], yaw: -0.5 - 0.6 * X.smooth(sp(pr + 4, pr + 14)), armR: [f < pr + 4 ? -1.5 : -0.4, -0.2], elbowR: 0.2, face: f >= pr + 16 ? "shock" : "grin", head: [0, f >= pr + 4 ? 0.6 : 0, 0] });
      if (f >= pr + 16 && f < pr + 24) FXS.push({ kind: "puff", pos: [BLK[2][0], 0.2, HEAP[2][2]], size: 2.6, t: (f - pr - 16) / 8 });
      if (f >= pr + 16) shk = [pr + 16, 0.06, 6];
      cam = { pos: [1.8, 2.7, 5.8], look: [-0.2, 1.6, -3.5], fov: 62 };
      break; }
    case 5: { // MED: rebuilt with tape; PLAY; the whole taped chain comes down in one piece
      const a = S(5), pr = a + 40, dr = X.easeIn(sp(pr + 4, pr + 14)), tip = X.easeIn(sp(pr + 14, pr + 26)); press(pr);
      const piv = V().set(BLK[0][0], 0, BLK[0][2] + 0.5), ang = -0.4636 * tip, c = Math.cos(ang), s = Math.sin(ang);
      R.b.forEach((b, i) => { const p = BLK[i], y = p[1] - BLK[0][1] * dr, z = p[2] - piv.z; place(b, [p[0], y * c - z * s, piv.z + y * s + z * c], [ang, 0, 0]); });
      const top = R.b[5].position; place(R.flag, [top.x - 0.25, top.y + 1.0 * Math.cos(ang), top.z + Math.sin(ang)], [ang, 0, 0]);
      tapes(); if (f >= pr) mode = "PLAYING"; parts = f >= pr + 26 ? 0 : 6;
      T.pose({ pos: [POST[0] - 0.55, 0, POST[2] + 0.75], yaw: -0.5, armR: [f < pr + 4 ? -1.5 : -2.6, -0.2], armL: [f < a + 30 ? -2.6 : -0.3, 0.3], elbowR: 0.2, face: f >= pr + 26 ? "shock" : say("toast", "grin") });
      if (f >= pr + 26 && f < pr + 34) FXS.push({ kind: "puff", pos: [BLK[2][0], 0.2, -4.5], size: 3.0, t: (f - pr - 26) / 8 });
      if (f >= pr + 26) shk = [pr + 26, 0.07, 6];
      cam = { pos: [1.8, 2.7, 5.8], look: [-0.2, 1.6, -3.5], fov: 62 };
      break; }
    case 6: { // WIDE: rebuilt again; he stands under, both hands flat under the lowest block, foot stretched to PLAY
      const a = S(6), kick = X.smooth(sp(a + 18, a + 46)), pr = a + 46; press(pr); obby(0);
      T.pose({ pos: [BLK[0][0], 0, BLK[0][2] + 0.1], yaw: 0.35, armL: [-3.0, 0.2], armR: [-3.0, -0.2], elbowL: 0.1, elbowR: 0.1, legR: -1.5 * kick, legL: 0.1, lean: -0.1 * kick, face: "grin", head: [-0.3, 0, 0] });
      if (f >= pr) mode = "PLAYING";
      cam = { pos: [0.9, 3.0, 5.8], look: [0.2, 2.9, -4.0], fov: 64 };
      break; }
    case 7: { // CRASH: Toast's face, arms up; blocks above start to shake. Eyes pop
      const a = S(7), ep = X.spring(sp(a + 6, a + 18)), z = X.back(sp(a + 1, a + 8)); obby(0); mode = "PLAYING";
      R.b.forEach((b, i) => { b.position.x += 0.05 * Math.sin(f * 2.1 + i); b.rotation.z = 0.04 * Math.sin(f * 1.7 + i * 2); });
      T.pose({ pos: [BLK[0][0], 0, BLK[0][2] + 0.1], yaw: 0.35, armL: [-3.0, 0.2], armR: [-3.0, -0.2], elbowL: 0.1, elbowR: 0.1, head: [-0.45, 0, 0], face: f >= a + 5 ? "shock" : "grin", eyePop: ep, headScale: 1 + 0.08 * ep });
      const hp = headPt(T, 0.1); cam = { pos: [hp.x + 0.7, hp.y - X.lerp(0.2, 0.5, z), hp.z + X.lerp(3.2, 2.4, z)], look: [hp.x, hp.y + 0.55, hp.z], fov: 54 };
      if (f >= a + 5) shk = [a + 5, 0.05, 6]; skip.push(T);
      break; }
    case 8: { // LOW: they land on him one after another, the flag last, stuck in the top of the pile. Fail screen
      const a = S(8); mode = "PLAYING"; const tp = [BLK[0][0], 0, BLK[0][2] + 0.1];
      const land = (i) => a + 4 + i * 4, sq = f >= land(0) ? 1 : 0;
      T.pose({ pos: tp, yaw: 0.35, stretch: sq ? [1.25, 0.55] : [1, 1], armL: [sq ? -1.4 : -3.0, 0.9 * sq + 0.2], armR: [sq ? -1.4 : -3.0, -0.9 * sq - 0.2], face: f >= IMP ? "dizzy" : "shock" });
      const baseY = 2.22 * 0.55;
      R.b.forEach((b, i) => { const u = X.easeIn(sp(land(i) - 6, land(i))), h = BLK[i], py = baseY + i * 0.98, jx = [0.05, -0.12, 0.1, -0.06, 0.12, -0.1][i];
        place(b, [X.lerp(h[0], tp[0] + jx, u), X.lerp(h[1], py, u), X.lerp(h[2], tp[2], u)], [0, [0.1, -0.2, 0.15, -0.1, 0.25, -0.15][i] * u, 0]); });
      const fu = X.easeIn(sp(land(6) - 6, land(6))), tpy = baseY + 6 * 0.98; place(R.flag, [X.lerp(BLK[5][0] - 0.25, tp[0] - 0.1, fu), X.lerp(BLK[5][1] + 1.0, tpy - 0.35, fu), X.lerp(BLK[5][2], tp[2], fu)], [0, 0, 0.25 * fu]);
      parts = f >= land(5) ? 0 : 6 - [0, 1, 2, 3, 4, 5].filter((i) => f >= land(i)).length;
      if (f >= land(0) && f < land(5) + 4) shk = [land(0), 0.08, 20];
      pinned.push(T); skip.push(T);
      cam = { pos: [tp[0] + 1.2, 0.9, tp[2] + 5.4], look: [tp[0], 3.0, tp[2]], fov: 66 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 11); }
      break; }
    case 9: { // Pixi rolls in. PRO TIP
      mode = "PLAYING"; parts = 0; const tp = [BLK[0][0], 0, BLK[0][2] + 0.1], baseY = 2.22 * 0.55;
      T.pose({ pos: tp, yaw: 0.35, stretch: [1.25, 0.55], armL: [-1.4, 1.1], armR: [-1.4, -1.1], face: "dizzy" });
      R.b.forEach((b, i) => place(b, [tp[0] + [0.05, -0.12, 0.1, -0.06, 0.12, -0.1][i], baseY + i * 0.98, tp[2]], [0, [0.1, -0.2, 0.15, -0.1, 0.25, -0.15][i], 0])); place(R.flag, [tp[0] - 0.1, baseY + 6 * 0.98 - 0.35, tp[2]], [0, 0, 0.25]);
      const rk = X.smooth(sp(S(9), S(9) + 22)), px = X.lerp(4.5, tp[0] + 1.6, rk), pz = X.lerp(0.6, tp[2] + 0.9, rk);
      P.boardAt([px, 0, pz], Math.PI / 2 + 0.15, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: -0.5, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [tp[0] + 1.0, 2.6, tp[2] + 6.4], look: [tp[0] + 0.6, 2.8, tp[2]], fov: 62 };
      proTip(OV, X, f, wordF(4, "pro") - 2); skip.push(P);
      break; }
    case 10: { // Step 1: two blocks float side by side, one marked; Pixi presses PLAY: the bare one drops
      const a = S(10), pr = wordF(5, "loose") - 4, fall = X.easeIn(sp(pr + 4, pr + 14)); press(pr); mode = f >= pr ? "PLAYING" : "BUILD MODE"; parts = 0;
      place(R.demo[0], [POST[0] + 1.0, 1.6, POST[2] - 1.6], [0, -0.2, 0]); R.demo[0].userData.mark.visible = true;
      place(R.demo[1], [POST[0] + 2.3, X.lerp(1.6, 0, fall), POST[2] - 1.9], [0, -0.2 + 0.3 * fall, 0]);
      if (f >= pr + 14 && f < pr + 22) FXS.push({ kind: "puff", pos: [POST[0] + 2.3, 0.2, POST[2] - 1.9], size: 1.8, t: (f - pr - 14) / 8 });
      const reach = f >= pr - 8 && f < pr + 6;
      P.pose({ pos: [POST[0] + 0.75, 0, POST[2] + 0.5], yaw: -0.9, armR: [reach ? -1.5 : -0.3, -0.1], elbowR: 0.3, face: say("pixi", "deadpan") });
      cam = { pos: [POST[0] + 0.6, 2.7, POST[2] + 6.0], look: [POST[0] + 1.0, 1.8, POST[2] - 1.2], fov: 58 };
      break; }
    case 11: { // Step 2: the six blocks float again; Pixi draws a dotted box round them, flips ANCHOR: a mark pops on every block
      const a = S(11), sel = X.smooth(sp(a + 6, a + 34)), sw = wordF(6, "turn") + 4, marks = BLK.map((_, i) => f >= sw + 6 + i * 4);
      obby(0, marks); selBox = sel; parts = 6;
      R.lever.rotation.z = f >= sw ? -0.6 : 0.6; R.swOn.visible = f >= sw; R.swOff.visible = f < sw;
      const reach = f >= sw - 8 && f < sw + 6;
      P.pose({ pos: [POST[0] + 0.75, 0, POST[2] + 0.5], yaw: -0.7, armR: [reach ? -1.4 : -0.3, -0.1], armL: [f < a + 36 ? -2.4 : -0.3, 0.2 + 0.4 * Math.sin(f * 0.3) * (f < a + 36 ? 1 : 0)], elbowR: 0.3, face: say("pixi", "deadpan") });
      cam = { pos: [0.8, 3.1, 6.6], look: [0.3, 3.0, -4.5], fov: 64 };
      break; }
    case 12: { // Step 3: PLAY; nothing moves; Pixi hops up the staircase, shoulders one block (it stays), reaches the flag
      const a = S(12), pr = a + 6; press(pr); mode = f >= pr ? "PLAYING" : "BUILD MODE"; obby(0, true); R.swOn.visible = true; R.swOff.visible = false; R.lever.rotation.z = -0.6; parts = 6; partsCol = "#4dff6a";
      const route = [[POST[0] - 0.3, 0, POST[2] + 0.9], ...BLK.map((b) => [b[0], b[1] + 1.0, b[2]])], t0 = a + 16, per = 13;
      const k = Math.max(0, Math.min(route.length - 1.001, (f - t0) / per)), i = Math.floor(k), u = k - i, p0 = route[i], p1 = route[Math.min(route.length - 1, i + 1)];
      const pp = f < t0 ? route[0] : [X.lerp(p0[0], p1[0], u), X.lerp(p0[1], p1[1], u) + 0.9 * Math.sin(Math.PI * u), X.lerp(p0[2], p1[2], u)];
      const bump = i === 2 ? Math.sin(Math.PI * u) : 0;
      P.pose({ pos: pp, yaw: Math.PI + 0.1, armL: [-0.6 - bump, 0.6], armR: [-0.6, -0.6], legL: 0.5 * Math.sin(Math.PI * u), legR: -0.3 * Math.sin(Math.PI * u), face: say("pixi", "smug"), lean: 0.2 * bump });
      if (bump > 0.5 && bump < 0.7) FXS.push({ kind: "puff", pos: [BLK[3][0] + 0.4, BLK[3][1] + 0.5, BLK[3][2] + 0.5], size: 0.8, t: bump });
      cam = { pos: [pp[0] + 2.4, pp[1] + 2.2, pp[2] + 6.6], look: [pp[0] - 0.2, pp[1] + 1.2, pp[2] - 1.0], fov: 62 }; skip.push(P);
      break; }
    case 13: { // Recap; Pixi points
      obby(0, true); R.swOn.visible = true; R.swOff.visible = false; R.lever.rotation.z = -0.6; parts = 6; partsCol = "#4dff6a";
      const pt = X.smooth(sp(S(13) + 4, S(13) + 14)); P.boardAt([1.4, 0, 0.7], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [0.9, 0, 0.2], yaw: -0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      cam = { pos: [0.6, 1.5, 4.0], look: [0.6, 2.55, 0.2], fov: 56 };
      break; }
    case 14: { // Toast proud in front of the anchored obby; lifts a new big red block (no mark), sets it floating above his head, reaches for PLAY
      obby(0, true); R.swOn.visible = true; R.swOff.visible = false; R.lever.rotation.z = -0.6; parts = 6;
      const a = S(14), lift = X.smooth(sp(wordF(9, "this") - 6, wordF(9, "this") + 10)), go = X.smooth(sp(wordF(9, "float") - 4, wordF(9, "float") + 8));
      const tp = [TP[0] + 0.6, 0, TP[2] + 0.6];
      T.pose({ pos: tp, yaw: 0.45 - 0.9 * go, armL: [-0.3 - 2.6 * lift * (1 - go), 0.2], armR: [lift < 1 ? -0.3 - 2.6 * lift : go > 0 ? -1.6 : -2.9, -0.2], elbowL: 0.1, elbowR: 0.1, face: say("toast", "grin") });
      const hp = headPt(T, 0); R.big.position.set(hp.x - 0.15 * lift, X.lerp(0.0, hp.y + T.dims.HH + 0.55, lift), hp.z + X.lerp(0.9, -0.05, lift)); R.big.rotation.set(0, 0.45 * lift, 0);
      if (lift <= 0) R.big.position.set(tp[0] + 1.2, 0, tp[2] + 0.4);
      cam = { pos: [tp[0] + 1.6, 2.8, tp[2] + 6.4], look: [tp[0] + 0.7, 2.6, tp[2] - 1.0], fov: 62 };
      break; }
  }
  unclip([T, P], { gap: 0.15, skip, pinned });
  // HUD
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`PARTS STILL UP: ${parts}`, 92, 64, 1, partsCol || (parts === 0 ? "#ff6a5a" : "#ffe14a")));
  if (mode && showCounter) OV.push((g, w, h) => { const k = w / 1080; g.save(); g.font = F(38, k); const tw = g.measureText(mode).width + 44 * k; g.fillStyle = mode === "PLAYING" ? "rgba(31,154,58,0.9)" : "rgba(40,44,54,0.8)"; g.beginPath(); g.roundRect(28 * k, h - 120 * k, tw, 64 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(mode, 50 * k, h - 86 * k); g.restore(); });
  if (selBox > 0.01) { const pts = []; R.b.forEach((b) => [[-0.55, 0, 0.55], [0.55, 0, 0.55], [-0.55, 1.05, 0.55], [0.55, 1.05, -0.55]].forEach((o) => pts.push(b.position.clone().add(V().set(...o)))));
    OV.push((g, w, h) => { const ps = pts.map((p) => proj(p, w, h)).filter(Boolean); if (!ps.length) return; const x0 = Math.min(...ps.map((p) => p[0])) - 24, x1 = Math.max(...ps.map((p) => p[0])) + 24, y0 = Math.min(...ps.map((p) => p[1])) - 24, y1 = Math.max(...ps.map((p) => p[1])) + 24, k = w / 1080;
      const per = 2 * (x1 - x0 + y1 - y0); g.save(); g.strokeStyle = "#2f6bff"; g.lineWidth = 10 * k; g.setLineDash([28 * k, 18 * k]); g.lineDashOffset = -f * 2; g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.setLineDash([28 * k, 18 * k]); g.save(); g.globalAlpha = 1; g.restore();
      const len = per * selBox; g.setLineDash([Math.min(len, per), per]); g.lineDashOffset = 0; g.stroke(); g.setLineDash([]); g.restore(); }); }
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("ANCHOR", pop(wordF(8, "comment") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light: LIGHT, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
