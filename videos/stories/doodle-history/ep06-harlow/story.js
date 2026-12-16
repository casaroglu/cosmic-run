// History Sketches · Human Nature #2 · Harlow's cloth mother, 1958 (58.9 s). Cold open on the fear test, then the story from the start.
export const meta = { fps: 30, frames: 1754 };
const S_ = (s) => Math.round(s * 30);
const SHOTS = [[0, "cold"], [2.0, "sci1"], [4.49, "hook"], [7.16, "uni"], [9.2, "paper"], [12.97, "lab"], [15.69, "two"], [17.37, "wire"], [19.7, "cloth"],
  [22.45, "sci2"], [25.5, "drink"], [29.9, "bear"], [33.4, "run"], [38.5, "alone"], [40.9, "brave"], [44.2, "cruel"], [48.15, "stay"], [49.85, "hug"], [55.1, "next"]];
const END = 1754;
const shotAt = (f) => { let i = 0; while (i < SHOTS.length - 1 && f >= S_(SHOTS[i + 1][0])) i++; return { i, name: SHOTS[i][1], t: f - S_(SHOTS[i][0]) }; };
const LIPS = {"0": {"sp": "t", "t0": 0.25, "cues": [[0.0, 0.04, "X"], [0.04, 0.17, "F"], [0.17, 0.52, "B"], [0.52, 0.8, "C"], [0.8, 0.94, "G"], [0.94, 1.08, "D"], [1.08, 1.61, "B"], [1.61, 1.71, "C"], [1.71, 1.99, "B"], [1.99, 2.18, "C"], [2.18, 2.23, "E"], [2.23, 2.41, "F"], [2.41, 2.62, "B"], [2.62, 2.76, "E"], [2.76, 2.83, "G"], [2.83, 2.9, "B"], [2.9, 3.04, "F"], [3.04, 3.25, "C"], [3.25, 3.32, "D"], [3.32, 3.53, "B"], [3.53, 3.64, "A"], [3.64, 3.97, "B"], [3.97, 3.98, "X"]]}, "5": {"sp": "t", "t0": 22.453, "cues": [[0.0, 0.04, "X"], [0.04, 0.1, "G"], [0.1, 0.22, "E"], [0.22, 0.3, "A"], [0.3, 0.45, "C"], [0.45, 0.53, "A"], [0.53, 0.96, "B"], [0.96, 1.04, "A"], [1.04, 1.51, "B"], [1.51, 1.58, "E"], [1.58, 1.65, "F"], [1.65, 1.79, "B"], [1.79, 1.86, "G"], [1.86, 1.93, "B"], [1.93, 2.01, "A"], [2.01, 2.08, "C"], [2.08, 2.28, "F"], [2.28, 2.35, "C"], [2.35, 2.49, "E"], [2.49, 2.63, "F"], [2.63, 2.77, "C"], [2.77, 2.81, "X"]]}};
const lip = (f, k) => { const L = LIPS[k]; if (!L) return "X"; const t = f / 30 - L.t0; for (const c of L.cues) if (t >= c[0] && t < c[1]) return c[2]; return "X"; };
const BABY = { monkey: "#e9c9a4", skin: "#8a5a36", shirt: "#8a5a36", pants: "#7a4e2e", shoes: "#5a3a22", build: "kid", seed: 5 };
const MOM = { monkey: "#e6c39c", skin: "#7d5232", shirt: "#7d5232", pants: "#6e4628", shoes: "#4e3220", seed: 9 };
const SCI = { skin: "#f1c9a5", shirt: "#f4f1ea", jacket: "#f7f7f2", pants: "#4a4f57", tie: "#3a5a8a", hair: "part", hairCol: "#3a2a20", glasses: true, seed: 12 };
const BABIES = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => ({ ...BABY, skin: ["#8a5a36", "#7d5232", "#94633c", "#86562f"][i % 4], shirt: ["#8a5a36", "#7d5232", "#94633c", "#86562f"][i % 4], seed: 20 + i }));
const LAB = 0, OUT = 200, NEWS = 240, DARK = 120;
let R = {};
function faceTex(E, kind) { const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d");
  g.fillStyle = kind === "cloth" ? "#e9dcc0" : "#c9a87a"; g.fillRect(0, 0, 256, 256);
  g.fillStyle = "#1a1418"; for (const x of [88, 168]) { g.beginPath(); g.arc(x, 110, kind === "cloth" ? 30 : 16, 0, 6.3); g.fill(); }
  if (kind === "cloth") { g.fillStyle = "#fff"; for (const x of [96, 176]) { g.beginPath(); g.arc(x, 100, 9, 0, 6.3); g.fill(); } g.fillStyle = "#d24a3a"; g.beginPath(); g.ellipse(128, 180, 36, 14, 0, 0, 6.3); g.fill(); }
  else { g.strokeStyle = "#1a1418"; g.lineWidth = 8; g.beginPath(); g.moveTo(96, 185); g.lineTo(160, 185); g.stroke(); }
  const t = new E.THREE.CanvasTexture(c); t.colorSpace = E.THREE.SRGBColorSpace; return t; }
