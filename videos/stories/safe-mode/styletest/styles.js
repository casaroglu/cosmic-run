// one function per Lemo-Opuscar style, all drawing the same moment
const S = {};

// ---------- 1. Impasto (palette-knife oil)
S.impasto = (ctx) => {
  // value-planned flat reference first
  const ref = document.createElement("canvas"); ref.width = W; ref.height = H; const c = ref.getContext("2d");
  let g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#1b2a4a"); g.addColorStop(0.6, "#0f1830"); g.addColorStop(1, "#140d0a");
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); clipWindow(c); g = c.createLinearGradient(0, WIN.y0, 0, WIN.y1); g.addColorStop(0, "#5d7fb0"); g.addColorStop(1, "#2a3f68");
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  for (const d of DRONES) { c.fillStyle = `hsl(215,25%,${88 - d.z * 30}%)`; c.beginPath(); c.arc(d.x, d.y, d.r, 0, 7); c.fill();
    c.fillStyle = "#202838"; c.fillRect(d.x - d.r, d.y - d.r * 0.08, d.r * 2, d.r * 0.16);
    c.fillStyle = "#f4fbff"; c.beginPath(); c.arc(d.x, d.y, d.r * 0.3, 0, 7); c.fill(); }
  c.restore();
  bars(([x, y, w, h]) => { c.fillStyle = "#0c0f18"; c.fillRect(x, y, w, h); });
  glow(c, MATCH.fx, MATCH.fy + 40, 520, "255,140,40", 0.55);
  c.fillStyle = "#e9c79a"; stickPath(c, 14); c.fill(); c.fillStyle = "#7a1a10"; headPath(c, 1.2); c.fill();
  c.fillStyle = "#ff8a1e"; flamePath(c, 1.25); c.fill(); c.fillStyle = "#ffe08a"; flamePath(c, 0.7, 0, 18); c.fill();
  // knife strokes sampled from the reference
  const src = c.getImageData(0, 0, W, H).data, r = RNG(9);
  ctx.drawImage(ref, 0, 0); ctx.filter = "blur(2px)"; ctx.drawImage(ref, 0, 0); ctx.filter = "none";
  const N = 26000;
  for (let i = 0; i < N; i++) {
    const x = r() * W, y = r() * H, idx = ((y | 0) * W + (x | 0)) * 4;
    const near = Math.hypot(x - MATCH.fx, y - MATCH.fy) < 220 || (y > WIN.y0 && y < WIN.y1 && x > WIN.x0 && x < WIN.x1);
    const rad = near ? 5 + r() * 6 : 11 + r() * 14, len = rad * (1.7 + r() * 1.4), wid = rad * (0.95 + r() * 0.5);
    const ang = (y > WIN.y0 && y < WIN.y1 ? -0.35 : 0.55) + (r() - 0.5) * 0.45;
    const k = 1 + (r() - 0.5) * 0.12;
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
    ctx.fillStyle = `rgb(${src[idx] * k},${src[idx + 1] * k},${src[idx + 2] * k})`;
    ctx.beginPath(); ctx.moveTo(-len / 2, -wid / 2 + 2); ctx.lineTo(len / 2, -wid / 2); ctx.lineTo(len / 2 - 3, wid / 2); ctx.lineTo(-len / 2 + 2, wid / 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,0.13)"; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(-len / 2, -wid / 2 + 2); ctx.lineTo(len / 2, -wid / 2); ctx.stroke();
    ctx.strokeStyle = "rgba(0,0,0,0.18)"; ctx.beginPath(); ctx.moveTo(-len / 2 + 2, wid / 2); ctx.lineTo(len / 2 - 3, wid / 2); ctx.stroke();
    ctx.restore();
  }
  // crisp focus: re-lay the stick, flame and eyes
  ctx.fillStyle = "#d9b384"; stickPath(ctx, 14); ctx.fill(); ctx.fillStyle = "#7a1a10"; headPath(ctx, 1.2); ctx.fill();
  ctx.fillStyle = "#ff7a14"; flamePath(ctx, 1.2); ctx.fill(); ctx.fillStyle = "#ffd36b"; flamePath(ctx, 0.66, -2, 18); ctx.fill();
  ctx.fillStyle = "#fff6e0"; flamePath(ctx, 0.3, -2, 30); ctx.fill();
  ctx.save(); clipWindow(ctx); for (const d of DRONES) if (d.r > 30) { ctx.fillStyle = "#f6fbff"; ctx.beginPath(); ctx.ellipse(d.x, d.y, d.r * 0.3, d.r * 0.26, 0.3, 0, 7); ctx.fill(); } ctx.restore();
  vignette(ctx, 0.45);
};

