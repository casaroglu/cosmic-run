// cizgi-short · karakter çizimi (Canvas 2D). Tasarım alanı 600 x 1000 birim, tabanlar y = 975.
// Büyük yuvarlak kafa + küçük fasulye gövde + tek çizgi kollar/bacaklar + mürekkep kontur.
// Tamamen kod ile çizilir; dışarıdan görsel yok. (c) Burak Özer · MIT
export const INK = "#1d1622";
export const SKINS = ["#fbf5ea", "#f6dcc0", "#e9c3a0", "#c98f66", "#8d5a3b"];
const MOUTH = "#5b1d2a", TONGUE = "#e86f7a", WHITE = "#ffffff";

const rad = (d) => (d * Math.PI) / 180;
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const shade = (hex, k) => {
  const n = parseInt(hex.slice(1), 16);
  const c = (v) => clamp(Math.round(v * k), 0, 255).toString(16).padStart(2, "0");
  return "#" + c((n >> 16) & 255) + c((n >> 8) & 255) + c(n & 255);
};
export const mix = (a, b, t) => {
  const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16);
  const c = (s) => Math.round(((A >> s) & 255) * (1 - t) + ((B >> s) & 255) * t).toString(16).padStart(2, "0");
  return "#" + c(16) + c(8) + c(0);
};
const rnd = (seed, k) => { const x = Math.sin(seed * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };

// ---------- çizim yardımcıları ----------
class Pen {
  constructor(g) { this.g = g; this.ol = 9; }
  path(pts, close) { const g = this.g; g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); if (close) g.closePath(); }
  poly(pts, fill, ol = this.ol) {
    const g = this.g; this.path(pts, true);
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (ol) { g.lineWidth = ol; g.strokeStyle = INK; g.lineJoin = "round"; g.stroke(); }
  }
  ell(cx, cy, rx, ry, fill, ol = this.ol, rot = 0) { this.poly(ellPts(cx, cy, rx, ry, rot), fill, ol); }
  stroke(pts, w, col = INK) { const g = this.g; g.lineCap = "round"; g.lineJoin = "round"; this.path(pts, false); g.strokeStyle = col; g.lineWidth = w; g.stroke(); }
  limb(pts, col, w) { this.stroke(pts, w + 2 * this.ol * 0.8, INK); this.stroke(pts, w, col); }
  arc(cx, cy, rx, ry, a0, a1, w, col = INK) {
    const p = []; for (let i = 0; i <= 20; i++) { const a = rad(a0 + ((a1 - a0) * i) / 20); p.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a)]); }
    this.stroke(p, w, col);
  }
  dot(x, y, r, col = INK) { const g = this.g; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fillStyle = col; g.fill(); }
  clip(pts, fn) { const g = this.g; g.save(); this.path(pts, true); g.clip(); fn(); g.restore(); }
  // ışık sol üstten: karşı tarafa yumuşak gölge hilali
  crescent(pts, base, dark, cx, cy, R) {
    const g = this.g, gr = g.createRadialGradient(cx - 0.42 * R, cy - 0.5 * R, 0.1 * R, cx - 0.42 * R, cy - 0.5 * R, 1.75 * R);
    gr.addColorStop(0, base); gr.addColorStop(0.62, base); gr.addColorStop(1, dark);
    this.path(pts, true); g.fillStyle = gr; g.fill();
  }
  text(s, x, y, size, col = INK, weight = 900, align = "center") {
    const g = this.g; g.font = `${weight} ${size}px CizgiFont, Nunito, Arial, sans-serif`; g.textAlign = align; g.textBaseline = "middle"; g.fillStyle = col; g.fillText(s, x, y);
  }
}
const ellPts = (cx, cy, rx, ry, rot = 0, n = 48) => {
  const r = rad(rot), out = [];
  for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2, x = rx * Math.cos(a), y = ry * Math.sin(a); out.push([cx + x * Math.cos(r) - y * Math.sin(r), cy + x * Math.sin(r) + y * Math.cos(r)]); }
  return out;
};
const rrect = (x0, y0, x1, y1, r, n = 6) => {
  const p = [];
  for (const [cx, cy, a] of [[x1 - r, y0 + r, -90], [x1 - r, y1 - r, 0], [x0 + r, y1 - r, 90], [x0 + r, y0 + r, 180]])
    for (let i = 0; i <= n; i++) p.push([cx + r * Math.cos(rad(a + (90 * i) / n)), cy + r * Math.sin(rad(a + (90 * i) / n))]);
  return p;
};
// süper elips kafa (üst biraz sivri, çene dolgun), tohumla hafif asimetri
const headPts = (cx, cy, a, b, seed, n = 64) => {
  const out = [], bulge = (rnd(seed, 3) - 0.5) * 0.06;
  for (let i = 0; i < n; i++) {
    const t = (i / n) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
    const e = s < 0 ? 2.15 : 2.5;
    let x = a * Math.sign(c) * Math.pow(Math.abs(c), 2 / e), y = b * Math.sign(s) * Math.pow(Math.abs(s), 2 / e);
    x *= 1 + bulge * c; if (s > 0) x *= 1 - 0.06 * s;
    out.push([cx + x, cy + y]);
  }
  return out;
};
const taper = (p, a, b, wa, wb, col = INK) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
  p.poly([[a[0] + nx * wa / 2, a[1] + ny * wa / 2], [b[0] + nx * wb / 2, b[1] + ny * wb / 2], [b[0] - nx * wb / 2, b[1] - ny * wb / 2], [a[0] - nx * wa / 2, a[1] - ny * wa / 2]], col, 0);
  p.dot(a[0], a[1], wa / 2, col); p.dot(b[0], b[1], wb / 2, col);
};

// ---------- yüz ifadeleri ----------
// göz türleri: dot lid happy shock squint closed angry sad wide
export const FACES = {
  neutral: { eye: "dot", brow: [0, 0], mouth: "dash" },
  smug: { eye: "lid", brow: [2, -4], mouth: "smirk" },
  happy: { eye: "happy", brow: [-4, -4], mouth: "smile" },
  laugh: { eye: "closed", brow: [-6, -6], mouth: "laugh" },
  grin: { eye: "happy", brow: [-3, -3], mouth: "grin" },
  shock: { eye: "shock", brow: [-10, -9], mouth: "O" },
  angry: { eye: "angry", brow: [7, -5], mouth: "frown" },
  sad: { eye: "sad", brow: [-6, 5], mouth: "frown" },
  nervous: { eye: "dot", brow: [-6, 4], mouth: "wave" },
  sly: { eye: "lid", brow: [4, -6], mouth: "smirk" },
  think: { eye: "dot", brow: [-5, 2], mouth: "side", look: 0.6 },
  sleep: { eye: "closed", brow: [0, 0], mouth: "o" },
  determined: { eye: "lid", brow: [6, -3], mouth: "dash" },
  wow: { eye: "wide", brow: [-9, -9], mouth: "smileOpen" },
  talk: { eye: "dot", brow: [-2, -2], mouth: "talk" },
  scared: { eye: "shock", brow: [-8, 6], mouth: "wave" },
};

const drawEye = (p, kind, x, y, u, side, look, blink) => {
  const lx = x + look * 4 * u, w = 3.6 * u;
  if (blink >= 0.85 && kind !== "happy" && kind !== "closed") kind = "line";
  switch (kind) {
    case "dot": p.ell(lx, y, 4.6 * u, 6.4 * u, INK, 0); p.dot(lx - 1.3 * u, y - 2.4 * u, 1.3 * u, WHITE); break;
    case "wide": p.ell(lx, y, 5.6 * u, 7.6 * u, INK, 0); p.dot(lx - 1.6 * u, y - 3 * u, 1.6 * u, WHITE); break;
    case "lid": p.ell(lx, y + u, 5.2 * u, 4.6 * u, INK, 0); p.stroke([[x - 8 * u, y - 1.6 * u], [x + 8 * u, y - 1.6 * u]], w); break;
    case "happy": p.arc(x, y + 3 * u, 7 * u, 6 * u, 200, 340, w); break;
    case "closed": p.arc(x, y - 1 * u, 7 * u, 5 * u, 20, 160, w); break;
    case "line": p.stroke([[x - 7 * u, y], [x + 7 * u, y]], w); break;
    case "shock": p.ell(x, y, 8.5 * u, 9.5 * u, WHITE, 2.6 * u); p.dot(lx * 0.5 + x * 0.5, y + u, 2.6 * u); break;
    case "angry": p.ell(lx, y + 1.5 * u, 4.4 * u, 5 * u, INK, 0); break;
    case "sad": p.ell(lx, y + u, 4.4 * u, 5.8 * u, INK, 0); p.dot(lx - 1.2 * u, y - 1.5 * u, 1.2 * u, WHITE); break;
    case "squint": p.stroke([[x + 6 * u * side, y - 4 * u], [x - 6 * u * side, y], [x + 6 * u * side, y + 4 * u]], w); break;
  }
};
const drawMouth = (p, kind, mx, my, u, talk) => {
  const w = 3.4 * u;
  switch (kind) {
    case "dash": p.stroke([[mx - 6 * u, my], [mx + 6 * u, my - 0.6 * u]], w); break;
    case "smirk": p.arc(mx + 2 * u, my - 4 * u, 8 * u, 5 * u, 15, 140, w); break;
    case "smile": p.arc(mx, my - 5 * u, 10 * u, 6 * u, 20, 160, w); break;
    case "frown": p.arc(mx, my + 5 * u, 8 * u, 4.5 * u, 205, 335, w); break;
    case "side": p.stroke([[mx + 2 * u, my], [mx + 11 * u, my - 2 * u]], w); break;
    case "o": p.ell(mx, my, 3.4 * u, 4 * u, MOUTH, 2.4 * u); break;
    case "O": p.ell(mx, my + 2 * u, 8 * u, 10 * u, MOUTH, 3 * u); p.ell(mx, my + 7 * u, 4.6 * u, 3 * u, TONGUE, 0); break;
    case "wave": { const s = []; for (let i = 0; i <= 12; i++) s.push([mx - 9 * u + i * 1.5 * u, my + 1.6 * u * Math.sin(i * 1.4)]); p.stroke(s, 2.8 * u); break; }
    case "grin": case "laugh": case "smileOpen": {
      const W = kind === "laugh" ? 15 : kind === "grin" ? 12 : 11, H = kind === "laugh" ? 13 : kind === "grin" ? 8 : 9;
      const pts = []; for (let i = 0; i <= 16; i++) { const a = Math.PI * (i / 16); pts.push([mx + W * u * Math.cos(a), my - 2 * u + H * u * Math.sin(a)]); }
      p.poly(pts, kind === "grin" ? WHITE : MOUTH, 2.8 * u);
      if (kind !== "grin") p.clip(pts, () => p.ell(mx, my + H * u * 0.85, W * 0.55 * u, H * 0.45 * u, TONGUE, 0));
      else p.stroke([[mx - W * u, my + 2 * u], [mx + W * u, my + 2 * u]], 1.6 * u);
      break;
    }
    case "talk": {
      const o = clamp(talk, 0, 1);
      if (o < 0.15) { p.stroke([[mx - 6 * u, my], [mx + 6 * u, my]], w); break; }
      p.ell(mx, my + 1.5 * u, (5 + 3 * o) * u, (2.5 + 7 * o) * u, MOUTH, 2.8 * u);
      break;
    }
  }
};

