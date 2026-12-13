// History Sketches · Milgram obedience study, 1961 (57.7 s). Cold open at the 450 V switch, then the story from the start.
export const meta = { fps: 30 };
const S_ = (s) => Math.round(s * 30);
// shot starts (s) from work/segments.json
const SHOTS = [[0, "cold"], [2.78, "order"], [5.48, "hook"], [8.18, "ad"], [11.0, "queue"], [13.73, "draw"], [16.0, "strap"], [18.52, "panel"],
  [24.29, "ow"], [25.43, "ask"], [27.26, "cont"], [28.9, "wall"], [33.23, "stats"], [39.08, "actor"], [43.69, "refuse"], [48.38, "lesson"], [53.63, "next"]];
const END = 1751;
const shotAt = (f) => { let i = 0; while (i < SHOTS.length - 1 && f >= S_(SHOTS[i + 1][0])) i++; return { i, name: SHOTS[i][1], f0: S_(SHOTS[i][0]), f1: i + 1 < SHOTS.length ? S_(SHOTS[i + 1][0]) : END, t: f - S_(SHOTS[i][0]) }; };

// Rhubarb cues per character line: [start, end, viseme] relative to t0 (s)
const LIPS = {"0": {"sp": "t", "t0": 0.25, "cues": [[0.0, 0.03, "X"], [0.03, 0.17, "B"], [0.17, 0.31, "D"], [0.31, 0.66, "C"], [0.66, 0.73, "B"], [0.73, 0.87, "E"], [0.87, 1.23, "B"], [1.23, 1.5, "C"], [1.5, 1.57, "E"], [1.57, 1.88, "F"], [1.88, 2.23, "B"], [2.23, 2.27, "X"]]}, "1": {"sp": "e", "t0": 2.775, "cues": [[0.0, 0.04, "X"], [0.04, 0.18, "F"], [0.18, 0.32, "C"], [0.32, 0.39, "G"], [0.39, 0.46, "C"], [0.46, 0.53, "E"], [0.53, 0.6, "F"], [0.6, 0.74, "B"], [0.74, 0.81, "E"], [0.81, 0.95, "B"], [0.95, 1.09, "E"], [1.09, 1.44, "B"], [1.44, 1.51, "F"], [1.51, 1.59, "A"], [1.59, 1.7, "B"], [1.7, 2.19, "E"], [2.19, 2.4, "C"], [2.4, 2.45, "X"]]}, "6": {"sp": "l", "t0": 24.291, "cues": [[0.0, 0.03, "X"], [0.03, 0.09, "E"], [0.09, 0.22, "B"], [0.22, 0.3, "A"], [0.3, 0.79, "B"], [0.79, 0.88, "X"]]}, "7": {"sp": "t", "t0": 25.429, "cues": [[0.0, 0.04, "X"], [0.04, 0.1, "B"], [0.1, 0.22, "F"], [0.22, 0.29, "E"], [0.29, 0.43, "B"], [0.43, 0.5, "C"], [0.5, 0.78, "B"], [0.78, 0.85, "F"], [0.85, 0.92, "B"], [0.92, 0.99, "C"], [0.99, 1.2, "B"], [1.2, 1.3, "D"], [1.3, 1.34, "C"], [1.34, 1.54, "A"], [1.54, 1.58, "X"]]}, "8": {"sp": "e", "t0": 27.263, "cues": [[0.0, 0.07, "X"], [0.07, 0.21, "E"], [0.21, 0.35, "F"], [0.35, 0.42, "B"], [0.42, 0.7, "C"], [0.7, 0.98, "B"], [0.98, 1.33, "F"], [1.33, 1.38, "X"]]}};
const TEACH = { skin: "#f1c9a5", shirt: "#f4f1ea", jacket: "#4c5a73", pants: "#3a4356", tie: "#8a2b2b", hair: "part", hairCol: "#3a2a20", seed: 12 };
const EXPER = { skin: "#efd2b5", shirt: "#f4f1ea", jacket: "#9aa1a8", pants: "#4a4f57", tie: "#2b2f3a", hair: "short", hairCol: "#2a221c", glasses: true, seed: 22 };
const LEARN = { skin: "#eec6a2", shirt: "#e8e0cc", jacket: "#7a5a3c", pants: "#5a4632", hair: "short", hairCol: "#8a8a8a", moustache: "#6a6a6a", build: "stout", seed: 32 };
const PEER1 = { skin: "#d9a983", shirt: "#f4f1ea", jacket: "#5a4a3c", pants: "#3a3228", tie: "#2f5a3a", hair: "short", hairCol: "#1a1410", seed: 42 };
const PEER2 = { skin: "#f4d4b4", shirt: "#f4f1ea", jacket: "#3e4a3a", pants: "#2e3428", tie: "#6a4a2a", hair: "part", hairCol: "#a0703a", glasses: true, seed: 52 };
const NEXT = { skin: "#e7bd98", shirt: "#f4f1ea", jacket: "#6a3a3a", pants: "#3a2a2a", tie: "#2b2f3a", hair: "short", hairCol: "#4a3020", seed: 62 };
const QUEUE = [0, 1, 2, 3, 4, 5].map((i) => ({ skin: ["#f1c9a5", "#d9a983", "#eec6a2", "#f4d4b4", "#c98f6a", "#e7bd98"][i], shirt: "#f4f1ea", jacket: ["#4c5a73", "#5a4a3c", "#3e4a3a", "#6a3a3a", "#4a4a4a", "#5a5a7a"][i],
  pants: "#30343c", hat: i % 2 ? "fedora" : undefined, hatCol: "#3a3a40", hair: "short", hairCol: "#2a221c", seed: 70 + i }));

