// 04 Shoes. Style 1: stick figure on paper. VO two lines (bm_lewis), also shown as text so it works muted.
// Beats: 0 hook on the sofa (cover) | 2.5 tease | 4.8 rule note | 7.5 walk to the door, shoes on | 9.5 street + VO1 | 13.0 hidden | 14.2 sofa again + VO2 -> hook
var BG_STYLE = 'stick'; DUR = 18.0;
var VO = [{ id: 'v1', at: 10.3 }, { id: 'v2', at: 14.5 }];
const GR = 1450, SHOES_ON = 9.0;
function feet(x, y, s, P, t) { const bob = Math.sin(t * 2.2 + x) * 3 * s, leg = 150 * s, hip = [x, y - leg + bob * .3];
  return [P.ll, P.rl].map(a => { const r1 = a[0] * Math.PI / 180, r2 = (a[0] + a[1]) * Math.PI / 180, m = [hip[0] + Math.sin(r1) * leg / 2, hip[1] + Math.cos(r1) * leg / 2]; return [m[0] + Math.sin(r2) * leg / 2, m[1] + Math.cos(r2) * leg / 2]; }); }
function shoe(x, y, s = 1, a = 0) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = C.ember; ctx.beginPath(); ctx.moveTo(-26 * s, 0); ctx.lineTo(-26 * s, -26 * s); ctx.lineTo(0, -26 * s); ctx.quadraticCurveTo(10 * s, -8 * s, 40 * s, -8 * s); ctx.quadraticCurveTo(48 * s, 0, 40 * s, 4 * s); ctx.lineTo(-26 * s, 4 * s); ctx.closePath(); ctx.fill(); ctx.restore(); }
function shoesByDoor(t) { ctx.save(); ctx.globalAlpha = .18 + .1 * Math.sin(t * 4); ctx.fillStyle = C.ember; ctx.beginPath(); ctx.ellipse(745, GR - 14, 110, 34, 0, 0, 7); ctx.fill(); ctx.restore(); shoe(705, GR - 6, 1.3); shoe(775, GR - 2, 1.3); }
function sofa() { rrect(90, 1130, 440, 150, { fill: C.paper, w: 9 }); rrect(90, 1280, 440, 110, { fill: C.paper, w: 9 }); rrect(60, 1200, 60, 190, { fill: C.paper, w: 9 }); rrect(500, 1200, 60, 190, { fill: C.paper, w: 9 }); rline([[110, 1390], [110, GR]], { w: 9 }); rline([[510, 1390], [510, GR]], { w: 9 }); }
function room(t, phone = true) {
  rline([[0, GR], [W, GR]], { w: 8 }); door(860, GR, 1.25); sofa(); shoesByDoor(t);
  const h = fig(250, 1440, 1, 'sit', t, { face: 'flat' }); if (phone) { rrect(h.hand[0] - 14, h.hand[1] - 46, 34, 56, { fill: C.ink, w: 5 }); }
}
function draw(t) {
  if (t < 7.5 || t >= 14.2) room(t);
  else if (t < 9.5) {   // get up, walk to the door, shoes on
    rline([[0, GR], [W, GR]], { w: 8 }); door(860, GR, 1.25); sofa();
    const k = eio((t - 7.6) / 1.3), x = 300 + k * 420, walking = t > 7.6 && t < 8.9;
    if (t < SHOES_ON) shoesByDoor(t);
    const P = walking ? POSES.walk(t) : POSES.stand; fig(x, GR - 10, 1, walking ? 'walk' : 'stand', t, { face: t > SHOES_ON ? 'happy' : 'flat' });
    if (t >= SHOES_ON) feet(x, GR - 10, 1, P, t).forEach(([fx, fy]) => shoe(fx, fy + 6, 1));
  } else {   // the street: lamp posts pass by, shoes on
    rline([[0, GR], [W, GR]], { w: 8 });
    for (let i = 0; i < 4; i++) { const x = ((i * 420 - (t - 9.5) * 260) % 1680 + 1680) % 1680 - 200; rline([[x, GR], [x, 980], [x + 70, 980]], { w: 10 }); rcirc(x + 70, 1000, 18, { w: 7 }); }
    const P = POSES.walk(t * 1.5); fig(470, GR - 10, 1, 'walk', t * 1.5, { face: 'happy' }); feet(470, GR - 10, 1, P, t * 1.5).forEach(([fx, fy]) => shoe(fx, fy + 6, 1));
    const m = t < 11.3 ? 5 : 23; txt(`MINUTE ${m}`, 540, 760, { size: 56, font: 'Futura', col: C.steel, ls: 6, a: fade(t, 9.7, 12.9, .3, .3) });
  }
  // headline zone (Futura, Ink on Paper, one Ember word)
  beat('You don\'t need motivation. / You need *shoes.*', t, -1, 2.3, 540, 380, { size: 88, col: C.ink, lh: 112, max: 1000 });
  beat('You were waiting to / feel like it.', t, 2.5, 4.6, 540, 330, { size: 78, col: C.ink, lh: 100, max: 1000 });
  beat('How\'s that *going?*', t, 3.3, 4.6, 540, 520, { size: 66, col: C.ink, max: 1000 });
  if (t > 4.8 && t < 7.4) { const a = fade(t, 4.8, 7.4, .3, .25); ctx.save(); ctx.globalAlpha = a; ctx.translate(540, 470 + rise(t, 4.8)); ctx.rotate(-.025);
    rrect(-380, -230, 760, 460, { fill: C.paper, w: 8 }); ctx.restore();
    const rows = [['RULE:', C.steel, 4.9], ['Shoes on.', C.ember, 5.3], ['Five minutes.', C.ink, 5.8], ['Then you may quit.', C.ink, 6.3]];
    rows.forEach(([s, col, at], i) => txt(s, 540, 330 + i * 98 + rise(t, at) * .5, { size: 74, font: 'Marker Felt', col, a: Math.min(a, clamp((t - at) / .3)) })); }
  beat('You almost *never* quit.', t, 10.2, 12.8, 540, 360, { size: 80, col: C.ink, max: 1000 });
  if (t >= 13.0 && t < 14.0) para('Shoes first. / *Feelings later.*', 540, 400, { size: 90, col: C.ink, lh: 110, max: 1000, a: fade(t, 13.0, 14.0, .06, .06) });
  beat('Tomorrow you won\'t / feel like it either.', t, 14.4, DUR - .42, 540, 330, { size: 76, col: C.ink, lh: 98, max: 1000, out: .2 });
  beat('That\'s *fine.*', t, 16.2, DUR - .42, 540, 530, { size: 76, col: C.ink, out: .2 });
}
var EV = [[SHOES_ON, 'tap'], [SHOES_ON + .18, 'tap']];
