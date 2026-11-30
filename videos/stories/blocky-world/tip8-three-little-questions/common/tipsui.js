// "Don't Be Toast" tips UI kit (from TIP 1): TOASTED banner, PRO TIP / MISTAKE stamps, step cards (stack + recap),
// SUBSCRIBE chip, counter label, name tags, grey AT THE TIME OF THIS VIDEO chip. All 2D, 1080x1920 design units.
export const INK = "#221a26", GREEN = "#2fbf4a", RED = "#ff3b3b";
export const F = (px, k = 1, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
export const fit = (g, txt, size, maxW, w = 900) => { let s = size; g.font = F(s, 1, w); while (g.measureText(txt).width > maxW && s > 10) { s -= 2; g.font = F(s, 1, w); } return s; };
export const card = (E, w, h, draw) => { const { THREE } = E, c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

export const banner = (txt, s, a = 1, col = "#ffe14a", y = 560) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(w / 2, y * k); g.rotate(-0.07); g.scale(s, s);
  g.fillStyle = "#ff4d1f"; g.strokeStyle = INK; g.lineWidth = 18 * k; g.lineJoin = "round"; g.beginPath(); const n = 22; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? 0.8 : 1, an = (i / (n * 2)) * Math.PI * 2, px = Math.cos(an) * 640 * k * r, py = Math.sin(an) * 250 * k * r; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.closePath(); g.stroke(); g.fill();
  g.font = F(178, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 34 * k; g.strokeText(txt, 0, 8 * k); g.fillStyle = "#b8320a"; g.fillText(txt, 8 * k, 20 * k); g.fillStyle = col; g.fillText(txt, 0, 8 * k); g.restore(); };
export const label = (txt, y, size, a = 1, col = "#ffe14a", s = 1, x = 540, maxW = 1000) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(x * k, y * k); g.scale(s, s); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; const sz = fit(g, txt, size * k, maxW * k); g.lineWidth = sz * 0.2; g.strokeStyle = INK; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
// rounded stamp (PRO TIP green / MISTAKE red)
export const stamp = (txt, y, wid, hgt, size, col, rot, s, a = 1, x = 540) => (g, w) => { if (a <= 0 || s <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(x * k, y * k); g.rotate(rot); g.scale(s, s);
  g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 14 * k; g.beginPath(); g.roundRect(-wid / 2 * k, -hgt / 2 * k, wid * k, hgt * k, 34 * k); g.fill(); g.stroke();
  g.strokeStyle = "#ffffff"; g.lineWidth = 7 * k; g.beginPath(); g.roundRect((-wid / 2 + 16) * k, (-hgt / 2 + 16) * k, (wid - 32) * k, (hgt - 32) * k, 22 * k); g.stroke();
  g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, size * k, (wid - 70) * k); g.fillText(txt, 0, 6 * k); g.restore(); };
// step card: green tab with the number + white card, two lines of dark text. cards = [[l1, l2, red?], ...]
export const stepCard = (cards, i, cx, cy, s, a = 1) => (g, w) => { if (a <= 0 || s <= 0.01) return; const k = w / 1080, W = 940, Hc = 210, tab = 170; g.save(); g.globalAlpha = a; g.translate(cx * k, cy * k); g.scale(s, s);
  g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.roundRect((-W / 2 + 8) * k, (-Hc / 2 + 12) * k, W * k, Hc * k, 30 * k); g.fill();
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, W * k, Hc * k, 30 * k); g.fill(); g.stroke();
  g.fillStyle = GREEN; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, tab * k, Hc * k, [30 * k, 0, 0, 30 * k]); g.fill(); g.beginPath(); g.moveTo((-W / 2 + tab) * k, -Hc / 2 * k); g.lineTo((-W / 2 + tab) * k, Hc / 2 * k); g.stroke();
  g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(150, k); g.fillText(String(i + 1), (-W / 2 + tab / 2) * k, 8 * k);
  const [l1, l2, red] = cards[i], tw = (W - tab - 60) * k, sz = Math.min(fit(g, l1, 78 * k, tw), fit(g, l2, 78 * k, tw)); g.font = F(sz / k, k); const cxT = (tab / 2) * k;
  g.fillStyle = red === 1 ? "#d61f1f" : INK; g.fillText(l1, cxT, -sz * 0.55); g.fillStyle = red === 2 ? "#d61f1f" : INK; g.fillText(l2, cxT, sz * 0.62); g.restore(); };
