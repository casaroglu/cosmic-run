// 08 If, then. Style 1: stick figure on paper. VO one line (bm_lewis) on the loop, also shown as text.
// Beats: 0 hook + "I'll try" bubble (cover) | 2.0 bubble crumples | 3.2 template | 5.6 blanks fill | 8.4 kettle boils, figure reads | 11.2 tease | 13.6 hidden | 14.7 loop VO -> hook
var BG_STYLE = 'stick'; DUR = 17.9;
var VO = [{ id: 'v1', at: 14.7 }];
const GR = 1460;
function tryBubble(t, k = 1, x = 640, y = 900, s = 1, label = 'I\'ll try to / read more.') {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k * s, k * s); rrect(-270, -120, 540, 240, { fill: C.paper, w: 8 }); rline([[-150, 120], [-230, 200], [-80, 120]], { w: 8 });
  ctx.restore(); para(label, x, y, { size: 62 * k * s, font: 'Marker Felt', col: C.ink, lh: 74 * k * s, max: 900 }); }
function ball(x, y, r, rot) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); rcirc(0, 0, r, { fill: C.paper, w: 7 }); rline([[-r * .6, -r * .2], [0, r * .3], [r * .5, -r * .4]], { w: 5 }); rline([[-r * .3, r * .6], [r * .2, 0]], { w: 5 }); ctx.restore(); }
function kettle(x, y, t, boil) { const sh = boil ? Math.sin(t * 60) * 4 : 0; ctx.save(); ctx.translate(sh, 0);
  shape([[x - 90, y], [x + 90, y], [x + 70, y - 150], [x - 70, y - 150]], boil ? C.ember : C.paper); rline([[x - 90, y], [x + 90, y], [x + 70, y - 150], [x - 70, y - 150], [x - 90, y]], { w: 8 });
  rline([[x + 75, y - 110], [x + 150, y - 170]], { w: 9 }); rline([[x - 70, y - 120], [x - 120, y - 90], [x - 85, y - 40]], { w: 8 }); rline([[x - 30, y - 150], [x + 30, y - 150]], { w: 12 }); ctx.restore();
  if (boil) for (let i = 0; i < 3; i++) { const p = (t * .8 + i / 3) % 1; ctx.save(); ctx.globalAlpha = 1 - p; rline([[x + 150 + i * 10, y - 180 - p * 200], [x + 170 + i * 10, y - 230 - p * 200], [x + 150 + i * 10, y - 280 - p * 200]], { w: 6, col: C.steel }); ctx.restore(); } }
function draw(t) {
  rline([[0, GR], [W, GR]], { w: 8 });
  if (t < 2.0 || t >= 14.6) { fig(330, GR - 10, 1.05, 'shrug', t, { face: 'flat' }); tryBubble(t, 1); }
  else if (t < 3.2) { const k = eio((t - 2.0) / .5); fig(330, GR - 10, 1.05, 'stand', t, { face: 'flat' });
    if (k < 1) tryBubble(t, 1 - k * .8); const f = clamp((t - 2.5) / .6), bx = 640 + f * 260, by = 900 + (GR - 50 - 900) * f * f; if (k > .6) ball(bx, by, 50, f * 6); }
  else if (t < 8.4) { fig(330, GR - 10, 1.05, t > 5.6 ? 'think' : 'stand', t, { face: t > 7 ? 'happy' : 'flat' }); ball(900, GR - 50, 50, 6);
    const a = fade(t, 3.2, 8.4, .3, .25); ctx.save(); ctx.globalAlpha = a; ctx.translate(560, 760); ctx.rotate(.02); rrect(-420, -210, 840, 420, { fill: C.paper, w: 8 }); ctx.restore();
    const f1 = clamp((t - 5.6) / .9), f2 = clamp((t - 6.7) / .9);
    // blanks, then handwriting reveals left to right
    const row = (pre, fill, y, f) => { txt(pre, 200, y, { size: 66, font: 'Marker Felt', col: C.ink, al: 'left', a });
      ctx.save(); ctx.font = '700 66px "Marker Felt"'; const x0 = 200 + ctx.measureText(pre + ' ').width; ctx.restore();
      if (f <= 0) { rline([[x0, y + 10], [x0 + 260, y + 10]], { w: 6, col: C.steel }); return; }
      ctx.save(); ctx.beginPath(); ctx.rect(x0 - 10, y - 90, 760 * f, 140); ctx.clip(); txt(fill, x0, y, { size: 66, font: 'Marker Felt', col: C.ember, al: 'left' }); ctx.restore(); };
    row('When', 'the kettle is on,', 700, f1); row('I', 'read one page.', 840, f2);
    beat('Not *"I\'ll try"*. / A *when.*', t, 3.3, 8.2, 540, 380, { size: 82, col: C.ink, lh: 102, max: 1000 }); }
  else if (t < 11.1) {   // kitchen: kettle on, boils, figure reads one page
    rline([[560, 1180], [1020, 1180]], { w: 9 }); rline([[600, 1180], [600, GR]], { w: 9 }); rline([[980, 1180], [980, GR]], { w: 9 });
    kettle(790, 1180, t, t > 9.2); const h = fig(330, GR - 10, 1.05, 'carry', t, { face: t > 9.4 ? 'happy' : 'flat' });
    rrect(h.hand[0] - 90, h.hand[1] - 150, 140, 110, { fill: C.paper, w: 7 }); rline([[h.hand[0] - 20, h.hand[1] - 150], [h.hand[0] - 20, h.hand[1] - 40]], { w: 5 });
    beat('Kettle on. / *One page.*', t, 8.6, 11.0, 540, 380, { size: 86, col: C.ink, lh: 106, max: 1000 }); }
  else {   // tease: three "I'll try"s floating
    fig(330, GR - 10, 1.05, 'shrug', t, { face: 'shock' });
    [[640, 860, 'I\'ll try / to sleep earlier.'], [660, 1110, 'I\'ll try / to call more.'], [600, 1340, 'I\'ll try / to save.']].forEach(([x, y, s], i) => { const k = back((t - 11.4 - i * .35) / .4); if (k > 0) tryBubble(t, k, x + 40, y - 40, .78, s); }); }
  beat('You have three *"I\'ll try"s* / running right now.', t, 11.2, 13.4, 540, 330, { size: 70, col: C.ink, lh: 92, max: 1000 });
  beat('Name *one.*', t, 12.2, 13.4, 540, 510, { size: 70, col: C.ink });
  if (t >= 13.6 && t < 14.5) { ctx.save(); ctx.fillStyle = C.paper; ctx.fillRect(0, 220, W, 380); ctx.restore(); para('Tie it to something / you *already* do.', 540, 400, { size: 82, col: C.ink, lh: 102, max: 1000, a: fade(t, 13.6, 14.5, .06, .06) }); }
  if (t < 2.0) para('"I\'ll try" is / *not a plan.*', 540, 390, { size: 112, col: C.ink, lh: 130, max: 1000, a: fade(t, -1, 2.0, .3, .25) });
  beat('And if you just nodded / and scrolled on, *remember:*', t, 14.8, DUR - .42, 540, 380, { size: 70, col: C.ink, lh: 92, max: 1000, out: .2 });
}
var EV = [[2.95, 'tap'], [9.2, 'note', 783.99]];
