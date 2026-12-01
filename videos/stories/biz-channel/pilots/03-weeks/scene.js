// 03 Weeks. Style 4: life grid on Ink. No voice. Soft discrete notes while the grid fills (no riser), silence on the last beat.
// The grid is an illustration ("about 80 years"), not a prediction. The age of "you" is a prop.
// Beats: 0 hook (cover) | 1.8-4.6 lived weeks fill Steel | 4.7 "This one." | 6.8 grey | 9.0 pick one thing | 11.2 tease | 13.6 hidden | 14.9 loop -> hook
var BG_STYLE = 'ink'; DUR = 17.6;
const COLS = 52, ROWS = 80, CELL = 13, SQ = 10, GX = 540 - COLS * CELL / 2, GY = 620, NOW = 29 * 52 + 17;   // "you" are 29 and a bit
const FILL0 = 1.8, FILL1 = 4.6;
function lived(t) { return Math.floor(NOW * eio((t - FILL0) / (FILL1 - FILL0))); }
function grid(t) {
  const n = lived(t), loopK = clamp((t - 14.9) / .6);   // in the loop beat, the orange week turns grey
  ctx.save();
  for (let i = 0; i < COLS * ROWS; i++) { const c = i % COLS, r = Math.floor(i / COLS), x = GX + c * CELL, y = GY + r * CELL;
    ctx.fillStyle = i < n ? C.steel : C.char; if (i === NOW && t > FILL1) { ctx.fillStyle = loopK > 0 ? mixc(C.ember, C.steel, loopK) : C.ember; }
    ctx.fillRect(x, y, SQ, SQ); }
  if (t > FILL1) { const x = GX + (NOW % COLS) * CELL, y = GY + Math.floor(NOW / COLS) * CELL; ctx.fillStyle = loopK > 0 ? mixc(C.ember, C.steel, loopK) : C.ember; ctx.fillRect(x - 4, y - 4, SQ + 8, SQ + 8); }
  ctx.restore();
  // axis labels: an illustration, not a forecast
  ctx.save(); ctx.font = '700 26px Futura'; ctx.letterSpacing = '5px'; ctx.fillStyle = C.steel; ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
  ctx.fillText('52 WEEKS  →', 540, GY - 36); ctx.translate(GX - 34, GY + ROWS * CELL / 2); ctx.rotate(-Math.PI / 2); ctx.fillText('ABOUT 80 YEARS  →', 0, 0); ctx.restore();
}
function mixc(a, b, k) { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * k)).join(',')})`; }
function pulse(t) {   // the Ember week: a ring + a leader line to the label
  if (t < FILL1 + .05 || t > 14.9) return; const c = NOW % COLS, r = Math.floor(NOW / COLS), x = GX + c * CELL + SQ / 2, y = GY + r * CELL + SQ / 2, k = eo((t - FILL1) / .4);
  ctx.save(); ctx.strokeStyle = C.ember; ctx.lineWidth = 5; ctx.globalAlpha = k * (.6 + .4 * Math.sin(t * 5)); ctx.beginPath(); ctx.arc(x, y, 22 + 6 * Math.sin(t * 5), 0, 7); ctx.stroke(); ctx.restore();
}
function draw(t) {
  grid(t); pulse(t);
  beat('Every square here / is *one week.*', t, -1, 4.5, 540, 330, { size: 86, col: C.paper, lh: 104, max: 1000 });
  beat('*This one.*', t, 4.7, 6.6, 540, 330, { size: 110 });
  beat('You can\'t get the / _grey ones_ back.', t, 6.8, 8.8, 540, 330, { size: 84, col: C.paper, lh: 102, max: 1000 });
  beat('Pick one thing / for the *orange one.*', t, 9.0, 11.0, 540, 330, { size: 84, col: C.paper, lh: 102, max: 1000 });
  beat('You just tried to / count them. Don\'t.', t, 11.2, 13.4, 540, 310, { size: 80, col: C.paper, lh: 98, max: 1000 });
  beat('Use *this one.*', t, 12.3, 13.4, 540, 480, { size: 70, col: C.paper });
  if (t >= 13.6 && t < 14.6) para('One week. *One thing.*', 540, 330, { size: 84, max: 1000, col: C.paper, a: fade(t, 13.6, 14.6, .06, .06) });
  beat('Next week the / orange one is _grey too._', t, 14.9, DUR - .42, 540, 330, { size: 74, col: C.paper, lh: 94, max: 1000, out: .2 });
}
// one soft note every ~0.45 s while the grid fills (pentatonic, not rising pitch), one on "This one", none at the end
var EV = [[1.85, 'note', 392], [2.3, 'note', 440], [2.75, 'note', 523.25], [3.2, 'note', 440], [3.65, 'note', 392], [4.1, 'note', 440], [4.7, 'note', 659.25]];