export const chip = (txt, cx, cy, s, col = RED, play = true, size = 64) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(cx * k, cy * k); g.scale(s, s); g.font = F(size, k); const pad = play ? 120 : 70, tw = g.measureText(txt).width + pad * k, hh = size * 0.78; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 9 * k; g.beginPath(); g.roundRect(-tw / 2, -hh * k, tw, 2 * hh * k, hh * k); g.fill(); g.stroke();
  g.fillStyle = "#ffffff"; if (play) { g.beginPath(); g.moveTo(-tw / 2 + 38 * k, -20 * k); g.lineTo(-tw / 2 + 38 * k, 20 * k); g.lineTo(-tw / 2 + 72 * k, 0); g.closePath(); g.fill(); } g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, (play ? 20 : 0) * k, 4 * k); g.restore(); };
export const nameTag = (getPos, txt, size = 40) => (g, w, h) => { const p = getPos(w, h); if (!p) return; const [x, y] = p, k = w / 1080; g.save(); g.font = F(size, k); const tw = g.measureText(txt).width + 44 * k; g.fillStyle = "rgba(20,16,28,0.78)"; g.beginPath(); g.roundRect(x - tw / 2, y - size * 0.75 * k, tw, size * 1.5 * k, 16 * k); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, x, y + 2 * k); g.restore(); };
// small grey chip bottom-left (game details can change)
export const timeChip = (a = 1) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.font = F(34, k, 800); const txt = "AT THE TIME OF THIS VIDEO", tw = g.measureText(txt).width + 44 * k, x = 34 * k, y = 1730 * k; g.fillStyle = "rgba(70,72,84,0.82)"; g.beginPath(); g.roundRect(x, y, tw, 58 * k, 16 * k); g.fill(); g.fillStyle = "#e8e8ee"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(txt, x + 22 * k, y + 31 * k); g.restore(); };

