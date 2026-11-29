// Toast & Pixi · TIP 4 "The Quiet Server" (Don't Be Toast) — built from scripts/TIPS-1_series.md (14 shots)
import { makeToast, makePixi } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, GREEN, RED, F, fit, label, chip, nameTag, failScreen, proTip, stepCards, timeChip, bubble, hook, commentAsk } from "./common/tipsui.js";
import { yolkMap, BASES, GOLD, NAMES, bang } from "./common/yolk.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 14, FAIL = 7;
const CARDS = [["OPEN THE", "GAME'S PAGE"], ["SERVER LIST →", "SORT: FEWEST PLAYERS"], ["JOIN THE", "QUIET SERVER"]];
const TP = [0, 0, GOLD[2] + 2.7];                     // Toast by the pedestal
const RING_R = 1.75, CAMDIR = 0.32;                   // ring around Toast leaves a gap toward the camera
const LOWCAM = { pos: [TP[0] + 2.3, 1.35, TP[2] + 7.4], look: [TP[0] - 0.05, 1.95, TP[2] - 0.3], fov: 46 };
const COLS = ["#ff4545", "#3fcf55", "#9b4dff", "#ffd23a", "#19a0e0", "#ff8a1f", "#4ac8c8", "#d84a7a", "#8a5a3a", "#ffffff", "#2c3042"];
const PINK = "#ff5fa8", PINKL = "#ffe3f0";

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E));
  R.M = yolkMap(E);
  R.pl = COLS.map((c, i) => solid(R.M.player(c, i % 4, i)));
  R.carry = R.M.egg("gold", 1.0);
  R.shell = R.M.shell("gold", 1.0); R.chick = R.M.chick(true); R.chick2 = R.M.chick(true);
  // wander paths for the busy map (deterministic)
  let s = 5; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  R.wander = R.pl.map((p, i) => ({ c: [(rnd() - 0.5) * 9, -4 - rnd() * 15], r: 1.2 + rnd() * 2.2, w: (rnd() < 0.5 ? -1 : 1) * (0.05 + rnd() * 0.05), ph: rnd() * 6 }));
}
// the 2D "game page" card (our own font, white + pink + green only)
const page = (mode, k, f) => (g, w) => { const kk = w / 1080; g.save(); g.scale(kk, kk);
  g.fillStyle = PINKL; g.fillRect(0, 0, 1080, 1920);
  const bob = 4 * Math.sin(f * 0.15); g.translate(0, bob);
  g.fillStyle = "#ffffff"; g.strokeStyle = PINK; g.lineWidth = 10; g.beginPath(); g.roundRect(70, 640, 940, mode === 1 ? 560 : 520, 46); g.fill(); g.stroke();
  g.textBaseline = "middle"; g.textAlign = "center";
  if (mode === 1) { // title tile + SERVERS button
    g.fillStyle = PINK; g.beginPath(); g.roundRect(130, 690, 820, 250, 34); g.fill();
    g.fillStyle = "#ffffff"; fit(g, "SNATCH-A-YOLK", 120, 760); g.fillText("SNATCH-A-YOLK", 540, 815);
    const pr = k; g.save(); g.translate(540, 1070); g.scale(1 - 0.06 * pr, 1 - 0.06 * pr); g.fillStyle = pr > 0.5 ? "#2fbf4a" : "#ffffff"; g.strokeStyle = "#2fbf4a"; g.lineWidth = 12; g.beginPath(); g.roundRect(-260, -70, 520, 140, 70); g.fill(); g.stroke();
    g.fillStyle = pr > 0.5 ? "#ffffff" : "#2fbf4a"; fit(g, "SERVERS", 90, 440); g.fillText("SERVERS", 0, 6); g.restore();
  } else { // server list + SORT switch; k = sort progress
    g.fillStyle = PINK; g.font = F(60); g.textAlign = "left"; g.fillText("SERVERS", 120, 700);
    // switch
    g.fillStyle = "#2fbf4a"; g.font = F(46); g.fillText("SORT: FEWEST PLAYERS", 120, 778);
    g.fillStyle = k > 0.5 ? "#2fbf4a" : "#f2c6da"; g.beginPath(); g.roundRect(830, 746, 130, 64, 32); g.fill(); g.fillStyle = "#ffffff"; g.beginPath(); g.arc(862 + 66 * Math.min(1, k * 2), 778, 26, 0, 7); g.fill();
    const rows = [[12, 0], [9, 1], [2, 2]], sw = Math.max(0, Math.min(1, k * 1.4 - 0.3));
    rows.forEach(([v, i]) => { const to = v === 2 ? 0 : v === 12 ? 1 : 2, from = i; const yy = 835 + 100 * (from + (to - from) * (sw * sw * (3 - 2 * sw)));
      const good = v === 2 && sw > 0.6; g.fillStyle = good ? "#e6f9ea" : "#fff5fa"; g.strokeStyle = good ? "#2fbf4a" : "#f2c6da"; g.lineWidth = 6; g.beginPath(); g.roundRect(110, yy, 860, 86, 26); g.fill(); g.stroke();
      g.fillStyle = good ? "#2fbf4a" : PINK; g.textAlign = "left"; g.font = F(54); g.fillText(`${v}/12`, 140, yy + 45);
      g.fillStyle = "#f6dce8"; g.beginPath(); g.roundRect(370, yy + 27, 560, 32, 16); g.fill(); g.fillStyle = good ? "#2fbf4a" : PINK; g.beginPath(); g.roundRect(370, yy + 27, 560 * v / 12, 32, 16); g.fill(); });
  }
  g.restore(); };
