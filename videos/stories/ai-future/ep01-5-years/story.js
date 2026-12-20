// I Asked Claude · EP1 "AI in 5 years" — full (67 s): voice scams, agents, jobs, doctors, power, odds, takeaway.
export const meta = { fps: 30, frames: 2016 };
const S_ = (s) => Math.round(s * 30);
// shot starts (s) from work/phrases.json
const SHOTS = [[0, "ask"], [7.2, "why"], [8.4, "year"], [9.9, "copy"], [12.0, "scam"], [14.6, "pass"], [16.55, "scary"], [19.05, "chart"], [25.3, "week"],
  [31.4, "job"], [32.85, "junior"], [38.1, "senior"], [41.3, "else"], [42.3, "doctor"], [46.0, "tutor"], [48.1, "power"], [52.55, "certain"], [54.0, "odds"],
  [58.3, "sonow"], [60.05, "take"], [64.5, "cta"]];
const END = 2016;
const shotAt = (f) => { let i = 0; while (i < SHOTS.length - 1 && f >= S_(SHOTS[i + 1][0])) i++; return { i, name: SHOTS[i][1], f0: S_(SHOTS[i][0]), t: f - S_(SHOTS[i][0]) }; };

const ME = { skin: "#f1c9a5", shirt: "#ff8a5c", pants: "#2f3e6b", hair: "long", hairCol: "#5a3520", seed: 11 };
const GRAN = { skin: "#f3d2b8", dress: "#8e6bbf", shirt: "#f4efe4", hair: "bun", hairCol: "#d9d9d9", glasses: true, seed: 21 };
const SCAM = { skin: "#d9a983", shirt: "#2b2f3a", jacket: "#1f2430", pants: "#1a1d24", hat: "cap", hatCol: "#14161c", seed: 31 };
const MOM = { skin: "#e7bd98", shirt: "#3fae8f", pants: "#3a3f5a", hair: "long", hairCol: "#2a1d14", seed: 41 };
const KID = { skin: "#f1c9a5", shirt: "#ffcf4a", pants: "#3f6fb5", hair: "spiky", hairCol: "#5a3520", build: "kid", seed: 51 };

const DEV = { skin: "#c98f6a", shirt: "#5fb7a8", pants: "#2f3440", hair: "short", hairCol: "#1a1410", glasses: true, seed: 61 };
const JUN = [0, 1, 2].map((i) => ({ skin: ["#f1c9a5", "#8d5a3c", "#e7bd98"][i], shirt: ["#ff8a5c", "#8e6bbf", "#3f6fb5"][i], pants: "#2f3440", hair: ["spiky", "long", "short"][i], hairCol: ["#2a1d14", "#1a1410", "#a0703a"][i], seed: 70 + i }));
const SENIOR = { skin: "#efd2b5", shirt: "#f4f1ea", jacket: "#4c5a73", pants: "#3a4356", tie: "#b8262e", hair: "short", hairCol: "#bdbdbd", beard: "#bdbdbd", glasses: true, build: "stout", seed: 81 };
const DOC = { skin: "#d9a983", shirt: "#f4f1ea", jacket: "#f4f4f4", pants: "#4a6a8a", hair: "bun", hairCol: "#2a1d14", seed: 91 };
const HOME = 0, GRANX = 20, DEN = 40, KIT = 60, OFF = 80, HOSP = 100, DC = 120;
function laptop(E, x, y, z, glow = "#2f7bff") { E.box(0.46, 0.03, 0.32, E.mat("#9aa1a8"), [x, y, z]); E.box(0.46, 0.3, 0.02, E.mat("#1a2030", { emissive: glow }), [x, y + 0.03, z - 0.16]); }
let R = {};