/** fail screen overlays from frame IMP: TOASTED! + MISTAKE #n */
export function failScreen(OV, X, f, IMP, n) {
  const sp = (a, b) => X.span(f, a, b), b0 = IMP + 1, sc = f < b0 + 5 ? X.lerp(3.2, 1, X.easeIn(sp(b0, b0 + 5))) : 1 + 0.06 * Math.sin((f - b0 - 5) * 1.2) * Math.max(0, 1 - (f - b0 - 5) / 10);
  OV.push(banner("TOASTED!", sc, 1, "#ffe14a", 420));
  const m0 = IMP + 6, ms = f < m0 ? 0 : f < m0 + 5 ? X.lerp(2.4, 1, X.easeIn(sp(m0, m0 + 5))) : 1; OV.push(stamp("MISTAKE #" + n, 705, 470, 120, 76, "#e0262b", -0.05, ms));
}
/** PRO TIP stamp slamming in at frame a */
export function proTip(OV, X, f, a, y = 335) { const s = f < a ? 0 : f < a + 5 ? X.lerp(3.0, 1, X.easeIn(X.span(f, a, a + 5))) : 1 + 0.05 * Math.sin((f - a - 5) * 1.2) * Math.max(0, 1 - (f - a - 5) / 10); OV.push(stamp("PRO TIP", y, 594, 190, 130, GREEN, 0.105, s)); }
/** step cards: st = [start of step1, step2, step3, recap, end of recap]; n = phase: 0 before, 1..3 steps, 4 recap */
export function stepCards(OV, X, f, cards, st) {
  const sp = (a, b) => X.span(f, a, b), STK = (i) => [40 + 470 * 0.3, 196 + i * 70], FULL = [540, 470];
  const cardAt = (i) => { const s0 = st[i], s1 = st[i + 1]; if (f < s0 || f >= st[4]) return null;
    if (f >= st[3]) { const k = X.smooth(sp(st[3] + 2, st[3] + 14)), from = i < 2 ? STK(i) : FULL, fs0 = i < 2 ? 0.3 : 1, to = [540, 330 + i * 235];
      const bob = k >= 1 ? 1 + 0.012 * Math.sin((f - st[3]) * 0.25 + i) : 1; return [X.lerp(from[0], to[0], k), X.lerp(from[1], to[1], k), X.lerp(fs0, 0.95, k) * bob]; }
    if (f < s1 || i === 2) { const s = f < s0 + 6 ? X.back(sp(s0, s0 + 6)) : 1 + 0.008 * Math.sin((f - s0) * 0.2); return [FULL[0], FULL[1], s]; }
    const k = X.smooth(sp(s1, s1 + 8)); return [X.lerp(FULL[0], STK(i)[0], k), X.lerp(FULL[1], STK(i)[1], k), X.lerp(1, 0.3, k)]; };
  for (let i = 0; i < 3; i++) { const c = cardAt(i); if (c) { const [x, y, s] = c; OV.push((g, w) => { const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.translate(-x * k, -y * k); stepCard(cards, i, x, y, 1)(g, w); g.restore(); }); } }
}
/** speech bubble at design coords (tail points to tx,ty) */
export const bubble = (txt, x, y, tx, ty, s = 1, size = 70) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.font = F(size, k); const tw = g.measureText(txt).width + 80 * k, th = size * 1.7 * k;
  g.translate(x * k, y * k); g.scale(s, s); g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.lineJoin = "round";
  g.beginPath(); g.moveTo(-40 * k, th / 2 - 4 * k); g.lineTo((tx - x) * k, (ty - y) * k); g.lineTo(20 * k, th / 2 - 4 * k); g.closePath(); g.fill(); g.stroke();
  g.beginPath(); g.roundRect(-tw / 2, -th / 2, tw, th, 40 * k); g.fill(); g.stroke(); g.fillStyle = "#ffffff"; g.fillRect(-36 * k, th / 2 - 12 * k, 52 * k, 14 * k);
  g.fillStyle = INK; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 4 * k); g.restore(); };
/** hook title: two big lines on top of the opening face close-up, full from frame 0 */
export function hook(OV, l1, l2, f, c2 = "#ffe14a") { const b = 1 + 0.015 * Math.sin(f * 0.35); OV.push(label(l1, 250, 150, 1, "#ffffff", b, 540, 1010), label(l2, 420, 185, 1, c2, b, 540, 1010)); }
/** one-word comment ask (replaces SUBSCRIBE): COMMENT "WORD" */
export const commentAsk = (word, s, y = 1060) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(540 * k, y * k); g.scale(s, s); g.rotate(-0.03);
  g.font = F(86, k); const t1 = "COMMENT ", t2 = `"${word}"`, w1 = g.measureText(t1).width, w2 = g.measureText(t2).width, tw = w1 + w2 + 90 * k;
  g.fillStyle = "#ffe14a"; g.strokeStyle = INK; g.lineWidth = 12 * k; g.beginPath(); g.roundRect(-tw / 2, -72 * k, tw, 144 * k, 40 * k); g.fill(); g.stroke();
  g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = INK; g.fillText(t1, -tw / 2 + 45 * k, 6 * k); g.fillStyle = "#e0262b"; g.fillText(t2, -tw / 2 + 45 * k + w1, 6 * k); g.restore(); };