// ---------- Rhubarb ağız şekilleri (A-H, X) ----------
export const drawViseme = (p, v, mx, my, u) => {
  const w = 3.2 * u, open = (rw, rh, teeth, tongue, dy = 0) => {
    const pts = []; for (let i = 0; i <= 20; i++) { const a = (Math.PI * 2 * i) / 20; pts.push([mx + rw * u * Math.cos(a), my + dy * u + rh * u * Math.sin(a)]); }
    p.poly(pts, MOUTH, 2.6 * u);
    p.clip(pts, () => { if (teeth) p.poly(rrect(mx - rw * u, my + dy * u - rh * u, mx + rw * u, my + dy * u - rh * u * (1 - teeth), 1), WHITE, 0);
      if (tongue) p.ell(mx, my + dy * u + rh * u * (tongue > 1 ? 0.1 : 0.8), rw * 0.6 * u, rh * 0.5 * u, TONGUE, 0); });
  };
  switch (v) {
    case "A": p.stroke([[mx - 6 * u, my], [mx + 6 * u, my]], w * 1.3); break;                  // M B P: pressed lips
    case "B": open(7, 2.6, 0.6, 0); break;                                                     // K S T: teeth
    case "C": open(8, 5, 0.35, 1); break;                                                      // EH AE
    case "D": open(9.5, 9, 0.25, 1, 2); break;                                                 // AA: wide open
    case "E": open(6, 6.5, 0, 1); break;                                                       // AO ER: rounded
    case "F": open(3.6, 4, 0, 0); break;                                                       // UW OW W: pucker
    case "G": p.stroke([[mx - 6 * u, my + 1 * u], [mx + 6 * u, my + 1 * u]], w); p.poly(rrect(mx - 4 * u, my - 2 * u, mx + 4 * u, my + 1.2 * u, 1), WHITE, 1.6 * u); break; // F V
    case "H": open(7.5, 6, 0.3, 2); break;                                                     // L: tongue up
    default: p.stroke([[mx - 6 * u, my], [mx + 6 * u, my - 0.4 * u]], w);                       // X rest
  }
};

// ---------- kol pozları: [üst kol açısı, ön kol açısı] (derece, 0 = aşağı, + = dışa) ----------
export const ARMS = {
  hang: [[10, 4], [10, 4]], hip: [[42, -118], [42, -118]], up: [[132, 18], [132, 18]], shrug: [[58, -72], [58, -72]],
  point: [[10, 4], [88, 2]], wave: [[10, 4], [140, 30]], hold: [[18, 92], [18, 92]], holdR: [[10, 4], [20, 95]],
  chin: [[10, 4], [28, 148]], whisper: [[10, 4], [36, 150]], cheer: [[124, -34], [124, -34]], present: [[10, 4], [62, 40]],
  facepalm: [[10, 4], [30, 160]], cross: "cross", think: [[42, -118], [28, 148]], reach: [[70, 10], [70, 10]], count: [[10, 4], [35, 120]],
};