export function build(E) {
  const { S, T } = E;
  R.logo = new Image(); R.logo.src = "../logo.png";
  // ---- ME's room at night (x = 0)
  S.room({ x: HOME, w: 8, d: 7, h: 3.2, wall: T.wallpaper("#3d4a7a", "#35416c", "dots"), floor: T.planks("#8a5a3a"), window: true, door: false, night: true });
  S.chair(HOME, -1.07, { col: "#e0574a" }); S.rug(HOME, -0.6, { col: "#f0b84a" }); S.shelf(HOME - 2.6, -3.2); S.hangLamp(HOME + 1.4, 3.2, -1.2, { col: "#ffcf4a" });
  // ---- Gran's living room (x = 20)
  S.room({ x: GRANX, w: 8, d: 7, h: 3.2, wall: T.wallpaper("#f3d9a8", "#ebcb92", "diamond"), floor: T.carpet("#9a4a4a"), window: true, door: true });
  S.chair(GRANX, -1.07, { col: "#6a8f5a" }); S.table(GRANX + 1.1, -0.7, { w: 0.7, d: 0.6, h: 0.6, col: "#7a4a2a" });
  S.frame(GRANX - 1.6, 1.9, -3.45, { w: 1.0, h: 0.8, kind: "landscape" }); S.hangLamp(GRANX, 3.2, -0.8, { col: "#d98a3a" });
  // ---- the scammer's den (x = 40)
  S.room({ x: DEN, w: 7, d: 6, h: 3.0, wall: T.plaster("#3a3540"), floor: T.planks("#3a2c22"), window: false, door: false, night: true });
  S.table(DEN, -0.2, { w: 1.6, d: 0.8, h: 0.74, col: "#2a2a30" });
  E.box(0.5, 0.03, 0.34, E.mat("#9aa1a8"), [DEN - 0.1, 0.74, -0.1]);
  R.screen = E.box(0.5, 0.32, 0.02, E.mat("#1a2030", { emissive: "#2f7bff" }), [DEN - 0.1, 0.77, -0.27]);
  for (const x of [-2.4, 2.2]) E.box(0.06, 2.2, 0.06, E.mat("#1a1a1a"), [DEN + x, 0, -2.8]);
  // ---- family kitchen (x = 60)
  S.room({ x: KIT, w: 9, d: 7, h: 3.2, wall: T.tiles("#f4efe4", "#cfe3d8", 10), floor: T.tiles("#d8c9a8", "#b8a888", 8), window: true, door: true });
  S.table(KIT, -0.6, { w: 2.2, d: 1.0, h: 0.74, col: "#b07a4a" }); S.counter(KIT - 2.8, -3.0); S.shelf(KIT + 2.8, -3.2); S.hangLamp(KIT, 3.2, -0.6, { col: "#ffcf4a" });
  // ---- open-plan office (x = 80)
  S.room({ x: OFF, w: 10, d: 7, h: 3.2, wall: T.plaster("#e8e2d4"), floor: T.carpet("#5a6a8a"), window: true, door: true });
  for (const x of [-2.2, 0, 2.2]) { S.table(OFF + x, -1.5, { w: 1.4, d: 0.7, h: 0.74, col: "#c9b48a" }); laptop(E, OFF + x, 0.74, -1.45, x ? "#2f7bff" : "#5fb7a8"); }
  S.shelf(OFF - 4.2, -3.2); S.tree(OFF + 4.2, -3, { type: "round", s: 0.35 });
  E.label(T.sign("OPEN OFFICE", { bg: "#2b3a5a", fg: "#f4efe4", size: 90 }), 2.2, 0.38, [OFF, 2.6, -3.45]);
  // ---- hospital (x = 100)
  S.room({ x: HOSP, w: 8, d: 7, h: 3.2, wall: T.plaster("#cfe6ee"), floor: T.tiles("#e8eef0", "#c8d4d8", 8), window: true, door: true });
  E.box(1.4, 1.0, 0.06, E.mat("#dfefff", { emissive: "#7a9ab0" }), [HOSP + 0.9, 1.2, -3.4]);
  S.table(HOSP - 1.2, -1.2, { w: 1.2, d: 0.6, h: 0.74, col: "#9aa1a8" }); laptop(E, HOSP - 1.2, 0.74, -1.15, "#5fb7a8");
  // ---- data centre (x = 120)
  S.room({ x: DC, w: 10, d: 12, h: 3.6, wall: T.plaster("#5a6680"), floor: T.tiles("#8a90a0", "#6a7080", 12), window: false, door: false });
  R.leds = [];
  for (const row of [-1.6, 1.6]) for (let i = 0; i < 7; i++) { const z = -1 - i * 1.1, x = DC + row; E.box(0.8, 2.2, 0.9, E.mat("#3a4458"), [x, 0, z]);
    for (let j = 0; j < 6; j++) { const m = E.mat("#1a3a1a", { emissive: j % 2 ? "#3fdc6a" : "#2f7bff" }); R.leds.push(E.box(0.04, 0.04, 0.02, m, [x - Math.sign(row) * 0.41, 0.35 + j * 0.3, z + 0.2 * ((i + j) % 3 - 1)])); } }
  E.actor("dev", DEV); JUN.forEach((sp, i) => E.actor("j" + i, sp)); E.actor("senior", SENIOR); E.actor("doc", DOC);
  E.actor("me", ME); E.actor("gran", GRAN); E.actor("gran2", GRAN); E.actor("scam", SCAM); E.actor("mom", MOM); E.actor("kid", KID);
}

// ---------- 2D overlays ----------
const F = (px, k, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
const logoO = (g, w) => { const k = w / 1080; if (R.logo && R.logo.complete && R.logo.naturalWidth) { g.save(); g.globalAlpha = 0.92; g.drawImage(R.logo, 36 * k, 36 * k, 130 * k, 130 * k); g.restore(); }
  g.save(); g.font = F(30, k, 800); g.textBaseline = "middle"; const tx = "I ASKED CLAUDE · 5 YEARS", tw = g.measureText(tx).width; g.fillStyle = "rgba(20,14,24,.78)"; g.beginPath(); g.roundRect(182 * k, 80 * k, tw + 36 * k, 46 * k, 23 * k); g.fill(); g.fillStyle = "#ffcf4a"; g.fillText(tx, 200 * k, 104 * k); g.restore(); };
const bigText = (big, small, a = 1, y = 330, col = "#ffcf4a", size = 96) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = Math.min(1, a); g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(size, k); g.lineWidth = 16 * k; g.strokeStyle = "#1a1418"; g.lineJoin = "round";
  const sc = 0.7 + 0.3 * Math.min(1, a); g.translate(w / 2, y * k); g.scale(sc, sc);
  g.strokeText(big, 0, 0); g.fillStyle = col; g.fillText(big, 0, 0); if (small) { g.font = F(48, k, 800); g.lineWidth = 10 * k; g.strokeText(small, 0, 86 * k); g.fillStyle = "#fff"; g.fillText(small, 0, 86 * k); } g.restore(); };