// ---------- 2. Watercolor journal
function wash(ctx, pathFn, col, a, passes = 3, jit = 6, seed = 1) {
  const r = RNG(seed);
  for (let p = 0; p < passes; p++) { ctx.save(); ctx.translate((r() - 0.5) * jit, (r() - 0.5) * jit); ctx.globalAlpha = a / passes * 1.6; ctx.fillStyle = col; pathFn(); ctx.fill();
    ctx.globalAlpha = a / passes; ctx.strokeStyle = col; ctx.lineWidth = 2.5; ctx.stroke(); ctx.restore(); }
}
S.watercolor = (ctx) => {
  paper(ctx, "#f3ead8", 5, 3500);
  wash(ctx, () => { ctx.beginPath(); ctx.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0); }, "#5f7fa8", 0.55, 3, 10, 2);
  wash(ctx, () => { ctx.beginPath(); ctx.rect(0, WIN.y1 + 26, W, H); }, "#3a3330", 0.55, 3, 12, 3);
  wash(ctx, () => { ctx.beginPath(); ctx.rect(0, 0, WIN.x0 - 26, WIN.y1); ctx.rect(WIN.x1 + 26, 0, W, WIN.y1); ctx.rect(0, 0, W, WIN.y0 - 26); }, "#4a4540", 0.5, 3, 12, 4);
  ctx.save(); clipWindow(ctx);
  DRONES.forEach((d, i) => {
    wash(ctx, () => { ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); }, "#eef1f5", 0.85, 2, d.r * 0.08, i + 10);
    wash(ctx, () => { ctx.beginPath(); ctx.ellipse(d.x + d.r * 0.25, d.y + d.r * 0.35, d.r * 0.8, d.r * 0.5, 0, 0, 7); }, "#8da0b8", 0.35, 2, 3, i + 50);
    ctx.globalAlpha = 0.7; ctx.strokeStyle = "#39465a"; ctx.lineWidth = Math.max(1, d.r * 0.08); ctx.beginPath(); ctx.moveTo(d.x - d.r, d.y); ctx.quadraticCurveTo(d.x, d.y + d.r * 0.18, d.x + d.r, d.y); ctx.stroke();
    ctx.globalAlpha = 1; ctx.fillStyle = "#ffffff"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.26, 0, 7); ctx.fill();
    ctx.globalAlpha = 0.5; ctx.strokeStyle = "#6fa8d8"; ctx.lineWidth = 1.5; ctx.stroke(); ctx.globalAlpha = 1;
  });
  ctx.restore();
  bars(([x, y, w, h], i) => wash(ctx, () => { ctx.beginPath(); ctx.rect(x, y, w, h); }, "#2a2420", 0.75, 3, 4, 70 + i));
  glow(ctx, MATCH.fx, MATCH.fy + 30, 420, "255,170,80", 0.45);
  wash(ctx, () => stickPath(ctx, 14), "#c9a274", 0.9, 2, 2, 90); wash(ctx, () => headPath(ctx, 1.2), "#8b2416", 0.95, 2, 2, 91);
  wash(ctx, () => flamePath(ctx, 1.35), "#f08a2a", 0.75, 3, 8, 92); wash(ctx, () => flamePath(ctx, 0.75, 0, 16), "#ffd46a", 0.85, 3, 5, 93);
  ctx.strokeStyle = "#3b3026"; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(MATCH.fx + 50, MATCH.fy - 40); ctx.lineTo(700, 1150); ctx.stroke();
  label(ctx, "the first fire", 690, 1100, "italic 44px 'Bradley Hand', 'Snell Roundhand', cursive", "#3b3026", "left"); label(ctx, "in three years", 690, 1150, "italic 44px 'Bradley Hand', cursive", "#3b3026", "left");
  label(ctx, "Unsafe · night 1", 70, 1820, "italic 40px 'Bradley Hand', cursive", "#5a4a3a", "left");
};

// ---------- 3. Ink wash
function inkStroke(ctx, pts, w, r, dry = 0.2, tone = "20,18,16") {
  for (let b = 0; b < 18; b++) {
    const off = (b / 17 - 0.5) * w, load = 0.85 - b * 0.02;
    ctx.beginPath(); let started = false;
    for (let i = 0; i < pts.length; i++) {
      const [x, y] = pts[i], t = i / (pts.length - 1), ink = load - t * dry * 2 + (r() - 0.5) * 0.2;
      if (ink < 0.15) { started = false; continue; }
      const nx = x + off * 0.3, ny = y + off;
      if (!started) { ctx.moveTo(nx, ny); started = true; } else ctx.lineTo(nx, ny);
    }
    ctx.strokeStyle = `rgba(${tone},${0.35 + r() * 0.3})`; ctx.lineWidth = w / 10 + r() * 2; ctx.stroke();
  }
}
S["ink-wash"] = (ctx) => {
  paper(ctx, "#f2ecde", 7, 3000, "rgba(90,80,60,0.07)", 0.07);
  const r = RNG(11);
  // the window: a few loaded dry strokes
  for (let c = 0; c <= WIN.cols; c++) { const x = WIN.x0 + c * (WIN.x1 - WIN.x0) / WIN.cols; const pts = []; for (let y = WIN.y0 - 30; y < WIN.y1 + 30; y += 12) pts.push([x + Math.sin(y / 90) * 3, y]); inkStroke(ctx, pts.map(([a, b]) => [b, a]).map(([b, a]) => [a, b]), 26, r, 0.25); }
  for (let rr = 0; rr <= WIN.rows; rr++) { const y = WIN.y0 + rr * (WIN.y1 - WIN.y0) / WIN.rows; const pts = []; for (let x = WIN.x0 - 30; x < WIN.x1 + 30; x += 12) pts.push([x, y + Math.sin(x / 70) * 3]); inkStroke(ctx, pts, 22, r, 0.3); }
  // drones: pale ink discs with a single dark dot, far ones only a ring
  ctx.save(); clipWindow(ctx);
  for (const d of DRONES) {
    const a = 0.08 + (1 - d.z) * 0.25;
    ctx.fillStyle = `rgba(40,38,36,${a})`; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill();
    ctx.strokeStyle = `rgba(20,18,16,${0.3 + (1 - d.z) * 0.5})`; ctx.lineWidth = 1 + d.r * 0.07;
    ctx.beginPath(); ctx.arc(d.x, d.y, d.r, Math.PI * (0.1 + r() * 0.2), Math.PI * (1.7 + r() * 0.2)); ctx.stroke();
    ctx.fillStyle = "#f2ecde"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.32, 0, 7); ctx.fill();
    ctx.fillStyle = "rgba(15,14,12,0.95)"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.12, 0, 7); ctx.fill();
  }
  ctx.restore();
  // dark ground wash
  const g = ctx.createLinearGradient(0, WIN.y1, 0, H); g.addColorStop(0, "rgba(25,22,20,0.15)"); g.addColorStop(1, "rgba(25,22,20,0.75)"); ctx.fillStyle = g; ctx.fillRect(0, WIN.y1 + 20, W, H);
  // match: one stroke + a vermilion flame (the only colour)
  inkStroke(ctx, Array.from({ length: 30 }, (_, i) => [MATCH.bx + (MATCH.hx - MATCH.bx) * i / 29, MATCH.by + (MATCH.hy - MATCH.by) * i / 29]), 10, r, 0.05);
  ctx.fillStyle = "rgba(200,60,30,0.85)"; flamePath(ctx, 1.25); ctx.fill(); ctx.fillStyle = "rgba(240,130,60,0.7)"; flamePath(ctx, 0.6, 0, 18); ctx.fill();
  // seal + vertical title
  ctx.fillStyle = "#b8261c"; ctx.fillRect(900, 1640, 90, 90); label(ctx, "火", 945, 1708, "bold 62px 'Songti SC', serif", "#f2ecde");
  ctx.font = "54px 'Songti SC', serif"; ctx.fillStyle = "#1a1714"; ctx.textAlign = "center"; ["F", "I", "R", "S", "T"].forEach((ch, i) => ctx.fillText(ch, 980, 1300 + i * 62));
};