const LAB = 0, ROOM2 = 9, OUT = 200; // x positions: lab, learner room, Yale outside
let R = {}, panelTex, panelCan, SNAP = "";

function drawPanel(lit) {   // generator front: 30 switches, 15..450 V, group labels; switches up to `lit` are pressed
  const key = String(lit); if (key === SNAP) return; SNAP = key;
  const g = panelCan.getContext("2d"), w = panelCan.width, h = panelCan.height;
  g.fillStyle = "#3a3f46"; g.fillRect(0, 0, w, h); g.fillStyle = "#d8d2c2"; g.fillRect(14, 14, w - 28, 74);
  g.fillStyle = "#1a1a1a"; g.font = "900 44px CizgiFont, Nunito"; g.textAlign = "center"; g.fillText("SHOCK GENERATOR", w / 2, 66);
  const groups = ["SLIGHT", "MODERATE", "STRONG", "VERY STRONG", "INTENSE", "EXTREME", "DANGER", "XXX"];
  for (let i = 0; i < 30; i++) {
    const x = 40 + i * ((w - 80) / 29), on = i < lit;
    g.fillStyle = "#e8e2d2"; g.font = "800 17px CizgiFont, Nunito"; g.fillText(String(15 * (i + 1)), x, 130);
    g.fillStyle = on ? "#ff5a3a" : "#6a1a14"; g.beginPath(); g.arc(x, 160, 9, 0, 6.3); g.fill();
    g.fillStyle = "#c9c9c9"; g.fillRect(x - 9, 182, 18, 54); g.fillStyle = "#1a1a1a"; g.fillRect(x - 5, on ? 214 : 186, 10, 18);
  }
  for (let k = 0; k < 8; k++) { const x0 = 40 + k * 4 * ((w - 80) / 29) - 14, x1 = Math.min(w - 26, x0 + 4 * ((w - 80) / 29) - 4);
    g.fillStyle = k >= 6 ? "#c8321e" : "#d8d2c2"; g.fillRect(x0, 252, x1 - x0, 34); g.fillStyle = k >= 6 ? "#fff" : "#1a1a1a"; g.font = "900 18px CizgiFont, Nunito"; g.fillText(groups[k], (x0 + x1) / 2, 276); }
  panelTex.needsUpdate = true;
}

function generator(E, parent, x, y, z) {
  const g = E.group(parent, [x, y, z]);
  E.box(1.2, 0.3, 0.42, E.mat("#3a3f46"), [0, 0, 0], { parent: g });
  const p = E.plane(1.17, 0.29, E.flat("#ffffff", { map: panelTex }), [0, 0.15, 0.212], { parent: g }); p.userData.noink = true; p.castShadow = false;
  return g;
}

