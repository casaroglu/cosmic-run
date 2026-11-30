// Toast & Pixi · TIP 9 "He Never Trained" (Don't Be Toast) — built from scripts/TIPS-2_series.md (15 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, label, failScreen, proTip, stepCards, hook, commentAsk, timeChip } from "./common/tipsui.js";
import { flingMap, toastSlice, chick, meter, statChip, cashPop, BASE, BAR, BAR_Y, STAND, SPOT, COMMON_Z, RARE_Z } from "./common/fling.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["TRAIN ON THE", "PULL-UP BAR FIRST"], ["TAP WHEN THE", "METER IS HIGH"], ["PLACE ANIMALS", "IN YOUR BASE"]];
const GOLD = [0.6, 0, RARE_Z];
const LOOP_T = [0.9, 0, -7.0];                                            // Toast's spot in the loop picture (faces the camera)
const THROWCAM = { pos: [0.9, 5.0, -0.8], look: [-0.1, 0.3, -15.0], fov: 58 };

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  R.M = flingMap(E);
  // Toast's backpack (orange-blue) with two chick heads that can stick out of the top
  const T = R.T, { TH } = T.dims;
  R.bp = E.group(T.torso, [0, 0.08, -0.4]); E.box(0.62, 0.6, 0.34, E.mat("#2f6bff"), [0, 0, 0], { parent: R.bp }); E.box(0.64, 0.14, 0.36, E.mat("#ff8a1f"), [0, 0.5, 0], { parent: R.bp }); E.box(0.4, 0.22, 0.06, E.mat("#ff8a1f"), [0, 0.15, -0.19], { parent: R.bp });
  for (const s of [-1, 1]) E.box(0.08, 0.5, 0.06, E.mat("#23232e"), [s * 0.22, 0.1, 0.2], { parent: R.bp });
  R.heads = [0, 1].map((i) => { const c = chick(E); c.scale.setScalar(0.55); R.bp.add(c); c.position.set(i ? 0.14 : -0.14, 0.5, 0); c.rotation.y = Math.PI + (i ? -0.4 : 0.4); return c; });
  // slices: in-hand / flying, on head, big one under the dome
  R.sl = [0, 1, 2].map(() => toastSlice(E, 1)); R.head = toastSlice(E, 1); R.big = toastSlice(E, 1.75);
  R.cush = E.group(null, [0, -50, 0]); E.box(0.62, 0.1, 0.62, E.mat("#ffc21a", { emissive: "#5a3a00" }), [0, 0, 0], { parent: R.cush });
  R.carrot = R.M.carrotMesh();
  // chicks: two that Toast catches, five wanderers in COMMON, the crowned gold one in RARE, one for Toast's pen (shot 14)
  R.c = [chick(E), chick(E)]; R.w = [0, 1, 2, 3, 4].map(() => chick(E)); R.gold = chick(E, true); R.pen = chick(E);
  let s = 9; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  R.wander = R.w.map((_, i) => ({ c: [-4 + i * 2 + (rnd() - 0.5), COMMON_Z + (rnd() - 0.5) * 1.2], r: 0.4 + rnd() * 0.5, w: (rnd() < 0.5 ? -1 : 1) * (0.03 + rnd() * 0.03), ph: rnd() * 6 }));
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, M } = R;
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
  let cam, flash = 0, shk = null, light = "day", grade = null, caption = true, skip = [], pinned = [];
  // ---- reset ----
  [T, P].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -50, 0], 0, 0, 0, false);
  [...R.sl, R.head, R.big, R.cush, R.carrot, ...R.c, R.gold, R.pen].forEach((o) => { o.position.set(0, -50, 0); o.rotation.set(0, 0, 0); });
  R.c.forEach((o) => o.scale.setScalar(1)); R.sl.forEach((o) => o.scale.setScalar(1));
  R.bp.visible = true; R.heads.forEach((h) => (h.visible = false)); M.dome.position.y = 0.97; M.dome.scale.setScalar(1); M.tag4.visible = true; M.tag6.visible = false;
  const V = () => new THREE.Vector3();
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const handsMid = (rig) => handPt(rig, 0).add(handPt(rig, 1)).multiplyScalar(0.5);
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const at = (o, v, yaw = 0, rx = 0, rz = 0) => { o.position.copy(v); o.rotation.set(rx, yaw, rz, "YXZ"); };
  const arc = (a, b, h, u) => V().set(X.lerp(a[0] ?? a.x, b[0] ?? b.x, u), X.lerp(a[1] ?? a.y, b[1] ?? b.y, u) + 4 * h * u * (1 - u), X.lerp(a[2] ?? a.z, b[2] ?? b.z, u));
  const walk = (k, a = 0.45, s2 = 0.8, ph = 0) => ({ legL: Math.sin(f * s2 + ph) * a * k, legR: -Math.sin(f * s2 + ph) * a * k, armL: [-Math.sin(f * s2 + ph) * a * 0.8 * k, 0.1], armR: [Math.sin(f * s2 + ph) * a * 0.8 * k, 0.1] });
  const hop = (o, p, yaw, ph = 0, k = 1) => { o.position.set(p[0], p[1] + k * 0.18 * Math.abs(Math.sin(f * 0.35 + ph)), p[2]); o.rotation.set(0, yaw, 0); };
  const sliceOnHead = (tilt = 0) => { const hp = headPt(T, 0); R.head.position.set(hp.x, hp.y + T.dims.HH + 0.2, hp.z); R.head.rotation.set(0.05 + tilt, 0.35, -0.08); };
  const goldIdle = () => { R.gold.scale.setScalar(1.7); hop(R.gold, GOLD, 0.2, 0, 0.6); };
  const wanderers = (on = true) => R.w.forEach((o, i) => { if (!on) return; const W = R.wander[i], a = W.ph + f * W.w; o.position.set(W.c[0] + Math.cos(a) * W.r, 0.12 * Math.abs(Math.sin(f * 0.3 + i)), W.c[1] + Math.sin(a) * W.r); o.rotation.y = a + (W.w > 0 ? Math.PI : 0); });
  // hang on / pull up on a bar: k = 0 hanging, 1 chin over the bar
  const hang = (rig, bar, k, face, o = {}) => { const base = { pos: [bar[0], 0, bar[2]], yaw: 0, armL: [-3.0 + 0.5 * k, 0.12], armR: [-3.0 + 0.5 * k, -0.12], elbowL: 1.9 * k, elbowR: 1.9 * k, legL: 0.15, legR: -0.1, face, ...o };
    rig.pose(base); const hy = Math.max(handPt(rig, 0).y, handPt(rig, 1).y); rig.pose({ ...base, pos: [bar[0], BAR_Y - hy + 0.02, bar[2]] }); };
  let powT = null, powP = null, cash = 0, meterOn = null, pops = [], heads = 0, chipOn = n >= 2 && n <= 14 && n !== 7 && n !== 8;
  const loopPic = (face) => { T.pose({ pos: LOOP_T, yaw: 0.12, armL: [-0.5, 0.6], armR: [-0.5, -0.6], elbowL: 1.1, elbowR: 1.1, head: [0.06, 0, 0.04], face }); sliceOnHead(); goldIdle(); wanderers(); R.bp.visible = true;
    const hd = headPt(T, 0.35); cam = { pos: [hd.x + 0.25, hd.y + 1.4, hd.z + 2.55], look: [hd.x - 0.05, hd.y + 0.38, hd.z], fov: 52 }; pinned.push(T); };

  switch (n) {
    case 1: case 15: {
      loopPic(n === 1 ? say("toast", "scared") : "scared"); caption = false;
      if (n === 1) hook(OV, "HE NEVER", "TRAINED", f); else if (fs < 6) shk = [S(15), 0.12, 6];
      break; }
    case 2: { // WIDE: the map from the bases; Pixi hangs from her bar; Toast at the food stand lifting the dome
      const a = S(2), lift = X.smooth(sp(a + 20, a + 44)), pt = X.smooth(sp(segF(1) - 4, segF(1) + 6));
      hang(P, BAR.pink, 0.15 + 0.1 * Math.sin(f * 0.12), say("pixi", "deadpan"), { yaw: -0.5, armR: [X.lerp(-2.85, -1.2, pt), X.lerp(-0.12, -0.5, pt)], elbowR: X.lerp(1.9 * 0.2, 0.1, pt) });
      T.pose({ pos: [STAND[0] - 1.2, 0, STAND[2] - 0.15], yaw: 1.35, armL: [-1.3 - 0.9 * lift, 0.1], armR: [-1.3 - 0.9 * lift, -0.2], elbowL: 0.4, elbowR: 0.4, face: "grin" });
      M.dome.position.y = 0.97 + 0.7 * lift; R.sl[0].position.set(STAND[0] - 0.38, 1.0, STAND[2] + 0.02);
      goldIdle(); wanderers(); powT = 1;
      cam = { pos: [0.0, 6.6, 8.4], look: [0, 0.4, -9.0], fov: 64 };
      break; }
    case 3: { // CU: Toast, smug, holding the slice on its gold cushion
      T.pose({ pos: [SPOT[0], 0, SPOT[2] + 0.2], yaw: 0.2, armL: [-0.95, 0.25], armR: [-0.95, -0.25], elbowL: 0.55, elbowR: 0.55, head: [0.08, 0.15, 0.05], face: say("toast", "smug") });
      const hm = handsMid(T); R.cush.position.set(hm.x, hm.y + 0.02, hm.z + 0.05); R.cush.rotation.y = 0.2; R.sl[0].position.set(hm.x, hm.y + 0.1, hm.z + 0.05); R.sl[0].rotation.y = 0.5;
      M.dome.position.y = 1.67; goldIdle(); wanderers();
      const hp = headPt(T, 0.3); cam = { pos: [hp.x + 0.8, hp.y + 0.2, hp.z + 3.5], look: [hp.x + 0.15, hp.y - 0.2, hp.z], fov: 50 };
      break; }
    case 4: case 5: { // MED at the throw line: tap at the bottom of the meter, the slice flops one step; a chick eats it and goes into the backpack
      const a = S(n), i = n - 4, tap = a + 14, rel = tap + 6, land = rel + 12, eat0 = a + 44, eat1 = a + 54, grab = X.smooth(sp(eat1 + 2, eat1 + 16));
      const wind = n === 5 ? 1.6 : 1.0, sw = f < tap ? -0.6 - 0.9 * wind * X.smooth(sp(a + 2, tap)) : f < rel ? X.lerp(-0.6 - 0.9 * wind, -2.4, X.easeIn(sp(tap, rel))) : -2.0;
      const bend = Math.sin(Math.PI * grab);
      T.pose({ pos: SPOT, yaw: Math.PI, armR: [sw, -0.2], elbowR: 0.2, armL: [-0.3 - 1.0 * bend, 0.2], lean: 0.45 * bend, face: n === 5 ? say("toast", "angry") : "grin" });
      heads = i + (grab >= 1 ? 1 : 0);
      const landP = [SPOT[0] - 0.75, 0.05, SPOT[2] - 0.8];
      if (f < rel) at(R.sl[i], handPt(T, 1, 0.62, 0.15), 0.3); else if (f < land) at(R.sl[i], arc(handPt(T, 1, 0.62, 0.15), landP, 0.25, X.span(f, rel, land)), 0.3, 2.5 * X.span(f, rel, land));
      else if (f < eat1) { at(R.sl[i], V().set(...landP), 0.3); R.sl[i].scale.setScalar(f < eat0 ? 1 : Math.max(0.01, 1 - X.span(f, eat0, eat1))); }
      // the chick: wanders over from COMMON, eats, gets lifted into the backpack
      const ch = R.c[i], from = [-1.4 + i * 2.6, 0, COMMON_Z + 0.6], to = [landP[0] + 0.15 * (i ? -1 : 1), 0, landP[2] - 0.5], wk = X.smooth(sp(land - 6, eat0));
      if (grab < 1) { if (grab <= 0) hop(ch, [X.lerp(from[0], to[0], wk), 0, X.lerp(from[2], to[2], wk)], Math.atan2(to[0] - from[0], to[2] - from[2]) * (wk < 1 ? 1 : 0), i, wk > 0 && wk < 1 ? 1 : 0.2);
        else { const tgt = R.bp.localToWorld(V().set(0, 0.6, 0)); at(ch, arc(V().set(...to), tgt, 0.8, grab), Math.PI * grab); ch.scale.setScalar(1 - 0.45 * grab); } }
      meterOn = [T, f < tap ? 0.12 + 0.08 * Math.abs(Math.sin(f * 0.25)) : 0.06, f >= tap && f < tap + 8];
      wanderers(); goldIdle(); powT = 1; cash = 0;
      if (n === 5 && f >= eat1 + 16) cash = -1;   // flash
      cam = THROWCAM;
      break; }
    case 6: { // WIDE: third slice, aims at the gold chick, spins his arm three times, lets go: straight up
      const a = S(6), spin = sp(a + 4, a + 40), rel = a + 42;
      T.pose({ pos: SPOT, yaw: Math.PI, armR: f < rel ? [-1.2 - Math.PI * 2 * 3 * spin, -0.2] : [-3.0, -0.15], elbowR: 0.1, armL: [-1.5, 0.3], elbowL: 0.1, face: "grin", head: [-0.1, 0, 0] });
      if (f < rel) at(R.sl[2], handPt(T, 1, 0.62, 0.15), 0.3); else at(R.sl[2], V().set(SPOT[0] + 0.2, 2.6 + 0.4 * (f - rel), SPOT[2] - 0.1), 0.3, 0.4 * (f - rel));
      heads = 2; goldIdle(); wanderers(); powT = 1;
      cam = { pos: [1.3, 4.6, -0.6], look: [-0.3, 2.2, -16], fov: 58 };
      break; }
    case 7: { // CRASH: Toast looking straight up. Eyes pop
      const a = S(7), ep = X.spring(sp(a + 6, a + 18)), z = X.back(sp(a + 1, a + 8));
      T.pose({ pos: SPOT, yaw: Math.PI - 0.15, armR: [-0.3, -0.3], armL: [-0.3, 0.3], head: [-0.75, 0, 0], face: f >= a + 5 ? "shock" : "happy", eyePop: ep, headScale: 1 + 0.08 * ep });
      heads = 2; const hp = headPt(T, 0.1); cam = { pos: [hp.x - 0.4, hp.y + X.lerp(2.9, 2.3, z), hp.z - 1.4], look: [hp.x, hp.y + 0.1, hp.z], fov: 52 };
      if (f >= a + 5) shk = [a + 5, 0.05, 6]; skip.push(T);
      break; }
    case 8: { // the slice lands flat on his head; the chicks hop out of the backpack and walk off up the field. Fail screen
      const a = S(8), HIT = a + 12, fall = X.easeIn(sp(a, HIT));
      T.pose({ pos: SPOT, yaw: Math.PI - 0.15, stretch: f >= HIT ? [1.06, 0.94 + 0.06 * Math.min(1, (f - HIT) / 6)] : [1, 1], armL: [-0.2, 0.4], armR: [-0.2, -0.4], face: f >= IMP ? "dizzy" : f >= HIT ? "shock" : "scared", head: [f < HIT ? -0.5 : 0, 0, 0] });
      if (f < HIT) { const hp = headPt(T, 0); R.head.position.set(hp.x, X.lerp(6, hp.y + T.dims.HH + 0.2, fall), hp.z); R.head.rotation.set(0, 0.35, 0); } else sliceOnHead();
      const out = (k) => X.smooth(sp(HIT + 4 + k * 4, HIT + 14 + k * 4));
      heads = f < HIT + 4 ? 2 : 0;
      if (f >= HIT + 4) R.c.forEach((ch, i) => { const u = out(i), tgt = [SPOT[0] + (i ? 0.8 : -0.7), 0, SPOT[2] - 0.8], src = R.bp.localToWorld(V().set(0, 0.6, 0));
        if (u < 1) { at(ch, arc(src, tgt, 0.8, u), 0); ch.scale.setScalar(0.55 + 0.45 * u); } else { const wk = Math.min(1, (f - HIT - 18 - i * 4) / 40); hop(ch, [tgt[0] + (i ? 0.6 : -0.6) * wk, 0, tgt[2] - 3.2 * wk], Math.PI, i); } });
      wanderers(); goldIdle(); pinned.push(T); skip.push(T);
      cam = { pos: [SPOT[0] + 1.3, 2.3, SPOT[2] - 4.6], look: [SPOT[0] + 0.1, 1.35, SPOT[2]], fov: 56 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 9); }
      break; }
    case 9: { // Pixi drops off her bar and rolls in. PRO TIP
      const a = S(9), drop = X.easeIn(sp(a, a + 8)), rk = X.smooth(sp(a + 10, a + 34));
      T.pose({ pos: SPOT, yaw: Math.PI - 0.15, stretch: [1.06, 1.0], armL: [-0.2, 0.4], armR: [-0.2, -0.4], face: "sad" }); sliceOnHead(); pinned.push(T);
      if (f < a + 10) hang(P, BAR.pink, 0, "deadpan", { pos: [BAR.pink[0], -drop, BAR.pink[2]] });
      if (f < a + 10) { const y0 = P.root.position.y; P.pose({ pos: [BAR.pink[0], Math.max(0, y0 - 2.0 * drop), BAR.pink[2]], yaw: 0, armL: [-3.0, 0.12], armR: [-3.0, -0.12], face: "deadpan" }); }
      else { const px = X.lerp(BAR.pink[0], SPOT[0] + 1.25, rk), pz = X.lerp(BAR.pink[2], SPOT[2] - 0.3, rk);
        P.boardAt([px, 0, pz], 0.3, 0, 0, true); P.pose({ pos: [px, 0.2, pz], yaw: Math.PI - 0.5, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") }); }
      wanderers(); goldIdle();
      cam = { pos: [SPOT[0] + 0.7, 2.4, SPOT[2] - 4.4], look: [SPOT[0] + 0.7, 1.4, SPOT[2] - 0.2], fov: 60 };
      proTip(OV, X, f, wordF(4, "pro") - 2); skip.push(P);
      break; }
    case 10: { // Step 1: Pixi does pull-ups; her THROW POWER chip climbs 1 -> 5
      const a = S(10), reps = [a + 14, a + 32, a + 50, a + 68], k = reps.reduce((m, r) => Math.max(m, Math.sin(Math.PI * Math.max(0, Math.min(1, (f - r) / 16)))), 0);
      hang(P, BAR.pink, k, say("pixi", k > 0.5 ? "smug" : "deadpan"), { yaw: Math.PI / 2 });
      powP = 1 + reps.filter((r) => f >= r + 8).length;
      T.pose({ pos: [BAR.pink[0] + 1.0, 0, BAR.pink[2] + 1.3], yaw: -2.4, face: "happy", head: [-0.15, 0, 0] }); sliceOnHead();
      cam = { pos: [BAR.pink[0] + 3.4, 1.6, BAR.pink[2] - 4.8], look: [BAR.pink[0] + 0.2, 2.2, BAR.pink[2] - 0.3], fov: 62 };
      break; }
    case 11: { // Step 2: Pixi's meter; she taps in the green top; a plain carrot flies the whole field into RARE
      const a = S(11), tap = a + 30, rel = tap + 6, land = rel + 40;
      const sw = f < tap ? -0.6 - 0.9 * X.smooth(sp(a + 6, tap)) : f < rel ? X.lerp(-1.5, -2.6, X.easeIn(sp(tap, rel))) : -2.2;
      P.pose({ pos: SPOT, yaw: Math.PI, armR: [sw, -0.2], elbowR: 0.2, armL: [-0.3, 0.2], face: say("pixi", "deadpan") });
      const tgt = [GOLD[0] - 0.6, 0.05, GOLD[2] + 0.9];
      if (f < rel) at(R.carrot, handPt(P, 1, 0.62, 0.15), 0, 0.6); else if (f < land) at(R.carrot, arc(handPt(P, 1, 0.62, 0.15), tgt, 7.5, X.span(f, rel, land)), 0, 0.6 + 0.4 * (f - rel)); else at(R.carrot, V().set(...tgt), 0, 1.5);
      if (f >= land && f < land + 8) FXS.push({ kind: "puff", pos: tgt, size: 1.6, t: (f - land) / 8 });
      meterOn = [P, f < tap ? 0.55 + 0.45 * Math.abs(Math.sin((f - a) * 0.11)) : 0.93, f >= tap && f < tap + 8]; powP = 5;
      goldIdle(); if (f >= land + 6) { R.gold.rotation.y = Math.atan2(tgt[0] - GOLD[0], tgt[2] - GOLD[2]); } wanderers();
      T.pose({ pos: [SPOT[0] + 1.7, 0, SPOT[2] - 0.7], yaw: Math.PI + 0.4, face: "shock", head: [f >= land ? -0.1 : 0, 0, 0] }); sliceOnHead();
      cam = THROWCAM;
      break; }
    case 12: { // Step 3: the gold chick follows the carrot's line home; Pixi lifts it into her pen; +$ pops twice
      const a = S(12), wk = X.smooth(sp(a, a + 54)), lift = X.smooth(sp(a + 58, a + 74)), pen = M.pen.pink.spot;
      const pp = [BASE.pink[0] + 0.4, 0, BASE.pink[2] - 1.8];
      P.boardAt([0, -50, 0], 0, 0, 0, false);
      const reach = Math.sin(Math.PI * lift);
      P.pose({ pos: pp, yaw: Math.PI * 0.85 - Math.PI * 0.85 * X.smooth(sp(a + 50, a + 58)), armL: [-0.4 - 1.0 * reach, 0.2], armR: [-0.4 - 1.0 * reach, -0.2], lean: 0.35 * reach, face: say("pixi", "deadpan") });
      R.gold.scale.setScalar(1.0);
      if (lift <= 0) { const from = [pp[0] - 0.6, 0, pp[2] - 6.5], to = [pp[0] - 0.1, 0, pp[2] - 0.9]; hop(R.gold, [X.lerp(from[0], to[0], wk), 0, X.lerp(from[2], to[2], wk)], 0, 0, wk < 1 ? 1 : 0.2); }
      else at(R.gold, arc(V().set(pp[0] - 0.1, 0, pp[2] - 0.9), V().set(...pen), 1.0, lift), Math.PI * lift);
      if (lift >= 1) { hop(R.gold, pen, Math.PI + 0.3, 0, 0.3); const p1 = a + 80, p2 = a + 104; pops = [[pen, f - p1], [pen, f - p2]]; cash = f >= p2 ? 10 : f >= p1 ? 5 : 0; }
      powP = 5; wanderers();
      cam = { pos: [5.4, 2.9, -4.6], look: [1.6, 0.8, -1.1], fov: 56 };
      skip.push(P);
      break; }
    case 13: { // Recap: Pixi points
      const pt = X.smooth(sp(S(13) + 4, S(13) + 14)); cash = 10;
      P.boardAt([BASE.pink[0] - 0.4, 0, BASE.pink[2] - 1.6], Math.PI / 2, 0, 0, true);
      P.pose({ pos: [BASE.pink[0] - 0.9, 0, BASE.pink[2] - 2.2], yaw: Math.PI - 0.2, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      hop(R.gold, M.pen.pink.spot, Math.PI + 0.3, 0, 0.3); R.gold.scale.setScalar(1.0);
      cam = { pos: [BASE.pink[0] - 1.4, 1.5, BASE.pink[2] - 5.4], look: [BASE.pink[0] - 1.2, 2.55, BASE.pink[2] - 2.2], fov: 56 };
      break; }
    case 14: { // Toast on his bar (THROW POWER 5), one chick in his pen popping +$; counts; sees the bigger toast under the dome; drops off the bar
      const a = S(14), see = wordF(9, "ooh"), drop = X.easeIn(sp(see + 14, see + 22)), pen = M.pen.blue.spot;
      M.tag4.visible = false; M.tag6.visible = true; M.dome.scale.setScalar(1.7); R.big.position.set(STAND[0] - 0.38, 1.0, STAND[2] + 0.02); R.big.rotation.y = 0.2;
      hop(R.pen, pen, Math.PI - 0.4, 0, 0.3); pops = [[pen, f - (a + 12)], [pen, f - (a + 52)]]; cash = f >= a + 12 ? 1 : 0;
      const cnt = Math.max(0, Math.min(3, Math.floor((f - segF(9)) / 14)));
      if (f < see + 14) hang(T, BAR.blue, 0.3, say("toast", f >= see ? "grin" : "happy"), { yaw: -2.6, armL: f < see ? [-0.6, 0.5] : [-3.0 + 0.15, 0.12], elbowL: f < see ? 1.4 + 0.25 * cnt : 0.57, head: [0, f >= see ? -0.7 : 0, 0] });
      else { T.pose({ pos: [BAR.blue[0], 0, BAR.blue[2]], yaw: -2.2, stretch: [1 + 0.08 * (1 - drop), 1 - 0.08 * (1 - drop)], armL: [-0.4, 0.3], armR: [-1.5, -0.3], face: "grin", head: [0, -0.6, 0] });
        const y0 = T.root.position.y; if (drop < 1) T.root.position.y = (1 - drop) * 0.7 + y0 * 0; }
      powT = 5; wanderers(); goldIdle();
      const pan = X.smooth(sp(see - 4, see + 12)); cam = { pos: [X.lerp(-6.0, -2.6, pan), X.lerp(2.8, 2.8, pan), X.lerp(-1.6, -6.0, pan)], look: [X.lerp(-3.6, -0.3, pan), X.lerp(1.9, 1.1, pan), X.lerp(0.0, -1.75, pan)], fov: 58 }; pinned.push(T);
      break; }
  }
  R.heads.forEach((h, i) => (h.visible = i < heads));
  unclip([T, P], { gap: 0.15, skip, pinned });
  // HUD
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`CASH/SEC: ${Math.max(0, cash)}`, 92, 64, 1, cash > 0 ? "#4dff6a" : cash < 0 ? (Math.floor(f / 4) % 2 ? "#ff6a5a" : "#ffffff") : "#ffe14a"));
  const chipAt = (rig, v) => { if (v == null || !rig.root.visible) return; const hp = headPt(rig, 1.3); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; statChip(`THROW POWER: ${v}`, Math.min(860, Math.max(220, p[0] / k)), Math.max(190, p[1] / k), 1, rig === T ? "#ff8a1f" : "#9b4dff")(g, w); }); };
  if (n !== 1 && n !== 15 && !(n === FAIL && f >= IMP)) { chipAt(T, powT); chipAt(P, powP); }
  if (meterOn) { const [rig, v, tapped] = meterOn, hp = headPt(rig, -0.6); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; meter(Math.min(980, p[0] / k + 210), p[1] / k, v, 1, tapped)(g, w); }); }
  pops.forEach(([pp, d]) => { const v = V().set(pp[0], pp[1] + 1.0, pp[2]); OV.push((g, w, h) => { const p = proj(v, w, h); if (!p) return; const k = w / 1080; cashPop(p[0] / k, p[1] / k, d / 24)(g, w); }); });
  if (chipOn && !(n === FAIL && f >= IMP)) OV.push(timeChip(1));
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("THROW", pop(wordF(8, "comment") - 2, 8)));
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