// ---------- 4. Ukiyo-e
S.ukiyoe = (ctx) => {
  paper(ctx, "#efe3c8", 13, 2200, "rgba(110,90,60,0.07)", 0.05);
  const blocks = [[2, -1.5], [-2, 1], [1.5, 2]];
  // bokashi night sky in the window (prussian blue wiped to pale)
  ctx.save(); ctx.translate(...blocks[0]); clipWindow(ctx);
  let g = ctx.createLinearGradient(0, WIN.y0, 0, WIN.y1); g.addColorStop(0, "#1d3557"); g.addColorStop(0.45, "#3d5a80"); g.addColorStop(1, "#dfd6bd");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const r = RNG(4); ctx.globalAlpha = 0.06; for (let i = 0; i < 600; i++) { ctx.fillStyle = "#000"; ctx.fillRect(WIN.x0 + r() * 940, WIN.y0 + r() * 1060, 2 + r() * 90, 1); } ctx.globalAlpha = 1;
  ctx.restore();
  // room walls: flat dark indigo block with woodgrain
  ctx.save(); ctx.translate(...blocks[1]); ctx.fillStyle = "#2b2a3a";
  ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.rect(WIN.x1, WIN.y0, WIN.x0 - WIN.x1, WIN.y1 - WIN.y0); ctx.fill("evenodd");
  ctx.globalAlpha = 0.08; for (let y = 0; y < H; y += 7) { ctx.fillStyle = y % 14 ? "#000" : "#fff"; ctx.fillRect(0, y + Math.sin(y) * 2, W, 2); } ctx.globalAlpha = 1; ctx.restore();
  // drones: white blocks + key line
  ctx.save(); clipWindow(ctx);
  for (const d of DRONES) {
    ctx.save(); ctx.translate(...blocks[2]); ctx.fillStyle = "#f4efe2"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill();
    ctx.fillStyle = "#c9c1ad"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0.1, Math.PI - 0.1); ctx.fill(); ctx.restore();
    ctx.strokeStyle = "#1b1712"; ctx.lineWidth = Math.max(1.2, d.r * 0.06); ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(d.x - d.r, d.y); ctx.lineTo(d.x + d.r, d.y); ctx.stroke();
    ctx.fillStyle = "#1b1712"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.26, 0, 7); ctx.fill();
    ctx.fillStyle = "#fffaf0"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.17, 0, 7); ctx.fill();
  }
  ctx.restore();
  bars(([x, y, w, h]) => { ctx.fillStyle = "#1b1712"; ctx.fillRect(x, y, w, h); ctx.fillStyle = "#3c2f25"; ctx.fillRect(x + 4, y + 4, w - 8, h - 8); });
  // match + flame: flat red/orange blocks with key line
  ctx.fillStyle = "#d9b47c"; stickPath(ctx, 14); ctx.fill(); ctx.strokeStyle = "#1b1712"; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.fillStyle = "#e2542b"; ctx.save(); ctx.translate(2, -2); flamePath(ctx, 1.3); ctx.fill(); ctx.restore(); ctx.fillStyle = "#f3b33d"; flamePath(ctx, 0.7, 0, 18); ctx.fill();
  ctx.strokeStyle = "#1b1712"; ctx.lineWidth = 3; flamePath(ctx, 1.3); ctx.stroke();
  // border, cartouche, seal
  ctx.strokeStyle = "#1b1712"; ctx.lineWidth = 10; ctx.strokeRect(24, 24, W - 48, H - 48); ctx.lineWidth = 2; ctx.strokeRect(40, 40, W - 80, H - 80);
  ctx.fillStyle = "#efe3c8"; ctx.fillRect(900, 1260, 100, 420); ctx.strokeRect(900, 1260, 100, 420);
  ctx.font = "bold 50px 'Hiragino Mincho ProN', serif"; ctx.fillStyle = "#1b1712"; ctx.textAlign = "center"; ["最", "初", "の", "火"].forEach((ch, i) => ctx.fillText(ch, 950, 1330 + i * 88));
  ctx.fillStyle = "#c0392b"; ctx.fillRect(915, 1700, 70, 70);
};

