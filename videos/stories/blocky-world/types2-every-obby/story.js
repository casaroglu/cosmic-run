// Toast & Pixi · TYPES 2 "Every Obby Has These Five" — built from scripts/TYPES-1_series.md (14 shots)
import { makeToast, makePixi, blocky } from "./blocky/rig.js";
import { solid, unclip } from "./common/staging.js";
import { INK, F, fit, card, label, commentAsk } from "./common/tipsui.js";
export const meta = { fps: 30 };
let R = {}, SH = [], L = [];
const FPS = 30, NSHOT = 14;
const TYPES = ["THE CHECKPOINT HUGGER", "THE OVERTHINKER", "THE RAGE QUITTER", 'THE "IT WAS LAG"', "THE SHOW-OFF"];
const TYPE_START = [3, 5, 7, 9, 11];
const LIGHT = { sun: "#fff4e6", sunI: 1.35, az: -35, el: 55, sky: "#eef3f8", ground: "#8a8f96", hemiI: 1.0, amb: 0.28, top: "#cfdcea", bot: "#f6f8fa", fog: "#eef2f6", fogNear: 35, fogFar: 140, card: "#ffffff", sat: 1.1, warm: 0.0, con: 1.05, vig: 0.26 };
const COLS = ["#ff4545", "#3fcf55", "#ffd23a", "#19a0e0", "#ff8a1f", "#9b4dff"];
const BW = 2.6, BD = 1.9, BT = 0.5;
const BLK = COLS.map((c, i) => [i % 2 ? 0.35 : -0.35, 0.6 + 0.75 * i, -2.2 - 2.4 * i]);   // [x, top y, z] of each block
const START = [0, 0, 0.6];
const top = (i, dx = 0, dz = 0) => [BLK[i][0] + dx, BLK[i][1], BLK[i][2] + dz];

function flag(E) { const g = E.group(null, [0, -60, 0]); E.cyl(0.05, 0.05, 1.6, E.mat("#e8e8ee"), [0, 0, 0], { parent: g, seg: 8 });
  const t = card(E, 160, 110, (c, w, h) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 6; x++) { c.fillStyle = (x + y) % 2 ? "#111" : "#fff"; c.fillRect(x * w / 6, y * h / 4, w / 6 + 1, h / 4 + 1); } });
  E.plane(0.7, 0.48, E.mat("#ffffff", { map: t, side: E.THREE.DoubleSide }), [0.37, 1.35, 0], { parent: g, noShadow: true }); return g; }
function kid(E, col, skin) { return solid(blocky(E, { skin, shirt: col, sleeve: col, pants: "#2c3042", shoe: "#f4f4f4", face: { skin, iris: "#3a2a22", brow: "#4a3020" },
  build: (P, E, M) => { const { HW, HH, HD } = P.dims; E.box(HW + 0.12, 0.18, HD + 0.1, M(col), [0, HH - 0.06, -0.02], { parent: P.head }); E.box(HW + 0.12, HH * 0.7, 0.12, M(col), [0, 0.2, -HD / 2 - 0.04], { parent: P.head }); } })); }

