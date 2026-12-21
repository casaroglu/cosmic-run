// I Asked Claude · LONG 16:9 (~8:50): AI in 5, 10, 20 and 50 years. Shot starts come from shots.js (work/make_shots.py).
import { SHOTS, END } from "./shots.js";
export const meta = { fps: 30, w: 1920, h: 1080, frames: END, capStyle: { y: 0.86, size: 78 } };
const S_ = (s) => Math.round(s * 30);
const shotAt = (f) => { let i = 0; while (i < SHOTS.length - 1 && f >= S_(SHOTS[i + 1][0])) i++;
  return { i, name: SHOTS[i][1], s: SHOTS[i][0], f0: S_(SHOTS[i][0]), f1: i + 1 < SHOTS.length ? S_(SHOTS[i + 1][0]) : END, t: f - S_(SHOTS[i][0]) }; };

// ---------- cast ----------
const ME = { skin: "#f1c9a5", shirt: "#ff8a5c", pants: "#2f3e6b", hair: "long", hairCol: "#5a3520", seed: 11 };
const GRAN = { skin: "#f3d2b8", dress: "#8e6bbf", shirt: "#f4efe4", hair: "bun", hairCol: "#d9d9d9", glasses: true, seed: 21 };
const SCAM = { skin: "#d9a983", shirt: "#2b2f3a", jacket: "#1f2430", pants: "#1a1d24", hat: "cap", hatCol: "#14161c", seed: 31 };
const MOM = { skin: "#e7bd98", shirt: "#3fae8f", pants: "#3a3f5a", hair: "long", hairCol: "#2a1d14", seed: 41 };
const KID = { skin: "#f1c9a5", shirt: "#ffcf4a", pants: "#3f6fb5", hair: "spiky", hairCol: "#5a3520", build: "kid", seed: 51 };
const DEV = { skin: "#c98f6a", shirt: "#5fb7a8", pants: "#2f3440", hair: "short", hairCol: "#1a1410", glasses: true, seed: 61 };
const JUN = [0, 1, 2].map((i) => ({ skin: ["#f1c9a5", "#8d5a3c", "#e7bd98"][i], shirt: ["#ff8a5c", "#8e6bbf", "#3f6fb5"][i], pants: "#2f3440", hair: ["spiky", "long", "short"][i], hairCol: ["#2a1d14", "#1a1410", "#a0703a"][i], seed: 70 + i }));
const SENIOR = { skin: "#efd2b5", shirt: "#f4f1ea", jacket: "#4c5a73", pants: "#3a4356", tie: "#b8262e", hair: "short", hairCol: "#bdbdbd", beard: "#bdbdbd", glasses: true, build: "stout", seed: 81 };
const DOC = { skin: "#d9a983", shirt: "#f4f1ea", jacket: "#f4f4f4", pants: "#4a6a8a", hair: "bun", hairCol: "#2a1d14", seed: 91 };
const ROBOT = (i) => ({ skin: "#c9d3dc", shirt: ["#8fa3b5", "#7a90a8", "#9ab0c0"][i], pants: "#5a6a7a", shoes: "#3a4450", hat: "helmet", hatCol: "#e8eef4", glasses: true, seed: 101 + i });
const ELDER = { skin: "#efd2b5", shirt: "#c9b48a", pants: "#5a4a3a", hair: "short", hairCol: "#e0e0e0", moustache: "#e0e0e0", glasses: true, build: "stout", seed: 111 };
const TYCOON = { skin: "#f1c9a5", shirt: "#f4f1ea", jacket: "#2a2a30", pants: "#2a2a30", tie: "#d4a017", hat: "tophat", hatCol: "#1a1a1a", moustache: "#3a2a20", build: "stout", seed: 121 };
const SCI = { skin: "#8d5a3c", shirt: "#f4f1ea", jacket: "#f4f4f4", pants: "#3a3f5a", hair: "short", hairCol: "#1a1410", glasses: true, seed: 131 };
const WORK = [{ skin: "#e7bd98", shirt: "#ff8a3a", pants: "#3a4356", hat: "hardhat", hatCol: "#ffcf4a", seed: 141 }, { skin: "#8d5a3c", shirt: "#5fb7a8", pants: "#5fb7a8", hair: "bun", hairCol: "#1a1410", seed: 142 },
  { skin: "#f1c9a5", shirt: "#3f6fb5", pants: "#2f3e6b", hat: "cap", hatCol: "#b8262e", moustache: "#5a3520", seed: 143 }, { skin: "#efd2b5", shirt: "#8e6bbf", pants: "#3a3f5a", hair: "long", hairCol: "#a0703a", glasses: true, seed: 144 }];
const CROWD = [0, 1, 2, 3, 4, 5].map((i) => ({ skin: ["#f1c9a5", "#d9a983", "#8d5a3c", "#f4d4b4", "#c98f6a", "#e7bd98"][i], shirt: ["#ff8a5c", "#5fb7a8", "#ffcf4a", "#8e6bbf", "#3f6fb5", "#e0574a"][i], pants: "#3a3f5a",
  hair: ["short", "long", "spiky", "bun", "part", "long"][i], hairCol: ["#2a1d14", "#5a3520", "#1a1410", "#a0703a", "#3a2a20", "#1a1410"][i], seed: 150 + i }));

const HOME = 0, GRANX = 20, DEN = 40, KIT = 60, OFF = 80, HOSP = 100, DC = 120, WARE = 140, FARM = 160, CARE = 180, LAB = 200, CTRL = 220, PARK = 240, PLAZA = 260, GAR = 280, MUS = 300;
let R = {};
function laptop(E, x, y, z, glow = "#2f7bff") { E.box(0.46, 0.03, 0.32, E.mat("#9aa1a8"), [x, y, z]); E.box(0.46, 0.3, 0.02, E.mat("#1a2030", { emissive: glow }), [x, y + 0.03, z - 0.16]); }

// ---------- v2: ana oda detayları (şehir manzarası, lamba, ışıklar, poster, bitki) ----------
function homeV2(E) {
  const { S, T, THREE } = E; let sd = 7; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const facade = (seed) => { const c = document.createElement("canvas"); c.width = 128; c.height = 256; const g = c.getContext("2d");
    g.fillStyle = ["#121833", "#161c3a", "#1a1630"][seed % 3]; g.fillRect(0, 0, 128, 256);
    for (let r = 0; r < 22; r++) for (let k = 0; k < 7; k++) { const v = rnd(); g.fillStyle = v < 0.3 ? "#ffd27a" : v < 0.36 ? "#9fd0ff" : v < 0.42 ? "#ff9a6a" : "#0d1124"; g.fillRect(8 + k * 17, 8 + r * 11, 10, 6); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const texs = [0, 1, 2, 3, 4, 5].map(facade);
  for (let i = 0; i < 46; i++) {               // şehir: pencerenin bakış çizgisi boyunca
    const z = -22 - rnd() * 80, tt = (3.2 - z) / 6.7, xc = 0.75 + 1.45 * tt, half = 0.9 * tt * 1.9;
    const x = xc + (rnd() - 0.5) * 2 * half, w = 3 + rnd() * 7, top = (1.3 - 0.08 * tt) + rnd() * (1.45 * tt) * 0.75, base = -40;
    const m = new THREE.MeshBasicMaterial({ map: texs[i % 6], fog: true }); m.color.setScalar(1.9); m.toneMapped = false;
    const geo = new THREE.BoxGeometry(w, top - base, w * 0.8); const mesh = new THREE.Mesh(geo, m); mesh.position.set(HOME + x, (top + base) / 2, z);
    geo.attributes.uv.array.forEach((v, j, arr) => { if (j % 2 === 1) arr[j] = v * (top - base) / 18; else arr[j] = v * w / 9; }); m.map.wrapS = m.map.wrapT = THREE.RepeatWrapping;
    E.scene.add(mesh);
  }
  const moon = new THREE.Mesh(new THREE.CircleGeometry(3.2, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.3, 2.0), fog: false, toneMapped: false }));
  moon.position.set(HOME + 38, 26, -150); moon.lookAt(HOME + 0.75, 1.3, 3.2); moon.userData.noink = true; E.scene.add(moon);
  // masa lambası (sıcak ışık havuzu)
  const LX = HOME + 1.2, LZ = -0.88, TOP = 0.55;
  E.cyl(0.09, 0.1, 0.03, E.mat("#2b2f3a"), [LX, TOP, LZ]); E.cyl(0.014, 0.014, 0.42, E.mat("#2b2f3a"), [LX, TOP + 0.03, LZ]);
  E.cone(0.15, 0.16, E.mat("#e0574a", { side: THREE.DoubleSide }), [LX, TOP + 0.4, LZ], { rot: [0, 0, 0] });
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.045, 16, 10), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 2.6, 1.6), toneMapped: false })); bulb.position.set(LX, TOP + 0.4, LZ); bulb.userData.noink = true; E.scene.add(bulb);
  const pl = new THREE.PointLight(0xffb066, 5, 6, 1.6); pl.position.set(LX, TOP + 0.36, LZ); E.scene.add(pl);
  R.lampKey = { pos: [LX, TOP + 0.4, LZ], color: "#ffc98a", amount: 0.45 };
  E.box(0.1, 0.11, 0.1, E.mat("#f4efe4"), [HOME + 0.85, TOP, -0.5]);      // kupa
  // peri ışıkları (bokeh için)
  const fairy = (x0, x1, y, z, n, sag) => { for (let i = 0; i <= n; i++) { const t = i / n, x = x0 + (x1 - x0) * t, yy = y - Math.sin(t * Math.PI) * sag;
    const c = ["#ffd27a", "#ff9a6a", "#fff0c0", "#9fe0ff"][i % 4], col = new THREE.Color(c).multiplyScalar(2.6);
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.028, 10, 8), new THREE.MeshBasicMaterial({ color: col, toneMapped: false })); b.position.set(HOME + x, yy, z); E.scene.add(b); } };
  fairy(-2.2, 0.9, 2.75, -3.42, 22, 0.32); fairy(1.2, 3.3, 3.0, -3.4, 14, 0.2);
  // posterler
  const poster = (draw, w, h, x, y) => { const c = document.createElement("canvas"); c.width = 256; c.height = Math.round(256 * h / w); const g = c.getContext("2d"); draw(g, c.width, c.height); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; E.label(t, w, h, [HOME + x, y, -3.44]); };
  poster((g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#2a1d5a"); gr.addColorStop(1, "#ff8a5c"); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = "#ffcf4a"; g.beginPath(); g.arc(w * 0.5, h * 0.45, w * 0.26, 0, 7); g.fill(); g.strokeStyle = "#fff3c4"; g.lineWidth = 8; g.beginPath(); g.ellipse(w * 0.5, h * 0.45, w * 0.42, w * 0.1, -0.3, 0, 7); g.stroke();
    g.fillStyle = "#fff"; for (let i = 0; i < 30; i++) g.fillRect((i * 97) % w, (i * 53) % (h * 0.8), 3, 3); g.font = "900 34px Nunito, sans-serif"; g.textAlign = "center"; g.fillText("BEYOND", w / 2, h * 0.9); }, 0.62, 0.86, -1.15, 1.75);
  poster((g, w, h) => { g.fillStyle = "#f4efe4"; g.fillRect(0, 0, w, h); g.fillStyle = "#e0574a"; g.fillRect(0, 0, w, h * 0.2); g.fillStyle = "#fff"; g.font = "900 40px Nunito, sans-serif"; g.textAlign = "center"; g.fillText("DEC", w / 2, h * 0.15);
    g.fillStyle = "#3a3f5a"; for (let r = 0; r < 5; r++) for (let k = 0; k < 7; k++) g.fillRect(14 + k * 34, h * 0.26 + r * 38, 24, 26); }, 0.42, 0.52, -0.35, 1.55);
  for (let i = 0; i < 5; i++) E.label(T.sign("", { bg: ["#ffcf4a", "#7ad06a", "#ff8a5c", "#9fd0ff", "#ffcf4a"][i], border: null }), 0.13, 0.13, [HOME + 0.15 + (i % 3) * 0.16, 1.22 + Math.floor(i / 3) * 0.16, -3.43]);
  // yerde kitap yığını + puf
  for (let i = 0; i < 5; i++) E.box(0.42 - i * 0.03, 0.07, 0.3, E.mat(["#b8262e", "#2f5fb0", "#e8a33c", "#3f8a4a", "#6a4a8a"][i]), [HOME + 2.1, i * 0.07, -1.9], { rot: [0, i * 0.25, 0] });
  E.sphere(0.5, E.mat("#4a6a8a"), [HOME + 3.1, 0.32, -2.2], { scale: [1.1, 0.65, 1] });
  // ön plan bitkisi (odak dışı, derinlik katmanı)
  E.cyl(0.2, 0.15, 0.4, E.mat("#c9764a"), [HOME - 0.35, 0, 1.75]);
  for (let i = 0; i < 11; i++) { const a = i * 2.4, tilt = 0.25 + (i % 3) * 0.12, hgt = 0.7 + (i % 4) * 0.18; E.cone(0.06, hgt, E.mat(i % 2 ? "#3f8a4a" : "#2f6f3a"), [HOME - 0.35 + Math.cos(a) * 0.08, 0.35, 1.75 + Math.sin(a) * 0.08], { rot: [Math.sin(a) * tilt, 0, -Math.cos(a) * tilt], seg: 4 }); }
}