// ---------- 5. Copperplate engraving
S.engraving = (ctx) => {
  paper(ctx, "#f1e8d2", 17, 1200, "rgba(120,100,70,0.05)", 0.03);
  const ink = "#1c1510";
  function hatch(clipFn, tone, ang, sp, seed) {
    ctx.save(); clipFn(); ctx.clip(); const r = RNG(seed);
    const fams = [[0.14, ang], [0.5, ang + 1.1], [0.75, ang + 0.55]];
    for (const [th, a] of fams) { if (tone < th) continue;
      const ca = Math.cos(a), sa = Math.sin(a);
      for (let o = -2200; o < 2200; o += sp) {
        ctx.beginPath(); const x0 = W / 2 + ca * -2200 - sa * o, y0 = H / 2 + sa * -2200 + ca * o; ctx.moveTo(x0, y0);
        ctx.lineTo(x0 + ca * 4400, y0 + sa * 4400); ctx.strokeStyle = ink; ctx.lineWidth = 0.5 + (tone - th) * 2.2 + r() * 0.3; ctx.stroke(); } }
    ctx.restore();
  }
  // room: dark (three families), window sky: light single family
  hatch(() => { ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.rect(WIN.x1, WIN.y0, WIN.x0 - WIN.x1, WIN.y1 - WIN.y0); }, 0.9, 0.3, 7, 1);
  hatch(() => { ctx.beginPath(); ctx.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0); }, 0.3, 0.02, 9, 2);
  ctx.save(); clipWindow(ctx);
  for (const d of DRONES) {
    ctx.fillStyle = "#f1e8d2"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill();
    if (d.r > 18) { ctx.save(); ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.clip();       // contour hatching: shade lower right
      for (let k = 0; k < d.r / 3; k++) { const rr = d.r * (1 - k / (d.r / 3) * 0.9); ctx.beginPath(); ctx.arc(d.x - d.r * 0.25, d.y - d.r * 0.25, rr * 1.3, 0.1, 1.5); ctx.strokeStyle = ink; ctx.lineWidth = 0.4 + (k / (d.r / 3)) * 1.1; ctx.stroke(); } ctx.restore(); }
    ctx.strokeStyle = ink; ctx.lineWidth = 0.8 + d.r * 0.025; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(d.x - d.r, d.y); ctx.quadraticCurveTo(d.x, d.y + d.r * 0.15, d.x + d.r, d.y); ctx.stroke();
    ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.24, 0, 7); ctx.stroke();
  }
  ctx.restore();
  bars(([x, y, w, h]) => hatch(() => { ctx.beginPath(); ctx.rect(x, y, w, h); }, 1, 0.8, 4, 3));
  // match engraved; flame left bare paper then hand-coloured wash (colour as an event)
  ctx.fillStyle = "#f1e8d2"; flamePath(ctx, 1.35); ctx.fill(); stickPath(ctx, 14); ctx.fill();
  ctx.strokeStyle = ink; ctx.lineWidth = 1.6; stickPath(ctx, 14); ctx.stroke(); flamePath(ctx, 1.35); ctx.stroke();
  ctx.globalAlpha = 0.55; ctx.fillStyle = "#e8913a"; flamePath(ctx, 1.45, 3, 2); ctx.fill(); ctx.fillStyle = "#f5cf6a"; flamePath(ctx, 0.75, 0, 18); ctx.fill(); ctx.globalAlpha = 1;
  // plate mark, rules, lettering
  ctx.strokeStyle = "rgba(60,45,30,0.5)"; ctx.lineWidth = 3; ctx.strokeRect(46, 46, W - 92, H - 260); ctx.lineWidth = 1; ctx.strokeRect(58, 58, W - 116, H - 284);
  label(ctx, "THE FIRST FIRE", W / 2, H - 140, "600 54px 'Baskerville', 'Times New Roman', serif", ink);
  label(ctx, "Flamma prima, post annos tres", W / 2, H - 88, "italic 34px 'Baskerville', serif", ink);
  label(ctx, "del.", 90, H - 40, "italic 22px serif", ink, "left"); label(ctx, "sculp.", W - 90, H - 40, "italic 22px serif", ink, "right");
};

// ---------- 6. 80s cel anime
S["cel-anime-80s"] = (ctx) => {
  let g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#160f2e"); g.addColorStop(1, "#06050c"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); clipWindow(ctx); g = ctx.createLinearGradient(0, WIN.y0, 0, WIN.y1); g.addColorStop(0, "#2c1b5e"); g.addColorStop(0.6, "#5b3a8c"); g.addColorStop(1, "#d36aa0");
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const r = RNG(8); for (let i = 0; i < 120; i++) { ctx.fillStyle = "rgba(255,255,255,0.7)"; ctx.fillRect(WIN.x0 + r() * 940, WIN.y0 + r() * 500, 2, 2); }
  for (const d of DRONES) {          // flat two-tone cel, coloured outline
    ctx.fillStyle = "#e9ecf7"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill();
    ctx.fillStyle = "#9a9cc7"; ctx.beginPath(); ctx.arc(d.x + d.r * 0.2, d.y + d.r * 0.2, d.r * 0.92, 0.2, Math.PI * 0.95); ctx.fill();
    ctx.strokeStyle = "#4b3d8f"; ctx.lineWidth = Math.max(1, d.r * 0.06); ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.stroke();
    ctx.fillStyle = "#2d2a55"; ctx.fillRect(d.x - d.r, d.y - d.r * 0.07, d.r * 2, d.r * 0.14);
    glow(ctx, d.x, d.y, d.r * 1.1, "120,220,255", 0.55); ctx.fillStyle = "#f2fdff"; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.22, 0, 7); ctx.fill();
  }
  ctx.restore();
  bars(([x, y, w, h]) => { ctx.fillStyle = "#0c0918"; ctx.fillRect(x, y, w, h); ctx.fillStyle = "#3a2a6a"; ctx.fillRect(x, y, 3, h); });
  glow(ctx, MATCH.fx, MATCH.fy, 700, "255,90,40", 0.5);
  ctx.fillStyle = "#d8a36b"; stickPath(ctx, 14); ctx.fill(); ctx.fillStyle = "#8a4a2a"; ctx.beginPath(); ctx.moveTo(MATCH.bx + 4, MATCH.by); ctx.lineTo(MATCH.hx + 4, MATCH.hy); ctx.lineTo(MATCH.hx + 7, MATCH.hy); ctx.lineTo(MATCH.bx + 7, MATCH.by); ctx.fill();
  ctx.fillStyle = "#ff5a2a"; flamePath(ctx, 1.35); ctx.fill(); ctx.fillStyle = "#ffd24a"; flamePath(ctx, 0.8, 0, 14); ctx.fill(); ctx.fillStyle = "#fffbe8"; flamePath(ctx, 0.38, 0, 28); ctx.fill();
  // star flare + anamorphic streak
  ctx.globalCompositeOperation = "lighter";
  for (let i = 0; i < 6; i++) { const a = i * Math.PI / 6; ctx.strokeStyle = "rgba(255,200,140,0.35)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(MATCH.fx - Math.cos(a) * 160, MATCH.fy - Math.sin(a) * 160); ctx.lineTo(MATCH.fx + Math.cos(a) * 160, MATCH.fy + Math.sin(a) * 160); ctx.stroke(); }
  g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, "rgba(255,120,60,0)"); g.addColorStop(0.5, "rgba(255,150,90,0.6)"); g.addColorStop(1, "rgba(255,120,60,0)"); ctx.fillStyle = g; ctx.fillRect(0, MATCH.fy - 3, W, 6);
  ctx.globalCompositeOperation = "source-over";
  // tape + CRT: chroma shift, scanlines, dark corners
  const im = ctx.getImageData(0, 0, W, H), d = im.data, o = new Uint8ClampedArray(d);
  for (let y = 0; y < H; y++) for (let x = 6; x < W; x++) { const i = (y * W + x) * 4; d[i] = o[i - 24]; }
  for (let y = 0; y < H; y += 4) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4; d[i] *= 0.72; d[i + 1] *= 0.72; d[i + 2] *= 0.72; }
  ctx.putImageData(im, 0, 0); vignette(ctx, 0.7); grain(ctx, 14, 3);
  label(ctx, "SAFE MODE  第3話", 60, 120, "bold 40px 'Avenir Next Condensed', sans-serif", "rgba(255,240,220,0.9)", "left");
};