// ---------- şapka / saç ----------
const drawHair = (p, s, cx, crown, hc, a, b, u) => {
  const col = s.hairCol || "#3a2a20";
  if (s.hair === "short" || s.hair === "part") {
    const pts = []; for (let i = 0; i <= 24; i++) { const t = Math.PI + (Math.PI * i) / 24; pts.push([cx + a * 1.02 * Math.cos(t), hc + b * 1.02 * Math.sin(t) * 1.0]); }
    const cut = hc - b * 0.42;
    const body = pts.map(([x, y]) => [x, Math.min(y, cut + (s.hair === "part" ? (x < cx ? 8 * u : -4 * u) : 0))]);
    body.push([cx + a * 0.98, cut + 6 * u]); body.unshift([cx - a * 0.98, cut + 6 * u]);
    p.poly(body, col, p.ol);
  } else if (s.hair === "long") {
    const pts = []; for (let i = 0; i <= 28; i++) { const t = Math.PI * 0.92 + (Math.PI * 1.16 * i) / 28; pts.push([cx + a * 1.1 * Math.cos(t), hc + b * 1.08 * Math.sin(t)]); }
    pts.push([cx + a * 1.08, hc + b * 0.9]); pts.push([cx + a * 0.8, hc + b * 0.95]); pts.push([cx + a * 0.78, hc - b * 0.2]);
    pts.push([cx, hc - b * 0.55]); pts.push([cx - a * 0.78, hc - b * 0.2]); pts.push([cx - a * 0.8, hc + b * 0.95]); pts.push([cx - a * 1.08, hc + b * 0.9]);
    p.poly(pts, col, p.ol);
  } else if (s.hair === "bun") {
    p.ell(cx, crown - 14 * u, 22 * u, 18 * u, col);
    drawHair(p, { ...s, hair: "short" }, cx, crown, hc, a, b, u);
  } else if (s.hair === "spiky") {
    const pts = [[cx - a * 0.95, hc - b * 0.3]];
    for (let i = 0; i <= 8; i++) { const t = i / 8, x = cx - a * 0.95 + 1.9 * a * t; pts.push([x, hc - b * (i % 2 ? 1.25 : 0.82) - 4 * u]); }
    pts.push([cx + a * 0.95, hc - b * 0.3]); pts.push([cx, hc - b * 0.5]);
    p.poly(pts, col, p.ol);
  }
};
const drawHat = (p, s, cx, crown, hc, a, b, u) => {
  const col = s.hatCol || "#2b2633", band = s.hatBand || "#9b2c3a";
  switch (s.hat) {
    case "kabuto": { // samuray miğferi: kubbe + yanlarda yelpaze ense koruması + altın hilal
      const k = s.hatCol || "#2b2633", lc = s.hatBand || "#b8262e", by = hc - b * 0.42;
      for (const sd of [-1, 1]) for (let i = 2; i >= 0; i--) p.poly([[cx + sd * a * 0.86, by - 4 * u], [cx + sd * a * (1.32 + i * 0.1), by + (18 + i * 24) * u], [cx + sd * a * (1.12 + i * 0.06), by + (34 + i * 24) * u], [cx + sd * a * 0.92, by + 20 * u]], i % 2 ? lc : k);
      const pts = []; for (let i = 0; i <= 24; i++) { const t = Math.PI + (i / 24) * Math.PI; pts.push([cx + a * 1.04 * Math.cos(t), by + b * 0.86 * Math.sin(t)]); }
      p.poly(pts, k); for (let i = 1; i < 6; i++) p.stroke([[cx - a + i * a / 3, by - 2 * u], [cx - a * 0.4 + i * a * 0.13, by - b * 0.8]], 2.4 * u, "#5a5466");
      p.poly(rrect(cx - a * 1.1, by - 8 * u, cx + a * 1.1, by + 8 * u, 4 * u), lc);
      p.poly([[cx - 6 * u, by - b * 0.78], [cx - 74 * u, by - b * 0.78 - 80 * u], [cx - 50 * u, by - b * 0.78 - 30 * u], [cx, by - b * 0.78 - 8 * u], [cx + 50 * u, by - b * 0.78 - 30 * u], [cx + 74 * u, by - b * 0.78 - 80 * u], [cx + 6 * u, by - b * 0.78]], s.crest || "#f2c23a");
      break; }
    case "galea": { const c = s.hatCol || "#b9c2cc", br = "#d8b44a"; // Roma miğferi: kubbe + yanak + ense koruması
      const pts = []; for (let i = 0; i <= 24; i++) { const t = Math.PI + (i / 24) * Math.PI; pts.push([cx + a * 1.04 * Math.cos(t), hc - b * 0.3 + b * 0.92 * Math.sin(t)]); }
      p.poly([[cx - a * 1.04, hc - b * 0.32], [cx - a * 1.3, hc - b * 0.1], [cx - a * 1.2, hc - b * 0.02], [cx - a * 0.98, hc - b * 0.16]], c);
      p.poly(pts, c); p.poly(rrect(cx - a * 1.06, hc - b * 0.4, cx + a * 1.06, hc - b * 0.28, 4 * u), br);
      for (const sd of [-1, 1]) p.poly([[cx + sd * a * 0.98, hc - b * 0.32], [cx + sd * a * 1.06, hc - b * 0.32], [cx + sd * a * 1.0, hc + b * 0.3], [cx + sd * a * 0.8, hc + b * 0.12]], c);
      p.stroke([[cx, hc - b * 1.2], [cx, hc - b * 0.42]], 5 * u, br); break; }
    case "steppe": { const c = s.hatCol || "#2f6db5", fur = s.hatBand || "#8a6a4a"; // bozkır başlığı: sivri + kürk kenar
      p.poly([[cx - a * 0.9, hc - b * 0.4], [cx - a * 0.3, crown - 60 * u], [cx + a * 0.1, crown - 76 * u], [cx + a * 0.9, hc - b * 0.4]], c);
      const fp = []; for (let i = 0; i <= 14; i++) fp.push([cx - a * 1.08 + i * a * 2.16 / 14, hc - b * 0.42 + (i % 2 ? -10 : 6) * u]);
      p.poly([...fp, [cx + a * 1.08, hc - b * 0.3], [cx - a * 1.08, hc - b * 0.3]], fur); break; }
    case "hood": { const c = s.hatCol || "#9a7a52"; p.poly([[cx - a * 1.02, hc - b * 0.3], [cx - a * 0.2, crown - 54 * u], [cx + a * 1.02, hc - b * 0.3]], c); p.poly(rrect(cx - a * 1.06, hc - b * 0.38, cx + a * 1.06, hc - b * 0.26, 4 * u), shade(c, 0.8)); break; }
    case "coif": { const st = s.hatCol || "#b9c2cc", ml = "#8f98a3"; // şövalye: zincir başlık + çelik kubbe (yüz açık)
      p.poly([[cx - a * 1.14, hc + b * 0.62], [cx - a * 1.16, hc - b * 0.5], [cx, crown - 18 * u], [cx + a * 1.16, hc - b * 0.5], [cx + a * 1.14, hc + b * 0.62], [cx + a * 0.8, hc + b * 0.62], [cx + a * 0.86, hc - b * 0.2], [cx - a * 0.86, hc - b * 0.2], [cx - a * 0.8, hc + b * 0.62]], ml);
      for (let y = hc - b * 0.3; y < hc + b * 0.6; y += 12 * u) { p.stroke([[cx - a * 1.1, y], [cx - a * 0.84, y]], 2 * u, "#5f6772"); p.stroke([[cx + a * 0.84, y], [cx + a * 1.1, y]], 2 * u, "#5f6772"); }
      const pts = []; for (let i = 0; i <= 24; i++) { const t = Math.PI + (i / 24) * Math.PI; pts.push([cx + a * 1.0 * Math.cos(t), hc - b * 0.36 + b * 0.84 * Math.sin(t)]); }
      p.poly(pts, st); p.poly(rrect(cx - a * 1.02, hc - b * 0.44, cx + a * 1.02, hc - b * 0.3, 4 * u), shade(st, 0.8)); p.stroke([[cx - a * 0.4, crown + 6 * u], [cx - a * 0.2, crown - 10 * u]], 4 * u, "#ffffff"); break; }
    case "brim": { const c = s.hatCol || "#2b2633"; p.ell(cx, crown + 22 * u, a * 1.5, 20 * u, c); p.poly(rrect(cx - a * 0.7, crown - 34 * u, cx + a * 0.7, crown + 18 * u, 12 * u), c); p.poly(rrect(cx - a * 0.72, crown + 2 * u, cx + a * 0.72, crown + 14 * u, 2 * u), s.hatBand || "#b8262e");
      if (s.feather) p.limb([[cx + a * 0.5, crown], [cx + a * 1.0, crown - 50 * u], [cx + a * 1.3, crown - 70 * u]], s.feather, 12 * u); break; }
    case "goggles": { p.poly(rrect(cx - a * 0.86, hc - 8 * u, cx + a * 0.86, hc + 30 * u, 10 * u), "#2b2f3a"); p.poly(rrect(cx - a * 0.7, hc - 2 * u, cx + a * 0.7, hc + 22 * u, 6 * u), "#7cc4ff", 0); p.stroke([[cx - a * 0.86, hc + 10 * u], [cx - a * 1.05, hc + 4 * u]], 7 * u, "#2b2f3a"); p.stroke([[cx + a * 0.86, hc + 10 * u], [cx + a * 1.05, hc + 4 * u]], 7 * u, "#2b2f3a");
      p.arc(cx, hc - b * 0.1, a * 1.06, b * 0.95, 200, 340, 8 * u, "#2b2f3a"); for (const sd of [-1, 1]) p.ell(cx + sd * a * 1.02, hc - 6 * u, 16 * u, 22 * u, "#2b2f3a"); break; }
    case "wild": { const c = s.hairCol || "#3a2a1a", pts = []; // dağınık mağara saçı
      for (let i = 0; i <= 16; i++) { const t = Math.PI + (i / 16) * Math.PI, r = i % 2 ? 1.0 : 1.28; pts.push([cx + a * 1.08 * r * Math.cos(t), hc - b * 0.15 + b * 0.95 * r * Math.sin(t)]); }
      p.poly(pts, c); for (const sd of [-1, 1]) p.poly([[cx + sd * a * 0.9, hc - b * 0.3], [cx + sd * a * 1.22, hc + b * 0.2], [cx + sd * a * 0.96, hc + b * 0.05]], c); break; }
    case "nasal": { // normand/şövalye konik miğfer + burun koruması
      const st = s.hatCol || "#b9c2cc";
      p.poly([[cx - a * 1.06, hc - b * 0.28], [cx - a * 0.7, crown - 24 * u], [cx, crown - 84 * u], [cx + a * 0.7, crown - 10 * u], [cx + a * 1.06, hc - b * 0.28]], st);
      p.poly(rrect(cx - a * 1.08, hc - b * 0.36, cx + a * 1.08, hc - b * 0.2, 4 * u), shade(st, 0.8));
      p.poly(rrect(cx - 9 * u, hc - b * 0.24, cx + 9 * u, hc + b * 0.12, 3 * u), shade(st, 0.85));
      p.stroke([[cx - a * 0.4, crown + 10 * u], [cx - a * 0.2, crown - 20 * u]], 4 * u, "#ffffff");
      break; }
    case "tricorn": { const c = s.hatCol || "#1f1d24";
      p.poly([[cx - a * 1.25, crown + 26 * u], [cx, crown - 44 * u], [cx + a * 1.25, crown + 26 * u], [cx, crown + 8 * u]], c);
      p.stroke([[cx - a * 1.2, crown + 24 * u], [cx, crown + 6 * u], [cx + a * 1.2, crown + 24 * u]], 6 * u, s.hatBand || "#e9d9a8"); break; }
    case "ops": { const c = s.hatCol || "#6b6a4a"; // modern miğfer + gece görüş montu
      const pts = []; for (let i = 0; i <= 24; i++) { const t = Math.PI + (i / 24) * Math.PI; pts.push([cx + a * 1.1 * Math.cos(t), hc - b * 0.18 + b * 1.0 * Math.sin(t)]); }
      p.poly(pts, c); p.poly(rrect(cx - a * 1.12, hc - b * 0.24, cx + a * 1.12, hc - b * 0.1, 6 * u), shade(c, 0.8));
      p.poly(rrect(cx - 22 * u, crown - 2 * u, cx + 22 * u, crown + 26 * u, 5 * u), "#2b2f3a");
      for (const sd of [-1, 1]) p.ell(cx + sd * a * 1.02, hc - b * 0.45, 14 * u, 22 * u, "#3a3d45"); break; }
    case "headband": p.poly(rrect(cx - a * 1.02, hc - b * 0.5, cx + a * 1.02, hc - b * 0.34, 6 * u), s.hatCol || "#f4efe4"); p.dot(cx, hc - b * 0.42, 9 * u, s.hatBand || "#b8262e"); break;
    case "tophat": {
      p.poly(rrect(cx - 42 * u, crown - 78 * u, cx + 42 * u, crown + 10 * u, 6 * u), col);
      p.poly(rrect(cx - 42 * u, crown - 8 * u, cx + 42 * u, crown + 6 * u, 2 * u), band, 0);
      p.poly(rrect(cx - 66 * u, crown + 4 * u, cx + 66 * u, crown + 16 * u, 6 * u), col);
      break;
    }
    case "bowler": {
      const pts = []; for (let i = 0; i <= 20; i++) { const t = Math.PI + (Math.PI * i) / 20; pts.push([cx + 48 * u * Math.cos(t), crown + 14 * u + 52 * u * Math.sin(t)]); }
      p.poly(pts, col); p.poly(rrect(cx - 62 * u, crown + 8 * u, cx + 62 * u, crown + 20 * u, 6 * u), col);
      p.poly(rrect(cx - 47 * u, crown + 2 * u, cx + 47 * u, crown + 9 * u, 2 * u), band, 0);
      break;
    }
    case "fedora": {
      p.poly([[cx - 46 * u, crown + 10 * u], [cx - 40 * u, crown - 40 * u], [cx - 8 * u, crown - 30 * u], [cx, crown - 44 * u], [cx + 8 * u, crown - 30 * u], [cx + 40 * u, crown - 40 * u], [cx + 46 * u, crown + 10 * u]], col);
      p.poly(rrect(cx - 46 * u, crown - 4 * u, cx + 46 * u, crown + 6 * u, 2 * u), band, 0);
      p.poly([[cx - 80 * u, crown + 18 * u], [cx - 60 * u, crown + 4 * u], [cx + 60 * u, crown + 4 * u], [cx + 80 * u, crown + 18 * u], [cx + 50 * u, crown + 22 * u], [cx - 50 * u, crown + 22 * u]], col);
      break;
    }
    case "cap": {
      const pts = []; for (let i = 0; i <= 20; i++) { const t = Math.PI + (Math.PI * i) / 20; pts.push([cx + a * 0.98 * Math.cos(t), hc - b * 0.28 + b * 0.82 * Math.sin(t)]); }
      p.poly(pts, col); p.poly([[cx - 10 * u, hc - b * 0.32], [cx + a * 1.35, hc - b * 0.3], [cx + a * 1.3, hc - b * 0.18], [cx - 10 * u, hc - b * 0.2]], col);
      p.dot(cx, crown + 4 * u, 5 * u, shade(col, 0.7));
      break;
    }
    case "softcap": { const col = s.hatCol || "#7d6e48";
      p.poly(rrect(cx - a * 1.08, crown - 4 * u, cx + a * 1.12, crown + 40 * u, 18 * u), col); p.poly(rrect(cx - a * 0.98, crown + 26 * u, cx + a * 0.98, crown + 44 * u, 6 * u), shade(col, 0.8));
      p.poly([[cx + a * 0.2, crown + 40 * u], [cx + a * 1.32, crown + 44 * u], [cx + a * 1.22, crown + 58 * u], [cx + a * 0.2, crown + 52 * u]], shade(col, 0.7)); p.dot(cx + a * 0.1, crown + 12 * u, 6 * u, "#c9a23a"); break; }
    case "beret": p.ell(cx - 6 * u, crown + 6 * u, a * 0.95, 26 * u, col, p.ol, -8); p.dot(cx - 4 * u, crown - 20 * u, 5 * u, INK); break;
    case "crown": {
      const y0 = crown + 14 * u, pts = [[cx - 44 * u, y0], [cx - 48 * u, y0 - 50 * u], [cx - 24 * u, y0 - 26 * u], [cx, y0 - 58 * u], [cx + 24 * u, y0 - 26 * u], [cx + 48 * u, y0 - 50 * u], [cx + 44 * u, y0]];
      p.poly(pts, s.hatCol || "#f2c23a"); for (const x of [-48, 0, 48]) p.dot(cx + x * u, y0 - (x ? 50 : 58) * u, 6 * u, "#e04848");
      break;
    }
    case "helmet": {
      const pts = []; for (let i = 0; i <= 20; i++) { const t = Math.PI + (Math.PI * i) / 20; pts.push([cx + a * 1.06 * Math.cos(t), hc - b * 0.12 + b * 0.95 * Math.sin(t)]); }
      p.poly(pts, s.hatCol || "#5d6b3a"); p.poly(rrect(cx - a * 1.18, hc - b * 0.2, cx + a * 1.18, hc - b * 0.08, 5 * u), s.hatCol || "#5d6b3a");
      break;
    }
    case "brodie": {
      const col = s.hatCol || "#5b6340";
      p.poly(rrect(cx - a * 1.55, hc - b * 0.5, cx + a * 1.55, hc - b * 0.36, 6 * u), shade(col, 0.85));
      const pts = []; for (let i = 0; i <= 20; i++) { const t = Math.PI + (Math.PI * i) / 20; pts.push([cx + a * 0.98 * Math.cos(t), hc - b * 0.42 + b * 0.86 * Math.sin(t)]); }
      p.poly(pts, col); p.stroke([[cx - a * 0.5, hc - b * 1.05], [cx - a * 0.2, hc - b * 1.18]], 5 * u, "#ffffff"); p.dot(cx, hc - b * 1.24, 4 * u, shade(col, 0.7));
      break;
    }
    case "chef": {
      for (const [dx, dy, r] of [[-26, -40, 26], [0, -54, 30], [26, -40, 26]]) p.ell(cx + dx * u, crown + dy * u, r * u, r * u, WHITE);
      p.poly(rrect(cx - 40 * u, crown - 30 * u, cx + 40 * u, crown + 12 * u, 4 * u), WHITE);
      break;
    }
    case "hardhat": {
      const pts = []; for (let i = 0; i <= 20; i++) { const t = Math.PI + (Math.PI * i) / 20; pts.push([cx + a * 0.92 * Math.cos(t), crown + 26 * u + 58 * u * Math.sin(t)]); }
      p.poly(pts, s.hatCol || "#f4b62c"); p.poly(rrect(cx - a * 1.1, crown + 18 * u, cx + a * 1.1, crown + 30 * u, 5 * u), s.hatCol || "#f4b62c");
      break;
    }
    case "fez": p.poly([[cx - 30 * u, crown + 12 * u], [cx - 24 * u, crown - 46 * u], [cx + 24 * u, crown - 46 * u], [cx + 30 * u, crown + 12 * u]], s.hatCol || "#b8262e"); p.stroke([[cx, crown - 46 * u], [cx + 20 * u, crown - 10 * u]], 3 * u); break;
    case "turban": {
      const c = s.hatCol || "#f4efe4";
      p.ell(cx, crown + 18 * u, 70 * u, 40 * u, c);
      for (let i = 0; i < 3; i++) p.arc(cx, crown + 4 * u + i * 13 * u, 64 * u - i * 4 * u, 22 * u, 200, 340, 3.2 * u, shade(c, 0.8));
      p.dot(cx, crown - 14 * u, 9 * u, s.hatBand || "#b8262e");
      break;
    }
    case "kavuk": {
      const c = s.hatCol || "#f4efe4";
      p.poly(rrect(cx - 44 * u, crown - 92 * u, cx + 44 * u, crown + 22 * u, 22 * u), c);
      for (let i = 0; i < 4; i++) p.stroke([[cx - 42 * u, crown - 70 * u + i * 24 * u], [cx + 42 * u, crown - 60 * u + i * 24 * u]], 3 * u, shade(c, 0.8));
      p.ell(cx, crown + 20 * u, 66 * u, 22 * u, s.hatBand || "#c9a24a");
      p.dot(cx, crown - 96 * u, 10 * u, "#b8262e");
      break;
    }
    case "police": {
      p.poly(rrect(cx - 50 * u, crown - 34 * u, cx + 50 * u, crown + 10 * u, 10 * u), s.hatCol || "#22305a");
      p.poly([[cx - 44 * u, crown + 6 * u], [cx + 44 * u, crown + 6 * u], [cx + 56 * u, crown + 20 * u], [cx - 56 * u, crown + 20 * u]], INK, 0);
      p.dot(cx, crown - 12 * u, 8 * u, "#e8c45a");
      break;
    }
  }
};