export function build(E) {
  const { S, T, THREE } = E;
  R.logo = new Image(); R.logo.src = "../logo.png";
  panelCan = document.createElement("canvas"); panelCan.width = 1200; panelCan.height = 300;
  panelTex = new THREE.CanvasTexture(panelCan); panelTex.colorSpace = THREE.SRGBColorSpace; drawPanel(0);
  // ---- lab (x = 0): grey-green walls, table with the generator
  S.room({ x: LAB, w: 9, d: 8, h: 3.4, wall: T.wallpaper("#9aa596", "#8e9a8a", "stripe"), floor: T.tiles("#c9c2ad", "#a9a28d", 8), floorRep: 0.5, window: false, door: true });
  S.table(LAB, 0.4, { w: 2.0, d: 0.9, h: 0.74, col: "#6b4428" });
  R.gen = generator(E, null, LAB, 0.74, 0.45);
    S.shelf(LAB - 3.2, -3.6); S.hangLamp(LAB, 3.4, 0, { col: "#3f5a4a" });
  E.label(T.sign("YALE · LINSLY-CHITTENDEN HALL", { bg: "#2b3a5a", fg: "#f4efe4", size: 90 }), 2.4, 0.4, [LAB + 2.2, 2.6, -3.95]);
  // ---- learner room (x = 9): chair with straps, electrode wire, wall shared with the lab side
  S.room({ x: ROOM2, w: 6, d: 6, h: 3.4, wall: T.plaster("#c9bfa8"), floor: T.tiles("#c9c2ad", "#a9a28d", 8), floorRep: 0.5, window: false, door: false });
  S.chair(ROOM2, -0.62, { col: "#5a4636" });
  R.strap = E.box(0.7, 0.07, 0.06, E.mat("#2a1d14"), [ROOM2, 0.62, -0.08]);
  E.cyl(0.02, 0.02, 2.6, E.mat("#1a1a1a"), [ROOM2 + 0.9, 0, -0.4], { seg: 6 });
  // ---- Yale outside (x = 200)
  E.ground(T.grass("#7fa85a"), 240, 0.2, [OUT, -0.02, 0]);
  S.street({ len: 120, width: 8, z: -3, x: OUT });
  S.building(OUT, -16, { w: 28, d: 10, floors: 3, fh: 3.6, wall: "#a8584a", roof: "#4a3a3a", win: "#8fb6d8", cols: 9, brick: true });
  E.label(T.sign("YALE UNIVERSITY", { bg: "#2b3a5a", fg: "#f4efe4", size: 120 }), 6, 0.9, [OUT, 4.2, -10.9]);
  for (const x of [-9, 9]) S.tree(OUT + x, -8, { s: 1.1 });
  S.clouds();
  R.ad = T.newspaper("WE WILL PAY YOU $4.50\nFOR ONE HOUR OF\nYOUR TIME", { paper: "NEW HAVEN REGISTER", date: "1961", pic: false });
  R.adPlane = E.plane(0.9, 1.2, E.flat("#ffffff", { map: R.ad }), [OUT + 40, 1.6, 0]); R.adPlane.userData.noink = true;
  E.box(3, 3, 0.1, E.mat("#3a2c22", { map: T.wood("#3a2c22") }), [OUT + 40, 0, -0.1]);
  // ---- cast
  for (const [id, sp] of [["teach", TEACH], ["exper", EXPER], ["learn", LEARN], ["peer1", PEER1], ["peer2", PEER2], ["next", NEXT]]) E.actor(id, sp);
  QUEUE.forEach((sp, i) => E.actor("q" + i, sp));
}

const lip = (E, f, k) => { const L = LIPS[k]; if (!L) return "X"; const t = f / 30 - L.t0; for (const c of L.cues) if (t >= c[0] && t < c[1]) return c[2]; return "X"; };