// ---------- 7. Radar-sweep dark documentary
S["dark-documentary"] = (ctx) => {
  ctx.fillStyle = "#000"; ctx.fillRect(0, 0, W, H);
  const SC = 780;      // scan front height (moving down) — what's above it has been seen
  const seen = (y) => y < SC ? Math.exp(-(SC - y) / 900) : 0;
  // survey grid + range rings around the flame (the warm target)
  ctx.lineWidth = 1;
  for (let x = 0; x < W; x += 60) { ctx.strokeStyle = "rgba(120,190,230,0.07)"; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
  for (let y = 0; y < H; y += 60) { ctx.strokeStyle = `rgba(120,190,230,${0.04 + seen(y) * 0.08})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  for (let k = 1; k < 9; k++) { ctx.strokeStyle = `rgba(255,170,90,${0.25 - k * 0.025})`; ctx.beginPath(); ctx.arc(MATCH.fx, MATCH.fy, k * 120, 0, 7); ctx.stroke(); }
  // window edges + drones as echo contours (cold)
  bars(([x, y, w, h]) => { ctx.strokeStyle = `rgba(150,210,240,${0.12 + seen(y) * 0.5})`; ctx.strokeRect(x, y, w, h); });
  for (const d of DRONES) {
    const a = 0.15 + seen(d.y) * 0.85 * (1 - d.z * 0.5);
    for (let k = 0; k < 3; k++) { ctx.strokeStyle = `rgba(160,220,255,${a * (1 - k * 0.3)})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(d.x, d.y, d.r * (1 - k * 0.22), 0, 7); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(d.x - d.r, d.y); ctx.lineTo(d.x + d.r, d.y); ctx.stroke();
    ctx.fillStyle = `rgba(230,250,255,${a})`; ctx.beginPath(); ctx.arc(d.x, d.y, Math.max(1.5, d.r * 0.15), 0, 7); ctx.fill();
    if (d.r > 45) { ctx.font = "16px Menlo, monospace"; ctx.fillStyle = `rgba(160,220,255,${a})`; ctx.textAlign = "left"; ctx.fillText(`UNIT ${(d.x * 7 | 0) % 900} · FACING 0°`, d.x + d.r + 8, d.y - 4); }
  }
  // scan front
  let g = ctx.createLinearGradient(0, SC - 120, 0, SC + 6); g.addColorStop(0, "rgba(140,210,255,0)"); g.addColorStop(0.9, "rgba(170,225,255,0.25)"); g.addColorStop(1, "rgba(230,250,255,0.95)");
  ctx.fillStyle = g; ctx.fillRect(0, SC - 120, W, 126);
  // warm target: the flame, with a cold rim on the stick
  glow(ctx, MATCH.fx, MATCH.fy, 260, "255,150,60", 0.4);
  ctx.strokeStyle = "rgba(170,220,255,0.7)"; ctx.lineWidth = 1.5; stickPath(ctx, 12); ctx.stroke();
  ctx.fillStyle = "#ff9a3a"; flamePath(ctx, 1.2); ctx.fill(); ctx.fillStyle = "#ffe2a8"; flamePath(ctx, 0.55, 0, 18); ctx.fill();
  ctx.font = "20px Menlo, monospace"; ctx.fillStyle = "rgba(255,190,120,0.95)"; ctx.textAlign = "left";
  ctx.fillText("SIGNAL  1 · OPEN FLAME", MATCH.fx + 70, MATCH.fy - 30); ctx.fillText("T+00:00:03 · FIRST IN 1,096 DAYS", MATCH.fx + 70, MATCH.fy);
  ctx.fillStyle = "rgba(160,220,255,0.8)"; ctx.fillText("RETURNS 650 · ALL UNITS TURNING", 60, 70);
  label(ctx, "THE FIRST MATCH", W / 2, H - 110, "200 46px 'Helvetica Neue', sans-serif", "rgba(230,245,255,0.9)");
};

// ---------- 8. Red paper-cut
S["papercut-red"] = (ctx) => {
  paper(ctx, "#efe6d2", 21, 1500, "rgba(120,100,70,0.06)", 0.04);
  function cutPiece(drawFn, col, holesFn) {
    const c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d");
    x.fillStyle = col; drawFn(x); x.fill("evenodd");
    if (holesFn) { x.globalCompositeOperation = "destination-out"; holesFn(x); x.globalCompositeOperation = "source-over"; }
    ctx.save(); ctx.shadowColor = "rgba(60,20,10,0.35)"; ctx.shadowBlur = 6; ctx.shadowOffsetX = 3; ctx.shadowOffsetY = 4; ctx.drawImage(c, 0, 0); ctx.restore();
  }
  // night: dark blue paper behind the lattice
  cutPiece(x => { x.beginPath(); x.rect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0); }, "#22304a");
  // drones: pale cut discs, eye is a hole with a bridge, sawtooth band
  for (const d of DRONES) cutPiece(x => { x.beginPath(); x.arc(d.x, d.y, d.r, 0, 7); }, "#f3ece0", x => {
    x.beginPath(); x.arc(d.x, d.y, d.r * 0.28, 0.25, Math.PI - 0.25); x.arc(d.x, d.y, d.r * 0.14, Math.PI - 0.3, 0.3, true); x.fill();
    x.beginPath(); x.arc(d.x, d.y, d.r * 0.28, Math.PI + 0.25, -0.25); x.arc(d.x, d.y, d.r * 0.14, -0.3, Math.PI + 0.3, true); x.fill();
    if (d.r > 25) for (let k = -4; k <= 4; k++) { x.beginPath(); const bx = d.x + k * d.r * 0.2; x.moveTo(bx - d.r * 0.06, d.y + d.r * 0.55); x.lineTo(bx, d.y + d.r * 0.68); x.lineTo(bx + d.r * 0.06, d.y + d.r * 0.55); x.fill(); }
  });
  // the red room: a big red sheet with the window and a window-flower lattice cut out
  cutPiece(x => { x.beginPath(); x.rect(0, 0, W, H); }, "#b71c1c", x => {
    const cw = (WIN.x1 - WIN.x0) / WIN.cols, rh = (WIN.y1 - WIN.y0) / WIN.rows;
    for (let c = 0; c < WIN.cols; c++) for (let r = 0; r < WIN.rows; r++) { x.beginPath(); x.roundRect(WIN.x0 + c * cw + 14, WIN.y0 + r * rh + 14, cw - 28, rh - 28, 30); x.fill(); }
    for (let i = 0; i < 9; i++) { x.beginPath(); x.moveTo(60 + i * 110, WIN.y1 + 70); x.lineTo(115 + i * 110, WIN.y1 + 110); x.lineTo(60 + i * 110, WIN.y1 + 150); x.fill(); }      // sawtooth frieze
    for (let i = 0; i < 6; i++) { x.beginPath(); x.arc(110 + i * 170, H - 120, 46, 0, Math.PI, true); x.arc(110 + i * 170, H - 140, 30, Math.PI, 0); x.fill(); }                // crescents
    // the match + flame as holes, so the light shows through
    x.save(); x.translate(0, 0); flamePath(x, 1.35); x.fill(); x.restore();
  });
  // the flame: a gold sheet behind the hole + a red flame cut with yin lines
  cutPiece(x => { flamePath(x, 1.2); }, "#f2a81d", x => { x.lineWidth = 4; flamePath(x, 0.85, 0, 10); x.stroke(); flamePath(x, 0.45, 0, 24); x.stroke(); });
  cutPiece(x => stickPath(x, 16), "#e3c38f");
  label(ctx, "第一把火", W / 2, H - 230, "bold 70px 'Songti SC', serif", "#efe6d2");
};