// ---------- elde tutulan obje ----------
export const drawProp = (p, kind, x, y, u, opt = {}) => {
  switch (kind) {
    case "paper": { p.poly(rrect(x - 26 * u, y - 34 * u, x + 26 * u, y + 34 * u, 2 * u), "#fbf8ef", 3 * u); for (let i = 0; i < 5; i++) p.stroke([[x - 17 * u, y - 20 * u + i * 9 * u], [x + (i === 4 ? 4 : 17) * u, y - 20 * u + i * 9 * u]], 2.2 * u, "#9aa0b0"); if (opt.stamp) p.ell(x + 8 * u, y + 20 * u, 9 * u, 9 * u, null, 3 * u); break; }
    case "money": { for (let i = 2; i >= 0; i--) { p.poly(rrect(x - 32 * u + i * 3 * u, y - 16 * u - i * 5 * u, x + 32 * u + i * 3 * u, y + 16 * u - i * 5 * u, 3 * u), "#6fb46a", 3 * u); } p.ell(x + 6 * u, y - 10 * u, 8 * u, 8 * u, "#9fd59a", 2.4 * u); p.poly(rrect(x - 4 * u, y - 26 * u, x + 4 * u, y + 6 * u, 1), "#f0e3a8", 0); break; }
    case "bag": { if (opt.gold) for (const [dx, dy] of [[-10, -30], [8, -34], [0, -40]]) p.ell(x + dx * u, y + dy * u, 11 * u, 11 * u, "#f2c23a", 2.6 * u); p.poly([[x - 30 * u, y + 34 * u], [x - 34 * u, y - 4 * u], [x - 12 * u, y - 24 * u], [x + 12 * u, y - 24 * u], [x + 34 * u, y - 4 * u], [x + 30 * u, y + 34 * u]], opt.col || "#c79a5b", 3.2 * u); p.stroke([[x - 14 * u, y - 22 * u], [x + 14 * u, y - 22 * u]], 5 * u, opt.tie || INK); if (opt.text !== "") p.text(opt.text || "$", x, y + 10 * u, 34 * u, INK); break; }
    case "phone": p.poly(rrect(x - 14 * u, y - 26 * u, x + 14 * u, y + 26 * u, 5 * u), "#2b2f3a", 3 * u); p.poly(rrect(x - 10 * u, y - 20 * u, x + 10 * u, y + 18 * u, 2 * u), "#8fd0ff", 0); break;
    case "cup": p.poly([[x - 16 * u, y - 18 * u], [x + 16 * u, y - 18 * u], [x + 12 * u, y + 20 * u], [x - 12 * u, y + 20 * u]], opt.col || WHITE, 3 * u); p.arc(x + 18 * u, y - 2 * u, 8 * u, 9 * u, -80, 80, 3 * u); break;
    case "key": p.ell(x, y - 18 * u, 11 * u, 11 * u, "#f2c23a", 3 * u); p.limb([[x, y - 7 * u], [x, y + 26 * u]], "#f2c23a", 6 * u); p.limb([[x, y + 18 * u], [x + 9 * u, y + 18 * u]], "#f2c23a", 5 * u); break;
    case "coin": p.ell(x, y, 16 * u, 16 * u, "#f2c23a", 3 * u); p.ell(x, y, 10 * u, 10 * u, null, 2 * u); break;
    case "briefcase": p.poly(rrect(x - 36 * u, y - 14 * u, x + 36 * u, y + 30 * u, 5 * u), "#6b4428", 3 * u); p.poly(rrect(x - 12 * u, y - 24 * u, x + 12 * u, y - 12 * u, 3 * u), null, 3 * u); break;
    case "letter": p.poly(rrect(x - 32 * u, y - 20 * u, x + 32 * u, y + 20 * u, 2 * u), "#f4ecd6", 3 * u); p.stroke([[x - 32 * u, y - 20 * u], [x, y + 4 * u], [x + 32 * u, y - 20 * u]], 2.6 * u); p.dot(x, y + 4 * u, 6 * u, "#b8262e"); break;
    case "sign": {
      p.limb([[x, y + 10 * u], [x, y + 120 * u]], "#8a6a46", 7 * u);
      p.poly(rrect(x - 70 * u, y - 46 * u, x + 70 * u, y + 20 * u, 6 * u), opt.col || "#fbf3dc", 3.4 * u);
      if (opt.text) p.text(opt.text, x, y - 13 * u, (opt.size || 26) * u, opt.ink || INK);
      break;
    }
    case "magnifier": p.ell(x, y - 12 * u, 18 * u, 18 * u, "#cfe9ff", 4 * u); p.limb([[x + 12 * u, y + 2 * u], [x + 30 * u, y + 30 * u]], "#6b4428", 6 * u); break;
    case "pen": p.limb([[x - 4 * u, y + 20 * u], [x + 6 * u, y - 24 * u]], "#2f5fb0", 5 * u); break;
    case "scroll": p.poly(rrect(x - 22 * u, y - 36 * u, x + 22 * u, y + 36 * u, 3 * u), "#f2e2b8", 3 * u); p.ell(x, y - 36 * u, 26 * u, 6 * u, "#e2cc96", 3 * u); p.ell(x, y + 36 * u, 26 * u, 6 * u, "#e2cc96", 3 * u); break;
    case "laptop": p.poly([[x - 40 * u, y + 8 * u], [x + 40 * u, y + 8 * u], [x + 48 * u, y + 18 * u], [x - 48 * u, y + 18 * u]], "#9aa3b2", 3 * u); p.poly(rrect(x - 36 * u, y - 40 * u, x + 36 * u, y + 8 * u, 3 * u), "#2b2f3a", 3 * u); p.poly(rrect(x - 31 * u, y - 35 * u, x + 31 * u, y + 3 * u, 2 * u), opt.col || "#7cc4ff", 0); break;
    case "ticket": p.poly(rrect(x - 30 * u, y - 16 * u, x + 30 * u, y + 16 * u, 3 * u), opt.col || "#f6d36b", 3 * u); if (opt.text) p.text(opt.text, x, y, 14 * u, INK); break;
  }
};