// gündüz şehir manzarası: göz -> pencere bakış çizgisi boyunca binalar
function cityDay(E, eye, win, n = 40, seed = 3) {
  const { THREE } = E; let sd = seed * 7919 + 1; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const fac = (k) => { const c = document.createElement("canvas"); c.width = 128; c.height = 256; const g = c.getContext("2d");
    g.fillStyle = ["#d8dfe6", "#e9dcc6", "#b9c8d6", "#f0e6d2", "#c7b9a6"][k % 5]; g.fillRect(0, 0, 128, 256);
    for (let r = 0; r < 18; r++) for (let q = 0; q < 6; q++) { g.fillStyle = rnd() < 0.15 ? "#3a4a60" : ["#6f8fb0", "#8fb0d0", "#5a7898"][(r + q + k) % 3]; g.fillRect(9 + q * 19, 10 + r * 13.5, 12, 8); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };
  const texs = [0, 1, 2, 3, 4].map(fac), dx = win[0] - eye[0], dy = win[1] - eye[1], dz = win[2] - eye[2];
  for (let i = 0; i < n; i++) {
    const z = -18 - rnd() * 90, tt = (eye[2] - z) / -dz * -1 > 0 ? (z - eye[2]) / dz : 1, xc = eye[0] + dx * tt, yc = eye[1] + dy * tt, half = 0.9 * tt * 2.0;
    const x = xc + (rnd() - 0.5) * 2 * half, w = 4 + rnd() * 8, top = yc - 0.6 * tt + rnd() * 1.6 * tt, base = -30;
    const m = E.mat("#ffffff", { map: texs[i % 5] }); const geo = new THREE.BoxGeometry(w, top - base, w * 0.8);
    geo.attributes.uv.array.forEach((v, j, arr) => { arr[j] = j % 2 ? v * (top - base) / 16 : v * w / 8; });
    const mesh = new THREE.Mesh(geo, m); mesh.position.set(x, (top + base) / 2, z); mesh.castShadow = false; E.scene.add(mesh);
  }
}
function plant(E, x, z, s = 1, cols = ["#3f8a4a", "#2f6f3a"]) {
  E.cyl(0.2 * s, 0.15 * s, 0.4 * s, E.mat("#c9764a"), [x, 0, z]);
  for (let i = 0; i < 11; i++) { const a = i * 2.4, tilt = 0.25 + (i % 3) * 0.12, hgt = (0.7 + (i % 4) * 0.18) * s; E.cone(0.06 * s, hgt, E.mat(cols[i % 2]), [x + Math.cos(a) * 0.08 * s, 0.35 * s, z + Math.sin(a) * 0.08 * s], { rot: [Math.sin(a) * tilt, 0, -Math.cos(a) * tilt], seg: 4 }); }
}
// ---------- v2: ofis detayları ----------
function offV2(E) {
  const { S, T, THREE } = E, WX = OFF + 12 * 0.22;
  cityDay(E, [OFF - 0.3, 1.6, 3.2], [WX, 2.0, -3.5], 44, 5);
  // tavandan sarkan ışık barları
  for (const x of [-2.2, 0.4, 3.0]) { E.box(1.6, 0.06, 0.22, E.mat("#2b2f3a"), [OFF + x, 2.72, -1.4]); const b = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.02, 0.16), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 2.15, 2.0), toneMapped: false })); b.position.set(OFF + x, 2.71, -1.4); b.userData.noink = true; E.scene.add(b);
    for (const k of [-0.7, 0.7]) E.cyl(0.006, 0.006, 0.5, E.mat("#2b2f3a"), [OFF + x + k, 2.75, -1.4]); }
  // ofis sandalyeleri
  for (const x of [-2.2, 2.2]) { const g = E.group(null, [OFF + x, 0, -0.95]); E.cyl(0.28, 0.28, 0.04, E.mat("#2b2f3a"), [0, 0.04, 0], { parent: g }); E.cyl(0.03, 0.03, 0.42, E.mat("#9aa1a8"), [0, 0.05, 0], { parent: g }); E.box(0.5, 0.08, 0.48, E.mat("#3a4a6a"), [0, 0.46, 0], { parent: g }); E.box(0.48, 0.55, 0.07, E.mat("#3a4a6a"), [0, 0.6, 0.24], { parent: g }); }
  // beyaz tahta
  const c = document.createElement("canvas"); c.width = 512; c.height = 300; const g = c.getContext("2d"); g.fillStyle = "#fbfbf6"; g.fillRect(0, 0, 512, 300); g.lineWidth = 6; g.lineCap = "round";
  g.strokeStyle = "#2f5fb0"; g.beginPath(); g.moveTo(40, 240); g.lineTo(140, 190); g.lineTo(230, 205); g.lineTo(330, 120); g.lineTo(460, 60); g.stroke();
  g.strokeStyle = "#e0574a"; g.strokeRect(300, 170, 150, 90); g.fillStyle = "#3a3f5a"; g.font = "700 30px Nunito, sans-serif"; g.fillText("Q4 PLAN", 40, 50); g.fillText("→ ship", 320, 225);
  const wt = new THREE.CanvasTexture(c); wt.colorSpace = THREE.SRGBColorSpace; E.box(1.75, 1.05, 0.04, E.mat("#9aa1a8"), [OFF - 1.0, 1.1, -3.46]); E.label(wt, 1.65, 0.95, [OFF - 1.0, 1.625, -3.43]);
  // saat
  E.cyl(0.22, 0.22, 0.04, E.mat("#f4efe4"), [OFF + 0.9, 2.25, -3.46], { rot: [Math.PI / 2, 0, 0], center: true });
  E.box(0.02, 0.15, 0.01, E.mat("#2b2f3a"), [OFF + 0.9, 2.25, -3.42]); E.box(0.11, 0.02, 0.01, E.mat("#2b2f3a"), [OFF + 0.95, 2.25, -3.42], { center: true });
  // masa üstü: kupalar, kâğıt yığınları, ikinci ekranlar
  for (const x of [-2.2, 0, 2.2]) { E.box(0.09, 0.1, 0.09, E.mat(["#e0574a", "#ffcf4a", "#5fb7a8"][(x + 2.2) / 2.2 | 0]), [OFF + x + 0.45, 0.74, -1.3]); for (let i = 0; i < 4; i++) E.box(0.3, 0.012, 0.4, E.mat("#f4f1ea"), [OFF + x - 0.45, 0.74 + i * 0.012, -1.4], { rot: [0, i * 0.1, 0] });
    E.box(0.5, 0.32, 0.03, E.mat("#1a2030", { emissive: "#3a6ab0", glow: 1.3 }), [OFF + x + 0.05, 0.95, -1.78]); E.box(0.04, 0.2, 0.04, E.mat("#2b2f3a"), [OFF + x + 0.05, 0.74, -1.78]); }
  plant(E, OFF + 3.6, -2.6, 1.3); plant(E, OFF - 3.4, -2.8, 1.1);
  plant(E, OFF - 1.25, 2.15, 1.0);   // ön plan (odak dışı)
}