const wrap = (g, text, maxW) => { const out = []; let line = ""; for (const word of text.split(" ")) { const t = line ? line + " " + word : word; if (g.measureText(t).width > maxW && line) { out.push(line); line = word; } else line = t; } if (line) out.push(line); return out; };
// chat window: question typed by `q` (0..1), answer typed by `a` (0..1), dots while thinking
const chat = (q, a, dots, alpha = 1, Q = "What will AI look like in 5 years? Be honest.", A = "Stop trusting voices on the phone.") => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = alpha;
  const x0 = 80 * k, y0 = 190 * k, W = 920 * k, H = 430 * k;
  g.fillStyle = "rgba(250,246,238,.96)"; g.strokeStyle = "#1a1418"; g.lineWidth = 6 * k; g.beginPath(); g.roundRect(x0, y0, W, H, 36 * k); g.fill(); g.stroke();
  g.fillStyle = "#1a1418"; g.beginPath(); g.roundRect(x0, y0, W, 78 * k, [36 * k, 36 * k, 0, 0]); g.fill();
  g.fillStyle = "#5fb7a8"; g.beginPath(); g.arc(x0 + 52 * k, y0 + 39 * k, 22 * k, 0, 6.3); g.fill();
  g.fillStyle = "#fff"; g.font = F(36, k); g.textBaseline = "middle"; g.fillText("Claude", x0 + 92 * k, y0 + 40 * k);
  g.font = F(40, k, 800);
  const qs = Q.slice(0, Math.round(Q.length * q));
  if (q > 0) { const L = wrap(g, qs, 560 * k), bw = Math.max(...L.map((l) => g.measureText(l).width)) + 56 * k, bh = L.length * 50 * k + 34 * k, bx = x0 + W - 30 * k - bw, by = y0 + 104 * k;
    g.fillStyle = "#3f6fb5"; g.beginPath(); g.roundRect(bx, by, bw, bh, 26 * k); g.fill(); g.fillStyle = "#fff"; L.forEach((l, i) => g.fillText(l, bx + 28 * k, by + 42 * k + i * 50 * k)); }
  if (dots || a > 0) { const by = y0 + 245 * k, bx = x0 + 30 * k;
    if (a > 0) { g.font = F(50, k); const L = wrap(g, A.slice(0, Math.round(A.length * a)), 700 * k), bw = Math.max(...L.map((l) => g.measureText(l).width)) + 60 * k;
      g.fillStyle = "#ffcf4a"; g.beginPath(); g.roundRect(bx, by, bw, L.length * 62 * k + 40 * k, 26 * k); g.fill(); g.fillStyle = "#1a1418"; L.forEach((l, i) => g.fillText(l, bx + 30 * k, by + 50 * k + i * 62 * k)); }
    else { g.fillStyle = "#e6dfd2"; g.beginPath(); g.roundRect(bx, by, 170 * k, 80 * k, 26 * k); g.fill(); for (let i = 0; i < 3; i++) { g.fillStyle = "#6a6470"; g.globalAlpha = alpha * (0.4 + 0.6 * ((Math.floor(dots * 3) % 3) === i)); g.beginPath(); g.arc(bx + (45 + i * 40) * k, by + 40 * k, 11 * k, 0, 6.3); g.fill(); } g.globalAlpha = alpha; } }
  g.restore(); };
// two waveforms: the real voice (left) copied into a fake (right)
const waves = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = alpha;
  g.fillStyle = "rgba(20,14,24,.86)"; g.beginPath(); g.roundRect(80 * k, 1340 * k, 920 * k, 300 * k, 30 * k); g.fill();
  const wave = (x0, col, n) => { g.strokeStyle = col; g.lineWidth = 7 * k; g.lineCap = "round"; for (let i = 0; i < n; i++) { const h = (20 + 70 * Math.abs(Math.sin(i * 1.7) * Math.cos(i * 0.6))) * k; g.beginPath(); g.moveTo(x0 + i * 16 * k, 1480 * k - h); g.lineTo(x0 + i * 16 * k, 1480 * k + h); g.stroke(); } };
  wave(120 * k, "#7ad06a", 20); wave(640 * k, "#ff5a3a", Math.round(20 * p));
  g.fillStyle = "#ffcf4a"; g.font = F(60, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("→", 540 * k, 1480 * k);
  g.font = F(32, k, 800); g.fillStyle = "#fff"; g.fillText("REAL", 270 * k, 1600 * k); g.fillText("COPY", 800 * k, 1600 * k); g.restore(); };
// incoming call card, then a FAKE stamp
const call = (alpha, stamp) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = alpha;
  const x0 = 620 * k, y0 = 200 * k, W = 380 * k, H = 600 * k;
  g.fillStyle = "#1a1418"; g.beginPath(); g.roundRect(x0 - 14 * k, y0 - 14 * k, W + 28 * k, H + 28 * k, 50 * k); g.fill();
  g.fillStyle = "#2b3a5a"; g.beginPath(); g.roundRect(x0, y0, W, H, 40 * k); g.fill();
  g.fillStyle = "#ffcf4a"; g.beginPath(); g.arc(x0 + W / 2, y0 + 170 * k, 70 * k, 0, 6.3); g.fill();
  g.fillStyle = "#1a1418"; g.font = F(70, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("T", x0 + W / 2, y0 + 172 * k);
  g.fillStyle = "#fff"; g.font = F(52, k); g.fillText("Tommy", x0 + W / 2, y0 + 300 * k); g.font = F(32, k, 700); g.fillStyle = "#cfd8ee"; g.fillText("grandson · calling…", x0 + W / 2, y0 + 352 * k);
  g.fillStyle = "#e0412e"; g.beginPath(); g.arc(x0 + 110 * k, y0 + 530 * k, 48 * k, 0, 6.3); g.fill(); g.fillStyle = "#3fbf6a"; g.beginPath(); g.arc(x0 + W - 110 * k, y0 + 530 * k, 48 * k, 0, 6.3); g.fill();
  if (stamp > 0) { g.translate(x0 + W / 2, y0 + 250 * k); g.rotate(-0.25); const s = 1.6 - 0.6 * Math.min(1, stamp); g.scale(s, s); g.globalAlpha = Math.min(1, stamp * 2);
    g.strokeStyle = "#e0412e"; g.lineWidth = 12 * k; g.strokeRect(-170 * k, -70 * k, 340 * k, 140 * k); g.fillStyle = "#e0412e"; g.font = F(110, k); g.fillText("FAKE", 0, 6 * k); }
  g.restore(); };