// ---------- karakter ----------
// spec: { skin, shirt, pants, shoes, jacket, tie, dress, apron, hat, hatCol, hatBand, hair, hairCol, moustache, beard, glasses, build, seed, belly }
// st:   { face, look, blink, arms (ad veya [[u,l],[u,l]]), legs: stand|walk|sit|run, phase, tilt, headTilt, bob, talk, prop:{kind,hand,text,...}, lean }
export function drawChar(g, spec, st = {}) {
  if (!spec.horse) return drawChar0(g, spec, st);
  const p = new Pen(g); drawHorse(p, spec, st);
  g.save(); g.translate(-10, -300); drawChar0(g, spec, { ...st, legs: "sit", bob: (st.bob || 0) + 10 * Math.abs(Math.sin((st.gallop || 0) * Math.PI * 2)) }); g.restore();
  // binicinin önündeki bacak atın üstünde görünsün
  p.limb([[300, 700], [330, 770], [320, 830]], mix(spec.pants || "#3b3f52", INK, 0.25), 18); p.ell(336, 832, 30, 13, spec.shoes || INK, 7);
}
function drawChar0(g, spec, st = {}) {
  const p = new Pen(g), u = 1;
  const build = spec.build || "adult", kid = build === "kid", stout = build === "stout";
  const skin = spec.skin || SKINS[0], seed = spec.seed || 1;
  const sole = 975, legLen = kid ? 230 : 330, torsoH = kid ? 170 : stout ? 230 : 215, torsoW = kid ? 118 : stout ? 190 : 150;
  const headA = kid ? 142 : 156, headB = kid ? 134 : 144;
  const ph = (st.phase || 0) * Math.PI * 2, legs = st.legs || "stand";
  const bob = legs === "walk" ? 10 * Math.abs(Math.sin(ph)) : legs === "run" ? 22 * Math.abs(Math.sin(ph)) : 0;
  const sit = legs === "sit";
  const hipY = (sit ? sole - 150 : sole - legLen) - bob + (st.bob || 0);
  const cx = 300, top = hipY - torsoH, shoulderY = top + 38;
  const tilt = rad(st.tilt || 0);
  g.save();
  g.translate(cx, sole); g.rotate(tilt * 0.35); g.translate(-cx, -sole);

  // bacaklar + ayaklar
  const legCol = spec.pants || "#3b3f52", shoe = spec.shoes || INK, lw = kid ? 16 : 18;
  const hipL = [cx - torsoW * 0.22, hipY - 6], hipR = [cx + torsoW * 0.22, hipY - 6];
  let fL, fR;
  if (sit) { fL = [cx - 70, sole - 150]; fR = [cx + 70, sole - 150]; }
  else if (legs === "walk" || legs === "run") {
    const amp = legs === "run" ? 70 : 42, lift = legs === "run" ? 60 : 26;
    fL = [hipL[0] + amp * Math.sin(ph), sole - Math.max(0, lift * Math.sin(ph + Math.PI))];
    fR = [hipR[0] + amp * Math.sin(ph + Math.PI), sole - Math.max(0, lift * Math.sin(ph))];
  } else { fL = [hipL[0] - 8, sole]; fR = [hipR[0] + 8, sole]; }
  const knee = (h, f, side) => sit ? [h[0] + side * 14, h[1] + 4] : [(h[0] + f[0]) / 2 + side * 6, (h[1] + f[1]) / 2];
  for (const [h, f, side] of [[hipL, fL, -1], [hipR, fR, 1]]) {
    if (sit) { p.limb([h, [f[0], h[1] + 10], [f[0], sole - 8]], legCol === INK ? INK : mix(legCol, INK, 0.25), lw); p.ell(f[0] + side * 14, sole - 6, 30, 13, shoe, 7); }
    else { p.limb([h, knee(h, f, side), f], mix(legCol, INK, 0.25), lw); p.ell(f[0] + side * 16, f[1] - 6, 30, 13, shoe, 7); }
  }
  // elbise/etek bacakların üstüne
  if (spec.dress) {
    const pts = [[cx - torsoW * 0.5, top + 80], [cx + torsoW * 0.5, top + 80], [cx + torsoW * 0.82, hipY + 70], [cx - torsoW * 0.82, hipY + 70]];
    p.poly(pts, spec.dress);
  }
  // kanatlar (gövdenin arkasında)
  if (spec.wings) {
    const flap = st.flap ?? 20, wc = spec.wingCol || "#efe3cc", wt = spec.wingTip || "#8a6a46";
    for (const side of [-1, 1]) {
      const bx = cx + side * torsoW * 0.28, by = top + 34;
      for (let k = 5; k >= 0; k--) {
        const L = 370 - k * 36, w = 42 - k * 2;
        const ex = bx + side * Math.cos(rad(flap - k * 13 + 10)) * L, ey = by - Math.sin(rad(flap - k * 13 + 10)) * L;
        const mxp = (bx + ex) / 2, myp = (by + ey) / 2, ang = Math.atan2(ey - by, ex - bx) * 180 / Math.PI;
        p.ell(mxp, myp, L / 2, w, k < 2 ? wt : wc, 6, ang);
      }
      p.ell(bx + side * 55, by + 4, 85, 46, wc, 6, side * -(flap - 10));
    }
  }
  if (spec.monkey) { const fur = spec.shirt || "#8a5a36", tw = st.tailWag || 0; // kuyruk
    p.limb([[cx + torsoW * 0.3, hipY - 20], [cx + torsoW * 0.95, hipY - 40 + 20 * Math.sin(tw)], [cx + torsoW * 1.15, hipY - 170 + 30 * Math.cos(tw)], [cx + torsoW * 0.9, hipY - 230]], mix(fur, INK, 0.15), 14); }
  // gövde (fasulye)
  const lean = (st.lean || 0) * 30;
  const body = [];
  for (let i = 0; i <= 40; i++) {
    const t = (i / 40) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
    const wy = s > 0 ? 1 + 0.12 * s : 1 - 0.08 * -s;
    body.push([cx + lean * (0.5 - (s + 1) / 2) + (torsoW / 2) * wy * Math.sign(c) * Math.pow(Math.abs(c), 0.8), top + torsoH / 2 + (torsoH / 2) * Math.sign(s) * Math.pow(Math.abs(s), 0.9)]);
  }
  const shirt = spec.shirt || "#3f6fb5";
  p.crescent(body, shirt, shade(shirt, 0.74), cx, top + torsoH / 2, torsoW * 0.6);
  if (spec.jacket) {
    p.clip(body, () => {
      p.poly([[cx - torsoW, top - 10], [cx - 14, top - 10], [cx - 6, top + torsoH * 0.62], [cx - torsoW, hipY + 40]], spec.jacket, 0);
      p.poly([[cx + torsoW, top - 10], [cx + 14, top - 10], [cx + 6, top + torsoH * 0.62], [cx + torsoW, hipY + 40]], spec.jacket, 0);
      p.stroke([[cx - 16, top], [cx - 4, top + torsoH * 0.6]], 5); p.stroke([[cx + 16, top], [cx + 4, top + torsoH * 0.6]], 5);
    });
  }
  if (spec.apron) p.clip(body, () => p.poly(rrect(cx - torsoW * 0.32, top + 40, cx + torsoW * 0.32, hipY + 30, 12), spec.apron, 5));
  if (spec.tie) p.poly([[cx - 9, top + 6], [cx + 9, top + 6], [cx + 13, top + 70], [cx, top + 88], [cx - 13, top + 70]], spec.tie, 5);
  if (spec.buttons) for (let i = 0; i < 3; i++) p.dot(cx, top + 60 + i * 38, 6, spec.buttons);
  if (spec.belt) p.clip(body, () => p.poly(rrect(cx - torsoW, hipY - 30, cx + torsoW, hipY - 10, 2), spec.belt, 5));
  p.poly(body, null, p.ol);
  if (spec.armor) drawArmor(p, spec, body, cx, top, torsoW, torsoH, hipY);
  if (st.belt) p.clip(body, () => { p.stroke([[cx - torsoW * 0.6, top - 10], [cx + torsoW * 0.6, hipY - 20]], 34, "#c8321e"); p.ell(cx, top + torsoH * 0.52, 40, 30, "#f2c23a", 5); p.text("★", cx, top + torsoH * 0.52 + 2, 38, "#c8321e"); });

  // kollar
  let arms = st.arms || "hang";
  const sway = legs === "walk" ? 16 * Math.sin(ph) : legs === "run" ? 34 * Math.sin(ph) : 0;
  const armCol = spec.sleeve || (spec.jacket ? mix(spec.jacket, INK, 0.12) : mix(shirt, INK, 0.12)), aw = kid ? 14 : 16, U = kid ? 96 : 112, L = kid ? 86 : 100;
  const hands = [];
  if (arms === "cross") {
    p.limb([[cx - torsoW * 0.42, shoulderY], [cx - torsoW * 0.25, shoulderY + 90], [cx + torsoW * 0.3, shoulderY + 70]], armCol, aw);
    p.limb([[cx + torsoW * 0.42, shoulderY], [cx + torsoW * 0.25, shoulderY + 90], [cx - torsoW * 0.3, shoulderY + 76]], armCol, aw);
    p.dot(cx + torsoW * 0.3, shoulderY + 70, 13, skin); p.dot(cx - torsoW * 0.3, shoulderY + 76, 13, skin);
  } else {
    const A = typeof arms === "string" ? ARMS[arms] || ARMS.hang : arms;
    [[-1, A[0], sway], [1, A[1], -sway]].forEach(([side, [ua, la], sw]) => {
      const sx = cx + side * torsoW * 0.44, sy = shoulderY;
      const wave = arms === "wave" && side === 1 ? 18 * Math.sin((st.phase || 0) * Math.PI * 6) : 0;
      const a1 = rad(ua + sw * 0.4 * side), a2 = rad(ua + la + wave + sw * 0.2 * side);
      const e = [sx + side * U * Math.sin(a1), sy + U * Math.cos(a1)], h = [e[0] + side * L * Math.sin(a2), e[1] + L * Math.cos(a2)];
      p.limb([[sx, sy], e, h], armCol, aw);
      p.ell(h[0], h[1], 14, 14, skin, 6);
      hands.push(h);
    });
  }

  if (spec.armor) drawPauldrons(p, spec, cx, shoulderY, torsoW);
  // önde tutulan silah kafanın arkasında kalmasın diye sonra çiziliyor
  // kafa
  const hTilt = rad(st.headTilt || 0) + tilt * 0.3;
  const hc = top - headB + 26, crown = hc - headB;
  g.save(); g.translate(cx, top + 10); g.rotate(hTilt); g.translate(-cx, -(top + 10));
  const head = headPts(cx, hc, headA, headB, seed);
  if (spec.hair === "long") drawHair(p, spec, cx, crown, hc, headA, headB, u);
  if (spec.monkey) for (const side of [-1, 1]) { p.ell(cx + side * headA * 0.98, hc - 4, headA * 0.34, headA * 0.32, skin, p.ol); p.ell(cx + side * headA * 0.98, hc - 4, headA * 0.2, headA * 0.19, spec.monkey, 0); }
  p.crescent(head, skin, shade(skin, 0.86), cx, hc, headA);
  p.poly(head, null, p.ol + 1);
  if (spec.monkey) { const fc = spec.monkey, U5 = headA / 50; // yüz maskesi (iki göz dairesi + ağız bölgesi)
    p.ell(cx - 15 * U5, hc + 2 * U5, 17 * U5, 18 * U5, fc, 0); p.ell(cx + 15 * U5, hc + 2 * U5, 17 * U5, 18 * U5, fc, 0); p.ell(cx, hc + 27 * U5, 27 * U5, 18 * U5, fc, 0);
    p.dot(cx - 4 * U5, hc + 19 * U5, 1.8 * U5, INK); p.dot(cx + 4 * U5, hc + 19 * U5, 1.8 * U5, INK);  taper(p, [cx - 6 * U5, crown + 4 * U5], [cx + 2 * U5, crown - 12 * U5], 5 * U5, 2 * U5, shade(skin, 0.7)); taper(p, [cx + 4 * U5, crown + 4 * U5], [cx + 12 * U5, crown - 8 * U5], 4 * U5, 2 * U5, shade(skin, 0.7)); }
  if (spec.hair) drawHair(p, spec.hair === "long" ? { ...spec, hair: "part" } : spec, cx, crown, hc, headA, headB, u);
  const F = FACES[st.face || "neutral"] || FACES.neutral;
  const uu = headA / 50, look = st.look ?? F.look ?? 0, ey = hc + 6 * uu, ex = 17 * uu, mx = cx + look * 5 * uu, my = hc + 30 * uu;
  drawEye(p, F.eye, cx - ex, ey, uu, -1, look, st.blink || 0);
  drawEye(p, F.eye, cx + ex, ey, uu, 1, look, st.blink || 0);
  const [bi, bo] = F.brow;
  for (const side of [-1, 1]) taper(p, [cx + side * (ex - 7 * uu) + look * 3 * uu, ey - 13 * uu + bi * uu * 0.6], [cx + side * (ex + 8 * uu) + look * 3 * uu, ey - 14 * uu + bo * uu * 0.6], 4 * uu, 2.6 * uu);
  if (spec.glasses) { for (const side of [-1, 1]) p.ell(cx + side * ex + look * 3 * uu, ey, 11 * uu, 10 * uu, null, 2.4 * uu); p.stroke([[cx - ex + 11 * uu, ey], [cx + ex - 11 * uu, ey]], 2.4 * uu); }
  if (spec.moustache) {
    const mc = spec.moustache;
    taper(p, [mx - 2 * uu, my - 8 * uu], [mx - 16 * uu, my - 4 * uu], 6 * uu, 2.6 * uu, mc);
    taper(p, [mx + 2 * uu, my - 8 * uu], [mx + 16 * uu, my - 4 * uu], 6 * uu, 2.6 * uu, mc);
  }
  if (spec.beard) { const pts = []; for (let i = 0; i <= 20; i++) { const t = (i / 20) * Math.PI; pts.push([cx + headA * 0.8 * Math.cos(t), hc + 22 * uu + headB * 0.62 * Math.sin(t)]); } pts.push([cx - headA * 0.8, hc + 22 * uu]); p.poly(pts, spec.beard, p.ol); }
  if (st.vis) drawViseme(p, st.vis, mx, my + (spec.beard ? -4 * uu : 0), uu);
  else drawMouth(p, F.mouth, mx, my + (spec.beard ? -4 * uu : 0), uu, st.talk || 0);
  if (spec.hat) drawHat(p, spec, cx, crown, hc, headA, headB, headA / 98);
  if (st.sweat) { p.poly([[cx + headA * 0.75, hc - 40], [cx + headA * 0.86, hc - 8], [cx + headA * 0.64, hc - 8]], "#8fd0ff", 4); }
  if (st.tear) { const t = Math.min(1, st.tear), tx = cx + ex * 0.9 + look * 5 * uu, ty = ey + 14 * uu + t * 34 * uu, r = (3 + 4 * Math.min(1, t * 3)) * uu;
    p.poly([[tx, ty - r * 2], [tx + r, ty], [tx, ty + r], [tx - r, ty]], "#9fdcff", 3); p.dot(tx - r * 0.3, ty - r * 0.2, r * 0.35, "#ffffff"); }
  if (st.blush) for (const side of [-1, 1]) p.ell(cx + side * 34 * uu, my - 6 * uu, 9 * uu, 5 * uu, "#f4a3a3", 0);
  g.restore();

  // eldeki obje
  if (st.prop2 && WEAPONS[st.prop2.kind] && hands.length) { const h = hands[0]; p.g.save(); p.g.translate(h[0] + (st.prop2.dx || 0), h[1] + (st.prop2.dy || 0)); p.g.rotate(rad(st.prop2.ang || 0)); p.g.scale(st.prop2.s || 1.5, st.prop2.s || 1.5); WEAPONS[st.prop2.kind](p, st.prop2); p.g.restore(); }
  if (st.prop && hands.length) {
    const h = st.prop.hand === "l" ? hands[0] : hands[hands.length - 1];
    if (WEAPONS[st.prop.kind]) { p.g.save(); p.g.translate(h[0], h[1]); p.g.rotate(rad(st.prop.ang || 0)); p.g.scale(st.prop.s || 1.5, st.prop.s || 1.5); WEAPONS[st.prop.kind](p, st.prop); p.g.restore(); p.ell(h[0], h[1], 15, 15, skin, 6); }
    else drawProp(p, st.prop.kind, h[0] + (st.prop.dx || 0), h[1] - 24 + (st.prop.dy || 0), 1.15, st.prop);
  }
  g.restore();
}



