// SAFE MODE style test: one shared scene (lit match in front, drones turned toward us behind a gridded window)
const W = 1080, H = 1920;
function RNG(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const rnd = RNG(42);
// value noise
const PERM = Array.from({ length: 512 }, (_, i) => ((i * 2654435761) >>> 0) % 256 / 255);
function hash(x, y) { const h = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return h - Math.floor(h); }
function vnoise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const s = t => t * t * (3 - 2 * t), u = s(xf), v = s(yf);
  const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
}
function fbm(x, y, o = 4) { let t = 0, a = 0.5, f = 1; for (let i = 0; i < o; i++) { t += a * vnoise(x * f, y * f); f *= 2; a *= 0.5; } return t; }

// ---- scene
const WIN = { x0: 70, x1: 1010, y0: 120, y1: 1180, cols: 3, rows: 4, bar: 26 };
const DRONES = [];
for (let i = 0; i < 120; i++) {
  const z = Math.pow(rnd(), 0.8);                 // 0 near … 1 far
  const r = 12 + Math.pow(1 - z, 2.2) * 78;
  const x = WIN.x0 + rnd() * (WIN.x1 - WIN.x0);
  const y = WIN.y0 + 40 + (0.15 + 0.85 * rnd()) * (WIN.y1 - WIN.y0 - 80) * (0.55 + 0.45 * z);
  DRONES.push({ x, y, r, z });
}
DRONES.sort((a, b) => b.z - a.z);                 // far first
const MATCH = { bx: 610, by: 1990, hx: 548, hy: 1385, fx: 545, fy: 1270, fw: 34, fh: 120 };

function bars(each) {   // window mullions as rects
  const { x0, x1, y0, y1, cols, rows, bar } = WIN, out = [];
  out.push([x0 - bar, y0 - bar, x1 - x0 + 2 * bar, bar], [x0 - bar, y1, x1 - x0 + 2 * bar, bar], [x0 - bar, y0, bar, y1 - y0], [x1, y0, bar, y1 - y0]);
  for (let c = 1; c < cols; c++) out.push([x0 + c * (x1 - x0) / cols - bar / 2, y0, bar, y1 - y0]);
  for (let r = 1; r < rows; r++) out.push([x0, y0 + r * (y1 - y0) / rows - bar / 2, x1 - x0, bar]);
  out.forEach(each);
}
function clipWindow(ctx) { ctx.beginPath(); ctx.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0); ctx.clip(); }
function flamePath(ctx, s = 1, dx = 0, dy = 0) {   // teardrop, tip up
  const { fx, fy, fw, fh } = MATCH, w = fw * s, h = fh * s, cx = fx + dx, cy = fy + dy;
  ctx.beginPath(); ctx.moveTo(cx, cy - h * 0.62);
  ctx.bezierCurveTo(cx + w * 0.35, cy - h * 0.25, cx + w, cy + h * 0.1, cx + w * 0.62, cy + h * 0.34);
  ctx.bezierCurveTo(cx + w * 0.3, cy + h * 0.5, cx - w * 0.3, cy + h * 0.5, cx - w * 0.62, cy + h * 0.34);
  ctx.bezierCurveTo(cx - w, cy + h * 0.1, cx - w * 0.35, cy - h * 0.25, cx, cy - h * 0.62); ctx.closePath();
}
function stickPath(ctx, w = 12) {
  const { bx, by, hx, hy } = MATCH, a = Math.atan2(hy - by, hx - bx) + Math.PI / 2, ox = Math.cos(a) * w / 2, oy = Math.sin(a) * w / 2;
  ctx.beginPath(); ctx.moveTo(bx - ox, by - oy); ctx.lineTo(hx - ox * 0.85, hy - oy * 0.85); ctx.lineTo(hx + ox * 0.85, hy + oy * 0.85); ctx.lineTo(bx + ox, by + oy); ctx.closePath();
}
function headPath(ctx, s = 1) { ctx.beginPath(); ctx.ellipse(MATCH.hx, MATCH.hy - 6, 11 * s, 17 * s, -0.05, 0, 7); }
function grain(ctx, amt = 10, seed = 1) {
  const im = ctx.getImageData(0, 0, W, H), d = im.data, r = RNG(seed);
  for (let i = 0; i < d.length; i += 4) { const n = (r() - 0.5) * amt; d[i] += n; d[i + 1] += n; d[i + 2] += n; }
  ctx.putImageData(im, 0, 0);
}
function vignette(ctx, a = 0.55, col = "0,0,0") {
  const g = ctx.createRadialGradient(W / 2, H * 0.55, H * 0.25, W / 2, H * 0.55, H * 0.8);
  g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function glow(ctx, x, y, r, col, a) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`);
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
}
function paper(ctx, base, seed = 3, fib = 2500, fibCol = "rgba(120,100,70,0.08)", mott = 0.05) {
  ctx.fillStyle = base; ctx.fillRect(0, 0, W, H);
  const im = ctx.getImageData(0, 0, W, H), d = im.data;
  for (let y = 0; y < H; y += 2) for (let x = 0; x < W; x += 2) {
    const n = (fbm(x / 160, y / 160) - 0.5) * mott * 255 + (hash(x, y) - 0.5) * 8;
    for (const [dx, dy] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const i = ((y + dy) * W + x + dx) * 4; d[i] += n; d[i + 1] += n; d[i + 2] += n; }
  }
  ctx.putImageData(im, 0, 0);
  const r = RNG(seed); ctx.strokeStyle = fibCol; ctx.lineWidth = 0.8;
  for (let i = 0; i < fib; i++) { const x = r() * W, y = r() * H, a = r() * 6.28, l = 6 + r() * 26; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + Math.cos(a + 0.5) * l / 2, y + Math.sin(a + 0.5) * l / 2, x + Math.cos(a) * l, y + Math.sin(a) * l); ctx.stroke(); }
}
function label(ctx, text, x, y, font, col, align = "center") { ctx.font = font; ctx.fillStyle = col; ctx.textAlign = align; ctx.fillText(text, x, y); }
