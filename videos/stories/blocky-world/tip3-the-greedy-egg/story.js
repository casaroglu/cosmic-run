// Toast & Pixi · TIP 3 "The Greedy Egg" (Don't Be Toast) — built from scripts/TIPS-1_series.md (15 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, label, chip, nameTag, failScreen, proTip, stepCards, timeChip, hook, commentAsk } from "./common/tipsui.js";
import { yolkMap, BASES, GOLD, COMMON, NAMES, speedChip, cashPop } from "./common/yolk.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 15, FAIL = 8;
const CARDS = [["SPEED", "UPGRADES FIRST"], ["PLAN THE WAY", "HOME FIRST"], ["CLOSE EGG KEPT >", "GREAT EGG LOST"]];
const PILE = [-0.7, 0, -8.6];
const LOWCAM = { pos: [1.0, 1.25, -3.7], look: [-0.55, 1.85, -8.8], fov: 52 };   // shot 1 == 15 == fail frame of 8

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  R.M = yolkMap(E);
  R.pl = { red: solid(R.M.player(BASES.red.col, 0, 1)), green: solid(R.M.player(BASES.green.col, 1, 2)), purple: solid(R.M.player(BASES.purple.col, 2, 3)) };
  R.carry = R.M.egg("gold", 1.0);               // the gold egg in someone's hands
  R.white = R.M.egg("white", 0.45);             // Pixi's white egg
  R.shell = R.M.shell("white", 0.45); R.chick = R.M.chick(false);
  R.route = R.M.route("#ff3b3b", [[BASES.blue.pos[0] + 1.0, 0, 0.2], [2.4, 0, -4.5], [2.2, 0, -7.5], [-2.2, 0, -10.5], [-2.0, 0, -13], [2.2, 0, -15.5], [1.4, 0, -18.5], [0, 0, -20.3]], 70);
  const pk = BASES.pink.pos;
  R.green = R.M.route("#2fdc4a", [[pk[0] - 0.3, 0, pk[2] - 1.3], [1.2, 0, -2.0], [COMMON[0] + 0.6, 0, COMMON[2] + 0.2], [-0.2, 0, -2.6], [0.6, 0, -1.4], [pk[0] - 0.8, 0, pk[2] - 1.1]], 34);
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, M } = R, PL = R.pl;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const IMP = S(FAIL) + 24; const f = f0 > IMP && f0 <= IMP + 4 ? IMP : f0;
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
  [T, P, PL.red, PL.green, PL.purple].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -50, 0], 0, 0, 0, false);
  T.torso.scale.set(1, 1, 1);
  [R.carry, R.white, R.shell, R.chick].forEach((o) => { o.position.set(0, -50, 0); o.rotation.set(0, 0, 0); });
  M.gold.visible = true; R.route.set(0); R.green.set(0); M.trailAt([]); M.runBelt("blue", 0); M.runBelt("pink", 0);
  const hand = (rig, side = 1, off = [0, -0.55, 0.05]) => { rig.root.updateMatrixWorld(true); const v = new THREE.Vector3(); rig.elbows[side].localToWorld(v.set(...off)); return v; };
  const handsMid = (rig, off = [0, -0.55, 0.1]) => { const a = hand(rig, 0, off), b = hand(rig, 1, off); return a.add(b).multiplyScalar(0.5); };
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = new THREE.Vector3(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const P2 = (v) => { const q = v.clone().project(E.camera); return [((q.x + 1) / 2) * 1080, ((1 - q.y) / 2) * 1920]; };
  let lost = 0, tSpeed = null, pSpeed = null, tags = [], time = n >= 2 && n <= 14 && n !== 7 && n !== FAIL;
  const egg = (pos, s = 1, rot = [0, 0, 0]) => { R.carry.position.set(pos.x ?? pos[0], (pos.y ?? pos[1]) - 0.62 * s, pos.z ?? pos[2]); R.carry.scale.setScalar(s); R.carry.rotation.set(...rot); };
  const walk = (k, amp = 0.45, sp2 = 0.8) => ({ legL: Math.sin(f * sp2) * amp * k, legR: -Math.sin(f * sp2) * amp * k });
  // the pile (shot 1 / fail / 15): flat Toast under three players; the top one holds the gold egg up
  const pile = (face, o = {}) => {
    T.pose({ pos: [PILE[0], 0.2, PILE[2]], pitch: Math.PI / 2, yaw: 0.35, armR: [-2.0, 1.3], elbowR: 0.2, armL: [-0.3, 0.6], legL: 0.1, legR: -0.1, face, head: [-1.45, 0.15, 0] }); T.root.scale.z = 0.6;
    PL.red.pose({ pos: [PILE[0] - 0.15, 0.55, PILE[2] - 0.4], pitch: Math.PI / 2 - 0.1, yaw: -1.2, armL: [-2.6, 0.4], armR: [-2.4, 0.4], legL: 0.3, face: "grin" });
    PL.green.pose({ pos: [PILE[0] + 0.55, 1.05, PILE[2] - 0.6], pitch: Math.PI / 2 - 0.25, yaw: 1.4, armL: [-2.8, 0.2], armR: [-2.0, 0.6], legR: 0.4, face: "happy" });
    PL.purple.pose({ pos: [PILE[0] + 0.1, 1.35, PILE[2] - 0.6], yaw: 0.55, legL: -1.3, legR: -1.3, kneeL: 1.3, kneeR: 1.3, armL: [-2.95, 0.15], armR: [-2.95, -0.05], elbowL: 0.1, elbowR: 0.1, face: "grin", ...o });
    const hm = handsMid(PL.purple, [0, -0.5, 0]); egg([hm.x, hm.y + 0.55, hm.z], 0.95);
    M.gold.visible = false; pinned.push(T, PL.red, PL.green, PL.purple); skip.push(T, PL.red, PL.green, PL.purple); };
  const toastSpd = (v) => (tSpeed = v);
  switch (n) {
    case 1: case 15: {
      pile(n === 1 ? say("toast", "scared") : "scared");
      // opening / loop picture: close on Toast's face under the pile
      T.root.updateMatrixWorld(true); const hc = T.head.localToWorld(new THREE.Vector3(0, T.dims.HH / 2, 0)), fd = new THREE.Vector3(); T.head.getWorldDirection(fd); fd.y = Math.max(0.04, fd.y) * 0.5; fd.normalize();
      cam = { pos: [hc.x + fd.x * 3.8 + 0.2, hc.y + fd.y * 3.8 + 0.2, hc.z + fd.z * 3.8], look: [hc.x, hc.y + 0.5, hc.z], fov: 50 };
      caption = false; if (n === 1) hook(OV, "GREEDY =", "TOASTED", f);
      else { caption = false; lost = 3; if (fs < 6) shk = [S(15), 0.12, 6]; }
      lost = n === 15 ? 3 : 0;
      break; }
    case 2: { // TOP: the whole map, red dotted line to the gold egg; Pixi at her nest sets down a white egg
      const a = S(2); R.route.set(X.smooth(sp(a + 4, a + 40)));
      const np = M.base.pink.nestPos, down = X.smooth(sp(segF(1) - 4, segF(1) + 14));
      P.pose({ pos: [np[0] + 0.15, 0.14, np[2] + 0.75], yaw: Math.PI + 0.2, lean: 0.5 * down, armL: [-1.2 - 0.3 * down, 0.15], armR: [-1.2 - 0.3 * down, -0.15], elbowL: 0.3, elbowR: 0.3, face: say("pixi", "deadpan") });
      if (down < 1) { const hm = handsMid(P); R.white.position.set(hm.x, hm.y - 0.25, hm.z); } else R.white.position.set(np[0], np[1], np[2]);
      T.pose({ pos: [BASES.blue.pos[0] + 0.4, 0.14, BASES.blue.pos[2] - 0.2], yaw: Math.PI - 0.2, head: [-0.3, 0, 0], face: "happy" }); toastSpd(1);
      PL.red.pose({ pos: M.base.red.gate, yaw: -1.4, face: "happy" }); PL.green.pose({ pos: M.base.green.gate, yaw: 1.4, face: "happy" }); PL.purple.pose({ pos: M.base.purple.gate, yaw: -1.4, face: "happy" });
      const k = Math.min(1, fs / 90); cam = { pos: [0.3, X.lerp(17, 16, k), X.lerp(9.0, 8.4, k)], look: [0.1, 0, X.lerp(-8.8, -9.2, k)], fov: 60 };
      break; }
    case 3: { // CU: Toast, smug, pointing up the field
      const pt = X.smooth(sp(S(3) + 2, S(3) + 12));
      T.pose({ pos: [0.6, 0, -2.6], yaw: 0.35, armR: [X.lerp(0, -2.4, pt), X.lerp(0.1, -0.35, pt)], elbowR: 0.05, armL: [0.05, 0.12], head: [-0.12, 0, 0.06], face: say("toast", "smug") }); toastSpd(1);
      const hp = headPt(T, 0.42); cam = { pos: [hp.x + 0.5, hp.y + 0.25, hp.z + 3.2], look: [hp.x - 0.05, hp.y - 0.45, hp.z - 1], fov: 50 };
      break; }
    case 4: { // MED: Toast waddles hugging the gold egg; the red player strolls beside him and lifts it out of his arms
      const a = S(4), wk = sp(a, Eo(4)), lift = X.smooth(sp(a + 34, a + 52));
      const tp = [0.4, 0, X.lerp(-9.5, -8.6, wk)];
      T.pose({ pos: tp, yaw: 0.05, roll: 0.12 * Math.sin(f * 0.35), armL: [-1.25, 0.2], armR: [-1.25, 0.2], elbowL: X.lerp(1.2, 0.5, lift), elbowR: X.lerp(1.2, 0.5, lift), legL: Math.sin(f * 0.35) * 0.25, legR: -Math.sin(f * 0.35) * 0.25, lean: -0.08, face: lift > 0.4 ? "shock" : "happy" }); toastSpd(1);
      const rp = [X.lerp(1.6, 1.75, wk), 0, X.lerp(-10.6, -8.9, wk) + 0.6 * lift];
      PL.red.pose({ pos: [rp[0] + 0.7 * lift, 0, rp[2]], yaw: X.lerp(0.1, -0.9, X.smooth(sp(a + 24, a + 34))) + 0.9 * lift, armL: [X.lerp(0, -2.3, X.smooth(sp(a + 28, a + 40))), 0.1], armR: [X.lerp(0, -2.3, X.smooth(sp(a + 28, a + 40))), -0.1], ...walk(1, 0.35, 0.5), face: "happy" });
      const own = handsMid(T, [0, -0.45, 0.35]), red = handsMid(PL.red, [0, -0.5, 0.0]);
      egg(lift < 0.5 ? [own.x, own.y + 0.1, own.z + 0.25] : [red.x, red.y + 0.5, red.z], 0.8);
      if (f >= a + 46) lost = 1; M.gold.visible = false;
      tags.push(["red", PL.red]);
      cam = { pos: [1.4, 2.2, tp[2] + 5.6], look: [0.8, 1.2, tp[2] - 0.5], fov: 50 };
      break; }
    case 5: { // Again: he holds it over his head; green and purple pass it between them over him like a ball
      lost = 1; const a = S(5), hit = segF(3), up = X.smooth(sp(a, a + 6));
      const tp = [0.4, 0, -8.8];
      const ball = f >= a + 10; const passes = Math.max(0, (f - a - 10) / 16);
      T.pose({ pos: tp, yaw: 0.05, armL: [ball ? X.lerp(-2.9, -2.2, Math.abs(Math.sin(passes * Math.PI))) : -2.9, 0.15], armR: [-2.9, 0.15], elbowL: 0.1, elbowR: 0.1, head: [-0.45, 0.2 * Math.sin(passes * Math.PI), 0], face: f >= hit - 2 ? say("toast", "angry") : "happy", legL: 0.05 }); toastSpd(1);
      const gp = [-0.9, 0, -8.9], pp = [1.7, 0, -8.9];
      PL.green.pose({ pos: gp, yaw: 1.4, armL: [-2.6, 0.2], armR: [-2.6, -0.2], elbowL: 0.2, elbowR: 0.2, face: "grin" });
      PL.purple.pose({ pos: pp, yaw: -1.4, armL: [-2.6, 0.2], armR: [-2.6, -0.2], elbowL: 0.2, elbowR: 0.2, face: "grin" });
      if (!ball) { const hm = handsMid(T, [0, -0.45, 0]); egg([hm.x, hm.y + 0.55, hm.z], 0.8); }
      else { const i = Math.floor(passes), k = passes - i, A = i % 2 === 0 ? handsMid(T) : (i % 2 ? handsMid(PL.purple) : handsMid(PL.green)), from = i === 0 ? handsMid(T, [0, -0.45, 0]) : (i % 2 ? handsMid(PL.green) : handsMid(PL.purple)), to = i % 2 ? handsMid(PL.purple) : handsMid(PL.green);
        const p = from.clone().lerp(to, k); p.y += 1.3 * Math.sin(Math.PI * k) + 0.45; egg(p, 0.8, [0, 0, k * 6]); }
      if (f >= a + 12) lost = 2; M.gold.visible = false;
      tags.push(["green", PL.green], ["purple", PL.purple]);
      cam = { pos: [0.4, 2.5, -3.2], look: [0.4, 1.9, -9.0], fov: 52 };
      break; }
    case 6: { // WIDE: third egg under his hoodie (a bulge twice his width); he tiptoes; all three turn their heads together
      lost = 2; const a = S(6), turn = X.smooth(sp(a + 38, a + 46));
      const tp = [0.4, 0.08 + 0.04 * Math.abs(Math.sin(f * 0.3)), X.lerp(-10.5, -9.6, sp(a, Eo(6)))];
      T.pose({ pos: tp, yaw: 0.1, armL: [-0.4, 0.9], armR: [-0.4, 0.9], elbowL: 1.2, elbowR: 1.2, legL: Math.sin(f * 0.3) * 0.2, legR: -Math.sin(f * 0.3) * 0.2, head: [0, 0.35 * Math.sin(f * 0.12), 0], face: "smug" }); T.torso.scale.set(2.0, 1.05, 2.0); toastSpd(1);
      const H3 = [["red", [1.9, 0, -7.6], -0.9], ["green", [-1.5, 0, -11.8], 0.9], ["purple", [2.0, 0, -12.9], -0.4]];
      for (const [k, pos, y0] of H3) { const r = PL[k], to = Math.atan2(tp[0] - pos[0], tp[2] - pos[2]); r.pose({ pos, yaw: y0, head: [0, X.lerp(0, to - y0, turn), 0], face: turn > 0.5 ? "angry" : "happy" }); }
      M.gold.visible = false;
      cam = { pos: [0.5, 4.6, -2.4], look: [0.3, 0.9, -10.4], fov: 56 };
      break; }
    case 7: { // CRASH: mid-tiptoe, eyes pop
      lost = 2; const z = X.back(sp(S(7) + 2, S(7) + 9)), ep = X.spring(sp(S(7) + 6, S(7) + 18));
      const tp = [0.4, 0.1, -9.6];
      T.pose({ pos: tp, yaw: 0.1, armL: [-0.4, 0.9], armR: [-0.4, 0.9], elbowL: 1.2, elbowR: 1.2, legL: 0.2, legR: -0.2, face: f >= S(7) + 4 ? "shock" : "smug", eyePop: ep, headScale: 1 + 0.1 * ep }); T.torso.scale.set(2.0, 1.05, 2.0); toastSpd(1);
      M.gold.visible = false;
      const hp = headPt(T, 0.45); cam = { pos: [X.lerp(1.6, hp.x + 0.2, z), X.lerp(2.6, hp.y, z), X.lerp(-4.6, hp.z + 3.6, z)], look: [hp.x, X.lerp(1.5, hp.y - 0.1, z), hp.z], fov: X.lerp(52, 46, z) };
      if (f >= S(7) + 5) shk = [S(7) + 5, 0.05, 6];
      break; }
    case 8: { // LOW: all three jump on him; the gold egg squeezes out of the pile into the top player's hand. Fail
      lost = 2; const a = S(8), LAND = a + 14;
      if (f < LAND) { const k = X.smooth(sp(a, LAND));
        T.pose({ pos: [PILE[0], 0, PILE[2]], yaw: 0.35, armL: [-0.4, 0.9], armR: [-0.4, 0.9], face: "scared" }); T.torso.scale.set(2.0, 1.05, 2.0);
        const jumps = [["red", [1.9, 0, -7.6], [PILE[0] - 0.15, 0.55, PILE[2] - 0.4]], ["green", [-1.5, 0, -11.8], [PILE[0] + 0.55, 1.05, PILE[2] - 0.6]], ["purple", [2.0, 0, -12.9], [PILE[0] + 0.1, 1.35, PILE[2] - 0.6]]];
        jumps.forEach(([kk, p0, p1], i) => { const kj = X.smooth(sp(a + i * 2, LAND)); PL[kk].pose({ pos: [X.lerp(p0[0], p1[0], kj), X.lerp(p0[1], p1[1], kj) + 2.2 * Math.sin(Math.PI * kj), X.lerp(p0[2], p1[2], kj)], yaw: Math.atan2(PILE[0] - p0[0], PILE[2] - p0[2]), armL: [-2.8, 0.4], armR: [-2.8, 0.4], legL: -0.6, legR: 0.4, face: "grin" }); });
        skip.push(T, PL.red, PL.green, PL.purple); M.gold.visible = false; R.carry.position.set(0, -50, 0);
      } else { pile(f >= IMP ? "dizzy" : "shock"); lost = 3;
        const sq = X.smooth(sp(LAND, LAND + 10)); const hm = handsMid(PL.purple, [0, -0.5, 0]); const from = new THREE.Vector3(PILE[0], 0.6, PILE[2]); const p = from.lerp(new THREE.Vector3(hm.x, hm.y + 0.55, hm.z), sq); egg(p, X.lerp(0.6, 0.95, sq));
        if (f >= LAND && f < LAND + 6) FXS.push({ kind: "puff", pos: [PILE[0], 0.6, PILE[2] + 0.8], size: 1.6, t: (f - LAND) / 6 }); }
      const ci = 1 - X.smooth(sp(a, LAND)); cam = { pos: [LOWCAM.pos[0] + 0.3 * ci, LOWCAM.pos[1] + 0.6 * ci, LOWCAM.pos[2] + 1.0 * ci], look: [...LOWCAM.look], fov: 52 + 4 * ci };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 3); }
      break; }
    case 9: { // MED: Pixi rolls in beside the pile. PRO TIP + AT THE TIME OF THIS VIDEO
      lost = 3; pile("dizzy");
      const a = S(9), rk = X.smooth(sp(a, a + 22)), px = X.lerp(3.4, 0.9, rk), pz = X.lerp(-5.6, -7.4, rk);
      P.boardAt([px, 0, pz], -Math.PI / 2 + 0.5, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: -0.45, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [1.5, 1.9, -3.4], look: [0.0, 1.4, -8.4], fov: 52 };
      proTip(OV, X, f, wordF(4, "pro") - 2);
      skip.push(P);
      break; }
    case 10: { // Step 1: Pixi runs on her treadmill; SPEED 1 -> 5; a pink trail appears behind her
      lost = 3; const a = S(10), tm = M.tread.pink.top, ticks = [a + 10, a + 22, a + 34, a + 46], v = 1 + ticks.filter((x) => f >= x).length;
      M.runBelt("pink", f, 1 + v);
      const run = Math.sin(f * (0.5 + v * 0.12));
      P.pose({ pos: [tm[0], tm[1], tm[2]], yaw: 0, lean: 0.15, armL: [run * 0.9, 0.1], armR: [-run * 0.9, 0.1], elbowL: 1.2, elbowR: 1.2, legL: run * 0.8, legR: -run * 0.8, kneeL: 0.6, kneeR: 0.6, face: say("pixi", "grin") });
      if (v >= 4) { const nt = Math.min(14, (f - ticks[2]) * 0.5 | 0), pts = []; for (let i = 0; i < nt; i++) pts.push([tm[0] + 0.12 * Math.sin(i + f * 0.3), 0.55 + 0.35 * Math.sin(i * 0.7), tm[2] - 0.6 - i * 0.32, 1 - i / 18]); M.trailAt(pts); }
      pSpeed = [v, P, ticks.find((x) => f >= x && f < x + 6)];
      cam = { pos: [tm[0] - 1.8, 2.0, tm[2] + 3.9], look: [tm[0] - 0.1, 1.3, tm[2] - 0.6], fov: 50 };
      break; }
    case 11: { // Step 2 TOP: a short green dotted route from the pink base to the white eggs and back; the red line fades
      lost = 3; const a = S(11); R.route.set(1, 1 - X.smooth(sp(a + 30, a + 60))); R.green.set(X.smooth(sp(a + 4, a + 44)));
      P.pose({ pos: [BASES.pink.pos[0] - 0.2, 0.14, BASES.pink.pos[2] + 0.2], yaw: Math.PI, head: [-0.3, 0, 0], face: "deadpan" });
      T.pose({ pos: [BASES.blue.pos[0] + 0.4, 0.14, BASES.blue.pos[2] - 0.2], yaw: Math.PI - 0.2, face: "happy" });
      const k = X.smooth(sp(a, a + 50)); cam = { pos: [0.6, X.lerp(16, 9.0, k), X.lerp(8.4, 5.6, k)], look: [0.5, 0, X.lerp(-9.2, -2.6, k)], fov: 60 };
      break; }
    case 12: { // Step 3: Pixi's white egg cracks in the nest: a yellow cube chick, +$ pops twice
      lost = 3; const a = S(12), np = M.base.pink.nestPos, crack = a + 26, sh = X.back(sp(crack, crack + 8));
      if (f < crack) { R.white.position.set(np[0], np[1], np[2]); R.white.rotation.z = f > crack - 12 ? 0.12 * Math.sin(f * 2.2) : 0; }
      else { R.shell.position.set(np[0], np[1], np[2]); R.shell.userData.hi.position.set(-0.5 * sh, 0.62 + 0.5 * sh, 0); R.shell.userData.hi.rotation.z = 1.2 * sh; R.chick.position.set(np[0], np[1] + 0.32 * sh, np[2]); R.chick.scale.setScalar(0.8 * sh + 0.01); R.chick.rotation.y = -0.4 + 0.1 * Math.sin(f * 0.3); }
      P.pose({ pos: [np[0] - 1.0, 0.14, np[2] + 0.2], yaw: 0.9, armL: [-0.3, 0.2], armR: [-1.2, -0.3], elbowR: 0.4, face: say("pixi", "smug") });
      cam = { pos: [np[0] + 1.6, 1.9, np[2] + 3.6], look: [np[0] - 0.1, 0.9, np[2]], fov: 46 };
      if (f >= crack) { const hp = new THREE.Vector3(np[0], np[1] + 1.0, np[2]); const c1 = crack + 14, c2 = crack + 44; OV.push((g, w, h) => { const p = P2(hp); cashPop(p[0], p[1], (f - c1) / 26)(g, w); cashPop(p[0] + 40, p[1], (f - c2) / 26)(g, w); }); }
      break; }
    case 13: { // Recap
      lost = 3; const np = M.base.pink.nestPos; R.shell.position.set(np[0], np[1], np[2]); R.shell.userData.hi.position.set(-0.5, 1.12, 0); R.shell.userData.hi.rotation.z = 1.2; R.chick.position.set(np[0], np[1] + 0.32, np[2]); R.chick.scale.setScalar(0.8);
      const pt = X.smooth(sp(S(13) + 4, S(13) + 14));
      P.pose({ pos: [np[0] - 0.9, 0.14, np[2] + 0.6], yaw: 0.25, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      cam = { pos: [np[0] - 0.3, 1.4, np[2] + 4.4], look: [np[0] - 0.3, 1.85, np[2]], fov: 50 };
      break; }
    case 14: { // Toast on his treadmill, SPEED 5, counting on his fingers; far behind him the gold egg glints; his head turns to it
      lost = 3; const a = S(14), tm = M.tread.blue.top, turn = X.smooth(sp(wordF(9, "or") - 4, wordF(9, "or") + 8)); M.runBelt("blue", f, 6);
      const run = Math.sin(f * 1.1), cnt = Math.min(3, Math.floor((f - a) / 20));
      T.pose({ pos: [tm[0], tm[1], tm[2]], yaw: 0, armL: [-1.3, 0.3], elbowL: 1.0, armR: [-1.1 + 0.15 * Math.sin(f * 0.6), -0.2], elbowR: 1.2, legL: run * 0.6, legR: -run * 0.6, kneeL: 0.5, kneeR: 0.5, head: [0, X.lerp(0, 2.3, turn), 0], face: say("toast", turn > 0.5 ? "grin" : "deadpan") }); toastSpd(5);
      cam = { pos: [tm[0] + 1.2, 2.45, tm[2] + 4.4], look: [tm[0] + 0.1, 1.7, tm[2] - 2.0], fov: 50 };
      const gl = wordF(9, "or") - 8; OV.push((g, w) => { const p = P2(new THREE.Vector3(GOLD[0] - 0.25, 2.3, GOLD[2] + 0.4)); const k = sp(gl, gl + 16); if (k <= 0 || k >= 1) return; const s = Math.sin(Math.PI * k) * (w / 1080); g.save(); g.translate(p[0] * w / 1080, p[1] * w / 1080); g.rotate(k * 1.5); g.fillStyle = "#fffbe0"; g.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 14 * s : 70 * s, an = (i / 8) * Math.PI * 2; g.lineTo(Math.cos(an) * r, Math.sin(an) * r); } g.closePath(); g.fill(); g.restore(); });
      break; }
  }
  unclip([T, P, PL.red, PL.green, PL.purple], { gap: 0.15, skip, pinned });
  for (const [k, rig] of tags) if (rig.root.visible) { const hp = headPt(rig, 1.2); OV.push(nameTag((w, h) => proj(hp, w, h), NAMES[k], 38)); }
  if (tSpeed && T.root.visible && n !== 15 && n !== 1 && !(n === FAIL && f >= S(FAIL) + 14)) { const hp = headPt(T, 1.1); OV.push((g, w, h) => { const p = proj(hp, w, h); if (p) speedChip(tSpeed, p[0] * 1080 / w + 0, p[1] * 1080 / w, 1, tSpeed >= 5 ? "#2fbf4a" : "#19a0e0")(g, w); }); }
  if (pSpeed) { const hp = headPt(pSpeed[1], 1.1); const bump = pSpeed[2] ? 1 + 0.25 * (1 - (f - pSpeed[2]) / 6) : 1; OV.push((g, w, h) => { const p = proj(hp, w, h); if (p) speedChip(pSpeed[0], p[0] * 1080 / w, p[1] * 1080 / w, bump, pSpeed[0] >= 5 ? "#2fbf4a" : "#19a0e0")(g, w); }); }
  const showCounter = n >= 2 && n <= 14 && !(n === FAIL && f >= IMP);
  if (showCounter) OV.push(label(`EGGS LOST: ${lost}`, 92, 76, 1, lost ? "#ff6a4d" : "#ffe14a"));
  stepCards(OV, X, f, CARDS, [S(10), S(11), S(12), S(13), S(14)]);
  if (n === 13) OV.push(commentAsk("EGG", pop(wordF(8, "egg") - 2, 8)));
  if (time && !(n === FAIL && f >= IMP)) OV.push(timeChip());
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