// ---------- at (yandan, sağa bakar; st.gallop 0..1 = dörtnal evresi) ----------
function drawHorse(p, s, st) {
  const coat = s.horseCol || "#c9a46a", mane = s.maneCol || "#3a2a1a", g = st.gallop || 0, ph = g * Math.PI * 2, run = st.gallop !== undefined;
  const by = 640 - (run ? 14 * Math.abs(Math.sin(ph)) : 0), dark = shade(coat, 0.78);
  // bacaklar: arka çift + ön çift, dörtnalda faz farkı
  const leg = (hx, off, col) => { const a = run ? Math.sin(ph + off) : 0, k = run ? Math.cos(ph + off) : 0;
    const knee = [hx + 26 * a, by + 150 - 10 * Math.max(0, k)], hoof = [hx + 70 * a, 975 - Math.max(0, 70 * k)];
    p.limb([[hx, by + 40], knee, hoof], col, 40); p.ell(hoof[0] + 8, hoof[1] - 6, 26, 14, INK, 4); };
  leg(130, 0.6, dark); leg(450, 2.4, dark);
  // kuyruk
  p.limb([[60, by - 40], [0, by + 10 + (run ? 24 * Math.sin(ph) : 0)], [-30, by + 130]], mane, 38);
  // gövde
  p.ell(300, by, 255, 118, coat);
  p.crescent(ellPts(300, by, 255, 118, 0), coat, dark, 300, by, 210); p.ell(300, by, 255, 118, null);
  // boyun + kafa
  p.poly([[420, by - 70], [505, by - 240], [600, by - 205], [540, by + 30]], coat);
  p.ell(605, by - 220, 82, 48, coat, p.ol, 25); p.ell(640, by - 196, 30, 24, shade(coat, 0.9), 6, 25);
  p.poly([[548, by - 262], [560, by - 312], [578, by - 258]], coat); p.dot(588, by - 234, 8, INK); p.dot(585, by - 237, 2.6, "#ffffff"); p.dot(656, by - 192, 4, INK);
  for (let i = 0; i < 6; i++) p.stroke([[520 - i * 14, by - 250 + i * 34], [490 - i * 14, by - 220 + i * 34]], 16, mane);
  leg(170, 3.6, coat); leg(480, 5.4, coat);
  // eyer + örtü
  p.poly(rrect(220, by - 110, 380, by - 60, 14), s.saddle || "#8a2a1a"); p.poly(rrect(240, by - 70, 360, by + 30, 8), s.blanket || "#2f6db5");
  if (s.trapper) { p.poly([[60, by - 40], [540, by - 40], [560, by + 150], [40, by + 150]], s.trapper); if (s.chevron) p.stroke([[110, by + 120], [300, by - 10], [490, by + 120]], 34, s.chevron); }
  if (s.quiver) { p.poly([[392, by - 70], [426, by - 80], [440, by + 40], [404, by + 46]], "#6b4428"); for (const dx of [0, 10, 20]) p.stroke([[400 + dx, by - 74], [396 + dx, by - 120]], 4, "#d8c49a"); }
}