// ---------- 9. Sci-fi hologram HUD
S["hologram-hud"] = (ctx) => {
  const hue = "110,220,255";
  ctx.fillStyle = "#03070b"; ctx.fillRect(0, 0, W, H); glow(ctx, W / 2, 700, 900, "40,90,120", 0.35);
  for (let y = 0; y < H; y += 36) for (let x = 0; x < W; x += 36) { ctx.fillStyle = "rgba(110,220,255,0.12)"; ctx.fillRect(x, y, 2, 2); }
  bars(([x, y, w, h]) => { ctx.strokeStyle = `rgba(${hue},0.35)`; ctx.lineWidth = 1.3; ctx.strokeRect(x, y, w, h); });
  for (const d of DRONES) {
    const a = 0.25 + (1 - d.z) * 0.75;
    ctx.strokeStyle = `rgba(${hue},${a * 0.8})`; ctx.lineWidth = 1.3;
    for (let k = -3; k <= 3; k++) { ctx.beginPath(); ctx.ellipse(d.x, d.y, d.r * Math.cos(k * 0.4), d.r, 0, 0, 7); ctx.stroke(); }       // meridians
    for (let k = -2; k <= 2; k++) { const yy = d.y + k * d.r * 0.4; ctx.beginPath(); ctx.ellipse(d.x, yy, d.r * Math.sqrt(1 - (k * 0.4) ** 2), d.r * 0.08, 0, 0, 7); ctx.stroke(); }
    glow(ctx, d.x, d.y, d.r * 0.6, "220,250,255", a * 0.8);
  }
  // target boxes on near drones
  for (const d of DRONES.filter(d => d.r > 40).slice(-6)) {
    const s = d.r * 1.35; ctx.strokeStyle = "rgba(255,255,255,0.9)"; ctx.lineWidth = 2;
    for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { ctx.beginPath(); ctx.moveTo(d.x + sx * s, d.y + sy * s * 0.6); ctx.lineTo(d.x + sx * s, d.y + sy * s); ctx.lineTo(d.x + sx * s * 0.6, d.y + sy * s); ctx.stroke(); }
    ctx.font = "16px Menlo, monospace"; ctx.fillStyle = `rgba(${hue},0.95)`; ctx.textAlign = "left"; ctx.fillText(`GDN-${(d.x * 13 | 0) % 9000} LOCK`, d.x + s + 6, d.y - s + 14);
  }
  // the flame is a hot target
  ctx.strokeStyle = "rgba(255,170,90,0.9)"; ctx.lineWidth = 1.5; stickPath(ctx, 12); ctx.stroke();
  glow(ctx, MATCH.fx, MATCH.fy, 240, "255,150,60", 0.55); ctx.fillStyle = "#ffb05a"; flamePath(ctx, 1.15); ctx.fill(); ctx.fillStyle = "#fff0cc"; flamePath(ctx, 0.5, 0, 18); ctx.fill();
  ctx.strokeStyle = "rgba(255,120,60,0.95)"; ctx.lineWidth = 2; ctx.strokeRect(MATCH.fx - 90, MATCH.fy - 110, 180, 220);
  ctx.beginPath(); ctx.moveTo(MATCH.fx + 90, MATCH.fy - 110); ctx.lineTo(MATCH.fx + 200, MATCH.fy - 220); ctx.lineTo(MATCH.fx + 420, MATCH.fy - 220); ctx.stroke();
  ctx.font = "bold 26px Menlo, monospace"; ctx.fillStyle = "#ffb070"; ctx.textAlign = "left"; ctx.fillText("ANOMALY · OPEN FLAME", MATCH.fx + 205, MATCH.fy - 232);
  ctx.font = "20px Menlo, monospace"; ctx.fillText("RISK: UNACCEPTABLE", MATCH.fx + 205, MATCH.fy - 196);
  // foreground HUD brackets + ruler
  ctx.strokeStyle = `rgba(${hue},0.6)`; ctx.lineWidth = 2; for (const [x, y, sx, sy] of [[40, 40, 1, 1], [W - 40, 40, -1, 1], [40, H - 40, 1, -1], [W - 40, H - 40, -1, -1]]) { ctx.beginPath(); ctx.moveTo(x, y + sy * 80); ctx.lineTo(x, y); ctx.lineTo(x + sx * 80, y); ctx.stroke(); }
  for (let y = 200; y < H - 200; y += 20) { ctx.fillStyle = `rgba(${hue},0.4)`; ctx.fillRect(W - 60, y, y % 100 ? 10 : 22, 1); }
  ctx.font = "18px Menlo, monospace"; ctx.fillStyle = `rgba(${hue},0.8)`; ctx.fillText("GUARDIAN · SECTOR 7 · 650 UNITS RE-TASKED", 60, 90);
};