function gridTex(E) { const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d"); g.clearRect(0, 0, 256, 256);
  g.strokeStyle = "#9aa0a8"; g.lineWidth = 7; for (let i = 0; i <= 256; i += 32) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 256); g.stroke(); g.beginPath(); g.moveTo(0, i); g.lineTo(256, i); g.stroke(); }
  const t = new E.THREE.CanvasTexture(c); t.wrapS = t.wrapT = E.THREE.RepeatWrapping; t.repeat.set(3, 3); t.colorSpace = E.THREE.SRGBColorSpace; return t; }
function mother(E, kind, x, z, rot = 0) {  // Harlow-style surrogate: wooden base, tilted body, round head
  const g = E.group(null, [x, 0, z], rot);
  E.box(0.9, 0.08, 0.7, E.mat("#7a5232"), [0, 0, 0], { parent: g });
  const body = E.group(g, [0, 0.08, 0]); body.rotation.x = -0.35;
  if (kind === "wire") { const m = new E.THREE.MeshBasicMaterial({ map: gridTex(E), transparent: true, alphaTest: 0.3, side: E.THREE.DoubleSide });
    E.cyl(0.2, 0.24, 0.95, m, [0, 0, 0], { parent: body, seg: 16 }); E.cyl(0.03, 0.03, 0.95, E.mat("#5a5f66"), [0, 0, 0], { parent: body, seg: 6 });
    R.bottle = E.cyl(0.05, 0.05, 0.22, E.mat("#f4f1ea"), [0, 0.55, 0.2], { parent: body, seg: 10 }); R.bottle.rotation.x = 1.3; }
  else { E.cyl(0.24, 0.27, 0.95, E.mat("#d8c4a0", { map: E.T.plaster("#d8c4a0") }), [0, 0, 0], { parent: body, seg: 20 }); }
  const head = E.sphere(0.2, E.mat("#ffffff", { map: faceTex(E, kind) }), [0, 1.12, 0.02], { parent: body }); head.rotation.y = -Math.PI / 2;
  return g; }