export function build(E) {
  const { S, T } = E;
  R.logo = new Image(); R.logo.src = "../logo.png";
  // HOME: ME's room at night
  S.room({ x: HOME, w: 10, d: 7, h: 3.2, wall: T.wallpaper("#3d4a7a", "#35416c", "dots"), floor: T.planks("#8a5a3a"), window: true, door: false, night: true, view: E.look !== "v1" });
  if (E.look !== "v1") homeV2(E);
  S.chair(HOME, -1.07, { col: "#e0574a" }); S.rug(HOME, -0.6, { col: "#f0b84a" }); S.shelf(HOME - 2.6, -3.2); S.shelf(HOME + 2.8, -3.2); S.hangLamp(HOME + 1.4, 3.2, -1.2, { col: "#ffcf4a" });
  S.table(HOME + 1.0, -0.7, { w: 0.6, d: 0.5, h: 0.55, col: "#7a4a2a" });
  R.phone = E.box(0.09, 0.012, 0.17, E.mat("#1a2030", { emissive: "#2f7bff" }), [HOME + 1.0, 0.55, -0.7]);
  // GRAN's living room
  S.room({ x: GRANX, w: 10, d: 7, h: 3.2, wall: T.wallpaper("#f3d9a8", "#ebcb92", "diamond"), floor: T.carpet("#9a4a4a"), window: true, door: true });
  S.chair(GRANX, -1.07, { col: "#6a8f5a" }); S.table(GRANX + 1.1, -0.7, { w: 0.7, d: 0.6, h: 0.6, col: "#7a4a2a" });
  S.frame(GRANX - 1.6, 1.9, -3.45, { w: 1.0, h: 0.8, kind: "landscape" }); S.hangLamp(GRANX, 3.2, -0.8, { col: "#d98a3a" });
  // DEN: scammer / hacker
  S.room({ x: DEN, w: 9, d: 6, h: 3.0, wall: T.plaster("#3a3540"), floor: T.planks("#3a2c22"), window: false, door: false, night: true });
  S.table(DEN, -0.2, { w: 1.6, d: 0.8, h: 0.74, col: "#2a2a30" }); laptop(E, DEN - 0.1, 0.74, -0.1);
  for (const x of [-0.7, 0.7]) E.box(0.6, 0.4, 0.05, E.mat("#1a2030", { emissive: "#1f6a3a" }), [DEN + x, 1.5, -2.9]);
  // KIT: family kitchen
  S.room({ x: KIT, w: 10, d: 7, h: 3.2, wall: T.tiles("#f4efe4", "#cfe3d8", 10), floor: T.tiles("#d8c9a8", "#b8a888", 8), window: true, door: true });
  S.table(KIT, -0.6, { w: 2.2, d: 1.0, h: 0.74, col: "#b07a4a" }); S.counter(KIT - 2.8, -3.0); S.shelf(KIT + 2.8, -3.2); S.hangLamp(KIT, 3.2, -0.6, { col: "#ffcf4a" });
  for (let i = 0; i < 7; i++) E.box(0.3, 0.06, 0.25, E.mat(["#e0574a", "#ffcf4a", "#5fb7a8", "#8e6bbf"][i % 4]), [KIT - 2 + i * 0.6, 0, 0.6 + (i % 3) * 0.3]); // mess on the floor
  // OFF: open office
  S.room({ x: OFF, w: 12, d: 7, h: 3.2, wall: T.plaster("#e8e2d4"), floor: T.carpet("#5a6a8a"), window: true, door: true, view: E.look !== "v1" });
  if (E.look !== "v1") offV2(E);
  for (const x of [-2.2, 0, 2.2]) { S.table(OFF + x, -1.5, { w: 1.4, d: 0.7, h: 0.74, col: "#c9b48a" }); laptop(E, OFF + x, 0.74, -1.45, x ? "#2f7bff" : "#5fb7a8"); }
  S.shelf(OFF - 4.6, -3.2); S.tree(OFF + 4.6, -3, { type: "round", s: 0.35 });
  E.label(T.sign("OPEN OFFICE", { bg: "#2b3a5a", fg: "#f4efe4", size: 90 }), 2.2, 0.38, [OFF, 2.6, -3.45]);
  // HOSP
  S.room({ x: HOSP, w: 10, d: 7, h: 3.2, wall: T.plaster("#cfe6ee"), floor: T.tiles("#e8eef0", "#c8d4d8", 8), window: true, door: true });
  E.box(1.4, 1.0, 0.06, E.mat("#dfefff", { emissive: "#7a9ab0" }), [HOSP + 0.9, 1.2, -3.4]);
  S.table(HOSP - 1.2, -1.2, { w: 1.2, d: 0.6, h: 0.74, col: "#9aa1a8" }); laptop(E, HOSP - 1.2, 0.74, -1.15, "#5fb7a8");
  // DC: data centre
  S.room({ x: DC, w: 10, d: 12, h: 3.6, wall: T.plaster("#5a6680"), floor: T.tiles("#8a90a0", "#6a7080", 12), window: false, door: false });
  R.leds = [];
  for (const row of [-1.6, 1.6]) for (let i = 0; i < 7; i++) { const z = -1 - i * 1.1, x = DC + row; E.box(0.8, 2.2, 0.9, E.mat("#3a4458"), [x, 0, z]);
    for (let j = 0; j < 6; j++) R.leds.push(E.box(0.04, 0.04, 0.02, E.mat("#1a3a1a", { emissive: j % 2 ? "#3fdc6a" : "#2f7bff" }), [x - Math.sign(row) * 0.41, 0.35 + j * 0.3, z + 0.2 * ((i + j) % 3 - 1)])); }
  // WARE: warehouse
  S.room({ x: WARE, w: 12, d: 9, h: 4.2, wall: T.brick("#a8584a"), floor: T.tiles("#9a9a90", "#8a8a80", 10), window: false, door: true });
  for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) S.crate(WARE - 4.5 + i * 0.9, -3.6 + (j % 2) * 0.1, { s: 0.8 });
  for (let i = 0; i < 4; i++) { E.box(0.1, 2.6, 0.1, E.mat("#3f6fb5"), [WARE + 2.5 + i * 0.6, 0, -3.2]); }
  // FARM: outdoor field
  E.ground(T.grass("#8fbf5a"), 60, 0.2, [FARM, -0.02, 0]);
  for (let r = 0; r < 6; r++) for (let c = 0; c < 9; c++) E.sphere(0.16, E.mat(c % 2 ? "#5a9a3a" : "#6aaa4a"), [FARM - 4 + c, 0.1, -2 - r * 1.2]);
  S.tree(FARM - 6, -8, { s: 1.2 }); S.tree(FARM + 6, -9, { s: 1.4 }); E.box(3, 2.4, 2.5, E.mat("#c8321e"), [FARM + 4.5, 0, -7]); E.cone(1.9, 1.2, E.mat("#5a3a2a"), [FARM + 4.5, 2.4, -7]);
  // CARE home
  S.room({ x: CARE, w: 10, d: 7, h: 3.2, wall: T.wallpaper("#e8d8f0", "#dccbe6", "stripe"), floor: T.planks("#b08a5a"), window: true, door: true });
  S.chair(CARE - 0.4, -1.07, { col: "#5fb7a8" }); S.frame(CARE + 1.4, 1.9, -3.45, { w: 1.0, h: 0.8, kind: "portrait" }); S.hangLamp(CARE, 3.2, -0.8, { col: "#f0b84a" });
  // LAB
  S.room({ x: LAB, w: 10, d: 7, h: 3.2, wall: T.tiles("#f4f8fa", "#dfe9ee", 10), floor: T.tiles("#cfd8dc", "#b8c4c8", 8), window: true, door: true });
  S.table(LAB + 0.9, -1.0, { w: 2.0, d: 0.8, h: 0.9, col: "#e8eef0" });
  R.flasks = [0, 1, 2, 3].map((i) => E.cyl(0.07, 0.13, 0.32, E.mat(["#5fb7a8", "#ff8a3a", "#8e6bbf", "#7ad06a"][i], { emissive: ["#2a6a5a", "#7a3a10", "#3a2a6a", "#2a6a2a"][i] }), [LAB + 0.2 + i * 0.45, 0.9, -1.0]));
  S.shelf(LAB - 3, -3.2);
  // CTRL: control room
  S.room({ x: CTRL, w: 12, d: 7, h: 3.4, wall: T.plaster("#2a3040"), floor: T.tiles("#4a5060", "#3a4050", 10), window: false, door: false, night: true });
  for (let i = 0; i < 5; i++) E.box(1.0, 0.6, 0.05, E.mat("#0e1420", { emissive: ["#1a3a7a", "#1f6a3a", "#7a6020", "#7a2a20", "#2a5a54"][i] }), [CTRL - 2.8 + i * 1.4, 1.9, -3.4]);
  S.table(CTRL, -1.6, { w: 4, d: 0.8, h: 0.8, col: "#3a4050" });
  // PARK: bright outdoor (village, fork, future one, the bench)
  E.ground(T.grass("#7fc85a"), 80, 0.2, [PARK, -0.02, 0]);
  S.street({ len: 30, width: 3, z: -2.5, x: PARK });
  for (const [x, z, s] of [[-5, -7, 1.2], [4, -8, 1.4], [-8, -4, 1.0], [7, -4, 1.1], [0, -11, 1.5]]) S.tree(PARK + x, z, { s });
  S.bench(PARK - 2.4, -0.9); R.sign = E.group(null, [PARK + 2.6, 0, -1.2]);
  E.cyl(0.06, 0.06, 2.3, E.mat("#6b4428"), [0, 0, 0], { parent: R.sign });
  E.box(1.3, 0.34, 0.05, E.mat("#7ad06a"), [-0.55, 1.85, 0], { parent: R.sign }); E.box(1.3, 0.34, 0.05, E.mat("#9aa1a8"), [0.55, 1.4, 0], { parent: R.sign });
  // PLAZA: grey city square (future two, surveillance)
  E.ground(T.cobble("#8a8a90"), 60, 0.2, [PLAZA, -0.02, 0]);
  S.building(PLAZA - 6, -8, { w: 6, d: 4, floors: 4, wall: "#8a8f98", roof: "#4a4f58" }); S.building(PLAZA + 6, -8, { w: 6, d: 4, floors: 5, wall: "#7a808a", roof: "#4a4f58" });
  E.box(5, 2.8, 0.2, E.mat("#0e1420", { emissive: "#1a2a4a" }), [PLAZA, 1.4, -6]);
  R.cams = [];
  for (const x of [-3.5, 3.5]) { E.cyl(0.06, 0.06, 3.0, E.mat("#3a3f46"), [PLAZA + x, 0, -2.5]); R.cams.push(E.box(0.36, 0.2, 0.2, E.mat("#e8eef4"), [PLAZA + x, 2.9, -2.4])); }
  // GAR: 1976 garage
  S.room({ x: GAR, w: 9, d: 6, h: 3.0, wall: T.planks("#9a6a3a"), floor: T.dirt ? T.dirt() : T.planks("#6a4a2a"), window: true, door: false });
  S.table(GAR + 0.8, -0.9, { w: 1.6, d: 0.8, h: 0.8, col: "#6b4428" }); E.box(0.6, 0.45, 0.5, E.mat("#d8cba8"), [GAR + 0.8, 0.8, -0.95]); E.box(0.42, 0.3, 0.02, E.mat("#10202a", { emissive: "#3fdc6a" }), [GAR + 0.8, 0.88, -0.69]);
  S.crate(GAR - 2.6, -2.2); S.barrel(GAR - 3.2, -1.2);
  // MUS: museum
  S.room({ x: MUS, w: 10, d: 7, h: 3.6, wall: T.plaster("#efe6d2"), floor: T.marble ? T.marble() : T.tiles("#e8e2d4", "#d8d2c4", 8), window: false, door: true });
  for (const x of [-1.6, 0.9]) { E.box(0.8, 1.0, 0.8, E.mat("#f4f1ea"), [MUS + x, 0, -1.2]); }
  E.box(0.36, 0.36, 0.03, E.mat("#2b3a5a"), [MUS - 1.6, 1.0, -1.2]); E.box(0.12, 0.08, 0.035, E.mat("#c9c9c9"), [MUS - 1.6, 1.25, -1.19]);
  E.box(0.5, 0.36, 0.04, E.mat("#f4efe4", { emissive: "#5fb7a8" }), [MUS + 0.9, 1.0, -1.2]);
  E.label(T.sign("FLOPPY DISK · 1971", { bg: "#2b3a5a", fg: "#f4efe4", size: 70 }), 0.9, 0.2, [MUS - 1.6, 0.6, -0.79]);
  E.label(T.sign("AI ASSISTANT · 2026", { bg: "#2b3a5a", fg: "#f4efe4", size: 70 }), 0.9, 0.2, [MUS + 0.9, 0.6, -0.79]);
  // cast
  for (const [id, sp] of [["me", ME], ["gran", GRAN], ["scam", SCAM], ["mom", MOM], ["kid", KID], ["dev", DEV], ["senior", SENIOR], ["doc", DOC], ["elder", ELDER], ["tycoon", TYCOON], ["sci", SCI]]) E.actor(id, sp);
  JUN.forEach((sp, i) => E.actor("j" + i, sp)); [0, 1, 2].forEach((i) => E.actor("r" + i, ROBOT(i))); WORK.forEach((sp, i) => E.actor("w" + i, sp)); CROWD.forEach((sp, i) => E.actor("c" + i, sp));
}

// ---------- 2D overlays (1920x1080 coordinates) ----------
const F = (px, k, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
const K = (w, h) => h / 1080;
const INK = "#1a1418";
const logoO = (g, w, h) => { const k = K(w, h); if (R.logo && R.logo.complete && R.logo.naturalWidth) { g.save(); g.globalAlpha = 0.92; g.drawImage(R.logo, 36 * k, 30 * k, 110 * k, 110 * k); g.restore(); }
  g.save(); g.font = F(28, k, 800); g.textBaseline = "middle"; const tx = R.tag || "I ASKED CLAUDE", tw = g.measureText(tx).width; g.fillStyle = "rgba(20,14,24,.78)"; g.beginPath(); g.roundRect(160 * k, 64 * k, tw + 36 * k, 44 * k, 22 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillText(tx, 178 * k, 87 * k); g.restore(); };
const bigText = (big, small, a = 1, x = 1420, y = 230, col = "#ffcf4a", size = 104) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, a); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round";
  g.font = F(size, k); const fit = Math.min(1, (x < 1100 ? 1700 : 2 * (1880 - x)) * k / (g.measureText(big).width + 20 * k)); const sc = (0.7 + 0.3 * Math.min(1, a)) * fit; g.translate(x * k, y * k); g.scale(sc, sc); g.lineWidth = 16 * k; g.strokeStyle = INK;
  g.strokeText(big, 0, 0); g.fillStyle = col; g.fillText(big, 0, 0); if (small) { g.font = F(46, k, 800); g.lineWidth = 10 * k; g.strokeText(small, 0, size * 0.85 * k); g.fillStyle = "#fff"; g.fillText(small, 0, size * 0.85 * k); } g.restore(); };
const wrap = (g, text, maxW) => { const out = []; let line = ""; for (const word of text.split(" ")) { const t = line ? line + " " + word : word; if (g.measureText(t).width > maxW && line) { out.push(line); line = word; } else line = t; } if (line) out.push(line); return out; };
const chat = (msgs, dots, alpha = 1) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha;
  const x0 = 1040 * k, y0 = 150 * k, W = 820 * k, H = 540 * k;
  g.fillStyle = "rgba(250,246,238,.96)"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(x0, y0, W, H, 34 * k); g.fill(); g.stroke();
  g.fillStyle = INK; g.beginPath(); g.roundRect(x0, y0, W, 72 * k, [34 * k, 34 * k, 0, 0]); g.fill();
  g.fillStyle = "#5fb7a8"; g.beginPath(); g.arc(x0 + 48 * k, y0 + 36 * k, 20 * k, 0, 6.3); g.fill();
  g.fillStyle = "#fff"; g.font = F(34, k); g.textBaseline = "middle"; g.fillText("Claude", x0 + 84 * k, y0 + 37 * k);
  let y = y0 + 100 * k;
  for (const [who, text, p] of msgs) { if (p <= 0) continue; const me = who === "m"; g.font = F(me ? 36 : 40, k, me ? 800 : 900);
    const L = wrap(g, text.slice(0, Math.round(text.length * Math.min(1, p))), (me ? 520 : 680) * k), lh = (me ? 46 : 52) * k, bw = Math.max(...L.map((l) => g.measureText(l).width)) + 52 * k, bh = L.length * lh + 30 * k, bx = me ? x0 + W - 28 * k - bw : x0 + 28 * k;
    g.fillStyle = me ? "#3f6fb5" : "#ffcf4a"; g.beginPath(); g.roundRect(bx, y, bw, bh, 24 * k); g.fill(); g.fillStyle = me ? "#fff" : INK; L.forEach((l, i) => g.fillText(l, bx + 26 * k, y + 15 * k + lh / 2 + i * lh)); y += bh + 22 * k; }
  if (dots) { g.fillStyle = "#e6dfd2"; g.beginPath(); g.roundRect(x0 + 28 * k, y, 160 * k, 72 * k, 24 * k); g.fill(); for (let i = 0; i < 3; i++) { g.fillStyle = "#6a6470"; g.globalAlpha = alpha * (0.4 + 0.6 * ((Math.floor(dots * 3) % 3) === i)); g.beginPath(); g.arc(x0 + (70 + i * 38) * k, y + 36 * k, 10 * k, 0, 6.3); g.fill(); } }
  g.restore(); };
// fact / list card: title, items appear at their own times (alphas), optional source line
const card = (title, items, alphas, a, x = 1440, y = 170, W = 760, col = "#ffcf4a", srcTxt = "") => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, a);
  g.font = F(40, k, 800); const lines = items.map((t) => wrap(g, t, (W - 80) * k)); const H = 110 + lines.reduce((s, L) => s + L.length * 50 + 18, 0) + (srcTxt ? 44 : 0);
  g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect((x - W / 2) * k, y * k, W * k, H * k, 30 * k); g.fill(); g.fillStyle = col; g.fillRect((x - W / 2) * k, y * k, 12 * k, H * k);
  g.textBaseline = "middle"; g.textAlign = "left"; g.fillStyle = col; g.font = F(50, k); const tf = Math.min(1, (W - 70) * k / g.measureText(title).width); g.font = F(50 * tf, k); g.fillText(title, (x - W / 2 + 40) * k, (y + 58) * k);
  let yy = y + 120; g.font = F(40, k, 800);
  lines.forEach((L, i) => { const al = Math.min(1, alphas[i] ?? 1); if (al > 0) { g.globalAlpha = Math.min(1, a) * al; g.fillStyle = "#fff"; L.forEach((l, j) => g.fillText(l, (x - W / 2 + 40) * k, (yy + j * 50) * k)); } yy += L.length * 50 + 18; });
  if (srcTxt) { g.globalAlpha = Math.min(1, a); g.font = F(26, k, 700); g.fillStyle = "#b8b0c0"; g.fillText(srcTxt, (x - W / 2 + 40) * k, (yy + 6) * k); }
  g.restore(); };