// ---------- 10. Thermal camera (iron palette)
S["thermal-camera"] = (ctx) => {
  const T = new Float32Array(W * H);    // apparent temperature, °C
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    let t = 9 + fbm(x / 300, y / 300) * 3;                                   // cold room
    const inWin = x > WIN.x0 && x < WIN.x1 && y > WIN.y0 && y < WIN.y1; if (inWin) t = 2 + (y - WIN.y0) / 1060 * 3;   // glass mirrors cold sky
    T[y * W + x] = t;
  }
  const put = (cx, cy, r, f) => { for (let y = Math.max(0, cy - r | 0); y < Math.min(H, cy + r); y++) for (let x = Math.max(0, cx - r | 0); x < Math.min(W, cx + r); x++) { const v = f(x, y); if (v !== null) T[y * W + x] = Math.max(T[y * W + x], v); } };
  for (const d of DRONES) {   // drone shells near ambient, electronics warm in the eye
    put(d.x, d.y, d.r, (x, y) => { const q = Math.hypot(x - d.x, y - d.y) / d.r; if (q > 1) return null; return 6 + (1 - d.z) * 4 + Math.max(0, 1 - q / 0.35) * (30 - d.z * 12); });
  }
  bars(([x, y, w, h]) => { for (let yy = y | 0; yy < y + h; yy++) for (let xx = x | 0; xx < x + w; xx++) if (xx >= 0 && xx < W && yy >= 0 && yy < H) T[yy * W + xx] = 11; });
  // flame plume and hot match
  put(MATCH.fx, MATCH.fy, 1100, (x, y) => { const dx = (x - MATCH.fx) / 40, dy = (y - MATCH.fy) / 90; const core = Math.exp(-(dx * dx + dy * dy)) * 600; const halo = Math.exp(-Math.hypot(x - MATCH.fx, y - MATCH.fy) / 120) * 60; const plume = y < MATCH.fy ? Math.exp(-(((x - MATCH.fx) / (14 + (MATCH.fy - y) * 0.07)) ** 2)) * Math.exp(-(MATCH.fy - y) / 380) * 40 : 0; const add = core + halo * 0.4 + plume * 0.6; return add > 1.5 ? 9 + add : null; });
  // iron palette, sensor grid 4x, noise
  const iron = (v) => { const s = [[0, 0, 0, 0], [0.15, 32, 0, 90], [0.35, 140, 0, 160], [0.55, 220, 40, 60], [0.75, 250, 140, 0], [0.9, 255, 220, 60], [1, 255, 255, 240]]; for (let i = 1; i < s.length; i++) if (v <= s[i][0]) { const a = s[i - 1], b = s[i], t = (v - a[0]) / (b[0] - a[0]); return [a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3] + (b[3] - a[3]) * t]; } return [255, 255, 240]; };
  const im = ctx.createImageData(W, H), d = im.data, r = RNG(5), G = 4;
  for (let y = 0; y < H; y += G) for (let x = 0; x < W; x += G) {
    let t = T[y * W + x] + (r() - 0.5) * 0.6 + ((x / G) % 7 === 0 ? 0.3 : 0);
    const v = Math.min(1, Math.max(0, (t + 2) / 50));
    const [R, Gc, B] = iron(v);
    for (let yy = 0; yy < G; yy++) for (let xx = 0; xx < G; xx++) { const i = ((y + yy) * W + x + xx) * 4; d[i] = R; d[i + 1] = Gc; d[i + 2] = B; d[i + 3] = 255; }
  }
  ctx.putImageData(im, 0, 0); ctx.filter = "blur(2.5px)"; ctx.drawImage(ctx.canvas, 0, 0); ctx.filter = "none";
  vignette(ctx, 0.35);
  // instruments
  const g = ctx.createLinearGradient(0, 300, 0, 1300); [[0, "#fffff0"], [0.1, "#ffdc3c"], [0.25, "#fa8c00"], [0.45, "#dc283c"], [0.65, "#8c00a0"], [0.85, "#20005a"], [1, "#000"]].forEach(([o, c]) => g.addColorStop(o, c));
  ctx.fillStyle = g; ctx.fillRect(W - 70, 300, 24, 1000);
  ctx.font = "22px Menlo, monospace"; ctx.fillStyle = "#fff"; ctx.textAlign = "right"; ctx.fillText("48.0", W - 80, 318); ctx.fillText("-2.0", W - 80, 1300);
  ctx.textAlign = "left"; ctx.fillText("SP1  612.4 °C", MATCH.fx + 60, MATCH.fy - 60);
  ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(MATCH.fx - 14, MATCH.fy); ctx.lineTo(MATCH.fx + 14, MATCH.fy); ctx.moveTo(MATCH.fx, MATCH.fy - 14); ctx.lineTo(MATCH.fx, MATCH.fy + 14); ctx.stroke();
  const big = DRONES.filter(d => d.r > 50).slice(-1)[0]; if (big) { ctx.strokeRect(big.x - big.r, big.y - big.r, big.r * 2, big.r * 2); ctx.fillText("BX1 max 31.8 °C", big.x - big.r, big.y - big.r - 10); }
  ctx.fillText("Ɛ 0.95   IRON   2041-03-14 02:17:06", 40, 60);
};