// Pixi's finger (2D) coming in from the right side
const finger = (x, y, press) => (g, w) => { const k = w / 1080; g.save(); g.scale(k, k); g.translate(x, y + 10 * press); g.rotate(-0.5);
  g.lineJoin = "round"; g.lineWidth = 9; g.strokeStyle = INK;
  g.fillStyle = "#1c1c26"; g.beginPath(); g.roundRect(70, -10, 600, 190, 30); g.fill(); g.stroke(); g.fillStyle = "#19e0c6"; g.fillRect(70, 20, 40, 130);
  g.fillStyle = "#c98d62"; g.beginPath(); g.roundRect(-60, 0, 160, 170, 30); g.fill(); g.stroke(); g.beginPath(); g.roundRect(-210, 30, 190, 70, 30); g.fill(); g.stroke(); g.restore(); };
const playersChip = (txt, col, s = 1) => (g, w) => { const k = w / 1080; g.save(); g.translate(890 * k, 100 * k); g.scale(s, s); g.font = F(48, k); const tw = g.measureText(txt).width + 54 * k; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(-tw / 2, -40 * k, tw, 80 * k, 24 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 4 * k); g.restore(); };

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P, M } = R, PL = R.pl;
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
  let cam, flash = 0, shk = null, light = "day", grade = null, caption = true, skip = [], pinned = [], cover = null;
  // ---- reset ----
  [T, P, ...PL].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -50, 0], 0, 0, 0, false);
  [R.carry, R.shell, R.chick, R.chick2].forEach((o) => { o.position.set(0, -50, 0); o.rotation.set(0, 0, 0); });
  M.gold.visible = true; M.trailAt([]);
  const handsMid = (rig, off = [0, -0.55, 0.1]) => { rig.root.updateMatrixWorld(true); const a = new THREE.Vector3(), b = new THREE.Vector3(); rig.elbows[0].localToWorld(a.set(...off)); rig.elbows[1].localToWorld(b.set(...off)); return a.add(b).multiplyScalar(0.5); };
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = new THREE.Vector3(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const egg = (p, s = 1, rot = [0, 0, 0]) => { R.carry.position.set(p.x ?? p[0], (p.y ?? p[1]) - 0.62 * s, p.z ?? p[2]); R.carry.scale.setScalar(s); R.carry.rotation.set(...rot); };
  const walk = (k, a = 0.45, s2 = 0.8, ph = 0) => ({ legL: Math.sin(f * s2 + ph) * a * k, legR: -Math.sin(f * s2 + ph) * a * k, armL: [-Math.sin(f * s2 + ph) * a * 0.8 * k, 0.1], armR: [Math.sin(f * s2 + ph) * a * 0.8 * k, 0.1] });
  let players = null, tags = [], bangs = null, time = n >= 2 && n <= 13 && n !== 6 && n !== FAIL;
  const ringPos = (i, r = RING_R) => { const a = CAMDIR + 0.8 + (i / 10) * (Math.PI * 2 - 1.6); return [TP[0] + Math.sin(a) * r, 0, TP[2] + Math.cos(a) * r, a]; };
  const ring = (lean = 0.22, r = RING_R, face = "angry") => PL.forEach((p, i) => { const [x, , z, a] = ringPos(i, r); p.pose({ pos: [x, 0, z], yaw: a + Math.PI, lean, armL: [-1.5, 0.25], armR: [-1.5, 0.25], elbowL: 0.2, elbowR: 0.2, face }); });
  const tiptoe = (face) => { T.pose({ pos: [TP[0], 0.12, TP[2]], yaw: 0.25, armL: [-2.95, 0.12], armR: [-2.95, 0.12], elbowL: 0.15, elbowR: 0.15, legL: 0.05, legR: -0.05, face, head: [-0.25, 0, 0] }); const hm = handsMid(T, [0, -0.45, 0]); egg([hm.x, hm.y + 0.6, hm.z], 0.95); M.gold.visible = false; };
  const loopPic = (face) => { tiptoe(face); ring(); pinned.push(T, ...PL); skip.push(T, ...PL); };
  switch (n) {
    case 1: case 14: {
      loopPic(n === 1 ? say("toast", "scared") : "scared");
      // opening / loop picture: close on Toast's face, egg above, the ring's hands reaching in
      const hp = headPt(T, 0.42); cam = { pos: [hp.x + Math.sin(CAMDIR) * 3.6, hp.y - 0.25, hp.z + Math.cos(CAMDIR) * 3.6], look: [hp.x, hp.y + 0.15, hp.z], fov: 50 };
      caption = false; if (n === 1) hook(OV, "FULL SERVER.", "BAD IDEA.", f);
      else { caption = false; if (fs < 6) shk = [S(14), 0.12, 6]; }
      break; }
    case 2: { // WIDE: busy map, players run everywhere; Pixi points at the chip in the corner
      players = ["PLAYERS: 12/12", "#e0262b"];
      PL.forEach((p, i) => { const W = R.wander[i], a = W.ph + f * W.w, x = W.c[0] + Math.cos(a) * W.r, z = W.c[1] + Math.sin(a) * W.r; p.pose({ pos: [x, 0, z], yaw: Math.atan2(-Math.sin(a) * W.w, Math.cos(a) * W.w) + (W.w < 0 ? Math.PI : 0) + Math.PI / 2 * 0, ...walk(1, 0.6, 0.55, i), face: "happy" }); p.root.rotation.y = a + (W.w > 0 ? 0 : Math.PI); });
      const pt = X.smooth(sp(segF(1) - 6, segF(1) + 4));
      P.pose({ pos: [0.9, 0, -3.0], yaw: X.lerp(Math.PI, 0.5, pt), armL: [X.lerp(-0.1, -2.6, pt), X.lerp(0.1, 0.5, pt)], elbowL: 0.05, armR: [-0.1, 0.1], face: say("pixi", "deadpan") });
      T.pose({ pos: [-0.6, 0, -2.8], yaw: X.lerp(Math.PI, 0.3, X.smooth(sp(segF(2) - 6, segF(2) + 4))), armL: [-0.2, 0.3], armR: [-0.2, 0.3], face: say("toast", "happy") });
      cam = { pos: [0.2, 4.6, 1.6], look: [0.0, 1.0, -12], fov: 56 };
      break; }
    case 3: { // MED: Toast lifts the gold egg; every player stops and turns at once; a ! over each head
      players = ["PLAYERS: 12/12", "#e0262b"];
      const a = S(3), lift = X.smooth(sp(a, a + 14)), stop = a + 18;
      T.pose({ pos: TP, yaw: 0.2, armL: [X.lerp(-1.3, -2.9, lift), 0.12], armR: [X.lerp(-1.3, -2.9, lift), 0.12], elbowL: 0.15, elbowR: 0.15, face: f >= stop + 4 ? "scared" : "grin" });
      const hm = handsMid(T, [0, -0.45, 0]); egg(lift > 0 ? [hm.x, hm.y + 0.6, hm.z] : [GOLD[0], M.PED_TOP + 0.62 * 1.3, GOLD[2]], 0.95); M.gold.visible = false;
      PL.forEach((p, i) => { const W = R.wander[i], fz = Math.min(f, stop), aa = W.ph + fz * W.w; const x = W.c[0] * 0.8 + Math.cos(aa) * W.r, z = -19.5 + 3 + (W.c[1] + 4) * 0.35 + Math.sin(aa) * W.r * 0.6;
        const to = Math.atan2(TP[0] - x, TP[2] - z), run = f < stop; p.pose({ pos: [x, 0, z], yaw: run ? aa + (W.w > 0 ? 0 : Math.PI) : to, ...(run ? walk(1, 0.6, 0.55, i) : {}), face: run ? "happy" : "angry" }); });
      bangs = [stop, PL];
      cam = { pos: [TP[0] + 1.2, 3.4, TP[2] + 7.8], look: [TP[0], 1.3, TP[2] - 1.5], fov: 54 };
      break; }
    case 4: { // TOP: Toast runs for the base, a comet tail of eleven players behind him; the tail catches the head; one trots off with the egg
      players = ["PLAYERS: 12/12", "#e0262b"];
      const a = S(4), e = Eo(4), k = sp(a, a + 44), catchF = a + 44, tz = X.lerp(TP[2], TP[2] + 7.5, k);
      if (f < catchF) { T.pose({ pos: [0.2, 0, tz], yaw: 0, lean: 0.25, ...walk(1, 0.9, 1.0), armL: [-2.9, 0.12], armR: [-2.9, 0.12], face: "scared" }); const hm = handsMid(T, [0, -0.45, 0]); egg([hm.x, hm.y + 0.6, hm.z], 0.9); }
      else { const kk = X.smooth(sp(catchF, catchF + 10)); T.pose({ pos: [0.2, 0, tz], yaw: 0, roll: 0.4 * kk, armL: [-2.9, 0.12], armR: [-2.9, 0.12], face: "shock" }); }
      PL.forEach((p, i) => { const lag = 0.9 + i * 0.55 * (1 - 0.55 * sp(catchF - 20, catchF)), wob = Math.sin(i * 1.7 + f * 0.2) * (0.5 + i * 0.08);
        let pos = [0.2 + wob, 0, tz - lag]; if (i === 0 && f >= catchF) { const tk = X.smooth(sp(catchF + 4, e)); pos = [0.2 + 0.6 + 3.2 * tk, 0, tz - 0.2 - 0.5 * tk]; p.pose({ pos, yaw: 1.5, armL: [-2.9, 0.1], armR: [-2.9, 0.1], ...{ legL: Math.sin(f * 0.6) * 0.4, legR: -Math.sin(f * 0.6) * 0.4 }, face: "happy" }); const hm = handsMid(p, [0, -0.45, 0]); egg([hm.x, hm.y + 0.6, hm.z], 0.9); return; }
        p.pose({ pos, yaw: 0, lean: 0.25, ...walk(1, 0.9, 1.0, i), face: "angry" }); });
      skip.push(T, ...PL);
      cam = { pos: [0.3, 13, tz + 6.5], look: [0.2, 0, tz - 4.0], fov: 54 };
      break; }
    case 5: { // MED: second try: lifts the egg and gets two steps
      players = ["PLAYERS: 12/12", "#e0262b"];
      const a = S(5), lift = X.smooth(sp(a, a + 10)), step = X.smooth(sp(a + 12, a + 40)), close = X.smooth(sp(a + 30, Eo(5)));
      T.pose({ pos: [TP[0], 0, TP[2] + 0.8 * step], yaw: 0.15, armL: [X.lerp(-1.3, -2.9, lift), 0.12], armR: [X.lerp(-1.3, -2.9, lift), 0.12], elbowL: 0.15, elbowR: 0.15, legL: Math.sin(step * Math.PI * 2) * 0.4, legR: -Math.sin(step * Math.PI * 2) * 0.4, face: say("toast", "grin") });
      const hm = handsMid(T, [0, -0.45, 0]); egg(lift > 0 ? [hm.x, hm.y + 0.6, hm.z] : [GOLD[0], M.PED_TOP + 0.62 * 1.3, GOLD[2]], 0.95); M.gold.visible = false;
      PL.forEach((p, i) => { const [x, , z, an] = ringPos(i, X.lerp(4.0, 2.4, close)); p.pose({ pos: [x, 0, z + 0.8 * step], yaw: an + Math.PI, ...walk(1 - close, 0.6, 0.8, i), armL: [-1.4 * close, 0.2], armR: [-1.4 * close, 0.2], face: "angry" }); });
      skip.push(...PL);
      cam = { pos: [TP[0] + 1.6, 3.0, TP[2] + 7.6], look: [TP[0], 1.5, TP[2]], fov: 52 };
      break; }
    case 6: { // CRASH: third try, the ring is already closed; eyes pop
      players = ["PLAYERS: 12/12", "#e0262b"];
      const z = X.back(sp(S(6) + 2, S(6) + 9)), ep = X.spring(sp(S(6) + 6, S(6) + 18));
      tiptoe(f >= S(6) + 4 ? "shock" : "grin"); T.pose({ pos: [TP[0], 0.12, TP[2]], yaw: 0.25, armL: [-2.95, 0.12], armR: [-2.95, 0.12], elbowL: 0.15, elbowR: 0.15, face: f >= S(6) + 4 ? "shock" : "grin", eyePop: ep, headScale: 1 + 0.1 * ep });
      ring(0.35); skip.push(T, ...PL); pinned.push(T, ...PL);
      const hp = headPt(T, 0.45), dd = X.lerp(6.5, 3.9, z); cam = { pos: [hp.x + Math.sin(CAMDIR) * dd, X.lerp(3.2, hp.y + 0.1, z), hp.z + Math.cos(CAMDIR) * dd], look: [hp.x, X.lerp(1.6, hp.y - 0.05, z), hp.z], fov: X.lerp(54, 46, z) };
      if (f >= S(6) + 5) shk = [S(6) + 5, 0.05, 6];
      break; }
    case 7: { // LOW: the ring falls in on him; the egg pops up out of the pile and lands in a hand. Fail = the loop picture
      players = ["PLAYERS: 12/12", "#e0262b"];
      const a = S(7), fall = X.easeIn(sp(a + 2, a + 12)), up = sp(a + 10, a + 20), back = X.smooth(sp(a + 18, IMP - 2));
      if (f < IMP - 2) {
        T.pose({ pos: [TP[0], 0, TP[2]], yaw: 0.25, armL: [-2.95, 0.12], armR: [-2.95, 0.12], stretch: [1 + 0.25 * fall, 1 - 0.35 * fall], face: "scared" });
        ring(X.lerp(0.35, 1.05, fall) * (1 - back) + 0.35 * back, X.lerp(RING_R, 1.15, fall * (1 - back)) + 0 * back);
        const hp = new THREE.Vector3(TP[0], 1.6 + 3.2 * Math.sin(Math.PI * up), TP[2]); egg(hp, 0.95, [0, 0, up * 8]); M.gold.visible = false;
        if (f >= a + 10 && f < a + 16) FXS.push({ kind: "puff", pos: [TP[0], 0.9, TP[2] + 1.2], size: 2.0, t: (f - a - 10) / 6 });
        skip.push(T, ...PL);
      } else loopPic(f >= IMP ? "dizzy" : "shock");
      const ci = 1 - X.smooth(sp(a, IMP - 2)); cam = { pos: [LOWCAM.pos[0] + 0.4 * ci, LOWCAM.pos[1] + 1.0 * ci, LOWCAM.pos[2] + 1.2 * ci], look: [...LOWCAM.look], fov: 58 };
      if (f >= IMP) { grade = { uSat: 0.35 }; shk = [IMP, 0.22, 10]; flash = f0 <= IMP + 2 ? 0.4 : 0; caption = false; failScreen(OV, X, f, IMP, 4); players = null; }
      break; }
    case 8: { // MED: Pixi rolls in. PRO TIP + AT THE TIME OF THIS VIDEO
      players = ["PLAYERS: 12/12", "#e0262b"]; loopPic("dizzy");
      const a = S(8), rk = X.smooth(sp(a, a + 22)), px = X.lerp(TP[0] + 4.0, TP[0] + 1.8, rk), pz = X.lerp(TP[2] + 4.5, TP[2] + 2.4, rk);
      P.boardAt([px, 0, pz], -Math.PI / 2 + 0.6, 0, 0, true);
      P.pose({ pos: [px, 0.2, pz], yaw: -0.3, lean: 0.12 * (1 - rk), armL: [-0.4, 0.6], armR: [-0.4, 0.6], face: say("pixi", "smug") });
      cam = { pos: [TP[0] - 0.8, 2.3, TP[2] + 8.8], look: [TP[0] + 0.8, 1.4, TP[2]], fov: 50 };
      proTip(OV, X, f, wordF(4, "pro") - 2);
      skip.push(P);
      break; }
    case 9: { // INSERT: the 2D page: title tile + SERVERS; Pixi's finger presses the button
      players = ["PLAYERS: 12/12", "#e0262b"]; const a = S(9), Eo9 = Eo(9), press = f >= a + 52 ? X.smooth(sp(a + 52, a + 58)) * (1 - X.smooth(sp(a + 64, a + 72))) : 0, clicked = f >= a + 56 ? 1 : 0;
      const fx0 = X.lerp(1250, 690, X.smooth(sp(a + 20, a + 50)));
      cover = [page(1, Math.max(press, clicked), f), finger(fx0, 1020 + 20 * Math.sin(f * 0.1), press)];
      cam = { pos: [0, 5, 2], look: [0, 0, -10], fov: 50 };
      break; }
    case 10: { // INSERT: the list; her finger flips the switch; the rows swap so 2/12 is on top and turns green
      players = ["PLAYERS: 12/12", "#e0262b"]; const a = S(10), flip = X.smooth(sp(a + 50, a + 80));
      const fx0 = X.lerp(1250, 900, X.smooth(sp(a + 18, a + 46)));
      cover = [page(2, flip, f), finger(fx0 - 10 + 40 * flip, 800 + 6 * Math.sin(f * 0.1), f >= a + 46 && f < a + 56 ? 1 : 0)];
      cam = { pos: [0, 5, 2], look: [0, 0, -10], fov: 50 };
      break; }
    case 11: { // WIDE: the same map, empty and quiet; Pixi lifts the gold egg and rolls home; one player far away waves; gold chick hatches
      players = ["PLAYERS: 2/12", "#2fbf4a"];
      const a = S(11), e = Eo(11), lift = X.smooth(sp(a + 4, a + 18)), ride = X.smooth(sp(a + 22, a + 70)), hatch = a + 80, np = M.base.pink.nestPos;
      const p0 = [GOLD[0] + 1.0, 0, GOLD[2] + 1.6], p1 = [np[0] - 1.15, 0.14, np[2] + 0.35];
      const pos = [X.lerp(p0[0], p1[0], ride), X.lerp(0, 0.14, ride) + (ride > 0 && ride < 1 ? 0.2 : 0), X.lerp(p0[2], p1[2], ride)];
      if (ride > 0 && ride < 1) P.boardAt([pos[0], pos[1] - 0.2, pos[2]], 0, 0, 0, true);
      P.pose({ pos, yaw: ride > 0 && ride < 1 ? 0 : ride >= 1 ? -2.3 : Math.PI + 0.4, armL: [-1.3 - 1.5 * lift * (ride < 1 ? 1 : 0), 0.15], armR: [-1.3 - 1.5 * lift * (ride < 1 ? 1 : 0), -0.15], elbowL: 0.2, elbowR: 0.2, face: say("pixi", "smug") });
      if (ride > 0 && ride < 1) { const pts = []; for (let i = 0; i < 12; i++) pts.push([pos[0], 0.35, pos[2] - 0.8 - i * 0.45, 1 - i / 14]); M.trailAt(pts); }
      if (f < a + 72) { const hm = handsMid(P, [0, -0.45, 0]); egg(lift > 0 ? [hm.x, hm.y + 0.55, hm.z] : [GOLD[0], M.PED_TOP + 0.62 * 1.3, GOLD[2]], 0.75); M.gold.visible = false; }
      else if (f < hatch) { egg([np[0], np[1] + 0.48, np[2]], 0.75, [0, 0, f > hatch - 8 ? 0.15 * Math.sin(f * 2) : 0]); M.gold.visible = false; }
      else { const sh = X.back(sp(hatch, hatch + 8)); R.shell.scale.setScalar(0.75); R.shell.position.set(np[0], np[1], np[2]); R.shell.userData.hi.position.set(-0.5 * sh, 0.62 + 0.5 * sh, 0); R.shell.userData.hi.rotation.z = 1.2 * sh; R.chick.position.set(np[0], np[1] + 0.3 * sh, np[2]); R.chick.scale.setScalar(0.8 * sh + 0.01); M.gold.visible = false; }
      PL[0].pose({ pos: [-4.4, 0, -9.5], yaw: 0.6, armR: [-2.7, 0.25 + 0.35 * Math.sin(f * 0.45)], elbowR: 0.4, face: "happy" });
      const ck = X.smooth(sp(a + 18, a + 72));
      cam = { pos: [X.lerp(2.6, np[0] + 0.6, ck), X.lerp(4.0, 2.3, ck), X.lerp(GOLD[2] + 9.5, np[2] + 4.6, ck)], look: [X.lerp(GOLD[0], np[0] - 0.5, ck), X.lerp(1.2, 0.9, ck), X.lerp(GOLD[2], np[2], ck)], fov: 54 };
      break; }
    case 12: { // Recap
      players = ["PLAYERS: 2/12", "#2fbf4a"]; const np = M.base.pink.nestPos;
      R.shell.scale.setScalar(0.75); R.shell.position.set(np[0], np[1], np[2]); R.shell.userData.hi.position.set(-0.5, 1.12, 0); R.shell.userData.hi.rotation.z = 1.2; R.chick.position.set(np[0], np[1] + 0.3, np[2]); R.chick.scale.setScalar(0.8); M.gold.visible = false;
      const pt = X.smooth(sp(S(12) + 4, S(12) + 14));
      P.pose({ pos: [np[0] - 0.9, 0.14, np[2] + 0.6], yaw: 0.25, armL: [X.lerp(-0.4, -2.75, pt), 0.25], elbowL: 0.05, armR: [-0.4, 0.3], face: say("pixi", "smug") });
      cam = { pos: [np[0] - 0.3, 1.4, np[2] + 4.4], look: [np[0] - 0.3, 1.85, np[2]], fov: 50 };
      break; }
    case 13: { // Toast alone on the quiet map, gold chick in his nest; looks left, right; bubble EVERYBODY JOIN!!; chip climbs 2 -> 7
      const a = S(13), np = M.base.blue.nestPos; M.gold.visible = false;
      R.chick2.position.set(np[0], np[1] + 0.3, np[2]); R.chick2.scale.setScalar(0.8); R.chick2.rotation.y = 0.3 + 0.15 * Math.sin(f * 0.25);
      const look = fs < 30 ? Math.sin(fs / 30 * Math.PI * 2) * 0.8 : 0;
      T.pose({ pos: [np[0] + 1.1, 0.14, np[2] + 0.7], yaw: -0.3, head: [0, look, 0], armL: [-0.2, 0.2], armR: fs > 34 ? [-2.6, -0.3] : [-0.2, 0.2], elbowR: 0.3, face: say("toast", fs > 30 ? "grin" : "deadpan") });
      const bb = segF(9) + 6, ticks = [bb + 10, bb + 22, bb + 34], vals = [2, 3, 5, 7], vi = ticks.filter((x) => f >= x).length;
      players = [`PLAYERS: ${vals[vi]}/12`, vi === 0 ? "#2fbf4a" : vi < 3 ? "#e0a400" : "#ff7a1f", ticks.find((x) => f >= x && f < x + 6)];
      const hp = headPt(T, 1.5); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = 1080 / w; const rise = X.smooth(sp(bb, bb + 14)); bubble("EVERYBODY JOIN!!", 560, p[1] * k - 60 - 60 * rise, p[0] * k, p[1] * k + 30, X.back(sp(bb, bb + 8)), 62)(g, w); });
      cam = { pos: [np[0] + 0.9, 2.0, np[2] + 5.2], look: [np[0] + 0.6, 1.5, np[2] - 1.0], fov: 54 };
      break; }
  }
  unclip([T, P, ...PL], { gap: 0.12, skip, pinned });
  if (bangs) { const [st, rigs] = bangs; rigs.forEach((r, i) => { if (!r.root.visible) return; const hp = headPt(r, 1.25), s = pop(st + (i % 3), 6); OV.push((g, w, h) => { const p = proj(hp, w, h); if (p) bang(p[0] * 1080 / w, p[1] * 1080 / w, s)(g, w); }); }); }
  if ((n === 3 || n === 5) && f >= S(3)) [0, 1, 2].forEach((i) => { const r = PL[i]; if (r.root.visible) { const hp = headPt(r, n === 3 ? 1.75 : 1.25); OV.push(nameTag((w, h) => proj(hp, w, h), NAMES[["red", "green", "purple"][i]], 34)); } });
  if (cover) OV.unshift(...cover);
  if (players) OV.push(playersChip(players[0], players[1], players[2] ? 1 + 0.2 * (1 - (f - players[2]) / 6) : 1));
  stepCards(OV, X, f, CARDS, [S(9), S(10), S(11), S(12), S(13)]);
  if (n === 12) OV.push(commentAsk("QUIET", pop(wordF(8, "quiet") - 2, 8)));
  if (time && !(n === FAIL && f >= IMP)) OV.push(timeChip());
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light, grade, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