const timeline = (ps, alpha, labels = ["5 years", "10", "20", "50"], x0 = 980) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha; const xs = [0, 220, 440, 680].map((d) => x0 + 100 + d), y = 420 * k;
  g.strokeStyle = "#f4efe4"; g.lineWidth = 10 * k; g.lineCap = "round"; g.beginPath(); g.moveTo(x0 * k, y); g.lineTo((x0 + 880) * k, y); g.stroke();
  ["2031", "2036", "2046", "2076"].forEach((yr, i) => { const p = Math.min(1, ps[i]); if (p <= 0) return; const x = xs[i] * k, r = (34 + 10 * (1 - p)) * k;
    g.globalAlpha = alpha * p; g.fillStyle = ["#7ad06a", "#ffcf4a", "#ff8a3a", "#e0412e"][i]; g.strokeStyle = INK; g.lineWidth = 7 * k; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); g.stroke();
    g.font = F(54, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 12 * k; g.strokeText(yr, x, y - 90 * k); g.fillStyle = "#fff"; g.fillText(yr, x, y - 90 * k);
    g.font = F(30, k, 800); g.fillStyle = "#ffcf4a"; g.lineWidth = 8 * k; g.strokeText(labels[i], x, y + 76 * k); g.fillText(labels[i], x, y + 76 * k); });
  g.restore(); };
const noCard = (title, x, y, p, cross) => (g, w, h) => { if (p <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, p); g.translate(x * k, y * k); g.rotate(-0.04);
  g.fillStyle = "#f4efe4"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(-300 * k, -90 * k, 600 * k, 180 * k, 24 * k); g.fill(); g.stroke();
  g.fillStyle = INK; g.font = F(56, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(title, 0, 0);
  if (cross > 0) { g.globalAlpha = Math.min(1, cross * 2); g.strokeStyle = "#e0412e"; g.lineWidth = 22 * k; const s = 120 * Math.min(1, cross * 1.5) * k; g.beginPath(); g.moveTo(-s * 2, -s * 0.6); g.lineTo(s * 2, s * 0.6); g.moveTo(-s * 2, s * 0.6); g.lineTo(s * 2, -s * 0.6); g.stroke(); }
  g.restore(); };
const badge = (txt, sub, col, x, y, p) => (g, w, h) => { if (p <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, p); g.translate(x * k, y * k); const s = 0.8 + 0.2 * Math.min(1, p); g.scale(s, s);
  g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 7 * k; g.beginPath(); g.roundRect(-300 * k, -110 * k, 600 * k, 220 * k, 30 * k); g.fill(); g.stroke();
  g.fillStyle = INK; g.font = F(80, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, -24 * k); g.font = F(36, k, 800); g.fillText(sub, 0, 54 * k); g.restore(); };
const chapter = (num, year, sub, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, a);
  g.fillStyle = "rgba(20,14,24,.82)"; g.beginPath(); g.roundRect(1000 * k, 190 * k, 860 * k, 420 * k, 40 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillRect(1000 * k, 190 * k, 14 * k, 420 * k);
  g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffcf4a"; g.font = F(40, k, 800); g.fillText(num, 1430 * k, 260 * k);
  g.fillStyle = "#fff"; g.font = F(190, k); g.fillText(year, 1430 * k, 400 * k); g.fillStyle = "#cfd8ee"; g.font = F(50, k, 800); g.fillText(sub, 1430 * k, 540 * k); g.restore(); };
const waves = (p, alpha) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha;
  g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(1060 * k, 470 * k, 780 * k, 260 * k, 30 * k); g.fill();
  const wave = (x0, col, n) => { g.strokeStyle = col; g.lineWidth = 7 * k; g.lineCap = "round"; for (let i = 0; i < n; i++) { const hh = (16 + 60 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.6))) * k; g.beginPath(); g.moveTo(x0 + i * 15 * k, 590 * k - hh); g.lineTo(x0 + i * 15 * k, 590 * k + hh); g.stroke(); } };
  wave(1100 * k, "#7ad06a", 20); wave(1520 * k, "#ff5a3a", Math.round(20 * p));
  g.fillStyle = "#ffcf4a"; g.font = F(56, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("→", 1450 * k, 590 * k);
  g.font = F(30, k, 800); g.fillStyle = "#fff"; g.fillText("REAL", 1245 * k, 700 * k); g.fillText("COPY", 1665 * k, 700 * k); g.restore(); };
const call = (alpha, stamp) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha; const x0 = 1300 * k, y0 = 120 * k, W = 360 * k, H = 600 * k;
  g.fillStyle = INK; g.beginPath(); g.roundRect(x0 - 14 * k, y0 - 14 * k, W + 28 * k, H + 28 * k, 50 * k); g.fill(); g.fillStyle = "#2b3a5a"; g.beginPath(); g.roundRect(x0, y0, W, H, 40 * k); g.fill();
  g.fillStyle = "#ffcf4a"; g.beginPath(); g.arc(x0 + W / 2, y0 + 160 * k, 66 * k, 0, 6.3); g.fill(); g.fillStyle = INK; g.font = F(66, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("T", x0 + W / 2, y0 + 162 * k);
  g.fillStyle = "#fff"; g.font = F(50, k); g.fillText("Tommy", x0 + W / 2, y0 + 285 * k); g.font = F(30, k, 700); g.fillStyle = "#cfd8ee"; g.fillText("grandson · calling…", x0 + W / 2, y0 + 335 * k);
  g.fillStyle = "#e0412e"; g.beginPath(); g.arc(x0 + 100 * k, y0 + 500 * k, 46 * k, 0, 6.3); g.fill(); g.fillStyle = "#3fbf6a"; g.beginPath(); g.arc(x0 + W - 100 * k, y0 + 500 * k, 46 * k, 0, 6.3); g.fill();
  if (stamp > 0) { g.translate(x0 + W / 2, y0 + 240 * k); g.rotate(-0.25); const s = 1.6 - 0.6 * Math.min(1, stamp); g.scale(s, s); g.globalAlpha = Math.min(1, stamp * 2);
    g.strokeStyle = "#e0412e"; g.lineWidth = 12 * k; g.strokeRect(-160 * k, -66 * k, 320 * k, 132 * k); g.fillStyle = "#e0412e"; g.font = F(100, k); g.fillText("FAKE", 0, 6 * k); }
  g.restore(); };
const bars = (title, vals, labs, txts, cols, p, alpha, srcTxt, x0 = 1060, Wd = 800) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha;
  g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(x0 * k, 140 * k, Wd * k, 580 * k, 30 * k); g.fill(); g.textAlign = "center"; g.textBaseline = "middle";
  g.fillStyle = "#fff"; g.font = F(40, k); g.fillText(title, (x0 + Wd / 2) * k, 200 * k); const n = vals.length, mx = Math.max(...vals), bw = Math.min(120, (Wd - 120) / n - 20);
  for (let i = 0; i < n; i++) { const q = Math.min(1, Math.max(0, p * n - i)); if (q <= 0) continue; const x = (x0 + 60 + (i + 0.5) * (Wd - 120) / n) * k, hh = 400 * (vals[i] / mx) * q * k;
    g.fillStyle = cols[i % cols.length]; g.fillRect(x - bw / 2 * k, 650 * k - hh, bw * k, hh); g.fillStyle = "#fff"; g.font = F(30, k, 800); if (labs[i]) g.fillText(labs[i], x, 680 * k); if (txts[i]) { g.font = F(32, k); g.fillText(txts[i], x, 650 * k - hh - 24 * k); } }
  if (srcTxt) { g.font = F(24, k, 700); g.fillStyle = "#b8b0c0"; g.fillText(srcTxt, (x0 + Wd / 2) * k, 706 * k); } g.restore(); };
const weekO = (p, alpha) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha; g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(1060 * k, 420 * k, 800 * k, 260 * k, 30 * k); g.fill(); g.textAlign = "center"; g.textBaseline = "middle";
  ["MON", "TUE", "WED", "THU", "FRI"].forEach((d, i) => { const x = (1150 + i * 155) * k, on = p * 5 > i + 0.3; g.fillStyle = on ? "#3fbf6a" : "#3a3440"; g.beginPath(); g.roundRect(x - 62 * k, 460 * k, 124 * k, 180 * k, 18 * k); g.fill();
    g.fillStyle = "#fff"; g.font = F(34, k); g.fillText(d, x, 505 * k); if (on) { g.font = F(64, k); g.fillText("✓", x, 585 * k); } }); g.restore(); };
const pieO = (frac, p, x, y, r, a = 1) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = Math.min(1, a); const cx = x * k, cy = y * k, rr = r * k;
  g.fillStyle = "#3a3440"; g.beginPath(); g.arc(cx, cy, rr, 0, 6.3); g.fill(); g.fillStyle = "#3fbf6a"; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, rr, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * frac * Math.min(1, p)); g.closePath(); g.fill();
  g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.arc(cx, cy, rr, 0, 6.3); g.stroke(); g.restore(); };
const scanO = (p, alpha) => (g, w, h) => { if (alpha <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = alpha; const x0 = 1260 * k, y0 = 130 * k, W = 440 * k, H = 520 * k;
  g.fillStyle = "#0e1420"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(x0, y0, W, H, 24 * k); g.fill(); g.stroke();
  g.strokeStyle = "rgba(220,235,255,.8)"; g.lineWidth = 9 * k; const cx = x0 + W / 2; g.beginPath(); g.moveTo(cx, y0 + 70 * k); g.lineTo(cx, y0 + 450 * k); g.stroke();
  for (let i = 0; i < 6; i++) { const yy = y0 + (120 + i * 52) * k, r = (150 - Math.abs(i - 2) * 12) * k; g.beginPath(); g.ellipse(cx, yy, r, 28 * k, 0, 0.15, Math.PI - 0.15); g.stroke(); }
  if (p > 0) { g.globalAlpha = alpha * Math.min(1, p * 2); g.strokeStyle = "#ffcf4a"; g.lineWidth = 8 * k; g.beginPath(); g.arc(cx + 80 * k, y0 + 260 * k, (40 + 20 * (1 - Math.min(1, p))) * k, 0, 6.3); g.stroke();
    g.fillStyle = "#ffcf4a"; g.beginPath(); g.roundRect(x0 + 20 * k, y0 + H - 90 * k, W - 40 * k, 66 * k, 18 * k); g.fill(); g.fillStyle = INK; g.font = F(34, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("AI: 2nd opinion", cx, y0 + H - 57 * k); }
  g.restore(); };
// a ladder whose bottom rungs disappear
const ladder = (p, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = a; const x = 1450 * k;
  g.strokeStyle = "#f4efe4"; g.lineWidth = 14 * k; g.lineCap = "round"; g.beginPath(); g.moveTo(x - 110 * k, 150 * k); g.lineTo(x - 110 * k, 700 * k); g.moveTo(x + 110 * k, 150 * k); g.lineTo(x + 110 * k, 700 * k); g.stroke();
  const labs = ["SENIOR", "MID", "JUNIOR", "INTERN"]; for (let i = 0; i < 4; i++) { const yy = (230 + i * 140) * k, gone = i >= 2 && p > (i - 1.5) / 2.5; g.globalAlpha = a * (gone ? 0.15 : 1); g.strokeStyle = gone ? "#e0412e" : "#ffcf4a"; g.beginPath(); g.moveTo(x - 110 * k, yy); g.lineTo(x + 110 * k, yy); g.stroke();
    g.fillStyle = "#fff"; g.font = F(34, k); g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(labs[i], x + 150 * k, yy); }
  g.restore(); };
// 10 people icons -> 3 stay
const people = (n, keep, p, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); for (let i = 0; i < n; i++) { const x = (1100 + (i % 5) * 160) * k, y = (260 + Math.floor(i / 5) * 230) * k, on = i < keep || p < 0.05;
  g.globalAlpha = a * (on ? 1 : Math.max(0.12, 1 - p)); g.fillStyle = on ? "#ffcf4a" : "#9aa1a8"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.arc(x, y, 40 * k, 0, 6.3); g.fill(); g.stroke(); g.beginPath(); g.roundRect(x - 50 * k, y + 50 * k, 100 * k, 90 * k, 30 * k); g.fill(); g.stroke(); }
  g.restore(); };
const errorbars = (p, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = a; g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(1060 * k, 150 * k, 800 * k, 540 * k, 30 * k); g.fill();
  const xs = [1180, 1380, 1580, 1760], spread = [40, 90, 170, 250], cy = 420; g.textAlign = "center"; g.textBaseline = "middle";
  xs.forEach((x, i) => { const q = Math.min(1, Math.max(0, p * 4 - i)); if (q <= 0) return; g.globalAlpha = a * q; g.strokeStyle = "#ffcf4a"; g.lineWidth = 8 * k; const s = spread[i] * q * k; g.beginPath(); g.moveTo(x * k, cy * k - s); g.lineTo(x * k, cy * k + s); g.moveTo((x - 24) * k, cy * k - s); g.lineTo((x + 24) * k, cy * k - s); g.moveTo((x - 24) * k, cy * k + s); g.lineTo((x + 24) * k, cy * k + s); g.stroke();
    g.fillStyle = "#fff"; g.beginPath(); g.arc(x * k, cy * k, 14 * k, 0, 6.3); g.fill(); g.font = F(32, k); g.fillText(["2031", "2036", "2046", "2076"][i], x * k, 650 * k); });
  g.globalAlpha = a; g.fillStyle = "#fff"; g.font = F(38, k); g.fillText("How sure am I?", 1460 * k, 205 * k); g.restore(); };
const network = (p, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = a; const N = 16, pts = [];
  for (let i = 0; i < N; i++) pts.push([1120 + ((i * 97) % 700), 180 + ((i * 53) % 480)]);
  g.strokeStyle = "rgba(255,207,74,.6)"; g.lineWidth = 3 * k; for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) if ((i * 7 + j * 3) % 5 === 0) { g.beginPath(); g.moveTo(pts[i][0] * k, pts[i][1] * k); g.lineTo(pts[j][0] * k, pts[j][1] * k); g.stroke(); }
  pts.forEach(([x, y], i) => { g.fillStyle = i % 3 ? "#5fb7a8" : "#ff8a3a"; g.beginPath(); g.arc(x * k, y * k, 16 * k, 0, 6.3); g.fill(); });
  if (p > 0) { g.globalAlpha = a * Math.min(1, p); g.font = F(220, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 18 * k; g.strokeStyle = INK; g.strokeText("?", 1470 * k, 430 * k); g.fillStyle = "#ff5a3a"; g.fillText("?", 1470 * k, 430 * k); }
  g.restore(); };
const target = (p, a) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = a; const cx = 1440 * k, cy = 420 * k;
  ["#e0412e", "#f4efe4", "#e0412e", "#f4efe4", "#e0412e"].forEach((c, i) => { g.fillStyle = c; g.beginPath(); g.arc(cx, cy, (220 - i * 44) * k, 0, 6.3); g.fill(); });
  const q = Math.min(1, p), ax = cx + 150 * k, ay = cy - 130 * k; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.moveTo(ax + 300 * k * (1 - q), ay - 200 * k * (1 - q)); g.lineTo(ax + (300 * (1 - q) + 120) * k, ay - (200 * (1 - q) + 80) * k); g.stroke();
  g.fillStyle = INK; g.beginPath(); g.arc(ax + 300 * k * (1 - q), ay - 200 * k * (1 - q), 14 * k, 0, 6.3); g.fill();
  g.font = F(38, k); g.textAlign = "center"; g.fillStyle = "#fff"; g.lineWidth = 9 * k; g.strokeText("what we meant", cx, cy + 270 * k); g.fillText("what we meant", cx, cy + 270 * k);
  if (q >= 1) { g.fillStyle = "#ffcf4a"; g.strokeText("what we asked for", ax + 40 * k, ay - 70 * k); g.fillText("what we asked for", ax + 40 * k, ay - 70 * k); } g.restore(); };