// ---------- çağlar arası savaş: zırhlar ----------
function drawArmor(p, s, body, cx, top, W, H, hipY) {
  const k = s.armor;
  if (k === "fur") { // tek omuzlu kürk + yırtık etek
    p.clip(body, () => { p.poly([[cx - W, top - 20], [cx + W * 0.1, top - 20], [cx + W, top + H * 0.5], [cx + W, hipY + 60], [cx - W, hipY + 60]], s.furCol || "#8a5a32", 0);
      for (let i = 0; i < 9; i++) p.ell(cx - W * 0.6 + (i * 37) % (W * 1.2), top + 40 + (i * 53) % (H * 0.8), 10, 6, shade(s.furCol || "#8a5a32", 0.7), 0); });
    const hem = []; for (let i = 0; i <= 10; i++) hem.push([cx - W * 0.58 + i * W * 0.116, hipY - 8 + (i % 2 ? 46 : 18)]);
    p.poly([[cx - W * 0.6, hipY - 30], [cx + W * 0.6, hipY - 30], ...hem.reverse()], s.furCol || "#8a5a32");
  }
  if (k === "mail" || k === "plate") { // zincir zırh (+tabard) ya da tam plaka
    const steel = k === "plate" ? (s.steel || "#c4ccd6") : "#8f98a3";
    p.clip(body, () => { p.poly(body, steel, 0);
      if (k === "mail") for (let y = top; y < hipY + 40; y += 14) for (let x = cx - W; x < cx + W; x += 14) p.arc(x + ((y / 14) % 2) * 7, y, 6, 5, 200, 340, 2, "#5f6772");
      else { p.poly([[cx - 6, top], [cx + 6, top], [cx + 4, hipY], [cx - 4, hipY]], "#eef2f6", 0); p.stroke([[cx - W * 0.42, top + 40], [cx - W * 0.3, hipY - 40]], 10, "#e6ebf0"); for (const y of [hipY - 34, hipY - 4]) p.stroke([[cx - W, y], [cx + W, y]], 4, "#6e7782"); }
      if (s.tabard) { p.poly([[cx - W * 0.36, top - 10], [cx + W * 0.36, top - 10], [cx + W * 0.42, hipY + 60], [cx - W * 0.42, hipY + 60]], s.tabard, 5);
        if (s.cross) { p.poly(rrect(cx - 9, top + 30, cx + 9, top + 150, 2), s.cross, 0); p.poly(rrect(cx - 40, top + 62, cx + 40, top + 80, 2), s.cross, 0); }
        if (s.chevron) { p.stroke([[cx - W * 0.36, top + 120], [cx, top + 60], [cx + W * 0.36, top + 120]], 22, s.chevron); } } });
    p.poly(body, null, p.ol);
  }
  if (k === "lamellar") { // samuray dō: lake bantlar + renkli bağcık + etek plakaları
    const lac = s.lace || "#b8262e", lq = s.lacquer || "#2b2633";
    p.clip(body, () => { p.poly(body, lq, 0); for (let y = top + 30; y < hipY + 10; y += 26) { p.stroke([[cx - W, y], [cx + W, y]], 5, lac); for (let x = cx - W; x < cx + W; x += 22) p.stroke([[x, y - 12], [x + 6, y + 10]], 3, lac); }
      p.poly(rrect(cx - W, top - 10, cx + W, top + 26, 4), shade(lq, 1.3), 0); });
    p.poly(body, null, p.ol);
    for (let i = 0; i < 4; i++) { const x0 = cx - W * 0.58 + i * W * 0.3; p.poly(rrect(x0, hipY - 20, x0 + W * 0.27, hipY + 70, 4), lq); for (let y = hipY; y < hipY + 64; y += 20) p.stroke([[x0 + 4, y], [x0 + W * 0.27 - 4, y]], 4, lac); }
  }
  if (k === "coat") { // 18-19. yy kırmızı/mavi ceket + çapraz beyaz kemerler
    p.clip(body, () => { p.stroke([[cx - W * 0.5, top], [cx + W * 0.5, hipY]], 18, s.belts || "#f4efe4"); p.stroke([[cx + W * 0.5, top], [cx - W * 0.5, hipY]], 18, s.belts || "#f4efe4");
      p.ell(cx, top + H * 0.5, 16, 16, "#d8b44a", 4); for (let i = 0; i < 5; i++) p.dot(cx - W * 0.2, top + 30 + i * 34, 5, "#d8b44a"); });
  }
  if (k === "vest") { // modern plaka taşıyıcı + cepler
    const c = s.vestCol || "#5d6b3a";
    p.poly(rrect(cx - W * 0.46, top + 10, cx + W * 0.46, hipY - 4, 14), c);
    for (let i = 0; i < 3; i++) p.poly(rrect(cx - W * 0.4 + i * W * 0.28, hipY - 80, cx - W * 0.16 + i * W * 0.28, hipY - 12, 6), shade(c, 0.82));
    p.poly(rrect(cx - W * 0.2, top + 30, cx + W * 0.2, top + 60, 4), shade(c, 0.7));
  }
}
function drawPauldrons(p, s, cx, sy, W) {
  if (s.armor === "plate") for (const sd of [-1, 1]) { p.ell(cx + sd * W * 0.5, sy + 4, 46, 34, s.steel || "#c4ccd6"); p.arc(cx + sd * W * 0.5, sy + 10, 36, 22, 200, 340, 4, "#6e7782"); }
  if (s.armor === "lamellar") for (const sd of [-1, 1]) { const x = cx + sd * W * 0.62; p.poly(rrect(x - 36, sy - 16, x + 36, sy + 66, 5), s.lacquer || "#2b2633"); for (let y = sy; y < sy + 60; y += 18) p.stroke([[x - 32, y], [x + 32, y]], 4, s.lace || "#b8262e"); }
  if (s.armor === "fur") p.ell(cx - W * 0.42, sy, 44, 30, s.furCol || "#8a5a32");
}
// ---------- silahlar (el merkezli, 0° = yukarı) ----------
const WOOD = "#8a5a32", STEEL = "#c9d1da", DARKM = "#3a3d45";
const WEAPONS = {
  lance: (p, o) => { p.limb([[0, 160], [0, -520]], o.col || "#e9d9a8", 12); p.poly([[0, -580], [12, -520], [-12, -520]], STEEL, 4); p.poly([[-26, -30], [26, -30], [12, 30], [-12, 30]], "#8a929c"); if (o.pennant) p.poly([[0, -500], [70, -480], [0, -460]], o.pennant, 4); },
  yumi: (p, o) => { const d = o.draw || 0, pts = []; for (let i = 0; i <= 24; i++) { const t = -1 + i / 12, y = t < 0 ? t * 300 : t * 150; pts.push([-40 * (1 - t * t) - 6, y + 40]); }
    p.limb(pts, "#e8d49a", 18); for (const y of [-200, -60, 120]) p.stroke([[-34, y + 40], [-10, y + 40]], 10, "#2b2633"); p.stroke([[-6, -260], [d * 100, 40], [-6, 190]], 2.5, "#f4efe4");
    if (o.arrow) { p.limb([[d * 100, 40], [-170, 40]], "#d8c49a", 5); p.poly([[-196, 40], [-170, 31], [-170, 49]], STEEL, 3); } },
  rest: (p) => { p.limb([[0, 0], [0, 330]], WOOD, 9); p.stroke([[-22, -30], [0, 0], [22, -30]], 9, DARKM); },
  boltrifle: (p, o) => { p.poly([[-14, 70], [16, 50], [12, -40], [-10, -40]], WOOD); p.limb([[-2, -30], [-2, -300]], WOOD, 14); p.limb([[2, -40], [2, -340]], DARKM, 7); p.limb([[10, -60], [26, -70]], DARKM, 6); if (o.bayonet) p.poly([[2, -340], [7, -450], [-3, -340]], STEEL, 3); if (o.flash) p.poly([[2, -350], [-24, -390], [2, -380], [10, -420], [14, -380], [38, -390]], "#ffd34d", 3); },

  pilum: (p) => { p.limb([[0, 120], [0, -150]], WOOD, 10); p.poly(rrect(-8, -170, 8, -140, 3), DARKM); p.limb([[0, -160], [0, -330]], "#8f98a3", 4); p.poly([[0, -356], [8, -330], [-8, -330]], STEEL, 3); },
  scutum: (p, o) => { const c = o.col || "#c0392b", w = 95, h = 190; p.poly(rrect(-w, -h, w, h, 26), c); p.poly(rrect(-w + 12, -h + 12, w - 12, h - 12, 18), null, 3); p.ell(0, 0, 32, 32, "#d8b44a");
    p.stroke([[-w + 30, -h + 40], [-20, -40]], 6, "#e9d9a8"); p.stroke([[w - 30, -h + 40], [20, -40]], 6, "#e9d9a8"); p.stroke([[-w + 30, h - 40], [-20, 40]], 6, "#e9d9a8"); p.stroke([[w - 30, h - 40], [20, 40]], 6, "#e9d9a8");
    for (const [x, y, r] of o.arrows || []) { p.g.save(); p.g.translate(x, y); p.g.rotate(rad(r)); p.limb([[0, 0], [130, 0]], "#ecd8ac", 8); p.poly([[112, 0], [136, -16], [146, 0], [136, 16]], "#e04848", 4); p.g.restore(); } },
  recurve: (p, o) => { const d = o.draw || 0, pts = []; for (let i = 0; i <= 24; i++) { const t = -1 + i / 12; pts.push([-46 * (1 - t * t) + 26 * Math.pow(Math.abs(t), 6) - 8, t * 130]); }
    p.limb(pts, "#6b4428", 12); p.stroke([[18, -130], [d * 90, 0], [18, 130]], 2.5, "#f4efe4");
    if (o.arrow !== false) { p.limb([[d * 90, 0], [-120, 0]], "#d8c49a", 5); p.poly([[-146, 0], [-120, -9], [-120, 9]], STEEL, 3); } },
  club: (p) => { p.poly([[-9, 40], [9, 40], [22, -150], [0, -190], [-22, -150]], WOOD); p.ell(4, -165, 30, 34, shade(WOOD, 0.9)); p.dot(-6, -170, 5, shade(WOOD, 0.6)); p.dot(12, -150, 4, shade(WOOD, 0.6)); },
  spear: (p, o) => { p.limb([[0, 120], [0, -260]], WOOD, 9); p.poly([[0, -330], [16, -268], [0, -250], [-16, -268]], o.stone ? "#8d8a80" : STEEL); },
  bow: (p, o) => { const d = o.draw || 0; const pts = []; for (let i = 0; i <= 20; i++) { const t = -1 + i / 10; pts.push([-60 * (1 - t * t) - 8, t * 190]); }
    p.limb(pts, WOOD, 11); p.stroke([[-8, -190], [d * 120, 0], [-8, 190]], 2.5, "#f4efe4");
    if (o.arrow !== false) { p.limb([[d * 120, 0], [-150, 0]], "#d8c49a", 5); p.poly([[-178, 0], [-150, -9], [-150, 9]], STEEL, 3); p.poly([[d * 120 - 4, 0], [d * 120 + 18, -12], [d * 120 + 22, 0]], "#e04848", 3); } },
  sword: (p) => { p.poly([[-9, -20], [9, -20], [7, -250], [0, -275], [-7, -250]], STEEL); p.stroke([[0, -30], [0, -245]], 3, "#eef2f6"); p.poly(rrect(-46, -26, 46, -12, 4), "#d8b44a"); p.limb([[0, -12], [0, 40]], "#5a3a22", 12); p.dot(0, 46, 11, "#d8b44a"); },
  katana: (p) => { const bl = []; for (let i = 0; i <= 12; i++) { const t = i / 12; bl.push([10 * t * t * 3 + 6, -26 - t * 260]); } const br = bl.map(([x, y]) => [x - 12, y]).reverse();
    p.poly([...bl, [24, -296], ...br], STEEL); p.ell(0, -22, 26, 8, "#2b2633"); p.limb([[0, -14], [0, 56]], "#f4efe4", 13); for (let y = -6; y < 52; y += 12) p.stroke([[-7, y], [7, y + 6]], 3, "#2b2633"); },
  shield: (p, o) => { p.poly([[-70, -80], [70, -80], [64, 40], [0, 120], [-64, 40]], o.col || "#f4efe4"); if (o.cross) { p.poly(rrect(-10, -76, 10, 100, 2), o.cross, 0); p.poly(rrect(-66, -30, 66, -10, 2), o.cross, 0); } p.poly([[-70, -80], [70, -80], [64, 40], [0, 120], [-64, 40]], null); },
  musket: (p, o) => { p.poly([[-14, 60], [14, 40], [10, -20], [-8, -20]], WOOD); p.limb([[0, -10], [0, -330]], o.dark ? DARKM : "#7d838c", 9); p.limb([[-4, 10], [-4, -260]], WOOD, 12); if (o.bayonet) p.poly([[6, -330], [10, -440], [2, -330]], STEEL, 3); if (o.smoke) p.ell(0, -360, 40, 30, "#eeeeee", 4);
    if (o.rest) { p.limb([[0, -250], [70, 40]], WOOD, 9); p.stroke([[-18, -270], [0, -250], [18, -270]], 9, DARKM); }
    if (o.match) { p.limb([[-6, 30], [-40, 60], [-30, 100]], "#8a6a3a", 5); p.ell(-30, 104, 9, 9, "#ff6a2a", 3); const ph = (o.t || 0); for (let i = 0; i < 4; i++) p.ell(-30 + 12 * Math.sin(ph * 3 + i), 80 - i * 26, 10 + i * 4, 9 + i * 3, "rgba(235,235,235,0.85)", 0); } },
  rifle: (p, o) => { p.poly(rrect(-12, -120, 12, 50, 6), DARKM); p.poly([[-12, 30], [14, 30], [24, 110], [-4, 110]], DARKM); p.poly(rrect(10, -40, 40, 0, 4), "#2b2f3a"); p.limb([[0, -120], [0, -250]], "#2b2f3a", 7); p.poly(rrect(-10, -100, 22, -78, 4), "#1a1418"); if (o.flash) { p.poly([[0, -260], [-26, -300], [0, -290], [8, -330], [12, -290], [36, -300]], "#ffd34d", 3); } },
  tablet: (p) => { p.poly(rrect(-60, -44, 60, 44, 8), "#2b2f3a"); p.poly(rrect(-50, -34, 50, 34, 4), "#7cc4ff", 0); p.limb([[-30, 10], [-10, -12], [12, 4], [32, -18]], "#ffffff", 3); },
};

