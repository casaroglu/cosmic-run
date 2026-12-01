// 01 Ninety-six. Style 3: notification stack on Ink. No voice; one soft tick per card. All numbers are props.
// Beats: 0 hook (cover) | 1.6/3.3/5.0 cards | 6.9 ember card | 9.6 cards clear, tease | 13.1 hidden card (~1 s) | 14.4 loop line -> hook
var BG_STYLE = 'ink'; DUR = 17.4;
const CARDS = [
  { at: 1.6, app: 'SCREEN TIME', when: 'today', body: 'Screen time today: *6 h 12 m*', icon: 'ring' },
  { at: 3.3, app: 'FOCUS', when: '10:42 pm', body: 'Longest time without it: *41 min*', icon: 'bar' },
  { at: 5.0, app: 'PLANS', when: 'still open', body: 'Thing you meant to start: *0 min*', icon: 'box' },
  { at: 6.9, app: 'FROM TOMORROW YOU', when: 'now', body: 'Put it in another room for 25 minutes.', icon: 'door', ember: true },
];
const CLEAR = 9.6, X0 = 90, CW = 900, CH = 200, GAP = 26, TOP = 820;
function icon(kind, x, y, col) { ctx.save(); ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 6; ctx.lineCap = 'round';
  if (kind === 'ring') { ctx.beginPath(); ctx.arc(x, y, 20, -Math.PI / 2, Math.PI * 1.1); ctx.stroke(); }
  else if (kind === 'bar') { [10, 24, 16].forEach((h, i) => ctx.fillRect(x - 20 + i * 15, y + 18 - h * 1.5, 10, h * 1.5)); }
  else if (kind === 'box') { ctx.strokeRect(x - 18, y - 18, 36, 36); }
  else { ctx.strokeRect(x - 14, y - 22, 28, 44); ctx.beginPath(); ctx.arc(x + 6, y, 3, 0, 7); ctx.fill(); }
  ctx.restore(); }
function card(c, y, a) {
  ctx.save(); ctx.globalAlpha = a; const bg = c.ember ? C.ember : C.paper, fg = c.ember ? C.ink : C.char, sub = c.ember ? C.ink : C.steel;
  ctx.fillStyle = bg; ctx.beginPath(); ctx.roundRect(X0, y, CW, CH, 10); ctx.fill();
  ctx.fillStyle = c.ember ? C.paper : C.ink; ctx.beginPath(); ctx.roundRect(X0 + 30, y + 30, 64, 64, 8); ctx.fill(); icon(c.icon, X0 + 62, y + 62, c.ember ? C.ember : C.paper);
  ctx.font = '700 28px Futura'; ctx.letterSpacing = '4px'; ctx.fillStyle = sub; ctx.textBaseline = 'middle'; ctx.fillText(c.app, X0 + 120, y + 50);
  ctx.letterSpacing = '0px'; ctx.font = '500 28px Futura'; ctx.textAlign = 'right'; ctx.fillText(c.when, X0 + CW - 30, y + 50); ctx.restore();
  para(c.body, X0 + 120, y + 130, { size: 44, col: fg, al: 'left', max: CW - 150, a, wt: 700 });
}
function header(t) {   // original status row: day + battery made of five Steel bars (one Ember at low)
  const a = fade(t, -1, CLEAR, .3, .5); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a;
  ctx.font = '700 30px Futura'; ctx.letterSpacing = '6px'; ctx.fillStyle = C.steel; ctx.textBaseline = 'middle'; ctx.fillText('TUESDAY  ·  11:58 PM', 90, 170);
  for (let i = 0; i < 5; i++) { ctx.fillStyle = i === 0 ? C.ember : C.char; ctx.fillRect(850 + i * 28, 156, 20, 28); }
  ctx.fillStyle = C.char; ctx.fillRect(90, 220, 900, 4); ctx.restore();
}
function draw(t) {
  header(t);
  // the hook stays pinned until the cards clear; "96" counts up 95 -> 96 on the first card for a tiny jolt
  const hk = fade(t, -1, CLEAR, .3, .5);
  if (hk > 0) { const n = t >= 1.6 && t < 1.75 ? '95' : '96'; para(`You picked up / your phone / *${n}* times.`, 540, 500, { size: 104, col: C.paper, a: hk, lh: 124 }); }
  // cards: newest on top, older ones pushed down
  const shown = CARDS.filter(c => t >= c.at);
  shown.slice().reverse().forEach((c, i) => {
    const k = eo((t - c.at) / .35), younger = shown.filter(d => d.at > c.at).map(d => eo((t - d.at) / .35)).reduce((a, b) => a + b, 0);
    let y = TOP + younger * (CH + GAP) - (1 - k) * 60, a = k;
    if (t > CLEAR && !c.ember) { const q = eio((t - CLEAR) / .5); a *= 1 - q; y += q * 200; }
    if (t > CLEAR && c.ember) { const q = eio((t - CLEAR) / .6); y = y + (1180 - y) * q; a *= 1 - fade(t, 12.6, 99, .4, 1); }
    if (a > 0.01) card(c, y, a);
  });
  // tease, then a hidden ~1 s card, then the loop line
  beat('You\'ll check if that\'s / really your number.', t, 10.0, 12.9, 540, 560, { size: 76, col: C.paper });
  beat('It\'s *close.*', t, 11.4, 12.9, 540, 800, { size: 76, col: C.paper });
  if (t >= 13.1 && t < 14.15) { const k = fade(t, 13.1, 14.15, .08, .08); card({ app: 'NOTE TO SELF', when: '', body: 'Distance beats willpower.', icon: 'box' }, 860, k); }
  beat('It is tomorrow.', t, 14.4, DUR - .42, 540, 760, { size: 84, col: C.paper, out: .2 });
  beat('Same phone. / Same room.', t, 15.4, DUR - .42, 540, 980, { size: 84, col: C.steel, out: .2 });
}
var EV = CARDS.map(c => [c.at, 'card']);
