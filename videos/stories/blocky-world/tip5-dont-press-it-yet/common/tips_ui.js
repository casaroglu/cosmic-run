// "Don't Be Toast" tips UI kit (from TIP 1): TOASTED banner, PRO TIP / MISTAKE stamps, step cards + stack/recap, chips, counter labels.
export const INK = "#221a26", GREEN = "#2fbf4a", RED = "#ff3b3b";
export const F = (px, k = 1, w = 900) => `${w} ${px * k}px CizgiFont, Nunito, sans-serif`;
export const fit = (g, txt, size, maxW, w = 900) => { let s = size; g.font = F(s, 1, w); while (g.measureText(txt).width > maxW && s > 10) { s -= 2; g.font = F(s, 1, w); } return s; };
export const banner = (txt, s, a = 1, col = "#ffe14a", y = 560) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(w / 2, y * k); g.rotate(-0.07); g.scale(s, s);
  g.fillStyle = "#ff4d1f"; g.strokeStyle = INK; g.lineWidth = 18 * k; g.lineJoin = "round"; g.beginPath(); const n = 22; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? 0.8 : 1, an = (i / (n * 2)) * Math.PI * 2, px = Math.cos(an) * 640 * k * r, py = Math.sin(an) * 250 * k * r; i ? g.lineTo(px, py) : g.moveTo(px, py); } g.closePath(); g.stroke(); g.fill();
  g.font = F(178, k); g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 34 * k; g.strokeText(txt, 0, 8 * k); g.fillStyle = "#b8320a"; g.fillText(txt, 8 * k, 20 * k); g.fillStyle = col; g.fillText(txt, 0, 8 * k); g.restore(); };
export const label = (txt, y, size, a = 1, col = "#ffe14a", s = 1, x = 540, maxW = 1000) => (g, w) => { if (a <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(x * k, y * k); g.scale(s, s); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; const sz = fit(g, txt, size * k, maxW * k); g.lineWidth = sz * 0.2; g.strokeStyle = INK; g.strokeText(txt, 0, 0); g.fillStyle = col; g.fillText(txt, 0, 0); g.restore(); };
export const stamp = (txt, y, wid, hgt, size, col, rot, s, a = 1) => (g, w) => { if (a <= 0 || s <= 0) return; const k = w / 1080; g.save(); g.globalAlpha = a; g.translate(w / 2, y * k); g.rotate(rot); g.scale(s, s);
  g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 14 * k; g.beginPath(); g.roundRect(-wid / 2 * k, -hgt / 2 * k, wid * k, hgt * k, 34 * k); g.fill(); g.stroke();
  g.strokeStyle = "#ffffff"; g.lineWidth = 7 * k; g.beginPath(); g.roundRect((-wid / 2 + 16) * k, (-hgt / 2 + 16) * k, (wid - 32) * k, (hgt - 32) * k, 22 * k); g.stroke();
  g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; fit(g, txt, size * k, (wid - 70) * k); g.fillText(txt, 0, 6 * k); g.restore(); };
// step card: green tab with the number + white card; lines = [l1] or [l1, l2]; grey = small "next" card style
export const stepCard = (num, lines, cx, cy, s, a = 1, o = {}) => (g, w) => { if (a <= 0 || s <= 0.01) return; const k = w / 1080, W = o.W || 940, Hc = o.H || 210, tab = o.tab ?? 170; g.save(); g.globalAlpha = a; g.translate(cx * k, cy * k); g.scale(s, s);
  g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.roundRect((-W / 2 + 8) * k, (-Hc / 2 + 12) * k, W * k, Hc * k, 30 * k); g.fill();
  g.fillStyle = o.bg || "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, W * k, Hc * k, 30 * k); g.fill(); g.stroke();
  if (tab > 0) { g.fillStyle = o.tabCol || GREEN; g.beginPath(); g.roundRect(-W / 2 * k, -Hc / 2 * k, tab * k, Hc * k, [30 * k, 0, 0, 30 * k]); g.fill(); g.beginPath(); g.moveTo((-W / 2 + tab) * k, -Hc / 2 * k); g.lineTo((-W / 2 + tab) * k, Hc / 2 * k); g.stroke();
    g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.font = F(150 * Hc / 210, k); g.fillText(String(num), (-W / 2 + tab / 2) * k, 8 * k); }
  const tw = (W - tab - 60) * k, cxT = (tab / 2) * k; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = o.ink || INK;
  const base = (o.size || 78) * k;
  if (lines.length === 1) { const sz = fit(g, lines[0], base * 1.15, tw); g.fillText(lines[0], cxT, 6 * k); }
  else { const sz = Math.min(fit(g, lines[0], base, tw), fit(g, lines[1], base, tw)); g.font = F(sz / k, k); g.fillText(lines[0], cxT, -sz * 0.55); g.fillText(lines[1], cxT, sz * 0.62); }
  g.restore(); };
export const chip = (txt, cx, cy, s, col = RED) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(cx * k, cy * k); g.scale(s, s); g.font = F(64, k); const tw = g.measureText(txt).width + 120 * k; g.fillStyle = col; g.strokeStyle = INK; g.lineWidth = 9 * k; g.beginPath(); g.roundRect(-tw / 2, -50 * k, tw, 100 * k, 50 * k); g.fill(); g.stroke();
  g.fillStyle = "#ffffff"; g.beginPath(); g.moveTo(-tw / 2 + 38 * k, -20 * k); g.lineTo(-tw / 2 + 38 * k, 20 * k); g.lineTo(-tw / 2 + 72 * k, 0); g.closePath(); g.fill(); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 20 * k, 4 * k); g.restore(); };