export async function build(E) {
  const { THREE } = E;
  try { SH = (await (await fetch("../work/timeline.json?v=" + Date.now())).json()).shots; } catch (e) { SH = []; }
  try { L = await (await fetch("../work/segments.json?v=" + Date.now())).json(); } catch (e) { L = []; }
  if (SH.length) meta.frames = Math.round(SH[SH.length - 1].e * FPS);
  R.T = solid(makeToast(E)); R.P = solid(makePixi(E)); R.K = [kid(E, "#3fcf55", "#c98d62"), kid(E, "#ffc21a", "#ffcf9e"), kid(E, "#19a0e0", "#8a5a3a")];
  const gt = card(E, 128, 128, (g) => { g.fillStyle = "#c4c8ce"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#9aa0a8"; g.lineWidth = 4; g.strokeRect(0, 0, 128, 128); g.strokeStyle = "#b3b8bf"; g.lineWidth = 2; g.beginPath(); g.moveTo(64, 0); g.lineTo(64, 128); g.moveTo(0, 64); g.lineTo(128, 64); g.stroke(); });
  gt.wrapS = gt.wrapT = THREE.RepeatWrapping; gt.repeat.set(200, 200); gt.anisotropy = 8;
  E.plane(400, 400, E.mat("#ffffff", { map: gt }), [0, 0, -60], { rot: [-Math.PI / 2, 0, 0] }).castShadow = false;
  // START pad
  const sT = card(E, 512, 300, (c, w, h) => { c.fillStyle = "#19a0e0"; c.fillRect(0, 0, w, h); c.fillStyle = "#ffffff"; c.textAlign = "center"; c.textBaseline = "middle"; fit(c, "START", 160, w - 60); c.fillText("START", w / 2, h / 2 + 8); });
  E.box(2.4, 0.14, 1.6, E.mat("#19a0e0"), START); E.plane(2.2, 1.3, E.flat("#ffffff", { map: sT }), [START[0], 0.15, START[2]], { rot: [-Math.PI / 2, 0, 0], noink: true });
  // blocks
  BLK.forEach(([x, y, z], i) => { const c = E.mat(COLS[i], i === 1 ? { emissive: "#0a5a1a" } : {}); E.box(BW, BT, BD, c, [x, y - BT, z]); E.box(BW + 0.04, 0.06, BD + 0.04, E.mat("#ffffff"), [x, y - 0.06, z]); });
  // checkpoint dressing on block 2: post + pennant + glow ring
  const cp = BLK[1]; E.box(0.1, 1.5, 0.1, E.mat("#e8e8ee"), [cp[0] + 0.9, cp[1], cp[2] - 0.5]); R.post = [cp[0] + 0.9, cp[1], cp[2] - 0.5];
  const pT = card(E, 512, 200, (c, w, h) => { c.fillStyle = "#2fbf4a"; c.beginPath(); c.moveTo(0, 0); c.lineTo(w, h / 2); c.lineTo(0, h); c.closePath(); c.fill(); c.fillStyle = "#ffffff"; c.textAlign = "left"; c.textBaseline = "middle"; fit(c, "CHECKPOINT", 64, w * 0.7); c.fillText("CHECKPOINT", 20, h / 2 + 4); });
  E.plane(1.0, 0.4, E.flat("#ffffff", { map: pT, transparent: true, side: THREE.DoubleSide }), [cp[0] + 1.4, cp[1] + 1.25, cp[2] - 0.5], { noink: true });
  const halo = new THREE.Mesh(new THREE.RingGeometry(1.1, 1.45, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color("#7dff8a"), transparent: true, opacity: 0.45, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  halo.rotation.x = -Math.PI / 2; halo.position.set(cp[0], cp[1] + 0.02, cp[2]); halo.userData.noink = true; E.add(halo); R.halo = halo;
  R.flag = flag(E); R.flag.position.set(BLK[5][0] + 0.8, BLK[5][1], BLK[5][2] - 0.4);
  // costume: pencil, sunglasses
  const { HW, HH, HD } = R.T.dims;
  R.pencil = E.group(R.T.head, [HW / 2 + 0.04, HH * 0.62, 0.05]); E.box(0.06, 0.06, 0.5, E.mat("#ffd23a"), [0, 0, 0], { parent: R.pencil, center: true }); E.box(0.065, 0.065, 0.08, E.mat("#f2b8a0"), [0, 0, -0.26], { parent: R.pencil, center: true });
  R.shades = E.group(R.T.head, [0, HH * 0.47, HD / 2 + 0.05]); const blk = E.mat("#111116"); for (const s of [-1, 1]) E.box(0.36, 0.22, 0.05, blk, [s * 0.21, 0, 0], { parent: R.shades, center: true }); E.box(0.16, 0.05, 0.04, blk, [0, 0.05, 0], { parent: R.shades, center: true });
  R.fan = E.group(null, [0, -60, 0]); for (let i = 0; i < 5; i++) E.box(0.34, 0.48, 0.02, E.mat("#ffffff"), [0, 0, 0.01 * i], { parent: R.fan, center: true, rot: [0, 0, (i - 2) * 0.22] });
}

export function frame(f0, E) {
  const X = E.X, THREE = E.THREE, OV = [], FXS = [];
  const { T, P } = R, K = R.K, f = f0;
  const S = (n) => Math.round((SH[n - 1] ? SH[n - 1].s : 0) * FPS), Eo = (n) => Math.round((SH[n - 1] ? SH[n - 1].e : 0) * FPS);
  const t = f / FPS, sp = (a, b) => X.span(f, a, b), pop = (a, k = 9) => (f < a ? 0 : X.back(X.span(f, a, a + k)));
  let n = 1; while (n < NSHOT && f0 >= S(n + 1)) n++;
  const fs = f - S(n);
  const amp = (who) => { for (const w of E.words) if (w.sp === who && t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); return 0; };
  const OPEN = { happy: "grin", deadpan: "talk", smug: "talk", grin: "grin", scared: "scared", shock: "shock", angry: "angry", talk: "talk", sad: "talk" };
  const say = (who, base) => (amp(who) > 0.55 ? OPEN[base] || "talk" : base);
  const segF = (i) => (L[i] ? Math.round(L[i].s * FPS) : 0);
  const wordF = (i, word) => { const a = L[i] ? L[i].s - 0.05 : 0, b = L[i] ? L[i].e : 0; for (const w of E.words) if (w.s >= a && w.s <= b && w.w.toLowerCase().replace(/[^a-z]/g, "").startsWith(word)) return Math.round(w.s * FPS); return segF(i); };
  let cam, flash = 0, shk = null, caption = true, skip = [], pinned = [];
  const V = () => new THREE.Vector3();
  [T, P, ...K].forEach((q) => q.pose({ visible: false })); P.boardAt([0, -60, 0], 0, 0, 0, false);
  R.fan.position.set(0, -60, 0); R.pencil.visible = false; R.shades.visible = false; R.shades.position.y = T.dims.HH * 0.47;
  R.halo.material.opacity = 0.3 + 0.2 * Math.sin(f * 0.25);
  const headPt = (rig, up) => { rig.root.updateMatrixWorld(true); const v = V(); rig.head.getWorldPosition(v); v.y += up; return v; };
  const handPt = (rig, side, d = 0.58, fw = 0.12) => { rig.root.updateMatrixWorld(true); return rig.elbows[side].localToWorld(V().set(0, -d, fw)); };
  const proj = (v, w, h) => { const q = v.clone().project(E.camera); return q.z > 1 ? null : [((q.x + 1) / 2) * w, ((1 - q.y) / 2) * h]; };
  const walk = (k = 1, a = 0.5, ph = 0) => ({ legL: Math.sin(f * 0.8 + ph) * a * k, legR: -Math.sin(f * 0.8 + ph) * a * k, armL: [-Math.sin(f * 0.8 + ph) * a * 0.8 * k, 0.1], armR: [Math.sin(f * 0.8 + ph) * a * 0.8 * k, -0.1] });
  const hopTo = (a, b, h, u) => [X.lerp(a[0], b[0], u), X.lerp(a[1], b[1], u) + 4 * h * u * (1 - u), X.lerp(a[2], b[2], u)];
  const ROUTE = [[START[0], 0, START[2]], ...BLK.map((b, i) => top(i))];
  // kids hop up the course on their own clocks
  const kids = (skipI = []) => K.forEach((k, i) => { if (skipI.includes(i)) return; const per = 22, tot = per * (ROUTE.length - 1) + 30, ph = ((f + i * 52) % tot), seg = Math.min(ROUTE.length - 2, Math.floor(ph / per)), u = Math.min(1, (ph - seg * per) / 14);
    const a = ROUTE[seg], b = ROUTE[seg + 1], p = ph > per * (ROUTE.length - 1) ? b : hopTo(a, b, 0.9, u); k.pose({ pos: [p[0] + (i - 1) * 0.7, p[1], p[2]], yaw: Math.PI, legL: u < 1 ? 0.4 : 0, legR: u < 1 ? -0.3 : 0, armL: [u < 1 ? -2.2 : -0.2, 0.3], armR: [u < 1 ? -2.2 : -0.2, -0.3], face: "happy" }); });
  let typeN = TYPE_START.filter((s) => n >= s).length, ctr = null, chips = [], ring = false, recap = false;
  // the loop picture: Toast falling beside the last block, sunglasses slid down, flag and Pixi above
  const loopPic = (face) => { R.shades.visible = true; R.shades.position.y = T.dims.HH * 0.4; const fp = [BLK[5][0] - 2.0, BLK[5][1] - 1.6, BLK[5][2] + 0.6];
    T.pose({ pos: fp, yaw: 0.35, armL: [-2.7, 0.6], armR: [-2.6, -0.7], legL: -0.5, legR: 0.3, head: [-0.25, 0, 0.1], face }); pinned.push(T);
    P.pose({ pos: top(5, -0.3, 0.2), yaw: -0.6, head: [0.5, 0, 0], face: "deadpan", armL: [-0.2, 0.2], armR: [-0.2, -0.2] });
    const hd = headPt(T, 0.42); cam = { pos: [hd.x - 1.1, hd.y - 1.3, hd.z + 3.2], look: [hd.x + 0.25, hd.y + 0.7, hd.z - 0.6], fov: 58 }; };
  const recapCards = () => { recap = true; };

  switch (n) {
    case 1: case 14: {
      loopPic(n === 1 ? say("toast", "shock") : "shock"); typeN = 0; caption = n === 1;
      if (n === 1) { OV.push(label("ONE JUMP FROM", 250, 130, 1, "#ffffff", 1 + 0.015 * Math.sin(f * 0.35))); OV.push(label("WINNING", 400, 150, 1, "#ffe14a", 1 + 0.015 * Math.sin(f * 0.35))); }
      else if (fs < 6) shk = [S(14), 0.12, 6];
      break; }
    case 2: { // WIDE: the course; kids hop up; Toast not in frame; Pixi at START with five cards
      kids(); P.pose({ pos: [START[0] + 0.6, 0, START[2] + 0.4], yaw: 0.3, armR: [-2.0, -0.3], elbowR: 0.2, face: say("pixi", "deadpan") });
      R.fan.position.copy(handPt(P, 1, 0.65, 0.15)).add(V().set(0, 0.25, 0)); R.fan.rotation.set(0, 0.3, 0);
      cam = { pos: [3.6, 3.4, 5.4], look: [0.0, 2.6, -7.5], fov: 64 };
      break; }
    case 3: case 4: { // Type 1: hugs the checkpoint post; off and on; SAVES climbs
      const a = S(n), cp = BLK[1];
      const offs = n === 3 ? [wordF(3, "just") - 4] : [a + 6, a + 16, a + 25, a + 33, a + 40];
      const cur = offs.findIndex((o) => f >= o && f < o + (n === 3 ? 12 : 7)), off = cur >= 0 ? Math.sin(Math.PI * (f - offs[cur]) / (n === 3 ? 12 : 7)) : 0;
      const saves = (n === 3 ? 1 : 2) + offs.filter((o) => f >= o + 6).length; ctr = `SAVES: ${n === 3 ? Math.min(2, saves) : Math.min(7, saves)}`;
      const hug = off < 0.3; const pos = [R.post[0] - 0.45 - 0.7 * off, cp[1], R.post[2] + 0.25 + 0.4 * off];
      T.pose({ pos, yaw: 1.2, armL: hug ? [-1.3, 0.9] : [-0.3, 0.2], armR: hug ? [-1.3, -0.5] : [-0.3, -0.2], elbowL: hug ? 1.2 : 0, elbowR: hug ? 1.4 : 0, legR: off > 0.3 ? -0.5 : 0, face: say("toast", "grin") });
      offs.forEach((o) => { if (f >= o + 6 && f < o + 26) chips.push(["CHECKPOINT SAVED", headPt(T, 1.3), "#2fbf4a"]); });
      if (n === 4) { const u = X.smooth(sp(a + 8, a + 30)); K[0].pose({ pos: hopTo(top(1, 0.8, 0.5), top(2, 0.6, 0), 0.9, u), yaw: Math.PI, armL: [-2.2, 0.3], armR: [-2.2, -0.3], face: "happy" }); }
      cam = { pos: [cp[0] + 2.6, cp[1] + 1.6, cp[2] + 5.8], look: [cp[0] + 0.4, cp[1] + 0.8, cp[2] - 0.4], fov: 56 };
      break; }
    case 5: case 6: { // Type 2: edge of block 3; measures; runs, brakes; kids hop over his head; wet finger
      R.pencil.visible = true; const b = BLK[2], a = S(n), edge = [b[0], b[1], b[2] - BD / 2 + 0.25];
      if (n === 5) { const back = X.smooth(sp(a + 30, a + 46)), run = X.smooth(sp(a + 50, a + 66)), z = edge[2] + 0.9 * back - 0.9 * run * back;
        const meas = f < a + 30; T.pose({ pos: [edge[0], edge[1], meas ? edge[2] : f < a + 50 ? edge[2] + 0.9 * back : X.lerp(edge[2] + 0.9, edge[2], run)], yaw: Math.PI, lean: f >= a + 64 && f < a + 80 ? -0.35 : 0, armL: meas ? [-1.4, 0.6] : [-0.3, 0.2], armR: meas ? [-1.4, -0.6] : [-0.3, -0.2], ...(f >= a + 50 && f < a + 66 ? walk(1, 0.7) : {}), face: "deadpan" });
        cam = { pos: [b[0] + 7.0, b[1] + 2.8, b[2] + 3.2], look: [b[0] - 0.3, b[1] + 1.0, b[2] - 0.9], fov: 56 }; }
      else { T.pose({ pos: edge, yaw: Math.PI - 0.4, armR: [-2.8, -0.2], elbowR: 0.2, head: [-0.2, 0, 0], face: say("toast", "deadpan") });
        K.forEach((k, i) => { const t0 = a + 6 + i * 18, u = X.smooth(sp(t0, t0 + 14)), from = [b[0] + (i - 1) * 0.4, b[1], b[2] + 0.5], to = top(3, (i - 1) * 0.6, 0.3);
          const p = f < t0 ? from : hopTo(from, to, 2.4, u); k.pose({ pos: p, yaw: Math.PI, armL: [u > 0 && u < 1 ? -2.4 : -0.2, 0.3], armR: [u > 0 && u < 1 ? -2.4 : -0.2, -0.3], face: "happy" }); });
        cam = { pos: [b[0] + 7.6, b[1] + 3.6, b[2] + 4.0], look: [b[0] - 0.2, b[1] + 1.4, b[2] - 1.4], fov: 62 }; }
      break; }
    case 7: case 8: { // Type 3: slips off block 5, lands sitting by START, red-faced; pops out; LEFT / JOINED; pops back in on START running
      const a = S(n), seat = [START[0] - 1.8, 0, START[2] - 1.2];
      if (n === 7) { const fall = X.easeIn(sp(a, a + 14)), from = top(4, -0.9, 0); const p = fall < 1 ? [X.lerp(from[0], seat[0], fall), X.lerp(from[1], 0, fall), X.lerp(from[2], seat[2], fall)] : seat;
        T.pose({ pos: [p[0], p[1] - (fall >= 1 ? 0.45 : 0), p[2]], yaw: 0.3, legL: fall >= 1 ? -1.4 : 0.3, legR: fall >= 1 ? -1.4 : -0.3, armL: fall >= 1 ? [-0.9, 0.3] : [-2.6, 0.5], armR: fall >= 1 ? [-0.9, -0.3] : [-2.6, -0.5], elbowL: fall >= 1 ? 1.9 : 0, elbowR: fall >= 1 ? 1.9 : 0, face: say("toast", "angry") });
        if (f >= a + 14 && f < a + 20) shk = [a + 14, 0.08, 6]; }
      else { const outF = a + 14, inF = a + 66; if (f < outF) T.pose({ pos: [seat[0], -0.45, seat[2]], yaw: 0.3, legL: -1.4, legR: -1.4, armL: [-0.9, 0.3], armR: [-0.9, -0.3], elbowL: 1.9, elbowR: 1.9, face: "angry" });
        if (f >= outF && f < outF + 6) FXS.push({ kind: "puff", pos: [seat[0], 0.8, seat[2]], size: 1.6, t: (f - outF) / 6 });
        if (f >= outF) chips.push(["TOAST LEFT THE GAME", V().set(seat[0], 1.4, seat[2]), "#5a5c68"]);
        if (f >= inF) { chips.push(["TOAST JOINED THE GAME", V().set(seat[0], 0.8, seat[2]), "#5a5c68"]); if (f < inF + 6) FXS.push({ kind: "puff", pos: [START[0], 0.8, START[2]], size: 1.4, t: (f - inF) / 6 }); T.pose({ pos: [START[0], 0.14, START[2] - 0.3 * Math.min(1, (f - inF) / 20)], yaw: Math.PI, ...walk(1, 0.7), face: "angry" }); } }
      cam = { pos: [START[0] - 0.6, 2.2, START[2] + 4.6], look: [START[0] - 1.0, 1.0, START[2] - 1.0], fov: 60 };
      break; }
    case 9: case 10: { // Type 4: on block 4 with a loading ring; jumps hard left into empty air; then flat on his back pointing up, Pixi steps 4 -> 5
      const a = S(n), b = BLK[3];
      if (n === 9) { ring = true; const run = X.smooth(sp(a + 30, a + 44)), jmp = sp(a + 44, a + 66), land = [b[0] - 3.6, 0, b[2] + 0.4];
        const p = jmp <= 0 ? [b[0] + 0.6 - 1.0 * run, b[1], b[2] + 0.3] : hopTo([b[0] - 0.4, b[1], b[2] + 0.3], land, 1.0, X.easeIn(jmp));
        T.pose({ pos: p, yaw: -Math.PI / 2, ...(run > 0 && run < 1 ? walk(1, 0.7) : {}), armL: jmp > 0 ? [-2.6, 0.5] : [-0.3, 0.2], armR: jmp > 0 ? [-2.6, -0.5] : [-0.3, -0.2], face: jmp > 0.3 ? "shock" : "grin" });
        cam = { pos: [b[0] - 0.6, b[1] + 1.6, b[2] + 6.0], look: [b[0] - 1.2, b[1] + 0.4, b[2]], fov: 60 }; }
      else { const lp = [b[0] - 3.4, 0, b[2] + 0.6]; T.pose({ pos: [lp[0], 0.3, lp[2]], yaw: 0, pitch: -Math.PI / 2, armR: [-3.0, -0.1], elbowR: 0, armL: [0.1, 0.3], face: say("toast", "angry") }); skip.push(T);
        const u = X.smooth(sp(a + 30, a + 46)); P.pose({ pos: hopTo(top(3, 0.2, 0), top(4, 0.2, 0.2), 0.6, u), yaw: Math.PI, face: say("pixi", "deadpan") });
        cam = { pos: [lp[0] + 0.2, 1.6, lp[2] + 4.4], look: [lp[0] + 1.3, 2.4, lp[2] - 1.4], fov: 66 }; }
      break; }
    case 11: case 12: case 13: { // Type 5 / recap / last jump: block 5, back to the flag, sunglasses
      R.shades.visible = true; const a = S(n), b5 = BLK[4];
      const pp = n === 11 ? hopTo(top(4, 0.7, 0.2), top(5, -0.2, 0.3), 0.7, X.smooth(sp(a + 40, a + 58))) : top(5, -0.2, 0.3);
      P.pose({ pos: pp, yaw: n === 13 ? 0.4 : 0.1, armL: n === 12 ? [X.lerp(-0.4, -2.75, X.smooth(sp(a + 4, a + 14))), 0.25] : n === 13 ? [-1.4, 0.6] : [-0.2, 0.2], elbowL: 0.05, face: say("pixi", n === 12 ? "smug" : "deadpan") });
      const tp = top(4, -0.3, -BD / 2 + 0.35), flex = n !== 13 ? Math.abs(Math.sin(f * 0.25)) : 0;
      if (n === 13) { const jb = wordF(15, "backwards") + 10, u = X.easeIn(sp(jb, jb + 14)); const p = hopTo(tp, [BLK[5][0] - 2.0, BLK[5][1] - 1.6, BLK[5][2] + 0.6], 0.8, u);
        T.pose({ pos: p, yaw: 0, armL: [0.5, 0.2], armR: [0.5, -0.2], elbowL: 1.2, elbowR: 1.2, face: f >= wordF(15, "eyes") ? "blink" : say("toast", "smug") }); }
      else T.pose({ pos: tp, yaw: 0, armL: [-1.4, 0.9], armR: [-1.4, -0.9], elbowL: 1.4 + 0.4 * flex, elbowR: 1.4 + 0.4 * flex, face: say("toast", "smug") });
      if (n === 12) recapCards();
      cam = n === 12 ? { pos: [b5[0] + 0.8, b5[1] + 1.4, b5[2] + 4.2], look: [b5[0] + 0.2, b5[1] + 2.2, b5[2] - 1.2], fov: 60 } : { pos: [b5[0] + 1.6, b5[1] + 1.6, b5[2] + 4.6], look: [b5[0] - 0.2, b5[1] + 1.4, b5[2] - 1.2], fov: 60 };
      break; }
  }
  unclip([T, P, ...K], { gap: 0.15, skip, pinned });
  // HUD
  const typeCard = (i, y, s, small = false) => (g, w) => { const k = w / 1080, W = small ? 650 : 870, Hh = small ? 96 : 150; g.save(); g.translate(540 * k, y * k); g.scale(s, s); g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.roundRect((-W / 2 + 8) * k, (-Hh / 2 + 10) * k, W * k, Hh * k, 28 * k); g.fill();
    g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -Hh / 2 * k, W * k, Hh * k, 28 * k); g.fill(); g.stroke();
    const cw = small ? 90 : 120; g.fillStyle = "#ff5fa8"; g.beginPath(); g.roundRect((-W / 2 + 14) * k, (-Hh / 2 + 14) * k, cw * k, (Hh - 28) * k, 18 * k); g.fill(); g.fillStyle = "#ffffff"; g.font = F(small ? 40 : 52, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(`${i + 1}/5`, (-W / 2 + 14 + cw / 2) * k, 4 * k);
    g.fillStyle = INK; const tw = (W - cw - 60) * k; fit(g, TYPES[i], (small ? 54 : 78) * k, tw); g.fillText(TYPES[i], (cw / 2 + 10) * k, 5 * k); g.restore(); };
  if (recap) { TYPES.forEach((_, i) => OV.push(typeCard(i, 150 + i * 120, pop(S(12) + 2 + i * 3, 6), true))); OV.push(commentAsk("OBBY", pop(wordF(14, "comment") - 2, 8), 900)); }
  else if (typeN > 0) { const s0 = S(TYPE_START[typeN - 1]); OV.push(typeCard(typeN - 1, 290, f < s0 + 5 ? X.lerp(2.4, 1, X.easeIn(sp(s0, s0 + 5))) : 1)); }
  if (ctr) OV.push(label(ctr, 455, 54, 1, "#4dff6a"));
  chips.forEach(([txt, v, col]) => OV.push((g, w, h) => { const p = proj(v, w, h); if (!p) return; const k = w / 1080; g.save(); g.font = F(40, k); const tw = g.measureText(txt).width + 44 * k; g.fillStyle = col; g.globalAlpha = 0.92; g.beginPath(); g.roundRect(p[0] - tw / 2, p[1] - 32 * k, tw, 64 * k, 16 * k); g.fill(); g.globalAlpha = 1; g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, p[0], p[1] + 3 * k); g.restore(); }));
  if (ring) { const hp = headPt(T, 1.45); OV.push((g, w, h) => { const p = proj(hp, w, h); if (!p) return; const k = w / 1080; g.save(); g.translate(p[0], p[1]); g.rotate(f * 0.35); g.lineCap = "round"; g.lineWidth = 14 * k; g.strokeStyle = "rgba(90,92,104,0.35)"; g.beginPath(); g.arc(0, 0, 40 * k, 0, 7); g.stroke(); g.strokeStyle = "#5a5c68"; g.beginPath(); g.arc(0, 0, 40 * k, 0, 1.9); g.stroke(); g.restore(); }); }
  OV.push((g, w, h) => { if (n === 1 || n === 14) return; const k = w / 1080; g.save(); g.font = F(38, k); const tw = g.measureText("PLAYING").width + 44 * k; g.fillStyle = "rgba(31,154,58,0.9)"; g.beginPath(); g.roundRect(28 * k, h - 120 * k, tw, 64 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("PLAYING", 50 * k, h - 86 * k); g.restore(); });
  if (shk) { const q = E.shake(f0, ...shk); cam.pos = cam.pos.map((v, i) => v + q[i]); }
  return { cam, light: LIGHT, grade: null, dof: { focus: 6, amount: 0 }, actors: [], fx: FXS, flash, caption, focusPt: cam.look, overlay: (g, w, h, sc) => OV.forEach((o) => o(g, w, h, sc)) };
}