const approve = (a, n) => (g, w, h) => { if (a <= 0) return; const k = K(w, h); g.save(); g.globalAlpha = a; g.fillStyle = "rgba(240,244,248,.96)"; g.strokeStyle = INK; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(1120 * k, 300 * k, 680 * k, 440 * k, 30 * k); g.fill(); g.stroke();
  g.fillStyle = INK; g.font = F(40, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("AI recommends:", 1460 * k, 370 * k); g.font = F(36, k, 800); g.fillStyle = "#4a4f58";
  g.fillText(["New law #" + (4812 + n), "Budget plan #" + (220 + n), "Court ruling #" + (931 + n)][n % 3], 1460 * k, 440 * k);
  g.fillStyle = "#3fbf6a"; g.beginPath(); g.roundRect(1200 * k, 520 * k, 520 * k, 130 * k, 30 * k); g.fill(); g.fillStyle = "#fff"; g.font = F(64, k); g.fillText("APPROVE ✓", 1460 * k, 587 * k); g.restore(); };
const hidden = (txt) => (g, w, h) => { const k = K(w, h); g.save(); g.globalAlpha = 0.16; g.font = F(50, k); g.textAlign = "right"; g.fillStyle = "#fff"; g.fillText(txt, w - 40 * k, h - 40 * k); g.restore(); };

// ---------- frame ----------
const nrm = (s) => s.toLowerCase().replace(/[^a-z0-9'-]/g, "");
export function frame(f, E) {
  const X = E.X, sh = shotAt(f), A = [], FX = [], OV = [logoO];
  let cam, light = "day", dof = { focus: 4, amount: 6 }, focusPt = [0, 0, 0], flash = 0;
  const id = (fs) => ({ blink: E.blink(f, fs), ...E.idle(f, fs) });
  const at = (s) => S_(s);
  // time (s) of the first spoken `word` at or after this shot's start (+ nth repeat)
  const tw = (word, n = 0, after = sh.s) => { let c = 0; for (const x of E.words) if (x.s >= after - 0.05 && nrm(x.w) === nrm(word)) { if (c++ === n) return x.s; } return sh.s + 1; };
  const from = (word, d = 8, n = 0) => X.span(f, at(tw(word, n)), at(tw(word, n)) + d);   // 0..1 ramp at a word
  const past = (word, n = 0) => f >= at(tw(word, n));
  const In = X.span(f, sh.f0, sh.f0 + 8);
  const talkAll = () => { let o = 0; for (const x of E.words) { if (x.s > sh.s + 30) break; if (f / 30 >= x.s && f / 30 < x.e) o = 1; } return o; };
  const push = (x, y, z, lx, ly, lz, fov = 34, dz = 0.4, dx = 0) => E.camAt(f, [{ f: sh.f0, pos: [x, y, z], look: [lx, ly, lz], fov }, { f: sh.f1 + 10, pos: [x + dx, y, z - dz], look: [lx + dx * 0.5, ly, lz] }]);
  // ME seated left; camera aimed right of her so the right half is free for overlays
  const meCam = (z0 = 3.2, z1 = 2.9) => E.camAt(f, [{ f: sh.f0, pos: [HOME + 0.75, 1.3, z0], look: [HOME + 0.85, 1.0, -0.6], fov: 34 }, { f: sh.f1 + 10, pos: [HOME + 0.7, 1.3, z1], look: [HOME + 0.8, 1.02, -0.6] }]);
  const meAct = (st) => A.push({ id: "me", pos: [HOME, 0, -0.6], st: { arms: "holdR", legs: "sit", prop: { kind: "phone", hand: "r" }, ...st, ...id(2) } });
  const actor = (idn, pos, st, extra = {}) => A.push({ id: idn, pos, st: { ...st, ...id(idn.length * 7 + idn.charCodeAt(0)) }, ...extra });
  R.tag = f < at(33) ? "I ASKED CLAUDE" : f < at(176) ? "I ASKED CLAUDE · 2031" : f < at(292) ? "I ASKED CLAUDE · 2036" : f < at(413) ? "I ASKED CLAUDE · 2046" : f < at(494) ? "I ASKED CLAUDE · 2076" : "I ASKED CLAUDE";
  R.phone.position.x = HOME + 1.0;
  if (R.leds) R.leds.forEach((l, i) => { l.visible = ((Math.floor(f / 6) + i * 7) % 5) !== 0; });

  switch (sh.name) {
    // ================= COLD OPEN =================
    case "ask": { cam = meCam(3.4, 3.0); light = "night";
      meAct({ face: f < at(3.3) ? "talk" : f < at(4.2) ? "think" : "shock", talk: talkAll() });
      OV.push(chat([["m", "What does the world look like in 50 years?", X.span(f, at(0.4), at(2.4))], ["c", "I don't know. And anyone who says they do is selling something.", X.span(f, at(3.83), at(6.3))]], f > at(2.6) && f < at(3.83) ? f / 12 : 0, X.span(f, at(0.15), at(0.45))));
      if (f > at(4.3)) FX.push({ kind: "exclaim", pos: [HOME + 0.35, 1.95, -0.4], size: 0.4, t: X.span(f, at(4.3), at(4.7)) }); break; }
    case "years": { cam = meCam(3.0, 2.7); light = "night";
      meAct({ face: f < at(9.9) ? "talk" : "happy", arms: f < at(9.9) ? "holdR" : "count", prop: f < at(9.9) ? { kind: "phone", hand: "r" } : undefined, talk: talkAll() });
      OV.push(timeline([9.95, 10.85, 11.49, 12.45].map((s) => X.span(f, at(s), at(s) + 7)), X.span(f, at(7.8), at(8.2))));
      if (f < at(9.9)) OV.push(bigText("EASIER?", "", X.span(f, at(8.4), at(8.8)), 1420, 640, "#ffcf4a", 90)); break; }
    case "honest": { cam = meCam(3.2, 2.9); light = "night";
      meAct({ face: "determined", arms: f < at(15.1) ? "point" : "cross", prop: undefined, talk: talkAll() });
      OV.push(bigText("BE HONEST", "", X.span(f, at(13.9), at(14.2)), 1420, 210, "#7ad06a", 110));
      OV.push(noCard("ROBOT PARADISE", 1420, 470, X.span(f, at(15.2), at(15.5)), X.span(f, at(16.0), at(16.4))));
      OV.push(noCard("SCARE FOR CLICKS", 1420, 720, X.span(f, at(16.8), at(17.1)), X.span(f, at(17.6), at(18.0)))); break; }
    case "deal": { cam = meCam(3.4, 3.1); light = "night";
      meAct({ face: f < at(20.2) ? "happy" : "think", arms: f < at(20.2) ? "holdR" : "chin", prop: f < at(20.2) ? { kind: "phone", hand: "r" } : undefined });
      OV.push(chat([["m", "Be honest. No robot paradise, no scare stories.", 1], ["c", "Deal. One warning first: I'm an AI predicting AI.", X.span(f, at(18.5), at(21.4))],
        ["c", "I might overrate my own kind, or be too careful to admit what's coming.", X.span(f, at(22.1), at(25.0))]], 0, 1));
      if (f > at(20.3)) FX.push({ kind: "question", pos: [HOME + 0.4, 1.95, -0.4], size: 0.42, t: X.span(f, at(20.3), at(20.7)) }); break; }
    case "odds": { cam = meCam(3.1, 2.8); light = "night";
      meAct({ face: "happy", arms: "hip", prop: undefined });
      OV.push(badge("ODDS", "my honest estimate", "#7ad06a", 1420, 330, from("odds")));
      OV.push(badge("GUESS", "when I'm unsure", "#ffcf4a", 1420, 640, from("guessing"))); break; }

    // ================= ME QUESTIONS (reused) =================
    case "meQ": { const v = sh.i % 3; light = "night";
      cam = v === 0 ? meCam(2.9, 2.6) : v === 1 ? E.camAt(f, [{ f: sh.f0, pos: [HOME - 0.6, 1.25, 2.6], look: [HOME + 0.2, 1.05, -0.6], fov: 32 }, { f: sh.f1 + 10, pos: [HOME - 0.55, 1.25, 2.3], look: [HOME + 0.2, 1.07, -0.6] }])
        : E.camAt(f, [{ f: sh.f0, pos: [HOME + 0.9, 1.35, 2.4], look: [HOME + 0.75, 1.1, -0.6], fov: 32 }, { f: sh.f1 + 10, pos: [HOME + 0.85, 1.35, 2.1], look: [HOME + 0.75, 1.12, -0.6] }]);
      const faces = ["think", "nervous", "wow", "talk", "determined", "sly"], arms = ["chin", "shrug", "holdR", "hip", "point", "cross"];
      meAct({ face: faces[sh.i % 6], arms: arms[(sh.i * 5) % 6], prop: arms[(sh.i * 5) % 6] === "holdR" ? { kind: "phone", hand: "r" } : undefined, talk: talkAll() });
      FX.push({ kind: "question", pos: [HOME + 0.4, 1.95, -0.4], size: 0.4, t: X.span(f, sh.f0 + 3, sh.f0 + 12) }); break; }

    // ================= CHAPTER 1: 2031 =================
    case "title1": case "title2": case "title3": case "title4": {
      const c = { title1: ["CHAPTER 1", "2031", "five years from now"], title2: ["CHAPTER 2", "2036", "ten years from now"], title3: ["CHAPTER 3", "2046", "twenty years from now"], title4: ["CHAPTER 4", "2076", "fifty years from now"] }[sh.name];
      cam = E.camAt(f, [{ f: sh.f0, pos: [HOME + 0.9, 1.4, 3.4], look: [HOME + 0.95, 0.95, -0.6], fov: 36 }, { f: sh.f1 + 10, pos: [HOME + 0.9, 1.35, 2.8], look: [HOME + 0.95, 0.95, -0.6] }]); light = "night";
      const buzz = sh.name === "title1" && past("your");
      meAct({ face: buzz ? "shock" : "talk", arms: buzz ? "up" : "hang", prop: undefined, talk: talkAll(), look: buzz ? 0.8 : 0 });
      if (buzz) { R.phone.position.x = HOME + 1.0 + 0.012 * Math.sin(f * 2.4); FX.push({ kind: "exclaim", pos: [HOME + 1.0, 0.95, -0.7], size: 0.3, t: from("your") }); OV.push(bigText("YOUR PHONE CALLS", "", from("your"), 1420, 260, "#ff5a3a", 96)); }
      else OV.push(chapter(c[0], c[1], c[2], In));
      break; }
    case "vall": { cam = push(DEN + 0.5, 1.6, 3.0, DEN + 0.9, 1.3, -0.5); light = "night"; focusPt = [DEN, 0, 0]; dof = { focus: [DEN, 1.3, -0.7], amount: 8 };
      actor("scam", [DEN - 0.2, 0, -0.8], { face: "sly", arms: "reach", look: -0.3 });
      OV.push(card("2023 · VALL-E", ["A research model copied a voice", "from a 3-second recording."], [from("model", 10), from("three", 10)], from("twenty", 8), 1440, 130, 760, "#5fb7a8", "Microsoft Research, arXiv 2301.02111"));
      OV.push(waves(from("three", 30), from("three", 8))); break; }
    case "scam": { cam = push(GRANX + 0.85, 1.35, 3.2, GRANX + 0.95, 0.95, -0.6); light = "interior"; focusPt = [GRANX, 0, 0]; dof = { focus: [GRANX, 1.2, -0.6], amount: 8 };
      const fake = past("boss"); actor("gran", [GRANX, 0, -0.6], { face: fake ? "shock" : "happy", arms: "holdR", legs: "sit", prop: { kind: "phone", hand: "r" } });
      if (!fake) FX.push({ kind: "hearts", pos: [GRANX + 0.3, 1.9, -0.4], size: 0.4, t: from("scam", 30) });
      OV.push(call(from("scam"), fake ? from("boss") : 0));
      OV.push(bigText("2031", "a free app", from("twenty"), 1000, 200, "#ffcf4a", 90)); break; }
    case "fbi": { cam = push(GRANX + 0.85, 1.4, 3.4, GRANX + 0.95, 0.95, -0.6); light = "interior"; focusPt = [GRANX, 0, 0];
      actor("gran", [GRANX, 0, -0.6], { face: "think", arms: "chin", legs: "sit" });
      OV.push(card("OFFICIAL WARNINGS", ["Fake \"family emergency\" calls", "FBI: agree on a secret family word"], [from("officials"), from("fbi")], In, 1440, 170, 760, "#ff8a3a", "FBI IC3 PSA, Dec 2024 · FTC alert, Mar 2023")); break; }
    case "pass": { cam = push(KIT, 1.7, 4.8, KIT + 0.6, 1.0, -0.6, 36); light = "golden"; focusPt = [KIT, 0, 0];
      actor("mom", [KIT - 1.1, 0, -1.35], { face: "determined", arms: "point" }); actor("kid", [KIT - 0.4, 0, 0.3], { face: "grin", arms: past("word") ? "whisper" : "cheer" });
      actor("gran", [KIT + 0.2, 0, -1.35], { face: past("word") ? "laugh" : "happy", arms: "hip", look: -0.5 });
      OV.push(bigText("FAMILY", "PASSWORD", from("password"), 1480, 230, "#7ad06a", 130));
      if (past("money")) OV.push(card("IF A CALL ASKS FOR MONEY", ["→ ask for the word"], [1], from("money"), 1480, 440, 640, "#ffcf4a")); break; }
    case "chart": { cam = push(OFF - 0.2, 1.6, 3.0, OFF + 0.5, 1.25, -1.0); light = "day"; focusPt = [OFF, 0, -1];
      actor("dev", [OFF - 0.55, 0, -0.8], { face: past("lately") ? "wow" : "think", arms: past("lately") ? "up" : "chin" });
      const v = [1, 2, 4, 8, 16, 32, 64];
      OV.push(bars("Task an AI can finish alone", v, ["'19", "", "'21", "", "'23", "", "'26"], ["", "", "", "", "", "", ""], ["#5fb7a8", "#5fb7a8", "#5fb7a8", "#5fb7a8", "#ffcf4a", "#ff8a3a", "#ff5a3a"], from("twenty", 120), from("metr"), "coding tasks · METR 2025 & 2026 updates"));
      if (past("seven")) OV.push(bigText(past("lately") ? "×2 every ~4 months" : "×2 every ~7 months", "", 1, 1460, 790 - 0, past("lately") ? "#ff8a3a" : "#ffcf4a", 56));
      if (past("minutes")) OV.push(bigText(past("hours") ? "minutes → hours" : "minutes", "", 1, 1460, 860, "#fff", 44)); break; }
    case "week": { cam = push(OFF - 0.3, 1.6, 3.2, OFF + 0.4, 1.2, -0.8); light = "day"; focusPt = [OFF, 0, -1];
      const done = past("result"); actor("dev", [OFF - 0.5, 0, -0.7], { face: done ? "laugh" : "wow", arms: done ? "cheer" : "holdR", prop: done ? undefined : { kind: "cup", hand: "r" } });
      OV.push(bigText(past("colleague") ? "A COLLEAGUE" : "A TOOL", past("colleague") ? "takes a project" : "answers a question", past("colleague") ? from("colleague") : from("tool"), 1460, 230, past("colleague") ? "#7ad06a" : "#ffcf4a", 110));
      OV.push(weekO(from("week", 60), from("week"))); if (done) FX.push({ kind: "check", pos: [OFF - 0.05, 2.1, -0.5], size: 0.45, t: from("result") }); break; }
    case "bend": { cam = push(DC, 1.7, 2.2, DC, 1.3, -6, 40, 1.2); light = "interior"; focusPt = [DC, 0, -3];
      OV.push(card("TRENDS CAN BEND", ["chips", "electricity", "money", "a wall in the research"], [from("chips"), from("electricity"), from("money"), from("wall")], In, 1440, 130, 700, "#ffcf4a"));
      if (past("odds")) { OV.push(pieO(2 / 3, from("odds", 30), 760, 420, 170, from("odds"))); OV.push(bigText("2 IN 3", "pace holds 5 more years", from("two"), 760, 680, "#7ad06a", 90)); } break; }
    case "junior": { cam = push(OFF, 1.75, 4.6, OFF - 0.8, 1.1, -0.8, 38); light = "day"; focusPt = [OFF, 0, -1];
      const props = [{ kind: "laptop", hand: "r" }, { kind: "paper", hand: "r" }, { kind: "phone", hand: "r" }], drop = past("fifth");
      JUN.forEach((_, i) => actor("j" + i, [OFF - 2.0 + i * 0.95, 0, -0.8], { face: drop ? "sad" : "neutral", arms: "holdR", prop: props[i] }));
      OV.push(bars("Employment, age 22–25", [100, 81], ["less exposed", "most exposed"], ["100", "≈ 81"], ["#5fb7a8", "#ff8a3a"], from("stanford", 40), from("stanford"), "Stanford DEL, Aug 2026", 1100, 720));
      if (past("authors")) OV.push(bigText("not widespread job loss yet", "", from("authors"), 1460, 800, "#fff", 44));
      if (past("juniors")) OV.push(bigText("tasks we gave to juniors", "", from("juniors"), 1460, 860, "#ffcf4a", 44)); break; }
    case "senior": { cam = push(OFF + 2.6, 1.6, 2.2, OFF + 3.0, 1.25, -1.0); light = "day"; focusPt = [OFF + 2.2, 0, -1];
      actor("senior", [OFF + 2.2, 0, -0.9], { face: past("fired") ? "grin" : "determined", arms: past("fired") ? "cheer" : "reach" });
      if (!past("fired")) FX.push({ kind: "lines", pos: [OFF + 2.7, 1.0, -0.6], size: 0.45, t: (f % 12) / 12 });
      OV.push(bigText(past("fired") ? "NOT FIRED" : "FASTER", "for now", past("fired") ? from("fired") : In, 1460, 300, past("fired") ? "#ffcf4a" : "#7ad06a", 130)); break; }
    case "ladder": { cam = push(OFF, 1.75, 4.4, OFF - 0.8, 1.1, -0.8, 38); light = "day";
      actor("senior", [OFF - 1.4, 0, -0.9], { face: past("seniors") ? "think" : "neutral", arms: "chin" }); actor("j1", [OFF - 0.3, 0, -0.8], { face: "sad", arms: "hang" }, { scale: 0.92 });
      OV.push(ladder(from("juniors", 40), In)); if (past("seniors")) OV.push(bigText("2040?", "", from("seniors"), 1460, 820, "#ff8a3a", 80)); break; }
    case "doctor": { cam = push(HOSP - 0.5, 1.6, 3.0, HOSP + 0.4, 1.2, -0.8); light = "day"; focusPt = [HOSP, 0, -1];
      actor("doc", [HOSP - 0.8, 0, -0.8], { face: past("expect") ? "wow" : "think", arms: past("expect") ? "point" : "chin" });
      if (!past("expect")) OV.push(card("US FDA", ["More than 1,600 AI-enabled", "medical devices authorised", "Most: reading scans"], [1, 1, from("scans")], from("regulator"), 1440, 170, 740, "#5fb7a8", "FDA AI-enabled device list, Sep 2026"));
      else OV.push(scanO(from("second", 20), from("expect"))); break; }
    case "tutor": { cam = push(KIT + 0.5, 1.3, 2.8, KIT + 0.9, 0.95, 0.2); light = "day"; focusPt = [KIT, 0, 0];
      actor("kid", [KIT + 0.2, 0, 0.3], { face: past("why") ? "laugh" : "think", arms: "holdR", prop: { kind: "laptop", hand: "r" } });
      FX.push({ kind: "question", pos: [KIT + 0.45, 1.5, 0.4], size: 0.35, t: ((f - sh.f0) % 20) / 20 });
      OV.push(bigText("A TUTOR", "that never gets tired of \"why?\"", In, 1460, 260, "#ffcf4a", 120)); break; }
    case "power": { cam = push(DC, 1.7, 2.6, DC, 1.3, -6, 40, 1.6); light = "interior"; focusPt = [DC, 0, -3];
      OV.push(bars("Data-centre electricity", [415, 945], ["2024", "2030"], ["~415 TWh", "~945 TWh"], ["#5fb7a8", "#ff8a3a"], from("twice", 30), from("international"), "IEA base case, Energy and AI (2025)", 1100, 720));
      if (past("twice")) OV.push(bigText("×2", "", from("twice"), 700, 260, "#ff8a3a", 160)); break; }
    case "trust": { cam = push(GRANX + 0.85, 1.35, 3.0, GRANX + 0.95, 0.95, -0.6); light = "interior"; focusPt = [GRANX, 0, 0];
      actor("gran", [GRANX, 0, -0.6], { face: past("nothing") ? "angry" : "nervous", arms: "cross", legs: "sit", sweat: true });
      OV.push(noCard("REAL?", 1460, 300, from("faked"), from("faked", 20) > 0.99 ? 0 : 0)); OV.push(noCard("FAKE?", 1460, 560, from("faked"), 0));
      if (past("nothing")) OV.push(bigText("BELIEVE NOTHING", "", from("nothing"), 1460, 820, "#ff5a3a", 70)); break; }
    case "take1": case "take2": case "take3": { light = "golden";
      if (sh.name === "take1") { cam = push(KIT, 1.7, 4.8, KIT + 0.6, 1.0, -0.6, 36); focusPt = [KIT, 0, 0];
        actor("j0", [KIT - 1.0, 0, -1.3], { face: "sad", arms: "hold", prop: { kind: "briefcase", hand: "r" } }); actor("gran", [KIT + 0.1, 0, -1.35], { face: "nervous", arms: "holdR", prop: { kind: "phone", hand: "r" } });
        OV.push(card("IN 5 YEARS AI TAKES…", ["your first job", "your trust in phone calls"], [from("first"), from("trust")], In, 1480, 200, 700, "#ffcf4a")); }
      else if (sh.name === "take2") { cam = push(OFF, 1.75, 4.6, OFF - 0.6, 1.1, -0.8, 38); focusPt = [OFF, 0, -1];
        actor("tycoon", [OFF - 1.6, 0, -0.9], { face: "smug", arms: "hold", prop: { kind: "money", hand: "r" } }); actor("w0", [OFF - 0.5, 0, -0.8], { face: "think", arms: "shrug" }); actor("r0", [OFF + 0.4, 0, -0.9], { face: "neutral", arms: "reach" });
        FX.push({ kind: "money", pos: [OFF - 1.5, 2.2, -0.6], size: 0.4, t: ((f - sh.f0) % 30) / 30 });
        OV.push(bigText("WHO GETS PAID?", "", from("paid"), 1460, 300, "#ffcf4a", 110)); }
      else { cam = push(CTRL, 1.6, 3.0, CTRL + 0.6, 1.3, -1.0); light = "night"; focusPt = [CTRL, 0, -1];
        actor("me", [CTRL - 0.4, 0, -1.0], { face: "determined", arms: "reach" });
        OV.push(bigText("STAY IN CHARGE", "", from("staying"), 1460, 300, "#7ad06a", 110)); }
      break; }

    // ================= CHAPTER 2: 2036 =================
    case "headline": { cam = push(OFF, 1.75, 4.6, OFF - 0.6, 1.1, -0.8, 38); light = "day"; focusPt = [OFF, 0, -1];
      actor("dev", [OFF - 2.0, 0, -0.8], { face: "wow", arms: "up" }); actor("j2", [OFF - 1.0, 0, -0.8], { face: "think", arms: "chin" });
      OV.push(card("MY HEADLINE · 2036", ["AI does most computer-only work", "better than most people doing it today"], [from("ai"), from("better")], In, 1460, 150, 760, "#ffcf4a"));
      if (past("odds")) { OV.push(badge("ODDS", "a little better than even", "#7ad06a", 1460, 600, from("odds"))); } break; }
    case "slow": { cam = push(OFF, 1.75, 4.4, OFF - 0.6, 1.1, -0.8, 38); light = "day";
      actor("dev", [OFF - 1.4, 0, -0.8], { face: "think", arms: "chin" });
      OV.push(card("WHAT SLOWS IT DOWN", ["laws", "contracts", "trust", "habit"], [from("laws"), from("contracts"), from("trust"), from("habit")], In, 1460, 150, 760, "#5fb7a8"));
      if (!past("laws")) OV.push(bigText("not overnight", "", from("overnight"), 1460, 820, "#fff", 60)); break; }
    case "team": { cam = push(OFF, 1.75, 4.6, OFF - 0.6, 1.1, -0.8, 38); light = "day";
      JUN.forEach((_, i) => actor("j" + i, [OFF - 2.0 + i * 0.8, 0, -0.8], { face: i ? "nervous" : "happy", arms: "hang" }));
      OV.push(people(10, 3, from("three", 20), In)); OV.push(bigText(past("three") ? "10 → 3" : "10", "", 1, 1460, 820, "#ffcf4a", 80)); break; }
    case "hands": { cam = push(PARK, 1.7, 4.8, PARK, 1.1, -0.8, 40); light = "day"; focusPt = [PARK, 0, -1];
      const ws = ["electricians", "nurses", "plumbers", "teachers"];
      WORK.forEach((_, i) => actor("w" + i, [PARK - 1.5 + i * 1.0, 0, -0.8], { face: past(ws[i]) ? "grin" : "neutral", arms: past(ws[i]) ? "wave" : "hang" }, { scale: past(ws[i]) ? 1.04 : 1 }));
      OV.push(bigText("HANDS + PEOPLE", "the safest jobs", In, 960, 170, "#7ad06a", 96)); break; }
    case "warehouse": { cam = push(WARE, 1.8, 4.6, WARE - 0.4, 1.2, -1.2, 40); light = "interior"; focusPt = [WARE, 0, -1];
      [0, 1, 2].forEach((i) => actor("r" + i, [WARE - 1.8 + i * 1.0, 0, -1.2 - i * 0.3], { face: "neutral", arms: "hold", legs: "walk", phase: (f / 30 + i * 0.3) % 1, prop: { kind: "bag", hand: "r" } }, { pos: [WARE - 1.8 + i * 1.0 + 0.3 * Math.sin(f / 40 + i), 0, -1.2 - i * 0.3] }));
      OV.push(bigText("ROBOTS:", "warehouses and farms", In, 1460, 220, "#ffcf4a", 96)); OV.push(bigText("predictable floor ✓", "", from("predictable"), 1460, 820, "#7ad06a", 56)); break; }
    case "kitchen": { cam = push(KIT, 1.6, 4.0, KIT + 0.5, 0.9, -0.2, 38); light = "golden"; focusPt = [KIT, 0, 0];
      actor("r1", [KIT - 0.6, 0, 0.2], { face: "shock", arms: "up", sweat: true }); actor("kid", [KIT - 1.5, 0, -1.3], { face: "laugh", arms: "point" });
      FX.push({ kind: "question", pos: [KIT - 0.3, 2.2, 0.3], size: 0.45, t: In });
      OV.push(bigText("NOT YOUR KITCHEN", "(yet)", In, 1460, 220, "#ff8a3a", 96));
      if (past("least")) OV.push(badge("GUESS", "my least sure forecast", "#ffcf4a", 1460, 620, from("least"))); break; }
    case "drug": { cam = push(LAB + 0.2, 1.6, 3.2, LAB + 0.9, 1.25, -1.0); light = "day"; focusPt = [LAB, 0, -1];
      actor("sci", [LAB - 0.6, 0, -0.6], { face: past("encouraging") ? "happy" : "think", arms: "holdR", prop: { kind: "paper", hand: "r" } });
      OV.push(card("2025 · AI-DESIGNED DRUG", ["Lung disease: pulmonary fibrosis", "Encouraging mid-stage results", "Now in a larger phase 3 trial"], [from("lung"), from("encouraging"), from("encouraging", 60)], from("twenty"), 1440, 150, 780, "#7ad06a", "Nature Medicine, 2025 · Insilico phase 3, 2026")); break; }
    case "pharmacy": { cam = push(LAB + 0.2, 1.6, 3.0, LAB + 0.9, 1.25, -1.0); light = "day";
      actor("sci", [LAB - 0.6, 0, -0.6], { face: "grin", arms: "present" });
      R.flasks.forEach((m, i) => { m.position.y = 0.9 + 0.04 * Math.abs(Math.sin(f / 8 + i)); });
      OV.push(timeline([1, 1, 0, 0], In, ["first results", "in pharmacies?", "", ""])); OV.push(bigText("~10 YEARS", "trials take time", from("ten"), 1460, 700, "#ffcf4a", 80)); break; }
    case "hack": { cam = push(DEN + 0.5, 1.6, 3.0, DEN + 0.9, 1.3, -0.5); light = "night"; focusPt = [DEN, 0, 0];
      actor("scam", [DEN - 0.2, 0, -0.8], { face: "sly", arms: "reach" });
      OV.push(bigText("1. HACKING", "at machine speed", In, 1460, 220, "#ff5a3a", 110));
      for (let i = 0; i < 12; i++) if (f > at(tw("thousands")) + i * 3) FX.push({ kind: "cross", pos: [DEN + 0.6 + (i % 4) * 0.35, 1.4 + Math.floor(i / 4) * 0.35, -0.3], size: 0.18, t: 1 }); break; }
    case "surv": { cam = push(PLAZA, 1.8, 6.0, PLAZA + 0.6, 1.6, -2.5, 40); light = "day"; focusPt = [PLAZA, 0, -2];
      CROWD.slice(0, 4).forEach((_, i) => actor("c" + i, [PLAZA - 2 + i * 0.9, 0, -1.0 - (i % 2) * 0.6], { face: "neutral", arms: "hang", legs: "walk", phase: (f / 25 + i * 0.25) % 1 }));
      R.cams.forEach((c, i) => { c.rotation.y = 0.5 * Math.sin(f / 30 + i); });
      OV.push(bigText("2. SURVEILLANCE", "", In, 1460, 200, "#ffcf4a", 100));
      if (past("watching")) OV.push(card("CAMERAS: cheap", ["Watching the footage: was expensive", "With AI: free"], [from("watching"), from("free")], from("watching"), 1460, 330, 720, "#ff8a3a")); break; }
    case "money": { cam = push(OFF, 1.75, 4.4, OFF - 0.6, 1.1, -0.8, 38); light = "day";
      actor("tycoon", [OFF - 1.6, 0, -0.9], { face: "laugh", arms: "hold", prop: { kind: "money", hand: "r" } }); actor("r0", [OFF - 0.6, 0, -0.9], { face: "neutral", arms: "reach" });
      FX.push({ kind: "money", pos: [OFF - 1.4, 2.2, -0.6], size: 0.45, t: ((f - sh.f0) % 30) / 30 });
      OV.push(bigText("3. MONEY", "flows to whoever owns the models", In, 1460, 220, "#7ad06a", 110)); break; }
    case "vote": { cam = push(PLAZA, 1.8, 5.4, PLAZA - 0.5, 1.4, -2.0, 40); light = "day";
      CROWD.forEach((_, i) => actor("c" + i, [PLAZA - 2.6 + i * 0.6, 0, -1.5 - (i % 2) * 0.5], { face: "happy", arms: past("people") ? "up" : "hang" }));
      OV.push(bigText("NOT A FORECAST", "a vote", In, 1460, 200, "#ffcf4a", 96));
      OV.push(card("PEOPLE DECIDE", ["tax rules", "ownership", "competition", "schools"], [from("tax"), from("ownership"), from("competition"), from("schools")], from("tax"), 1460, 330, 560, "#5fb7a8")); break; }
    case "pie": { cam = meCam(3.2, 2.9); light = "night"; meAct({ face: "think", arms: "chin", prop: undefined });
      const g2 = from("bigger", 30), sl = from("slice", 20);
      OV.push((g, w, h) => { const k = K(w, h); g.save(); const r = (150 + 90 * g2) * k, cx = 1460 * k, cy = 430 * k; g.fillStyle = "#e0a040"; g.strokeStyle = INK; g.lineWidth = 8 * k; g.beginPath(); g.arc(cx, cy, r, 0, 6.3); g.fill(); g.stroke();
        if (sl > 0) { g.fillStyle = "#ffcf4a"; g.beginPath(); g.moveTo(cx + 40 * k * sl, cy); g.arc(cx + 40 * k * sl, cy, r, -0.3, 0.5); g.closePath(); g.fill(); g.stroke(); g.font = F(120, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 14 * k; g.strokeText("?", cx + r + 60 * k, cy); g.fillStyle = "#ff5a3a"; g.fillText("?", cx + r + 60 * k, cy); }
        g.restore(); }); break; }
    case "map": { cam = push(PARK - 0.3, 1.6, 3.4, PARK + 0.4, 1.2, -0.8); light = "day"; focusPt = [PARK, 0, -1];
      actor("c1", [PARK - 0.6, 0, -0.8], { face: "nervous", arms: "holdR", prop: { kind: "phone", hand: "r" }, look: 0.6 }); FX.push({ kind: "question", pos: [PARK - 0.4, 2.0, -0.6], size: 0.4, t: ((f - sh.f0) % 40) / 40 });
      OV.push(bigText("SKILLS FADE", "like finding your way without a map app", In, 1460, 220, "#ffcf4a", 100)); break; }
    case "fading": { cam = push(KIT + 0.5, 1.3, 2.8, KIT + 0.9, 0.95, 0.2); light = "day";
      actor("kid", [KIT + 0.2, 0, 0.3], { face: "sleep", arms: "hang" }); FX.push({ kind: "zzz", pos: [KIT + 0.45, 1.5, 0.4], size: 0.35, t: ((f - sh.f0) % 40) / 40 });
      OV.push(bigText("FADING THINKING", "something always builds the argument", In, 1460, 220, "#ff8a3a", 96)); break; }
    case "practice": { cam = push(KIT + 0.5, 1.3, 2.8, KIT + 0.9, 0.95, 0.2); light = "day";
      actor("kid", [KIT + 0.2, 0, 0.3], { face: "determined", arms: "holdR", prop: { kind: "pen", hand: "r" } });
      if (past("purpose")) FX.push({ kind: "check", pos: [KIT + 0.5, 1.6, 0.4], size: 0.4, t: from("purpose") });
      OV.push(bigText("PRACTISE WITHOUT HELP", "on purpose, sometimes", In, 1460, 220, "#7ad06a", 90)); break; }

    // ================= CHAPTER 3: 2046 =================
    case "errorbars": { cam = meCam(3.2, 2.9); light = "night"; meAct({ face: "think", arms: "chin", prop: undefined });
      OV.push(errorbars(from("forecasts", 40), In)); if (past("guess")) OV.push(badge("GUESS", "from here on", "#ffcf4a", 1460, 840, from("guess"))); break; }
    case "village": { cam = push(PARK, 1.5, 3.6, PARK + 0.6, 1.0, -0.6, 38); light = "day"; focusPt = [PARK, 0, -1];
      actor("kid", [PARK - 0.3, 0, -0.6], { face: "laugh", arms: "holdR", prop: { kind: "laptop", hand: "r" } }); actor("c2", [PARK - 1.1, 0, -0.9], { face: "happy", arms: "hang" }, { scale: 0.85 });
      OV.push(card("GROWING UP WITH…", ["a tutor", "a translator", "an assistant in every device"], [from("tutor"), from("translator"), from("assistant")], from("kids"), 1460, 150, 680, "#7ad06a"));
      if (!past("kids")) OV.push(bigText("THE LAST GENERATION", "that learned without AI", In, 1460, 260, "#ffcf4a", 90)); break; }
    case "farm": { cam = push(FARM, 1.9, 5.0, FARM + 0.6, 1.1, -2, 40); light = "day"; focusPt = [FARM, 0, -2];
      [0, 1, 2].forEach((i) => actor("r" + i, [FARM - 1.8 + i * 1.1, 0, -1.4 - i * 0.6], { face: "happy", arms: i === 1 ? "hold" : "reach", prop: i === 1 ? { kind: "bag", hand: "r" } : undefined }));
      OV.push(card("ROBOTS DO PHYSICAL WORK", ["farms", "building sites", "warehouses", "care homes"], [from("farms"), from("building"), from("warehouses"), from("care")], In, 1460, 150, 680, "#ffcf4a")); break; }
    case "care": { cam = push(CARE + 0.2, 1.45, 3.4, CARE + 0.8, 1.0, -0.8); light = "interior"; focusPt = [CARE, 0, -1];
      actor("elder", [CARE - 0.4, 0, -0.6], { face: "happy", arms: "hang", legs: "sit" }); actor("r0", [CARE + 0.35, 0, -0.7], { face: "happy", arms: "holdR", prop: { kind: "cup", hand: "r" } });
      if (past("only")) FX.push({ kind: "hearts", pos: [CARE, 1.9, -0.5], size: 0.4, t: from("only", 20) });
      OV.push(card("JAPAN", ["almost 3 in 10 people are over 65"], [1], from("japan"), 1460, 150, 680, "#ff8a3a", "Japan statistics bureau, Sep 2026: 29.6%"));
      if (past("hands")) OV.push(bigText("NOT ENOUGH YOUNG HANDS", "", from("hands"), 1460, 560, "#fff", 60)); break; }
    case "science": { cam = push(LAB + 0.2, 1.6, 3.2, LAB + 0.9, 1.25, -1.0); light = "day"; focusPt = [LAB, 0, -1];
      actor("sci", [LAB - 0.6, 0, -0.6], { face: past("miracle") ? "wow" : "happy", arms: past("breakthrough") ? "up" : "chin" });
      R.flasks.forEach((m, i) => { m.position.y = 0.9 + 0.05 * Math.abs(Math.sin(f / 7 + i)); });
      if (past("breakthrough")) FX.push({ kind: "idea", pos: [LAB - 0.3, 2.1, -0.4], size: 0.45, t: from("breakthrough") });
      OV.push(card("DECADES → YEARS", ["materials", "batteries", "medicines tailored to you"], [from("materials"), from("batteries"), from("medicines")], In, 1460, 150, 680, "#5fb7a8")); break; }
    case "meaning": { cam = push(PARK - 2.0, 1.4, 2.6, PARK - 1.6, 1.0, -0.9); light = "golden"; focusPt = [PARK - 2.4, 0, -1];
      actor("senior", [PARK - 2.4, 0, -0.55], { face: "sad", arms: "hang", legs: "sit" });
      OV.push(card("IF WORK DISAPPEARS…", ["pay", "routine", "meaning"], [from("pay"), from("routine"), from("meaning")], In, 1460, 150, 600, "#ff8a3a"));
      if (past("mailed")) OV.push(bigText("can't be mailed to you", "", from("mailed"), 1460, 620, "#fff", 56)); break; }
    case "grid": { cam = push(CTRL, 1.6, 3.4, CTRL + 0.6, 1.4, -2.0, 38); light = "night"; focusPt = [CTRL, 0, -1];
      actor("me", [CTRL - 0.6, 0, -0.9], { face: past("doesn't") ? "shock" : "think", arms: "chin" });
      OV.push(network(from("understands"), In)); OV.push(bigText("2. COMPLEXITY", "", In, 1460, 140, "#ffcf4a", 80));
      if (past("doesn't")) flash = Math.max(0, 1 - X.span(f, at(tw("doesn't")), at(tw("doesn't")) + 10)) * 0.5; break; }
    case "power3": { cam = push(PLAZA, 1.8, 5.4, PLAZA - 0.5, 1.4, -2.0, 40); light = "day";
      actor("tycoon", [PLAZA - 1.6, 0, -1.2], { face: "smug", arms: "cross" }, { scale: 1.35 });
      CROWD.slice(0, 4).forEach((_, i) => actor("c" + i, [PLAZA - 0.4 + i * 0.5, 0, -1.4], { face: "nervous", arms: "hang" }, { scale: 0.75 }));
      OV.push(bigText("3. POWER", "tools smarter than any expert", In, 1460, 200, "#ff5a3a", 100));
      if (past("history")) OV.push(bigText("rarely used gently", "", from("history"), 1460, 700, "#fff", 56)); break; }
    case "rogue": { cam = meCam(3.2, 2.9); light = "night"; meAct({ face: past("seriously") ? "determined" : "think", arms: "chin", prop: undefined });
      if (!past("quieter")) OV.push(noCard("RED EYES", 1460, 400, In, from("red")));
      else OV.push(target(from("slightly", 20), from("quieter")));
      if (past("seriously")) OV.push(bigText("I'M AN AI SAYING IT", "", from("ai", 8, 1), 1460, 850 - 30, "#ffcf4a", 60)); break; }
    case "noodds": { cam = meCam(3.2, 2.9); light = "night"; meAct({ face: "think", arms: "shrug", prop: undefined });
      OV.push(badge("ODDS: ?", "no honest number", "#9aa1a8", 1460, 300, In));
      if (past("understand")) OV.push(card("WHAT I CAN SAY", ["Understanding these systems", "may be this century's most important work"], [from("understand"), from("research")], from("understand"), 1460, 480, 760, "#7ad06a")); break; }

    // ================= CHAPTER 4: 2076 =================
    case "y1976": { cam = push(GAR + 0.2, 1.5, 3.2, GAR + 0.9, 1.1, -0.9); light = "golden"; focusPt = [GAR, 0, -1];
      actor("dev", [GAR - 0.5, 0, -0.7], { face: "happy", arms: "present" }, {});
      OV.push(chapter("50 YEARS AGO", "1976", "a computer company starts", from("fifty", 8)));
      if (past("pocket")) OV.push(bigText("a computer in every pocket?", "almost nobody imagined it", from("pocket"), 1430, 760, "#ffcf4a", 56)); break; }
    case "seller": { cam = push(PLAZA, 1.7, 4.4, PLAZA - 0.3, 1.2, -1.5, 38); light = "day";
      actor("tycoon", [PLAZA - 1.0, 0, -1.2], { face: "sly", arms: "present", prop: { kind: "sign", hand: "r", text: "THE FUTURE $$$" } });
      OV.push(card("A CONFIDENT 50-YEAR FORECAST?", ["guessing", "or selling"], [from("guessing"), from("selling")], In, 1460, 200, 760, "#ff8a3a")); break; }
    case "fork": { cam = push(PARK + 1.6, 1.6, 3.6, PARK + 2.2, 1.4, -1.2, 38); light = "day"; focusPt = [PARK + 2.6, 0, -1];
      actor("me", [PARK + 1.6, 0, -0.6], { face: "think", arms: "chin", look: 0.6 });
      OV.push(bigText("TWO FUTURES", "not one", In, 1500, 200, "#ffcf4a", 110)); break; }
    case "future1": { cam = push(PARK, 1.7, 5.0, PARK, 1.2, -1.0, 40); light = "day"; focusPt = [PARK, 0, -1];
      actor("elder", [PARK - 1.8, 0, -0.9], { face: "laugh", arms: "wave" }); actor("kid", [PARK - 0.9, 0, -0.4], { face: "laugh", arms: "cheer" }); actor("mom", [PARK + 0.1, 0, -1.0], { face: "happy", arms: "hip" });
      actor("r2", [PARK + 1.0, 0, -1.6], { face: "happy", arms: "hold", prop: { kind: "bag", hand: "r" } });
      FX.push({ kind: "sparkle", pos: [PARK, 2.3, -0.8], size: 0.6, t: ((f - sh.f0) % 45) / 45 });
      OV.push(card("FUTURE ONE", ["most diseases curable or manageable", "machines do dangerous, dull, heavy work", "cheap energy and food", "work you choose, not need"], [from("diseases"), from("machines"), from("energy"), from("choose")], In, 1500, 130, 760, "#7ad06a")); break; }
    case "future2": { cam = push(PLAZA, 1.8, 5.6, PLAZA - 0.5, 1.4, -2.0, 40); light = "golden"; focusPt = [PLAZA, 0, -2];
      CROWD.forEach((_, i) => actor("c" + i, [PLAZA - 2.6 + i * 0.6, 0, -1.4 - (i % 2) * 0.5], { face: past("convenience") ? "neutral" : "think", arms: "holdR", prop: { kind: "phone", hand: "r" }, look: 0.3 }));
      OV.push(bigText("FUTURE TWO", past("convenience") ? "not war · convenience" : "humans no longer decide", In, 1460, 140, "#ff8a3a", 90));
      if (past("handed")) OV.push(approve(from("handed"), Math.floor((f - at(tw("handed"))) / 25)));
      if (past("nobody")) OV.push(bigText("nobody chose it", "we just never chose against it", from("nobody"), 1460, 800, "#fff", 56)); break; }
    case "mix": { cam = push(PARK + 1.6, 1.6, 3.6, PARK + 2.2, 1.4, -1.2, 38); light = "golden";
      actor("me", [PARK + 1.6, 0, -0.6], { face: "think", arms: "shrug" });
      OV.push(bigText("BOTH POSSIBLE", "a mixture is most likely", In, 1500, 200, "#ffcf4a", 100)); break; }
    case "decide": { cam = meCam(3.2, 2.9); light = "night"; meAct({ face: "determined", arms: "point", prop: undefined });
      OV.push(bigText("DECIDED IN THE NEXT 10 YEARS", "", In, 1460, 190, "#7ad06a", 64));
      OV.push(card("WHAT DECIDES IT", ["the rules we write", "who builds these systems", "whether they can be checked", "curious, not just comfortable"], [from("rules"), from("builds"), from("checked"), from("curious")], from("rules"), 1460, 270, 760, "#ffcf4a")); break; }
    case "museum": { cam = push(MUS - 0.3, 1.5, 3.4, MUS - 0.2, 1.1, -1.2, 38); light = "interior"; focusPt = [MUS, 0, -1];
      actor("kid", [MUS - 0.35, 0, -0.4], { face: past("useful") ? "happy" : "wow", arms: "point" }, { yaw: -0.5 });
      if (past("useful")) OV.push(bigText("I hope I was useful.", "", from("useful"), 1460, 200, "#ffcf4a", 70)); break; }

    // ================= OUTRO =================
    case "outro": { cam = meCam(3.3, 3.0); light = "night"; meAct({ face: past("depends") ? "happy" : "talk", talk: talkAll() });
      OV.push(chat([["m", "So what's your most honest answer?", 1], ["c", "It depends on us.", from("depends", 20)]], 0, In)); break; }
    case "todo": { cam = push(KIT, 1.7, 4.8, KIT + 0.6, 1.0, -0.6, 36); light = "golden"; focusPt = [KIT, 0, 0];
      actor("mom", [KIT - 1.1, 0, -1.35], { face: "happy", arms: "hip" }); actor("kid", [KIT - 0.4, 0, 0.3], { face: "grin", arms: "holdR", prop: { kind: "pen", hand: "r" } }); actor("gran", [KIT + 0.2, 0, -1.35], { face: "laugh", arms: "hip" });
      OV.push(card("THIS WEEK", ["✓ agree on a family password", "✓ learn the tools", "✓ practise one skill without help", "✓ pay attention to AI rules"], [from("password"), from("learn"), from("practise"), from("attention")], In, 1480, 130, 760, "#7ad06a")); break; }
    case "recap": { cam = meCam(3.4, 3.0); light = "night"; meAct({ face: "happy", arms: "count", prop: undefined, talk: talkAll() });
      OV.push(timeline([from("five"), from("ten"), from("twenty"), from("fifty")], In, ["protect trust", "who gets paid", "stay in charge", "decided now"])); break; }
    case "cta": { cam = E.camAt(f, [{ f: sh.f0, pos: [HOME + 0.75, 1.3, 3.0], look: [HOME + 0.85, 1.0, -0.6], fov: 34 }, { f: END, pos: [HOME + 0.75, 1.3, 3.4], look: [HOME + 0.85, 1.0, -0.6], fov: 34 }]); light = "night";
      meAct({ face: "happy", arms: past("comments") ? "point" : "wave", prop: undefined, talk: talkAll() });
      OV.push(bigText("SUBSCRIBE", "History Sketches", In, 1460, 230, "#ffcf4a", 120));
      if (past("comments")) OV.push(card("WHICH FUTURE?", ["1 · Future one", "2 · Future two", "3 · A mixture"], [1, 1, 1], from("comments"), 1460, 420, 560, "#7ad06a"));
      if (f >= END - 30) OV.push(hidden("IT'S DECIDED NOW")); break; }
    default: { cam = meCam(); light = "night"; meAct({ face: "think" }); }
  }
  const homeV = E.look !== "v1" && cam && Math.abs(cam.pos[0] - HOME) < 6, offV = E.look !== "v1" && cam && Math.abs(cam.pos[0] - OFF) < 6;
  const extra = offV ? { rays: { pos: [OFF + 2.64, 2.0, -3.6], amount: 0.7, color: "#fff0d0", len: 0.7, thr: 0.55 }, motes: { center: [OFF + 1.6, 1.7, -1.8], size: [3.5, 2.0, 3.0], count: 55, color: "#fff3dc", alpha: 0.35 }, look: { haze: 0.1 } } : homeV ? { key: R.lampKey, rays: { pos: [HOME + 2.2, 2.0, -3.6], amount: 0.5, color: "#b8ccff", len: 0.6 }, motes: { center: [HOME + 1.6, 1.6, -2.2], size: [3.0, 2.0, 2.4], count: 60, color: "#d8e4ff", alpha: 0.4 } } : {};
  return { cam, light, dof, actors: A, fx: FX, flash, focusPt, ...extra, overlay: (g, w, h, s) => OV.forEach((o) => o(g, w, h, s)) };
}