// ---------- 2D overlays ----------
const F = (px, k, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
const logoO = (g, w) => { const k = w / 1080; if (R.logo && R.logo.complete && R.logo.naturalWidth) { g.save(); g.globalAlpha = 0.92; g.drawImage(R.logo, 36 * k, 36 * k, 130 * k, 130 * k); g.restore(); }
  g.save(); g.font = F(30, k, 800); g.textBaseline = "middle"; const tx = "HUMAN NATURE #1", tw = g.measureText(tx).width; g.fillStyle = "rgba(20,14,24,.78)"; g.beginPath(); g.roundRect(182 * k, 80 * k, tw + 36 * k, 46 * k, 23 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillText(tx, 200 * k, 104 * k); g.restore(); };
const bigText = (big, small, a = 1, y = 330, col = "#ffcf4a", size = 96) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = Math.min(1, a); g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(size, k); g.lineWidth = 16 * k; g.strokeStyle = "#1a1418"; g.lineJoin = "round";
  g.strokeText(big, w / 2, y * k); g.fillStyle = col; g.fillText(big, w / 2, y * k); if (small) { g.font = F(44, k, 800); g.lineWidth = 10 * k; g.strokeText(small, w / 2, (y + 84) * k); g.fillStyle = "#fff"; g.fillText(small, w / 2, (y + 84) * k); } g.restore(); };
const nameCard = (title, sub) => (g, w) => { const k = w / 1080, x = 70 * k, y = 1420 * k; g.save(); g.font = F(46, k); const pw = Math.max(g.measureText(title).width + 80 * k, 520 * k);
  g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(x, y, pw, 112 * k, 22 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillRect(x, y, 10 * k, 112 * k);
  g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText(title, x + 34 * k, y + 40 * k); g.font = F(30, k, 700); g.fillStyle = "#ffcf4a"; g.fillText(sub, x + 34 * k, y + 82 * k); g.restore(); };
// 40 little heads, `red` of them turned red (pressed to the end)
const heads = (E, red, a) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = Math.min(1, a); g.fillStyle = "rgba(20,14,24,.82)"; g.beginPath(); g.roundRect(90 * k, 560 * k, 900 * k, 760 * k, 40 * k); g.fill();
  for (let i = 0; i < 40; i++) { const cx = (175 + (i % 8) * 104) * k, cy = (650 + Math.floor(i / 8) * 132) * k, on = i < red;
    g.fillStyle = on ? "#e0412e" : "#e9dcc6"; g.beginPath(); g.arc(cx, cy, 34 * k, 0, 6.3); g.fill(); g.fillStyle = "#1a1418"; g.beginPath(); g.arc(cx - 11 * k, cy - 4 * k, 4.5 * k, 0, 6.3); g.arc(cx + 11 * k, cy - 4 * k, 4.5 * k, 0, 6.3); g.fill();
    g.fillRect(cx - 9 * k, cy + 13 * k, 18 * k, 4 * k); g.fillStyle = on ? "#e0412e" : "#e9dcc6"; g.fillRect(cx - 24 * k, cy + 38 * k, 48 * k, 40 * k); }
  g.restore(); };
const hidden = (txt) => (g, w, h) => { const k = w / 1080; g.save(); g.globalAlpha = 0.16; g.font = F(60, k); g.textAlign = "right"; g.fillStyle = "#ffffff"; g.fillText(txt, w - 40 * k, h - 60 * k); g.restore(); };

export function frame(f, E) {
  const X = E.X, sh = shotAt(f), t = sh.t, A = [], FX = [], OV = [logoO];
  let cam, light = "interior", dof = { focus: [LAB, 1.6, -0.6], amount: 9 }, flash = 0, focusPt = [LAB, 0, 0];
  const id = (fs) => ({ blink: E.blink(f, fs), ...E.idle(f, fs) });
  const at = (s) => S_(s);
  R.strap.visible = !(sh.name === "actor" && f > at(39.6));
  switch (sh.name) {
    case "cold": { // CU teacher at the last switch, sweating
      drawPanel(29);
      cam = E.camAt(f, [{ f: 0, pos: [LAB + 0.15, 1.85, 2.6], look: [LAB, 1.35, -0.4], fov: 34 }, { f: 83, pos: [LAB + 0.05, 1.8, 2.1], look: [LAB, 1.4, -0.4] }]);
      light = "dramatic"; dof = { focus: [LAB, 1.6, -0.6], amount: 12 };
      A.push({ id: "teach", pos: [LAB, 0, -0.6], st: { face: "nervous", arms: "reach", vis: lip(E, f, "0"), sweat: true, look: -0.3, ...id(2) } });
      OV.push(bigText("450 V", "XXX", X.span(f, 4, 10), 330, "#ff5a3a", 150));
      break; }
    case "order": { // experimenter over the teacher's shoulder
      cam = E.camAt(f, [{ f: at(2.78), pos: [LAB - 0.6, 1.8, 2.6], look: [LAB + 0.5, 1.6, -1.6], fov: 32 }, { f: at(5.48), pos: [LAB - 0.5, 1.8, 2.2], look: [LAB + 0.5, 1.62, -1.6] }]);
      light = "dramatic"; dof = { focus: [LAB + 0.6, 1.7, -1.6], amount: 12 };
      A.push({ id: "exper", pos: [LAB + 0.6, 0, -1.6], st: { face: "determined", arms: "cross", vis: lip(E, f, "1"), ...id(3) } });
      A.push({ id: "teach", pos: [LAB - 0.75, 0, -0.3], st: { face: "nervous", arms: "hang", sweat: true, look: 0.6, ...id(2) } });
      break; }
    case "hook": { // wide: hand hovering over the panel, big question
      drawPanel(29);
      cam = E.camAt(f, [{ f: at(5.48), pos: [LAB, 2.1, 4.4], look: [LAB, 1.3, 0], fov: 38 }, { f: at(8.18), pos: [LAB, 2.0, 3.7], look: [LAB, 1.3, 0] }]);
      light = "dramatic";
      A.push({ id: "teach", pos: [LAB, 0, -0.6], st: { face: "nervous", arms: "reach", sweat: true, ...id(2) } });
      A.push({ id: "exper", pos: [LAB + 1.0, 0, -1.4], st: { face: "neutral", arms: "cross", ...id(3) } });
      OV.push(bigText("WOULD YOU", "", 1, 290, "#ffcf4a", 120)); OV.push(bigText("PRESS IT?", "", 1, 420, "#ff5a3a", 120));
      flash = X.span(f, at(8.18) - 6, at(8.18));
      break; }
    case "ad": { // newspaper insert, 1961
      cam = E.camAt(f, [{ f: at(8.18), pos: [OUT + 40, 1.6, 3.4], look: [OUT + 40, 1.6, 0], fov: 36 }, { f: at(11), pos: [OUT + 40, 1.65, 3.0], look: [OUT + 40, 1.7, 0] }]);
      light = "day"; dof = { focus: [OUT + 40, 1.6, 0], amount: 4 }; focusPt = [OUT + 40, 0, 0];
      OV.push(bigText("1961", "New Haven, USA", X.span(f, at(8.18), at(8.18) + 8), 1560, "#ffcf4a", 110));
      FX.push({ kind: "money", pos: [OUT + 40.3, 2.1, 0.2], size: 0.4, t: X.span(f, at(10.5), at(11)) });
      break; }
    case "queue": { // men line up at Yale
      cam = E.camAt(f, [{ f: at(11), pos: [OUT + 4, 1.9, 6], look: [OUT, 1.4, -2], fov: 40 }, { f: at(13.73), pos: [OUT + 2.5, 1.8, 5.2], look: [OUT, 1.4, -2] }]);
      light = "day"; dof = { focus: [OUT, 1.4, -2], amount: 6 }; focusPt = [OUT, 0, -2];
      QUEUE.forEach((_, i) => A.push({ id: "q" + i, pos: [OUT - 2.5 + i * 0.95, 0, -2 - i * 0.35], st: { face: i % 3 ? "neutral" : "happy", arms: i === 2 ? [[10, 4], [20, 95]] : "hang", prop: i === 2 ? { kind: "paper", hand: "r" } : undefined, ...id(10 + i) } }));
      OV.push(bigText("$4.50", "for one hour", X.span(f, at(12.2), at(12.5)), 330, "#7ad06a", 130));
      break; }
    case "draw": { // rigged draw: both slips say TEACHER
      cam = E.camAt(f, [{ f: at(13.73), pos: [LAB - 2.5, 1.7, 1.6], look: [LAB - 2.6, 1.45, -2.4], fov: 38 }, { f: at(16), pos: [LAB - 2.55, 1.7, 1.1], look: [LAB - 2.6, 1.5, -2.4] }]);
      A.push({ id: "teach", pos: [LAB - 3.1, 0, -2.2], st: { face: "happy", arms: "holdR", prop: { kind: "paper", hand: "r", text: "TEACHER" }, ...id(2) } });
      A.push({ id: "learn", pos: [LAB - 2.1, 0, -2.2], st: { face: "neutral", arms: "holdR", prop: { kind: "paper", hand: "r", text: "LEARNER" }, look: -0.4, ...id(4) } });
      A.push({ id: "exper", pos: [LAB - 2.6, 0, -3.2], st: { face: "smug", arms: "cross", ...id(3) } });
      OV.push(bigText("TEACHER", "vs LEARNER", X.span(f, at(13.9), at(14.2)), 300));
      break; }
    case "strap": { // learner strapped to a chair next door
      cam = E.camAt(f, [{ f: at(16), pos: [ROOM2 + 0.4, 1.6, 3.2], look: [ROOM2, 1.1, -0.2], fov: 38 }, { f: at(18.52), pos: [ROOM2 + 0.2, 1.5, 2.6], look: [ROOM2, 1.1, -0.2] }]);
      dof = { focus: [ROOM2, 1.1, -0.2], amount: 8 }; focusPt = [ROOM2, 0, 0];
      A.push({ id: "learn", pos: [ROOM2, 0, -0.15], st: { face: "nervous", arms: "hang", legs: "sit", look: 0.5, ...id(4) } }); // strapped
      A.push({ id: "exper", pos: [ROOM2 + 0.8, 0, -0.5], st: { face: "neutral", arms: "reach", ...id(3) } });
      break; }
    case "panel": { // dolly along the switches 15 -> 450 V
      const k = X.smooth(X.span(f, at(18.9), at(23.8))), lit = Math.round(1 + 29 * k);
      drawPanel(lit);
      cam = E.camAt(f, [{ f: at(18.52), pos: [LAB - 0.35, 1.02, 1.45], look: [LAB - 0.35, 0.92, 0.6], fov: 32, creep: 0 }, { f: at(24.2), pos: [LAB + 0.35, 1.02, 1.35], look: [LAB + 0.35, 0.92, 0.6], fov: 32 }]);
      dof = { focus: [LAB, 0.92, 0.66], amount: 7 };
      A.push({ id: "teach", pos: [LAB, 0, -0.6], st: { face: "nervous", arms: "reach", ...id(2) } });
      OV.push(bigText(`${15 * lit} V`, "", 1, 330, lit > 24 ? "#ff5a3a" : "#ffcf4a", 140));
      break; }
    case "ow": { // learner yells
      cam = E.camAt(f, [{ f: at(24.29), pos: [ROOM2 + 0.1, 1.5, 2.6], look: [ROOM2, 1.3, -0.15], fov: 32 }, { f: at(25.43), pos: [ROOM2, 1.5, 2.2], look: [ROOM2, 1.32, -0.15] }]);
      dof = { focus: [ROOM2, 1.35, -0.15], amount: 12 }; focusPt = [ROOM2, 0, 0];
      A.push({ id: "learn", pos: [ROOM2, 0, -0.15], st: { face: "scared", arms: "up", legs: "sit", vis: lip(E, f, "6"), sweat: true, ...id(4) } });
      FX.push({ kind: "burst", pos: [ROOM2 + 0.25, 1.9, 0.1], size: 0.45, t: X.span(f, at(24.29), at(24.7)), opt: { text: "OW!" } });
      OV.push(bigText("150 V", "", 1, 330, "#ff8a3a", 130));
      break; }
    case "ask": { // teacher turns to the experimenter
      cam = E.camAt(f, [{ f: at(25.43), pos: [LAB + 0.3, 1.8, 3.4], look: [LAB + 0.3, 1.45, -0.9], fov: 38 }]);
      A.push({ id: "teach", pos: [LAB - 0.2, 0, -0.6], st: { face: "nervous", arms: "shrug", vis: lip(E, f, "7"), look: 0.7, sweat: true, ...id(2) } });
      A.push({ id: "exper", pos: [LAB + 0.8, 0, -1.5], st: { face: "neutral", arms: "cross", ...id(3) } });
      break; }
    case "cont": { // experimenter, calm
      cam = E.camAt(f, [{ f: at(27.26), pos: [LAB + 0.65, 1.72, 0.4], look: [LAB + 0.6, 1.7, -1.6], fov: 30 }, { f: at(28.9), pos: [LAB + 0.62, 1.72, 0.1], look: [LAB + 0.6, 1.72, -1.6] }]);
      dof = { focus: [LAB + 0.6, 1.7, -1.6], amount: 12 };
      A.push({ id: "exper", pos: [LAB + 0.6, 0, -1.6], st: { face: "neutral", arms: "cross", vis: lip(E, f, "8"), ...id(3) } });
      break; }
    case "wall": { // 300 V: pounding on the wall, then silence
      const bang = f < at(31.4), dark = X.span(f, at(31.4), at(32.2));
      cam = E.camAt(f, [{ f: at(28.9), pos: [ROOM2 + 0.3, 1.6, 2.6], look: [ROOM2, 1.2, -0.3], fov: 38 }, { f: at(33.2), pos: [ROOM2 + 0.1, 1.5, 2.0], look: [ROOM2, 1.1, -0.3] }]);
      light = ["interior", "dramatic", dark]; dof = { focus: [ROOM2, 1.2, -0.2], amount: 10 }; focusPt = [ROOM2, 0, 0];
      if (bang && f > at(29.6)) { const sk = E.shake(f, at(29.6) + Math.floor((f - at(29.6)) / 9) * 9, 0.05, 6); cam.pos = cam.pos.map((v, i) => v + sk[i]); }
      A.push({ id: "learn", pos: [ROOM2, 0, -0.15], st: bang ? { face: "angry", arms: (Math.floor(f / 5) % 2) ? "up" : "point", legs: "sit", ...id(4) } : { face: "sleep", arms: "hang", legs: "sit", headTilt: 14, tilt: 6, blink: 1 } });
      if (bang && f > at(29.6)) FX.push({ kind: "burst", pos: [ROOM2 + 0.2, 1.95, -0.6], size: 0.5, t: ((f - at(29.6)) % 9) / 9, opt: { text: "BANG" } });
      OV.push(bigText(bang ? "300 V" : "...", "", 1, 330, "#ff5a3a", 130));
      break; }
    case "stats": { // experts guessed 1 in 1,000 -> 26 of 40
      cam = E.camAt(f, [{ f: at(33.23), pos: [LAB, 2.0, 4.4], look: [LAB, 1.3, 0], fov: 40 }]);
      A.push({ id: "teach", pos: [LAB, 0, -0.6], st: { face: "sad", arms: "reach", ...id(2) } });
      const red = Math.round(26 * X.smooth(X.span(f, at(36.6), at(38.4))));
      OV.push(heads(E, red, X.span(f, at(33.4), at(33.9))));
      OV.push(f < at(36.4) ? bigText("EXPERTS GUESSED", "1 in 1,000", 1, 330, "#ffcf4a", 80) : bigText(`${red} / 40`, "went all the way", 1, 330, "#ff5a3a", 140));
      break; }
    case "actor": { // the learner stands up, unhurt: an actor
      cam = E.camAt(f, [{ f: at(39.08), pos: [ROOM2 + 0.2, 1.6, 3.0], look: [ROOM2, 1.3, -0.2], fov: 38 }, { f: at(43.6), pos: [ROOM2, 1.6, 2.5], look: [ROOM2, 1.4, -0.2] }]);
      light = ["dramatic", "interior", X.span(f, at(39.08), at(39.6))]; focusPt = [ROOM2, 0, 0]; dof = { focus: [ROOM2, 1.3, -0.2], amount: 8 };
      const up = f > at(39.6);
      A.push({ id: "learn", pos: [ROOM2, 0, -0.15], st: up ? { face: "grin", arms: f < at(41.3) ? "wave" : "present", ...id(4) } : { face: "sleep", arms: "hang", legs: "sit", headTilt: 14, blink: 1 } });
      OV.push(f < at(41.3) ? bigText("AN ACTOR", "", X.span(f, at(39.4), at(39.8)), 330, "#7ad06a", 120) : f < at(42.2) ? bigText("FAKE SHOCKS", "", 1, 330, "#ffcf4a", 110) : bigText("REAL", "obedience", 1, 330, "#ff5a3a", 140));
      break; }
    case "refuse": { // two other teachers refuse
      drawPanel(14);
      cam = E.camAt(f, [{ f: at(43.69), pos: [LAB, 1.9, 4.2], look: [LAB, 1.4, -0.6], fov: 40 }, { f: at(48.3), pos: [LAB, 1.8, 3.6], look: [LAB, 1.45, -0.6] }]);
      const no = f > at(45.2);
      A.push({ id: "peer1", pos: [LAB - 0.85, 0, -0.5], st: { face: no ? "determined" : "nervous", arms: no ? "cross" : "hang", ...id(5) } });
      A.push({ id: "teach", pos: [LAB, 0, -0.75], st: { face: f > at(46.6) ? "determined" : "think", arms: f > at(46.6) ? "cross" : "hang", look: -0.4, ...id(2) } });
      A.push({ id: "peer2", pos: [LAB + 0.85, 0, -0.5], st: { face: no ? "angry" : "nervous", arms: no ? "cross" : "hang", ...id(6) } });
      A.push({ id: "exper", pos: [LAB + 1.6, 0, -1.6], st: { face: f > at(46.6) ? "shock" : "neutral", arms: "cross", ...id(3) } });
      if (no) FX.push({ kind: "cross", pos: [LAB, 2.05, -0.2], size: 0.45, t: X.span(f, at(45.2), at(45.6)) });
      OV.push(f < at(46.6) ? bigText("2 REFUSED", "", X.span(f, at(45), at(45.3)), 330) : bigText("9 IN 10", "stopped too", 1, 330, "#7ad06a", 140));
      break; }
    case "lesson": { // takeaway
      cam = E.camAt(f, [{ f: at(48.38), pos: [LAB + 0.1, 1.8, 3.2], look: [LAB, 1.5, -0.6], fov: 36 }, { f: at(53.6), pos: [LAB, 1.8, 2.6], look: [LAB, 1.55, -0.6] }]);
      light = "golden";
      A.push({ id: "teach", pos: [LAB, 0, -0.6], st: { face: "determined", arms: f > at(50.3) ? "up" : "point", ...id(2) } });
      OV.push(f < at(50.3) ? bigText("IF IT FEELS WRONG", "", X.span(f, at(48.6), at(49)), 330, "#ffcf4a", 84) : bigText("SAY IT", "OUT LOUD", 1, 300, "#ffcf4a", 140));
      break; }
    case "next": { // CTA, then the next teacher sits at the panel (loops into the cold open)
      drawPanel(0);
      cam = E.camAt(f, [{ f: at(53.63), pos: [LAB, 2.0, 3.6], look: [LAB, 1.3, -0.5], fov: 38 }, { f: at(55.8), pos: [LAB, 1.8, 2.8], look: [LAB, 1.4, -0.5] }, { f: END, pos: [LAB + 0.15, 1.85, 2.6], look: [LAB, 1.35, -0.4], fov: 34 }]);
      light = ["interior", "dramatic", X.span(f, at(55.8), END)];
      A.push({ id: "next", pos: [LAB, 0, -0.6], st: { face: f > at(56.5) ? "nervous" : "neutral", arms: f > at(56.5) ? "reach" : "hang", ...id(7) } });
      A.push({ id: "exper", pos: [LAB + 1.0, 0, -1.4], st: { face: "neutral", arms: "cross", ...id(3) } });
      if (f < at(55.73)) OV.push(bigText("FOLLOW", "History Sketches", 1, 330, "#ffcf4a", 120));
      if (f >= END - 30) OV.push(hidden("65%"));
      break; }
  }
  return { cam, light, dof, actors: A, fx: FX, flash, focusPt, overlay: (g, w, h, s) => OV.forEach((o) => o(g, w, h, s)) };
}