const panel = (g, k, y, h, alpha) => { g.globalAlpha = alpha; g.fillStyle = "rgba(20,14,24,.88)"; g.beginPath(); g.roundRect(80 * k, y * k, 920 * k, h * k, 30 * k); g.fill(); };
const src = (g, k, y, t) => { g.font = F(26, k, 700); g.fillStyle = "#b8b0c0"; g.textAlign = "center"; g.fillText(t, 540 * k, y * k); };
// METR-style doubling bars: each bar 2x the last
const chartO = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); panel(g, k, 1340, 470, alpha); g.textBaseline = "middle";
  g.font = F(36, k); g.fillStyle = "#fff"; g.textAlign = "center"; g.fillText("Task an AI can finish alone", 540 * k, 1395 * k);
  const n = 7, shown = Math.min(n, Math.floor(p * (n + 0.99)));
  for (let i = 0; i < shown; i++) { const h = 6 * Math.pow(2, i * 0.9) * k, x = (170 + i * 118) * k; g.fillStyle = i === n - 1 ? "#ffcf4a" : "#5fb7a8"; g.fillRect(x - 40 * k, 1730 * k - h, 80 * k, h); }
  g.font = F(40, k); g.fillStyle = "#ffcf4a"; if (shown > 1) g.fillText("×2 every ~7 months", 540 * k, 1460 * k);
  src(g, k, 1770, "coding tasks, since 2019 · source: METR 2025"); g.restore(); };
// Mon..Fri ticked off in seconds
const weekO = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); panel(g, k, 1360, 300, alpha); g.textAlign = "center"; g.textBaseline = "middle";
  ["MON", "TUE", "WED", "THU", "FRI"].forEach((d, i) => { const x = (190 + i * 175) * k, on = p * 5 > i + 0.3; g.fillStyle = on ? "#3fbf6a" : "#3a3440"; g.beginPath(); g.roundRect(x - 70 * k, 1410 * k, 140 * k, 200 * k, 20 * k); g.fill();
    g.fillStyle = "#fff"; g.font = F(38, k); g.fillText(d, x, 1460 * k); if (on) { g.font = F(70, k); g.fillText("✓", x, 1550 * k); } }); g.restore(); };
// a chest scan with an AI marker
const scanO = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = alpha; const x0 = 560 * k, y0 = 200 * k, W = 440 * k, H = 520 * k;
  g.fillStyle = "#0e1420"; g.strokeStyle = "#1a1418"; g.lineWidth = 8 * k; g.beginPath(); g.roundRect(x0, y0, W, H, 24 * k); g.fill(); g.stroke();
  g.strokeStyle = "rgba(220,235,255,.8)"; g.lineWidth = 9 * k; const cx = x0 + W / 2; g.beginPath(); g.moveTo(cx, y0 + 70 * k); g.lineTo(cx, y0 + 450 * k); g.stroke();
  for (let i = 0; i < 6; i++) { const y = y0 + (120 + i * 52) * k, r = (150 - Math.abs(i - 2) * 12) * k; g.beginPath(); g.ellipse(cx, y, r, 28 * k, 0, 0.15, Math.PI - 0.15); g.stroke(); }
  if (p > 0) { g.globalAlpha = alpha * Math.min(1, p * 2); g.strokeStyle = "#ffcf4a"; g.lineWidth = 8 * k; g.beginPath(); g.arc(cx + 80 * k, y0 + 260 * k, (40 + 20 * (1 - Math.min(1, p))) * k, 0, 6.3); g.stroke();
    g.fillStyle = "#ffcf4a"; g.beginPath(); g.roundRect(x0 + 20 * k, y0 + H - 90 * k, W - 40 * k, 66 * k, 18 * k); g.fill(); g.fillStyle = "#1a1418"; g.font = F(34, k); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("AI: 2nd opinion", cx, y0 + H - 57 * k); }
  g.restore(); };
// IEA: data-centre electricity 2024 -> 2030
const powerO = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); panel(g, k, 1340, 470, alpha); g.textAlign = "center"; g.textBaseline = "middle";
  g.font = F(36, k); g.fillStyle = "#fff"; g.fillText("Data-centre electricity", 540 * k, 1395 * k);
  const b = (x, h, col, lab, val) => { g.fillStyle = col; g.fillRect(x - 90 * k, 1710 * k - h * k, 180 * k, h * k); g.fillStyle = "#fff"; g.font = F(34, k); g.fillText(lab, x, 1740 * k); g.font = F(32, k, 800); g.fillText(val, x, 1690 * k - h * k); };
  b(330, 120, "#5fb7a8", "2024", "~415 TWh"); const q = Math.min(1, Math.max(0, p)); if (q > 0) b(750, 120 + 154 * q, "#ff8a3a", "2030", "~945 TWh");
  src(g, k, 1790, "IEA base case, Energy and AI (2025)"); g.restore(); };