// ---------- efekt kartları (512 x 512) ----------
export function drawFx(g, kind, t = 0, opt = {}) {
  const p = new Pen(g); p.ol = 6;
  const c = 256;
  switch (kind) {
    case "question": p.text("?", c, c, 300, opt.col || "#ffd34d"); g.lineWidth = 10; g.strokeStyle = INK; g.strokeText("?", c, c); break;
    case "exclaim": p.text("!", c, c, 320, opt.col || "#ff5a4f"); g.lineWidth = 10; g.strokeStyle = INK; g.strokeText("!", c, c); break;
    case "zzz": for (let i = 0; i < 3; i++) { const s = 70 + i * 40; p.text("Z", 160 + i * 90, 360 - i * 110 - 20 * Math.sin(t * 6 + i), s, "#ffffff"); g.lineWidth = 6; g.strokeStyle = INK; g.strokeText("Z", 160 + i * 90, 360 - i * 110 - 20 * Math.sin(t * 6 + i)); } break;
    case "sweat": p.poly([[c, 60], [c + 70, 260], [c, 330], [c - 70, 260]], "#8fd0ff"); break;
    case "idea": { p.ell(c, 210, 120, 130, "#ffe066"); p.poly(rrect(c - 50, 320, c + 50, 400, 10), "#b9bfcc"); for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; p.stroke([[c + 160 * Math.cos(a), 210 + 160 * Math.sin(a)], [c + 210 * Math.cos(a), 210 + 210 * Math.sin(a)]], 14, "#ffe066"); } break; }
    case "stars": for (let i = 0; i < 5; i++) { const a = t * 4 + (i / 5) * Math.PI * 2; star(p, c + 170 * Math.cos(a), c + 60 * Math.sin(a), 40, "#ffe066"); } break;
    case "burst": { const n = 14, pts = []; for (let i = 0; i < n * 2; i++) { const a = (i / (n * 2)) * Math.PI * 2, r = i % 2 ? 140 : 250; pts.push([c + r * Math.cos(a), c + r * Math.sin(a)]); } p.poly(pts, opt.col || "#fff3a8"); if (opt.text) { p.text(opt.text, c, c, opt.size || 90, INK); } break; }
    case "puff": for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2, r = 90 + 120 * t; p.ell(c + r * Math.cos(a), c + r * 0.6 * Math.sin(a), 70 * (1 - t * 0.6), 60 * (1 - t * 0.6), "#f1ece2"); } break;
    case "hearts": for (let i = 0; i < 3; i++) heart(p, 140 + i * 120, 330 - i * 80 - 40 * t, 50 + i * 12); break;
    case "money": for (let i = 0; i < 6; i++) { const x = 70 + ((i * 83 + t * 300) % 380), y = 80 + ((i * 131 + t * 520) % 360); g.save(); g.translate(x, y); g.rotate(i + t * 3); p.poly(rrect(-50, -26, 50, 26, 5), "#6fb46a"); p.ell(0, 0, 14, 14, "#9fd59a", 4); g.restore(); } break;
    case "anger": for (const [x, y] of [[0, 0], [1, 0], [0, 1], [1, 1]]) p.arc(c + (x ? 50 : -50), c + (y ? 50 : -50), 50, 50, x ? (y ? 180 : 90) : (y ? 270 : 0), x ? (y ? 270 : 180) : (y ? 360 : 90), 22, "#e0393e"); break;
    case "lines": for (let i = 0; i < 9; i++) p.stroke([[40, 60 + i * 50], [200 + 200 * ((i * 37) % 7) / 7, 60 + i * 50]], 10, "#ffffff"); break;
    case "dust": for (let i = 0; i < 6; i++) p.ell(80 + i * 70, 420 - 60 * t - (i % 2) * 30, 50 * (1 - t * 0.5), 34 * (1 - t * 0.5), "#e9dcc4"); break;
    case "sparkle": for (let i = 0; i < 4; i++) star(p, 100 + i * 100, 140 + ((i * 97) % 240), 30 + 20 * Math.abs(Math.sin(t * 8 + i)), "#ffffff"); break;
    case "skull": p.ell(c, 230, 140, 130, "#f4f1ea"); p.ell(c - 50, 230, 34, 40, INK, 0); p.ell(c + 50, 230, 34, 40, INK, 0); p.poly(rrect(c - 70, 330, c + 70, 400, 14), "#f4f1ea"); break;
    case "check": p.ell(c, c, 200, 200, "#3fbf6a"); p.stroke([[c - 90, c + 6], [c - 20, c + 80], [c + 100, c - 70]], 44, "#ffffff"); break;
    case "cross": p.ell(c, c, 200, 200, "#e0393e"); p.stroke([[c - 80, c - 80], [c + 80, c + 80]], 44, "#ffffff"); p.stroke([[c + 80, c - 80], [c - 80, c + 80]], 44, "#ffffff"); break;
  }
}
const star = (p, x, y, r, col) => { const pts = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i / 10) * Math.PI * 2, rr = i % 2 ? r * 0.45 : r; pts.push([x + rr * Math.cos(a), y + rr * Math.sin(a)]); } p.poly(pts, col); };
const heart = (p, x, y, r) => { const pts = []; for (let i = 0; i < 40; i++) { const t = (i / 40) * Math.PI * 2; pts.push([x + r * 0.06 * 16 * Math.pow(Math.sin(t), 3), y - r * 0.06 * (13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t))]); } p.poly(pts, "#ff5d7a"); };
export { Pen, rrect, ellPts };