function bear(E, x, z) { // wind-up toy bear with a drum
  const g = E.group(null, [x, 0, z]); const fur = E.mat("#8a6a4a"), ink = E.mat("#1a1418");
  E.sphere(0.22, fur, [0, 0.32, 0], { parent: g, scale: [1, 1.2, 0.9] }); E.sphere(0.16, fur, [0, 0.68, 0], { parent: g });
  for (const s of [-1, 1]) { E.sphere(0.06, fur, [s * 0.12, 0.81, 0], { parent: g }); E.sphere(0.025, ink, [s * 0.055, 0.71, 0.14], { parent: g }); }
  E.sphere(0.05, E.mat("#d9b48a"), [0, 0.64, 0.14], { parent: g }); E.sphere(0.02, ink, [0, 0.66, 0.19], { parent: g });
  const drum = E.cyl(0.16, 0.16, 0.16, E.mat("#c8321e"), [0, 0.18, 0.26], { parent: g, seg: 20 }); drum.rotation.x = Math.PI / 2;
  E.cyl(0.165, 0.165, 0.01, E.mat("#f4efe4"), [0, 0.18, 0.345], { parent: g, seg: 20, rot: [Math.PI / 2, 0, 0], center: true });
  R.sticks = [-1, 1].map((s) => { const a = E.group(g, [s * 0.18, 0.46, 0.08]); E.cyl(0.035, 0.035, 0.28, fur, [0, -0.28, 0], { parent: a, seg: 8 }); E.cyl(0.012, 0.012, 0.2, E.mat("#e9dcc6"), [0, -0.45, 0.02], { parent: a, seg: 6 }); a.rotation.x = -0.9; return a; });
  return g;
}
export function build(E) {
  const { S, T } = E;
  R.logo = new Image(); R.logo.src = "../logo.png";
  // lab: green-grey room, two mothers
  S.room({ x: LAB, w: 7, d: 6, h: 3.2, wall: T.wallpaper("#b8c2b0", "#aab4a2", "stripe"), floor: T.tiles("#d4ccb6", "#b4ac96", 8), floorRep: 0.5, window: false, door: true });
  mother(E, "wire", LAB - 0.6, -0.6); mother(E, "cloth", LAB + 0.6, -0.6);
  R.bear = bear(E, LAB - 0.2, 0.9);
  S.desk(LAB + 2.4, -2.2); S.shelf(LAB - 2.6, -2.7);
  // dark room for the later isolation tests
  S.room({ x: DARK, w: 3, d: 3, h: 2.6, wall: T.plaster("#6a6a70"), floor: T.tiles("#5a5a60", "#4a4a50", 6), floorRep: 0.5, window: false, door: false });
  // campus
  E.ground(T.grass("#7fa85a"), 240, 0.2, [OUT, -0.02, 0]); S.street({ len: 120, width: 8, z: -3, x: OUT });
  S.building(OUT, -16, { w: 26, d: 10, floors: 3, fh: 3.6, wall: "#c9b48a", roof: "#5a4a3a", win: "#8fb6d8", cols: 8 });
  E.label(T.sign("UNIVERSITY OF WISCONSIN", { bg: "#8a1a1a", fg: "#f4efe4", size: 100 }), 8, 0.9, [OUT, 4.2, -10.9]);
  for (const x of [-8, 8]) S.tree(OUT + x, -8, { s: 1.1 }); S.clouds();
  // newspaper insert
  R.ad = T.newspaper("LOVE IS JUST\nABOUT FOOD", { paper: "BABY CARE ADVICE", date: "1950s", pic: false });
  const ad = E.plane(0.9, 1.2, E.flat("#ffffff", { map: R.ad }), [NEWS, 1.6, 0]); ad.userData.noink = true;
  E.box(3, 3, 0.1, E.mat("#3a2c22", { map: T.wood("#3a2c22") }), [NEWS, 0, -0.1]);
  E.actor("baby", BABY); E.actor("mom", MOM); E.actor("sci", SCI); BABIES.forEach((b, i) => E.actor("b" + i, b));
}
const F = (px, k, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
const logoO = (g, w) => { const k = w / 1080; if (R.logo && R.logo.complete && R.logo.naturalWidth) { g.save(); g.globalAlpha = 0.92; g.drawImage(R.logo, 36 * k, 36 * k, 130 * k, 130 * k); g.restore(); }
  g.save(); g.font = F(30, k, 800); g.textBaseline = "middle"; const tx = "HUMAN NATURE #2", tw = g.measureText(tx).width; g.fillStyle = "rgba(20,14,24,.78)"; g.beginPath(); g.roundRect(182 * k, 80 * k, tw + 36 * k, 46 * k, 23 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillText(tx, 200 * k, 104 * k); g.restore(); };
const bigText = (big, small, a = 1, y = 330, col = "#ffcf4a", size = 96) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = Math.min(1, a); g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(size, k); g.lineWidth = 16 * k; g.strokeStyle = "#1a1418"; g.lineJoin = "round";
  g.strokeText(big, w / 2, y * k); g.fillStyle = col; g.fillText(big, w / 2, y * k); if (small) { g.font = F(48, k, 800); g.lineWidth = 10 * k; g.strokeText(small, w / 2, (y + 88) * k); g.fillStyle = "#fff"; g.fillText(small, w / 2, (y + 88) * k); } g.restore(); };
const hidden = (txt) => (g, w, h) => { const k = w / 1080; g.save(); g.globalAlpha = 0.16; g.font = F(60, k); g.textAlign = "right"; g.fillStyle = "#ffffff"; g.fillText(txt, w - 40 * k, h - 60 * k); g.restore(); };

export function frame(f, E) {
  const X = E.X, sh = shotAt(f), A = [], FX = [], OV = [logoO], at = S_;
  let cam, light = "interior", dof = { focus: [LAB, 0.8, -0.4], amount: 8 }, flash = 0, focusPt = [LAB, 0, 0];
  const id = (fs) => ({ blink: E.blink(f, fs), ...E.idle(f, fs) });
  const drum = (on) => { const k = on ? Math.sin(f * 1.4) : 0; R.sticks.forEach((a, i) => a.rotation.x = -0.9 + (i ? k : -k) * 0.45); };
  const cling = (x, extra = {}) => A.push({ id: "baby", pos: [x, 0.32, -0.2], scale: 0.5, st: { face: "sad", arms: "up", ...id(5), ...extra } });
  R.bear.visible = true; R.bear.position.set(LAB - 0.25, 0, 0.55); drum(false);
  switch (sh.name) {
    case "cold": { drum(true);
      cam = E.camAt(f, [{ f: 0, pos: [LAB + 0.15, 1.15, 4.0], look: [LAB + 0.2, 0.7, -0.1], fov: 38 }, { f: at(2), pos: [LAB + 0.2, 1.1, 3.5], look: [LAB + 0.25, 0.7, -0.1] }]);
      light = ["interior", "dramatic", 0.5]; dof = { focus: [LAB + 0.6, 0.8, -0.3], amount: 6 };
      cling(LAB + 0.6, { face: "scared", sweat: true });
      FX.push({ kind: "burst", pos: [LAB - 0.2, 1.2, 0.6], size: 0.28, t: (f % 8) / 8, opt: { text: "BANG" } });
      break; }
    case "sci1": drum(true);
      cam = E.camAt(f, [{ f: at(2), pos: [LAB + 1.7, 1.7, 1.2], look: [LAB + 1.6, 1.65, -0.9], fov: 32 }, { f: at(4.49), pos: [LAB + 1.68, 1.7, 0.9], look: [LAB + 1.6, 1.68, -0.9] }]);
      dof = { focus: [LAB + 1.6, 1.7, -0.9], amount: 12 };
      A.push({ id: "sci", pos: [LAB + 1.6, 0, -0.9], st: { face: "shock", arms: "point", vis: lip(f, "0"), look: -0.6, ...id(3) } });
      break;
    case "hook": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(4.49), pos: [LAB, 1.5, 4.4], look: [LAB, 0.8, -0.4], fov: 38 }, { f: at(7.16), pos: [LAB, 1.4, 3.8], look: [LAB, 0.8, -0.4] }]);
      A.push({ id: "baby", pos: [LAB, 0, 0.4], scale: 0.55, st: { face: "think", arms: "hang", look: Math.sin(f / 12), ...id(5) } });
      OV.push(bigText("FOOD", "", 1, 300, "#7ad06a", 120), bigText("or", "", 1, 400, "#ffffff", 60), bigText("A HUG?", "", X.span(f, at(5.6), at(5.9)), 490, "#ff8fb0", 120));
      flash = X.span(f, at(7.16) - 6, at(7.16));
      break;
    case "uni": light = "day";
      cam = E.camAt(f, [{ f: at(7.16), pos: [OUT + 3, 2.2, 8], look: [OUT, 3.4, -10], fov: 42 }, { f: at(9.2), pos: [OUT + 2, 2.0, 6.5], look: [OUT, 3.6, -10] }]);
      dof = { focus: [OUT, 3, -10], amount: 3 }; focusPt = [OUT, 0, -6];
      OV.push(bigText("1958", "Wisconsin, USA", X.span(f, at(7.16), at(7.5)), 1540, "#ffcf4a", 120));
      break;
    case "paper": light = "day";
      cam = E.camAt(f, [{ f: at(9.2), pos: [NEWS, 1.6, 3.4], look: [NEWS, 1.6, 0], fov: 36 }, { f: at(12.97), pos: [NEWS, 1.65, 2.9], look: [NEWS, 1.7, 0] }]);
      dof = { focus: [NEWS, 1.6, 0], amount: 4 }; focusPt = [NEWS, 0, 0];
      OV.push(bigText("LOVE = FOOD?", "what experts believed", X.span(f, at(11.8), at(12.1)), 330, "#ff5a3a", 110));
      break;
    case "lab": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(12.97), pos: [LAB, 1.6, 4.6], look: [LAB, 0.9, 0.3], fov: 40 }, { f: at(15.69), pos: [LAB, 1.5, 4.0], look: [LAB, 0.9, 0.3] }]);
      A.push({ id: "sci", pos: [LAB + 1.3, 0, -0.2], st: { face: "think", arms: "chin", ...id(3) } });
      BABIES.forEach((_, i) => { if (f > at(14.43) + i * 3) A.push({ id: "b" + i, pos: [LAB - 1.05 + (i % 4) * 0.55, 0, 0.9 + Math.floor(i / 4) * 0.5], scale: 0.42, st: { face: i % 3 ? "neutral" : "happy", arms: "hang", ...id(20 + i) } }); });
      if (f > at(14.43)) OV.push(bigText("8", "newborn monkeys", 1, 330, "#ffcf4a", 150));
      break;
    case "two": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(15.69), pos: [LAB, 1.4, 4.0], look: [LAB, 0.9, -0.5], fov: 38 }]);
      OV.push(bigText("2", "fake mothers", 1, 330, "#ffcf4a", 150));
      break;
    case "wire": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(17.37), pos: [LAB - 0.6, 1.2, 2.2], look: [LAB - 0.6, 0.8, -0.6], fov: 36 }, { f: at(19.7), pos: [LAB - 0.6, 1.15, 1.8], look: [LAB - 0.6, 0.85, -0.6] }]);
      dof = { focus: [LAB - 0.6, 0.8, -0.6], amount: 8 };
      OV.push(bigText("WIRE", "+ milk", 1, 330, "#c9d2dc", 140));
      break;
    case "cloth": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(19.7), pos: [LAB + 0.6, 1.2, 2.2], look: [LAB + 0.6, 0.8, -0.6], fov: 36 }, { f: at(22.45), pos: [LAB + 0.6, 1.15, 1.8], look: [LAB + 0.6, 0.85, -0.6] }]);
      dof = { focus: [LAB + 0.6, 0.8, -0.6], amount: 8 };
      OV.push(bigText("CLOTH", "no milk", 1, 330, "#f2dfb8", 140));
      break;
    case "sci2": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(22.45), pos: [LAB + 1.7, 1.7, 1.1], look: [LAB + 1.6, 1.6, -0.9], fov: 32 }, { f: at(25.5), pos: [LAB + 1.68, 1.7, 0.8], look: [LAB + 1.6, 1.62, -0.9] }]);
      dof = { focus: [LAB + 1.6, 1.7, -0.9], amount: 12 };
      A.push({ id: "sci", pos: [LAB + 1.6, 0, -0.9], st: { face: "neutral", arms: "holdR", prop: { kind: "paper", hand: "r", text: "4 WIRE" }, vis: lip(f, "5"), ...id(3) } });
      break;
    case "drink": { R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(25.5), pos: [LAB, 1.3, 3.4], look: [LAB, 0.7, -0.4], fov: 38 }, { f: at(29.9), pos: [LAB, 1.25, 3.0], look: [LAB, 0.7, -0.4] }]);
      const k = X.smooth(X.span(f, at(26.87), at(28.3)));
      if (f < at(28.41)) A.push({ id: "baby", pos: [LAB - 0.6 + 1.2 * k, 0, -0.05], scale: 0.5, st: { face: f < at(26.87) ? "neutral" : "happy", arms: f < at(26.87) ? "reach" : "hang", legs: k > 0 && k < 1 ? "run" : "stand", phase: f / 12, ...id(5) } });
      else { cling(LAB + 0.6, { face: "happy", blush: true }); FX.push({ kind: "hearts", pos: [LAB + 0.6, 1.25, 0], size: 0.45, t: X.span(f, at(28.41), at(29.9)) }); }
      OV.push(f < at(26.87) ? bigText("DRINK...", "", 1, 330, "#c9d2dc", 110) : bigText("...THEN HUG", "", 1, 330, "#ff8fb0", 110));
      break; }
    case "bear": { drum(f > at(31.08));
      const k = X.smooth(X.span(f, at(30.2), at(33.4))); R.bear.position.set(LAB - 0.2, 0, 1.2 - 0.8 * k);
      cam = E.camAt(f, [{ f: at(29.9), pos: [LAB - 0.2, 0.75, 3.9], look: [LAB - 0.2, 0.55, 0.6], fov: 36 }, { f: at(33.4), pos: [LAB - 0.15, 0.75, 3.3], look: [LAB - 0.2, 0.55, 0.6] }]);
      light = ["interior", "dramatic", 0.6]; dof = { focus: [LAB - 0.2, 0.5, 0.9], amount: 6 };
      if (f > at(31.08)) FX.push({ kind: "burst", pos: [LAB - 0.45, 1.05, 1.0 - 0.6 * k], size: 0.28, t: (f % 8) / 8, opt: { text: "BANG" } });
      OV.push(bigText("THE FEAR TEST", "", X.span(f, at(29.94), at(30.3)), 330, "#ff5a3a", 100));
      break; }
    case "run": { drum(f < at(36.04));
      cam = E.camAt(f, [{ f: at(33.4), pos: [LAB + 0.2, 1.2, 4.1], look: [LAB + 0.2, 0.7, -0.1], fov: 38 }, { f: at(38.5), pos: [LAB + 0.1, 1.15, 3.6], look: [LAB + 0.15, 0.7, -0.1] }]);
      const brave = f > at(36.04), k = X.smooth(X.span(f, at(36.04), at(37.2)));
      if (!brave) { cling(LAB + 0.6, { face: f < at(35.16) ? "scared" : "happy", sweat: f < at(35.16) }); OV.push(f < at(35.16) ? bigText("RUN TO MOM", "", 1, 330, "#ff8fb0", 110) : bigText("CALM", "", 1, 330, "#7ad06a", 130)); }
      else { A.push({ id: "baby", pos: [LAB + 0.6 - 0.6 * k, 0, 0.2 + 0.3 * k], scale: 0.5, st: { face: "angry", arms: f > at(37.2) ? "point" : "hang", legs: k < 1 ? "walk" : "stand", phase: f / 10, ...id(5) } });
        FX.push({ kind: "anger", pos: [LAB + 0.3, 0.95, 0.5], size: 0.25 }); OV.push(bigText("FIGHT BACK", "", 1, 330, "#ffcf4a", 110)); }
      break; }
    case "alone": { R.bear.position.set(DARK - 0.45, 0, -0.2); drum(true);
      cam = E.camAt(f, [{ f: at(38.5), pos: [DARK + 0.1, 1.1, 2.0], look: [DARK - 0.1, 0.45, -0.5], fov: 38 }]);
      light = "night"; dof = { focus: [DARK, 0.4, -0.6], amount: 6 }; focusPt = [DARK, 0, 0];
      A.push({ id: "baby", pos: [DARK, 0, -0.7], scale: 0.5, st: { face: "sad", arms: "hang", legs: "sit", tear: X.span(f, at(39), at(40.5)), ...id(5) } });
      OV.push(bigText("ALONE:", "frozen", 1, 330, "#9fb4d0", 110));
      break; }
    case "brave": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(40.9), pos: [LAB + 0.6, 1.0, 2.2], look: [LAB + 0.6, 0.85, -0.4], fov: 36 }, { f: at(44.2), pos: [LAB + 0.6, 1.0, 1.8], look: [LAB + 0.6, 0.9, -0.4] }]);
      light = "golden"; cling(LAB + 0.6, { face: "happy" });
      OV.push(f < at(42.17) ? bigText("FOOD", "kept them alive", 1, 330, "#7ad06a", 130) : bigText("TOUCH", "made them brave", 1, 330, "#ff8fb0", 140));
      break;
    case "cruel": R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(44.2), pos: [DARK, 1.4, 1.6], look: [DARK, 0.4, -0.6], fov: 40 }, { f: at(48.15), pos: [DARK, 1.2, 1.1], look: [DARK, 0.4, -0.6] }]);
      light = "night"; dof = { focus: [DARK, 0.4, -0.6], amount: 6 }; focusPt = [DARK, 0, 0];
      A.push({ id: "baby", pos: [DARK, 0, -0.7], scale: 0.5, st: { face: "sad", arms: "hang", legs: "sit", headTilt: 10, ...id(5) } });
      OV.push(f < at(46.91) ? bigText("MONTHS ALONE", "his later tests", 1, 330, "#9fb4d0", 100) : bigText("CRUEL", "", 1, 330, "#ff5a3a", 150));
      break;
    case "stay": case "hug": { R.bear.visible = false;
      cam = E.camAt(f, [{ f: at(48.15), pos: [LAB, 1.2, 4.3], look: [LAB, 0.85, 0.3], fov: 38 }, { f: at(55.1), pos: [LAB, 1.15, 3.7], look: [LAB, 0.85, 0.3] }]);
      light = "golden"; dof = { focus: [LAB, 0.9, 0.4], amount: 8 };
      A.push({ id: "mom", pos: [LAB - 0.15, 0, 0.3], scale: 0.75, st: { face: "happy", arms: "reach", ...id(9) } });
      A.push({ id: "baby", pos: [LAB + 0.05, 0.25, 0.55], scale: 0.48, st: { face: "happy", arms: "up", blush: true, ...id(5) } });
      FX.push({ kind: "hearts", pos: [LAB + 0.45, 1.2, 0.5], size: 0.4, t: (f % 60) / 60 });
      if (sh.name === "stay") OV.push(bigText("THE LESSON STAYED", "", 1, 330, "#ffcf4a", 84));
      else OV.push(f < at(51.61) ? bigText("HUG", "the people you love", 1, 330, "#ff8fb0", 150) : bigText("COMFORT > FOOD", "for young monkeys", 1, 330, "#ffcf4a", 100));
      break; }
    case "next": { const go = f > at(56.62); drum(go);
      cam = E.camAt(f, [{ f: at(55.1), pos: [LAB, 1.4, 4.6], look: [LAB + 0.2, 0.75, -0.1], fov: 38 }, { f: END, pos: [LAB + 0.15, 1.15, 4.0], look: [LAB + 0.2, 0.7, -0.1] }]);
      light = ["interior", "dramatic", X.span(f, at(56.62), END)];
      A.push({ id: "baby", pos: [LAB + 0.3, 0, 0.3], scale: 0.5, st: { face: go ? "scared" : "happy", arms: go ? "up" : "hang", ...id(5) } });
      if (go) FX.push({ kind: "burst", pos: [LAB - 0.2, 1.2, 0.6], size: 0.28, t: (f % 8) / 8, opt: { text: "BANG" } });
      if (f < at(56.62)) OV.push(bigText("FOLLOW", "History Sketches", 1, 330, "#ffcf4a", 120));
      if (f >= END - 30) OV.push(hidden("8 babies"));
      break; }
  }
  return { cam, light, dof, actors: A, fx: FX, flash, focusPt, overlay: (g, w, h, s) => OV.forEach((o) => o(g, w, h, s)) };
}