// 2-in-3 pie
const pieO = (p, alpha) => (g, w) => { if (alpha <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = alpha; const cx = 540 * k, cy = 1520 * k, r = 170 * k;
  g.fillStyle = "#3a3440"; g.beginPath(); g.arc(cx, cy, r, 0, 6.3); g.fill(); g.fillStyle = "#3fbf6a"; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + (4 * Math.PI / 3) * Math.min(1, p)); g.closePath(); g.fill();
  g.strokeStyle = "#1a1418"; g.lineWidth = 8 * k; g.beginPath(); g.arc(cx, cy, r, 0, 6.3); g.stroke(); g.restore(); };
const hidden = (txt) => (g, w, h) => { const k = w / 1080; g.save(); g.globalAlpha = 0.16; g.font = F(60, k); g.textAlign = "right"; g.fillStyle = "#ffffff"; g.fillText(txt, w - 40 * k, h - 60 * k); g.restore(); };

export function frame(f, E) {
  const X = E.X, sh = shotAt(f), A = [], FX = [], OV = [logoO];
  let cam, light = "interior", dof = { focus: [HOME, 1.2, -0.6], amount: 9 }, flash = 0, focusPt = [HOME, 0, 0];
  const id = (fs) => ({ blink: E.blink(f, fs), ...E.idle(f, fs) });
  const at = (s) => S_(s);
  const talk = (s0, s1) => E.talk(f, at(s0), at(s1));
  switch (sh.name) {
    case "ask": { // ME in her room at night, asking Claude on her phone
      cam = E.camAt(f, [{ f: 0, pos: [HOME + 0.2, 1.3, 3.1], look: [HOME, 0.85, -0.6], fov: 38 }, { f: at(7.2), pos: [HOME + 0.05, 1.3, 2.6], look: [HOME, 0.88, -0.6] }]);
      light = "night"; dof = { focus: [HOME, 1.15, -0.6], amount: 10 };
      const shocked = f > at(4.6);
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: shocked ? "shock" : (f < at(2.8) ? "talk" : "think"), arms: "holdR", legs: "sit", prop: { kind: "phone", hand: "r" }, talk: talk(0.25, 4.0), look: 0.2, ...id(2) } });
      if (f < at(1.5)) OV.push(bigText("STOP TRUSTING", "voices on the phone", X.span(f, 0, 5), 1500, "#ff5a3a", 110));
      OV.push(chat(X.span(f, at(0.4), at(2.6)), X.span(f, at(4.47), at(6.1)), f > at(3.2) ? (f / 12) : 0, X.span(f, at(0.2), at(0.5))));
      if (shocked) FX.push({ kind: "exclaim", pos: [HOME + 0.35, 1.95, -0.4], size: 0.45, t: X.span(f, at(4.6), at(5.0)) });
      break; }
    case "why": { // reaction close-up
      cam = E.camAt(f, [{ f: at(7.2), pos: [HOME - 0.05, 1.3, 2.2], look: [HOME, 1.0, -0.6], fov: 34 }, { f: at(8.4), pos: [HOME, 1.3, 1.95], look: [HOME, 1.02, -0.6] }]);
      light = "night"; dof = { focus: [HOME, 1.22, -0.6], amount: 12 };
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: "talk", arms: "shrug", legs: "sit", talk: talk(7.38, 7.9), sweat: true, ...id(2) } });
      FX.push({ kind: "question", pos: [HOME + 0.4, 1.9, -0.4], size: 0.45, t: X.span(f, at(7.6), at(7.9)) });
      break; }
    case "year": { // 2031: Gran at home, phone on the side table
      cam = E.camAt(f, [{ f: at(8.4), pos: [GRANX + 0.6, 1.5, 3.8], look: [GRANX + 0.3, 0.8, -0.7], fov: 40 }, { f: at(9.9), pos: [GRANX + 0.5, 1.45, 3.3], look: [GRANX + 0.3, 0.82, -0.7] }]);
      light = "interior"; focusPt = [GRANX, 0, 0]; dof = { focus: [GRANX, 1.1, -0.6], amount: 8 };
      A.push({ id: "gran", pos: [GRANX, 0, -0.6], st: { face: "happy", arms: "hang", legs: "sit", ...id(3) } });
      OV.push(bigText("2031", "", X.span(f, at(8.5), at(8.8)), 380, "#ffcf4a", 190));
      break; }
    case "copy": { // the scammer copies a voice in seconds
      cam = E.camAt(f, [{ f: at(9.9), pos: [DEN + 0.9, 1.7, 2.9], look: [DEN, 1.45, -0.5], fov: 40 }, { f: at(12.0), pos: [DEN + 0.6, 1.7, 2.5], look: [DEN, 1.45, -0.5] }]);
      light = "night"; focusPt = [DEN, 0, 0]; dof = { focus: [DEN, 1.3, -0.7], amount: 10 };
      A.push({ id: "scam", pos: [DEN, 0, -0.75], st: { face: "sly", arms: "reach", look: -0.3, ...id(4) } });
      OV.push(waves(X.span(f, at(10.2), at(11.2)), X.span(f, at(9.95), at(10.25))));
      if (f > at(10.9)) OV.push(bigText("SECONDS", "", X.span(f, at(10.9), at(11.2)), 300, "#ff5a3a", 140));
      break; }
    case "scam": { // Gran answers a call that sounds like her grandson
      cam = E.camAt(f, [{ f: at(12.0), pos: [GRANX + 0.15, 1.35, 3.0], look: [GRANX + 0.3, 0.95, -0.6], fov: 36 }, { f: at(14.6), pos: [GRANX + 0.15, 1.33, 2.6], look: [GRANX + 0.3, 0.97, -0.6] }]);
      light = "interior"; focusPt = [GRANX, 0, 0]; dof = { focus: [GRANX, 1.2, -0.6], amount: 10 };
      const fake = f > at(13.6);
      A.push({ id: "gran", pos: [GRANX, 0, -0.6], st: { face: fake ? "shock" : "happy", arms: "holdR", legs: "sit", prop: { kind: "phone", hand: "r" }, ...id(3) } });
      if (!fake) FX.push({ kind: "hearts", pos: [GRANX - 0.3, 1.9, -0.4], size: 0.4, t: X.span(f, at(12.4), at(13.4)) });
      OV.push(call(X.span(f, at(12.0), at(12.3)), fake ? X.span(f, at(13.6), at(13.9)) : 0));
      break; }
    case "pass": { // family agrees a password; kid whispers to Gran
      cam = E.camAt(f, [{ f: at(14.6), pos: [KIT, 1.7, 4.6], look: [KIT, 0.95, -0.6], fov: 40 }, { f: END, pos: [KIT, 1.65, 4.0], look: [KIT, 1.0, -0.6] }]);
      light = "golden"; focusPt = [KIT, 0, 0]; dof = { focus: [KIT, 1.2, -0.9], amount: 7 };
      A.push({ id: "mom", pos: [KIT - 0.6, 0, -1.35], st: { face: "determined", arms: "point", ...id(5) } });
      A.push({ id: "kid", pos: [KIT + 0.1, 0, 0.3], st: { face: "grin", arms: f > at(15.6) ? "whisper" : "cheer", ...id(6) } });
      A.push({ id: "gran2", pos: [KIT + 0.6, 0, -1.35], st: { face: f > at(15.6) ? "laugh" : "happy", arms: "hip", look: -0.5, ...id(3) } });
      OV.push(bigText("FAMILY", "PASSWORD", X.span(f, at(15.0), at(15.3)), 330, "#7ad06a", 150));
      break; }
    case "scary": { // back to ME: scared, then hopeful
      cam = E.camAt(f, [{ f: at(16.55), pos: [HOME + 0.2, 1.3, 2.8], look: [HOME, 0.9, -0.6], fov: 36 }, { f: at(19.05), pos: [HOME + 0.1, 1.3, 2.4], look: [HOME, 0.92, -0.6] }]);
      light = "night"; dof = { focus: [HOME, 1.15, -0.6], amount: 10 };
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: f < at(18.0) ? "scared" : "happy", arms: f < at(18.0) ? "hang" : "chin", legs: "sit", talk: talk(16.69, 18.61), sweat: f < at(18.0), ...id(2) } });
      if (f > at(18.0)) FX.push({ kind: "sparkle", pos: [HOME + 0.4, 1.8, -0.4], size: 0.4, t: X.span(f, at(18.0), at(18.6)) });
      break; }
    case "chart": { // office: a developer watches the AI work; doubling chart
      cam = E.camAt(f, [{ f: at(19.05), pos: [OFF - 0.1, 1.6, 2.8], look: [OFF - 0.45, 1.25, -1.0], fov: 40 }, { f: at(25.3), pos: [OFF - 0.25, 1.6, 2.3], look: [OFF - 0.45, 1.28, -1.0] }]);
      light = "day"; focusPt = [OFF, 0, -1]; dof = { focus: [OFF, 1.5, -0.8], amount: 7 };
      A.push({ id: "dev", pos: [OFF - 0.55, 0, -0.8], st: { face: f > at(22) ? "wow" : "think", arms: f > at(22) ? "up" : "chin", ...id(5) } });
      OV.push(bigText("×2", "every ~7 months", X.span(f, at(23.3), at(23.6)), 330, "#ffcf4a", 170));
      OV.push(chartO(X.span(f, at(20.4), at(24.6)), X.span(f, at(19.3), at(19.7))));
      break; }
    case "week": { // a week of office work, handed back done
      cam = E.camAt(f, [{ f: at(25.3), pos: [OFF - 0.3, 1.6, 3.0], look: [OFF, 1.2, -0.8], fov: 40 }, { f: at(31.4), pos: [OFF - 0.1, 1.6, 2.5], look: [OFF, 1.25, -0.8] }]);
      light = "day"; focusPt = [OFF, 0, -1]; dof = { focus: [OFF, 1.3, -0.7], amount: 7 };
      const done = f > at(29.8);
      A.push({ id: "dev", pos: [OFF, 0, -0.7], st: { face: done ? "laugh" : "wow", arms: done ? "cheer" : "holdR", prop: done ? undefined : { kind: "cup", hand: "r" }, ...id(5) } });
      if (f < at(28.7)) OV.push(bigText("NOT JUST", "answers", X.span(f, at(26.6), at(26.9)), 330, "#ffcf4a", 120));
      else OV.push(bigText("A WEEK", "of work, done", 1, 330, "#7ad06a", 140));
      OV.push(weekO(X.span(f, at(28.8), at(30.6)), X.span(f, at(28.6), at(28.9))));
      if (done) FX.push({ kind: "check", pos: [OFF + 0.45, 2.1, -0.5], size: 0.45, t: X.span(f, at(29.8), at(30.2)) });
      break; }
    case "job": case "else": case "certain": case "sonow": { // ME close-up questions
      const m = { job: [31.51, 32.35, "nervous", "facepalm"], else: [41.44, 41.76, "think", "chin"], certain: [52.69, 53.49, "think", "cross"], sonow: [58.42, 59.7, "determined", "hold"] }[sh.name];
      cam = E.camAt(f, [{ f: sh.f0, pos: [HOME - 0.05, 1.3, 2.2], look: [HOME, 1.0, -0.6], fov: 34 }, { f: sh.f0 + 45, pos: [HOME, 1.3, 1.95], look: [HOME, 1.02, -0.6] }]);
      light = "night"; dof = { focus: [HOME, 1.22, -0.6], amount: 12 };
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: m[2], arms: m[3], legs: "sit", talk: talk(m[0], m[1]), sweat: sh.name === "job", ...id(2) } });
      if (sh.name === "job") FX.push({ kind: "sweat", pos: [HOME + 0.35, 1.7, -0.4], size: 0.4, t: X.span(f, sh.f0, sh.f0 + 15) });
      if (sh.name === "else" || sh.name === "certain") FX.push({ kind: "question", pos: [HOME + 0.4, 1.9, -0.4], size: 0.45, t: X.span(f, sh.f0 + 4, sh.f0 + 14) });
      break; }
    case "junior": { // beginner jobs shrink first
      cam = E.camAt(f, [{ f: at(32.85), pos: [OFF, 1.75, 4.4], look: [OFF, 1.05, -0.8], fov: 42 }, { f: at(38.1), pos: [OFF, 1.7, 3.8], look: [OFF, 1.1, -0.8] }]);
      light = "day"; focusPt = [OFF, 0, -1]; dof = { focus: [OFF, 1.3, -0.8], amount: 6 };
      const props = [{ kind: "laptop", hand: "r" }, { kind: "paper", hand: "r" }, { kind: "phone", hand: "r" }], hit = [35.7, 36.48, 37.34];
      JUN.forEach((_, i) => { const gone = f > at(hit[i]); A.push({ id: "j" + i, pos: [OFF - 0.95 + i * 0.95, 0, -0.8], st: { face: gone ? "sad" : "neutral", arms: "holdR", prop: props[i], ...id(70 + i) }, scale: gone ? 1 - 0.25 * X.span(f, at(hit[i]), at(hit[i]) + 8) : 1 });
        if (gone) FX.push({ kind: "cross", pos: [OFF - 0.95 + i * 0.95, 1.85, -0.6], size: 0.3, t: X.span(f, at(hit[i]), at(hit[i]) + 8) }); });
      OV.push(bigText("BEGINNER JOBS", "shrink first", X.span(f, at(33.6), at(33.9)), 330, "#ff8a3a", 110));
      break; }
    case "senior": { // experienced people get faster
      cam = E.camAt(f, [{ f: at(38.1), pos: [OFF + 2.6, 1.6, 1.6], look: [OFF + 2.2, 1.25, -1.0], fov: 38 }, { f: at(41.3), pos: [OFF + 2.45, 1.6, 1.2], look: [OFF + 2.2, 1.28, -1.0] }]);
      light = "day"; focusPt = [OFF + 2.2, 0, -1]; dof = { focus: [OFF + 2.2, 1.4, -0.9], amount: 8 };
      A.push({ id: "senior", pos: [OFF + 2.2, 0, -0.9], st: { face: f > at(40.4) ? "grin" : "determined", arms: f > at(40.4) ? "cheer" : "reach", ...id(81) } });
      if (f < at(40.4)) FX.push({ kind: "lines", pos: [OFF + 2.75, 1.0, -0.6], size: 0.45, t: (f % 12) / 12 });
      OV.push(f < at(40.4) ? bigText("FASTER", "", X.span(f, at(38.8), at(39.1)), 330, "#7ad06a", 150) : bigText("NOT FIRED", "", 1, 330, "#ffcf4a", 140));
      break; }
    case "doctor": { // AI second opinion on every scan
      cam = E.camAt(f, [{ f: at(42.3), pos: [HOSP - 0.6, 1.6, 2.6], look: [HOSP - 0.3, 1.2, -0.8], fov: 40 }, { f: at(46.0), pos: [HOSP - 0.5, 1.6, 2.2], look: [HOSP - 0.3, 1.25, -0.8] }]);
      light = "day"; focusPt = [HOSP, 0, -1]; dof = { focus: [HOSP - 0.5, 1.4, -0.8], amount: 7 };
      A.push({ id: "doc", pos: [HOSP - 0.5, 0, -0.8], st: { face: f > at(44.3) ? "wow" : "think", arms: f > at(44.3) ? "point" : "chin", ...id(91) } });
      OV.push(scanO(X.span(f, at(44.3), at(45.0)), X.span(f, at(42.4), at(42.7))));
      break; }
    case "tutor": { // a patient tutor for every kid
      cam = E.camAt(f, [{ f: at(46.0), pos: [KIT + 0.2, 1.3, 2.6], look: [KIT, 0.95, 0.2], fov: 38 }, { f: at(48.1), pos: [KIT + 0.1, 1.3, 2.3], look: [KIT, 0.95, 0.2] }]);
      light = "day"; focusPt = [KIT, 0, 0]; dof = { focus: [KIT, 1.0, 0.3], amount: 9 };
      A.push({ id: "kid", pos: [KIT, 0, 0.3], st: { face: f > at(46.9) ? "laugh" : "think", arms: "holdR", prop: { kind: "laptop", hand: "r" }, ...id(6) } });
      FX.push({ kind: "idea", pos: [KIT - 0.35, 1.35, 0.4], size: 0.4, t: X.span(f, at(46.9), at(47.3)) });
      OV.push(bigText("A PATIENT", "tutor for every kid", X.span(f, at(46.2), at(46.5)), 330, "#ffcf4a", 120));
      break; }
    case "power": { // data centres double their electricity
      cam = E.camAt(f, [{ f: at(48.1), pos: [DC, 1.7, 2.6], look: [DC, 1.3, -6], fov: 44 }, { f: at(53.6), pos: [DC, 1.55, -0.2], look: [DC, 1.3, -6] }]);
      light = "interior"; focusPt = [DC, 0, -3]; dof = { focus: [DC, 1.3, -3], amount: 5 };
      R.leds.forEach((l, i) => { l.visible = ((Math.floor(f / 6) + i * 7) % 5) !== 0; });
      OV.push(bigText("×2", "electricity by 2030", X.span(f, at(50.6), at(50.9)), 330, "#ff8a3a", 170));
      OV.push(powerO(X.span(f, at(50.4), at(51.4)), X.span(f, at(48.3), at(48.6))));
      break; }
    case "odds": { // honest odds: 2 in 3
      cam = E.camAt(f, [{ f: at(54.0), pos: [HOME + 0.2, 1.3, 3.1], look: [HOME, 0.85, -0.6], fov: 38 }, { f: at(58.3), pos: [HOME + 0.05, 1.3, 2.6], look: [HOME, 0.88, -0.6] }]);
      light = "night"; dof = { focus: [HOME, 1.15, -0.6], amount: 10 };
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: "think", arms: "holdR", legs: "sit", prop: { kind: "phone", hand: "r" }, ...id(2) } });
      OV.push(chat(1, X.span(f, at(54.1), at(57.3)), 0, 1, "Is any of this certain?", "No. My honest odds the pace holds: about 2 in 3."));
      if (f > at(56.4)) { OV.push(pieO(X.span(f, at(56.5), at(57.3)), 1)); OV.push(bigText("2 IN 3", "", 1, 1830, "#7ad06a", 90)); }
      break; }
    case "take": { // the takeaway: a family password
      cam = E.camAt(f, [{ f: at(60.05), pos: [KIT, 1.7, 4.6], look: [KIT, 0.95, -0.6], fov: 40 }, { f: at(64.5), pos: [KIT, 1.6, 3.6], look: [KIT, 1.0, -0.6] }]);
      light = "golden"; focusPt = [KIT, 0, 0]; dof = { focus: [KIT, 1.2, -0.9], amount: 7 };
      A.push({ id: "mom", pos: [KIT - 0.6, 0, -1.35], st: { face: "happy", arms: "hip", ...id(5) } });
      A.push({ id: "kid", pos: [KIT + 0.1, 0, 0.3], st: { face: "grin", arms: f > at(62.6) ? "whisper" : "hold", prop: f > at(62.6) ? undefined : { kind: "key", hand: "r" }, ...id(6) } });
      A.push({ id: "gran2", pos: [KIT + 0.6, 0, -1.35], st: { face: f > at(62.8) ? "laugh" : "happy", arms: "hip", look: -0.5, ...id(3) } });
      if (f > at(62.6)) FX.push({ kind: "hearts", pos: [KIT + 0.4, 1.5, 0.2], size: 0.35, t: X.span(f, at(62.6), at(63.6)) });
      OV.push(f < at(61.6) ? bigText("MOST VALUABLE", "thing you own", X.span(f, at(60.6), at(60.9)), 330, "#ffcf4a", 110) : bigText("FAMILY", "PASSWORD", 1, 330, "#7ad06a", 150));
      break; }
    case "cta": { // CTA, then back to the opening frame (loop)
      cam = E.camAt(f, [{ f: at(64.5), pos: [HOME + 0.05, 1.3, 2.4], look: [HOME, 0.9, -0.6], fov: 36 }, { f: END, pos: [HOME + 0.2, 1.3, 3.1], look: [HOME, 0.85, -0.6], fov: 38 }]);
      light = "night"; dof = { focus: [HOME, 1.15, -0.6], amount: 10 };
      A.push({ id: "me", pos: [HOME, 0, -0.6], st: { face: f < at(66.2) ? "happy" : "think", arms: f < at(66.2) ? "wave" : "holdR", legs: "sit", prop: f < at(66.2) ? undefined : { kind: "phone", hand: "r" }, talk: talk(64.7, 65.66), ...id(2) } });
      if (f < at(66.2)) OV.push(bigText("FOLLOW", "History Sketches", X.span(f, at(64.6), at(64.9)), 330, "#ffcf4a", 130));
      if (f >= END - 30) OV.push(hidden("FAMILY PASSWORD"));
      break; }
  }
  return { cam, light, dof, actors: A, fx: FX, flash, focusPt, overlay: (g, w, h, s) => OV.forEach((o) => o(g, w, h, s)) };
}