/** step cards over shots: steps = [firstStepShot, firstStepShot+1, firstStepShot+2], recap shot = first+3. Returns overlay fns. */
export function stepCards(X, f, n, S, CARDS, nStep, opts = {}) {
  const out = [], sp = (a, b) => X.span(f, a, b), REC = nStep + 3;
  const STK = (i) => [40 + 470 * 0.3, 196 + i * 70], FULL = [540, 470], recY = opts.recY || ((i) => 330 + i * 235);
  const cardAt = (i) => { const s0 = S(nStep + i), s1 = S(nStep + 1 + i); if (n < nStep + i || n > REC) return null;
    if (n === REC) { const k = X.smooth(sp(S(REC) + 2, S(REC) + 14)), from = i < 2 ? STK(i) : FULL, fs0 = i < 2 ? 0.3 : 1, to = [540, recY(i)];
      return [X.lerp(from[0], to[0], k), X.lerp(from[1], to[1], k), X.lerp(fs0, opts.recS || 0.95, k)]; }
    if (f < s1 || i === 2) { const s = f < s0 + 6 ? X.back(sp(s0, s0 + 6)) : 1; return [FULL[0], FULL[1], s]; }
    const k = X.smooth(sp(s1, s1 + 8)); return [X.lerp(FULL[0], STK(i)[0], k), X.lerp(FULL[1], STK(i)[1], k), X.lerp(1, 0.3, k)]; };
  for (let i = 0; i < 3; i++) { const c = cardAt(i); if (c) { const [x, y, s] = c; out.push((g, w) => { const k = w / 1080; g.save(); g.translate(x * k, y * k); g.scale(s, s); g.translate(-x * k, -y * k); stepCard(i + 1, CARDS[i], x, y, 1)(g, w); g.restore(); }); } }
  return out;
}
/** fail-screen overlays: TOASTED! banner + MISTAKE #n stamp, from impact frame IMP */
export function failScreen(X, f, IMP, nMistake) {
  const sp = (a, b) => X.span(f, a, b), out = [];
  const b0 = IMP + 1, sc = f < b0 + 5 ? X.lerp(3.2, 1, X.easeIn(sp(b0, b0 + 5))) : 1 + 0.06 * Math.sin((f - b0 - 5) * 1.2) * Math.max(0, 1 - (f - b0 - 5) / 10); out.push(banner("TOASTED!", sc, 1, "#ffe14a", 420));
  const m0 = IMP + 6, ms = f < m0 ? 0 : f < m0 + 5 ? X.lerp(2.4, 1, X.easeIn(sp(m0, m0 + 5))) : 1; out.push(stamp(`MISTAKE #${nMistake}`, 705, 470, 120, 76, "#e0262b", -0.05, ms));
  return out;
}
export const proTip = (X, f, a) => { const s = f < a ? 0 : f < a + 5 ? X.lerp(3.0, 1, X.easeIn(X.span(f, a, a + 5))) : 1 + 0.05 * Math.sin((f - a - 5) * 1.2) * Math.max(0, 1 - (f - a - 5) / 10); return stamp("PRO TIP", 335, 594, 190, 130, GREEN, 0.105, s); };
/** one-word comment ask: white speech bubble, small COMMENT + the word big in green, in quotes */
export const commentAsk = (word, cx, cy, s) => (g, w) => { if (s <= 0.01) return; const k = w / 1080; g.save(); g.translate(cx * k, cy * k); g.scale(s, s);
  g.font = F(54, k); const a = g.measureText("COMMENT ").width; g.font = F(104, k); const b = g.measureText(`"${word}"`).width; const tw = a + b + 90 * k, th = 150 * k;
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10 * k; g.lineJoin = "round"; g.beginPath(); g.roundRect(-tw / 2, -th / 2, tw, th, 40 * k); g.moveTo(-tw / 2 + 70 * k, th / 2); g.lineTo(-tw / 2 + 50 * k, th / 2 + 46 * k); g.lineTo(-tw / 2 + 120 * k, th / 2); g.fill(); g.stroke();
  g.fillStyle = "#ffffff"; g.fillRect(-tw / 2 + 64 * k, th / 2 - 12 * k, 62 * k, 10 * k);
  g.textBaseline = "middle"; g.textAlign = "left"; g.fillStyle = INK; g.font = F(54, k); g.fillText("COMMENT ", -tw / 2 + 45 * k, 6 * k); g.fillStyle = GREEN; g.font = F(104, k); g.fillText(`"${word}"`, -tw / 2 + 45 * k + a, 8 * k); g.restore(); };