// ---------- 11. Shadow puppetry
S["shadow-puppet"] = (ctx) => {
  const c = document.createElement("canvas"); c.width = W; c.height = H; const t = c.getContext("2d");
  t.fillStyle = "#fff"; t.fillRect(0, 0, W, H); t.globalCompositeOperation = "multiply";
  const hide = (fn, col) => { t.fillStyle = col; fn(); t.fill("evenodd"); };
  // carved lattice window (dark hide, mostly cut away)
  hide(() => { t.beginPath(); t.rect(0, 0, W, H); t.rect(WIN.x1, WIN.y0, WIN.x0 - WIN.x1, WIN.y1 - WIN.y0); }, "#4a2a18");
  bars(([x, y, w, h]) => { t.fillStyle = "#3b2214"; t.fillRect(x, y, w, h); });
  // night sky dyed indigo, translucent
  t.fillStyle = "#7d86b8"; t.fillRect(WIN.x0, WIN.y0, WIN.x1 - WIN.x0, WIN.y1 - WIN.y0);
  for (const d of DRONES) {            // dyed hide discs with a carved ring and an open eye
    t.fillStyle = d.z > 0.6 ? "#6a6f96" : "#c9c3a8"; t.beginPath(); t.arc(d.x, d.y, d.r, 0, 7); t.fill();
    t.fillStyle = "#3a2a1e"; t.beginPath(); t.arc(d.x, d.y, d.r, 0, 7); t.arc(d.x, d.y, d.r * 0.86, 0, 7, true); t.fill();
    t.fillRect(d.x - d.r, d.y - d.r * 0.05, d.r * 2, d.r * 0.1);
  }
  // the match: a rod puppet, flame dyed red-orange
  t.fillStyle = "#7a4a26"; stickPath(t, 16); t.fill();
  t.fillStyle = "#e86a2a"; flamePath(t, 1.4); t.fill(); t.fillStyle = "#f4b860"; flamePath(t, 0.7, 0, 18); t.fill();
  t.globalCompositeOperation = "source-over";
  // carved holes (shine brightest): drone eyes, crescents in the wall
  t.fillStyle = "#fff"; for (const d of DRONES) { t.beginPath(); t.arc(d.x, d.y, d.r * 0.22, 0, 7); t.fill(); }
  for (let i = 0; i < 14; i++) { t.beginPath(); t.arc(80 + i * 72, WIN.y1 + 110, 20, 0, Math.PI); t.arc(80 + i * 72, WIN.y1 + 100, 16, Math.PI, 0, true); t.fill(); }
  flamePath(t, 0.35, 0, 26); t.fill();
  // lamp light × transmission × cloth, tonemapped
  const src = t.getImageData(0, 0, W, H).data, im = ctx.createImageData(W, H), d = im.data;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = (y * W + x) * 4;
    const lamp = 1.9 * Math.exp(-((x - 540) ** 2 + (y - 1150) ** 2) / (2 * 760 ** 2)) + 1.2 * Math.exp(-((x - MATCH.fx) ** 2 + (y - MATCH.fy) ** 2) / (2 * 260 ** 2));
    const cloth = 0.93 + 0.05 * Math.sin(x * 1.3) * Math.sin(y * 1.3) + (fbm(x / 200, y / 200) - 0.5) * 0.12;
    const L = [1.0, 0.78, 0.5];
    for (let k = 0; k < 3; k++) d[i + k] = 255 * (1 - Math.exp(-lamp * L[k] * cloth * src[i + k] / 255 * 1.6));
    d[i + 3] = 255;
  }
  ctx.putImageData(im, 0, 0); vignette(ctx, 0.6, "60,30,10"); grain(ctx, 8, 2);
};

// ---------- 12. Projection-mapped white model
S["white-model"] = (ctx) => {
  ctx.fillStyle = "#0b0b0c"; ctx.fillRect(0, 0, W, H);
  // plinth + white massing model of the room (wall with window openings) and drone "pawns" on rods
  ctx.fillStyle = "#1d1d20"; ctx.beginPath(); ctx.moveTo(60, 1500); ctx.lineTo(1020, 1500); ctx.lineTo(1060, 1700); ctx.lineTo(20, 1700); ctx.fill();
  ctx.fillStyle = "#2a2a2e"; ctx.fillRect(20, 1700, 1040, 60);
  const shade = (base, k) => `rgb(${base * k},${base * k},${base * 0.985 * k})`;
  // back wall with openings
  ctx.fillStyle = shade(243, 0.78); ctx.beginPath(); ctx.rect(60, 80, 960, 1420); ctx.rect(WIN.x1, WIN.y0, WIN.x0 - WIN.x1, WIN.y1 - WIN.y0); ctx.fill("evenodd");
  ctx.save(); clipWindow(ctx); ctx.fillStyle = "#121214"; ctx.fillRect(0, 0, W, H);
  for (const d of DRONES) {        // matte white spheres, key light from upper left, AO below
    const g = ctx.createRadialGradient(d.x - d.r * 0.35, d.y - d.r * 0.4, d.r * 0.1, d.x, d.y, d.r * 1.05);
    const k = 0.95 - d.z * 0.45; g.addColorStop(0, shade(243, k)); g.addColorStop(1, shade(243, k * 0.45)); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, 7); ctx.fill();
    ctx.fillStyle = shade(243, k * 0.6); ctx.fillRect(d.x - 1.5, d.y + d.r, 3, 40);      // model rod
    ctx.fillStyle = shade(243, k * 0.35); ctx.beginPath(); ctx.arc(d.x, d.y, d.r * 0.2, 0, 7); ctx.fill();
  }
  ctx.restore();
  bars(([x, y, w, h]) => { ctx.fillStyle = shade(243, 0.9); ctx.fillRect(x, y, w, h); ctx.fillStyle = shade(243, 0.55); ctx.fillRect(x + w - 5, y, 5, h); });
  // projected data: the warm flame throw lands on the model, cold "unit facing" dots projected onto every drone eye
  ctx.globalCompositeOperation = "multiply";
  let g = ctx.createRadialGradient(MATCH.fx, MATCH.fy, 0, MATCH.fx, MATCH.fy, 700); g.addColorStop(0, "rgba(255,160,70,1)"); g.addColorStop(1, "rgba(255,255,255,1)"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.globalCompositeOperation = "screen"; glow(ctx, MATCH.fx, MATCH.fy, 500, "255,140,50", 0.35);
  ctx.save(); clipWindow(ctx); for (const d of DRONES) { glow(ctx, d.x, d.y, d.r * 0.5, "120,200,255", 0.9 - d.z * 0.5); } ctx.restore();
  ctx.globalCompositeOperation = "source-over";
  // the match itself as a white model piece with projected flame colour
  ctx.fillStyle = shade(243, 0.92); stickPath(ctx, 14); ctx.fill();
  ctx.fillStyle = "#ffb35c"; flamePath(ctx, 1.2); ctx.fill(); ctx.fillStyle = "#fff1d6"; flamePath(ctx, 0.5, 0, 18); ctx.fill();
  label(ctx, "1 : 50   SECTOR 7 WAREHOUSE", 70, 1640, "500 26px 'Helvetica Neue', sans-serif", "#bdbdbd", "left");
  label(ctx, "650 units · heading 180° · source: Guardian", 70, 1675, "300 22px 'Helvetica Neue', sans-serif", "#8d8d8d", "left");
};
