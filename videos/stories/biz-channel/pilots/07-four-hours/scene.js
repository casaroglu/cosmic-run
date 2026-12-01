// 07 Four hours. Style 4: vertical progress bar on Ink, 7 PM at top, 11 PM at bottom. No voice.
// Segments are proportional to the prop minutes (110 + 25 + 90 + 15 = 240). One soft note per segment, silence at the end.
// Beats: 0 hook (cover) | 1.6 scroll | 4.3 deciding | 5.4 watching | 8.1 orange slice | 9.5 reorder: orange first | 12.0 tease | 14.2 hidden | 15.3 loop -> hook
var BG_STYLE = 'ink'; DUR = 17.8;
const BX = 200, BW = 270, BY = 600, BH = 1000, MIN = BH / 240;
const SEG = [
  { min: 110, at: 1.6, dur: 2.5, lab: 'Scroll', val: '1 h 50', col: C.steel },
  { min: 25, at: 4.3, dur: .9, lab: 'Deciding what / to watch', val: '25 min', col: C.char, hatch: true },
  { min: 90, at: 5.4, dur: 2.4, lab: 'Watching', val: '1 h 30', col: C.steel },
  { min: 15, at: 8.1, dur: .6, lab: 'The thing you / care about', val: '15 min', col: C.ember, ember: true },
];
const REORDER = 9.5, DRAIN = 15.3;
function segTop(i, t) {   // y offset (in minutes) of segment i; after REORDER the ember slice moves to the top
  const r = eio((t - REORDER) / .8); let before = 0, after = SEG[3].min; for (let j = 0; j < i; j++) before += SEG[j].min;
  if (i === 3) return before * (1 - r); for (let j = 0; j < i; j++) after += SEG[j].min; return before + (after - before) * r;
}
function draw(t) {
  // frame + time marks
  ctx.save(); ctx.strokeStyle = C.char; ctx.lineWidth = 6; ctx.strokeRect(BX - 8, BY - 8, BW + 16, BH + 16);
  ctx.font = '700 30px Futura'; ctx.letterSpacing = '5px'; ctx.fillStyle = C.steel; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
  [['7 PM', 0], ['8', 60], ['9', 120], ['10', 180], ['11 PM', 240]].forEach(([s, m]) => { ctx.fillText(s, BX - 26, BY + m * MIN); ctx.fillRect(BX - 20, BY + m * MIN - 2, 12, 4); }); ctx.restore();
  // fill (drains at the loop beat)
  const drain = eio((t - DRAIN) / 1.4);
  SEG.forEach((s, i) => {
    const grow = eio((t - s.at) / s.dur); if (grow <= 0) return; const y = BY + segTop(i, t) * MIN, h = s.min * MIN * grow;
    ctx.save(); ctx.globalAlpha = 1 - drain; ctx.fillStyle = s.col; ctx.fillRect(BX, y, BW, h);
    if (s.hatch) { ctx.beginPath(); ctx.rect(BX, y, BW, h); ctx.clip(); ctx.strokeStyle = C.steel; ctx.lineWidth = 4; for (let x = -200; x < BW + 200; x += 26) { ctx.beginPath(); ctx.moveTo(BX + x, y); ctx.lineTo(BX + x + 120, y + 120); ctx.stroke(); } }
    ctx.restore();
    // label to the right, centred on the segment
    const la = clamp((t - s.at - .1) / .3) * (1 - clamp((t - DRAIN) / .4)); if (la <= 0) return;
    const cy = y + s.min * MIN / 2, ly = s.ember ? Math.max(cy, BY + 12) : cy;
    ctx.save(); ctx.globalAlpha = la; ctx.strokeStyle = s.ember ? C.ember : C.steel; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(BX + BW + 14, ly); ctx.lineTo(BX + BW + 50, ly); ctx.stroke(); ctx.restore();
    const lines = s.lab.split(' / ');
    lines.forEach((l, k) => para(l, BX + BW + 66, ly - 38 - (lines.length - 1) * 27 + k * 54, { size: 46, al: 'left', col: s.ember ? C.ember : C.paper, a: la, max: 600 }));
    para(s.val, BX + BW + 66, ly + 22 + (lines.length - 1) * 27, { size: 54, al: 'left', col: s.ember ? C.ember : C.steel, a: la, max: 600 });
  });
  // headline zone
  beat('Your evening has / *four hours.* Watch them.', t, -1, 9.3, 540, 330, { size: 74, col: C.paper, lh: 100, max: 1000 });
  beat('Do the *orange part* / *first.*', t, 9.6, 11.8, 540, 330, { size: 92, col: C.paper, lh: 108, max: 1000 });
  beat('You do the orange part / *last.* Every night.', t, 12.0, 14.0, 540, 330, { size: 76, col: C.paper, lh: 98, max: 1000 });
  if (t >= 14.2 && t < 15.15) para('First 15 minutes. / *Not the last.*', 540, 330, { size: 80, col: C.paper, lh: 100, max: 1000, a: fade(t, 14.2, 15.15, .06, .06) });
  beat('Tomorrow the bar / starts *empty* again.', t, 15.4, DUR - .42, 540, 330, { size: 80, col: C.paper, lh: 100, max: 1000, out: .2 });
}
var EV = [[1.6, 'note', 392], [4.3, 'note', 349.23], [5.4, 'note', 392], [8.1, 'note', 587.33], [9.6, 'note', 523.25]];
