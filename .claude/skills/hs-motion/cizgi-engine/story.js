// History Sketches · Christmas truce test (5.7 s): Tommy listens, cries, sings back, then "Merry Christmas, Fritz!"
export const meta = { fps: 30 };

const SHOTS = [[0, "listen"], [86, "sing"], [136, "greet"]];
const shotAt = (f) => { let i = 0; while (i < SHOTS.length - 1 && f >= SHOTS[i + 1][0]) i++; return { name: SHOTS[i][1], f0: SHOTS[i][0], t: f - SHOTS[i][0] }; };

const TOMMY = { skin: "#f1c7a3", shirt: "#6b5d3a", jacket: "#7a6a40", pants: "#6b5d3a", shoes: "#3a2a1c", hat: "brodie", hatCol: "#5b6340",
  hairCol: "#5a3a22", buttons: true, belt: "#4a3a22", seed: 11 };
const PAL1 = { skin: "#e9b896", shirt: "#6b5d3a", jacket: "#74643c", pants: "#6b5d3a", hat: "brodie", hatCol: "#545c3a", moustache: "#3a2a1c", seed: 21 };
const PAL2 = { skin: "#f4d0b0", shirt: "#6b5d3a", jacket: "#7d6c44", pants: "#6b5d3a", hat: "brodie", hatCol: "#5f6744", hairCol: "#c08a4a", seed: 31 };
const FRITZ = { skin: "#f2cfae", shirt: "#59615a", jacket: "#5f6a62", pants: "#59615a", shoes: "#2a2420", hat: "cap", hatCol: "#59615a",
  hatBand: "#9a2b25", moustache: "#7a5a32", seed: 41 };

const TOMMY_LINE = [{"start": 0.0, "end": 0.12, "value": "X"}, {"start": 0.12, "end": 0.18, "value": "C"}, {"start": 0.18, "end": 0.51, "value": "B"}, {"start": 0.51, "end": 1.07, "value": "C"}, {"start": 1.07, "end": 1.15, "value": "X"}]; // Rhubarb, from 4.5 s
const SING = ["C", "D", "E", "D", "B", "E"];
let SNOW = [];
export function build(E) {
  const { S, T } = E;
  E.ground(T.dirt("#5a4a3a"), 200, 0.25);
  // British trench: sandbag parapet in front of the cast, plank wall behind
  const bag = E.mat("#a08a62", { map: T.sand("#a08a62") });
  for (let row = 0; row < 4; row++) for (let i = -10; i <= 10; i++)
    E.sphere(0.3, bag, [i * 0.62 + (row % 2) * 0.31, row * 0.24 + 0.12, 0.9], { scale: [1.05, 0.42, 0.6] });
  for (let i = -10; i <= 10; i++) E.sphere(0.3, E.mat("#e8eef5"), [i * 0.62 + 0.15, 1.02, 0.9], { scale: [0.9, 0.12, 0.5] });
  E.box(14, 2.6, 0.2, E.mat("#5a4030", { map: T.planks("#5a4030", 2) }), [0, 0, -1.4]);
  for (let i = -8; i <= 8; i++) E.box(0.14, 2.8, 0.14, E.mat("#3f2c20"), [i * 0.9, 0, -1.25]);
  // German side across no man's land: sandbags + candle-lit trees
  for (let i = -5; i <= 5; i++) E.sphere(0.4, bag, [i * 0.8, 0.15, 22], { scale: [1.0, 0.45, 0.6] });
  const flame = E.mat("#ffd27a", { emissive: "#ffb347", glow: 2 });
  for (const x of [-3.2, -0.4, 2.6]) {
    E.cone(0.55, 1.3, E.mat("#2e5a3a"), [x, 0.4, 22.3]);
    for (let k = 0; k < 7; k++) E.sphere(0.05, flame, [x + Math.sin(k * 2.1) * 0.4 * (1 - k / 8), 0.55 + k * 0.15, 22.0]);
  }
  S.clouds();
  E.actor("tommy", TOMMY); E.actor("pal1", PAL1); E.actor("pal2", PAL2); E.actor("fritz", FRITZ);
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  SNOW = Array.from({ length: 140 }, () => ({ x: rnd(), y: rnd(), s: 2 + rnd() * 5, v: 0.002 + rnd() * 0.004, w: rnd() * 6 }));
}

const snow = (f) => (g, w, h) => {
  g.fillStyle = "rgba(255,255,255,0.85)";
  for (const p of SNOW) { const y = ((p.y + f * p.v) % 1) * h, x = (p.x + 0.01 * Math.sin(f * 0.05 + p.w)) * w; g.beginPath(); g.arc(x, y, p.s, 0, 6.283); g.fill(); }
};

export function frame(f, E) {
  const sh = shotAt(f), X = E.X;
  if (sh.name === "listen") {
    const cam = E.camAt(f, [{ f: 0, pos: [0.15, 1.75, 3.4], look: [0, 1.6, 0], fov: 30 }, { f: 85, pos: [0.05, 1.72, 2.6], look: [0, 1.65, 0], fov: 30 }]);
    const up = X.smooth(X.span(f, 18, 32));
    return { cam, light: "candle", dof: { focus: [0, 1.65, 0], amount: 12 }, overlay: snow(f), caption: false,
      actors: [{ id: "tommy", pos: [0, 0, 0], st: { face: f < 30 ? "neutral" : f < 55 ? "think" : "sad", arms: "hang", look: -0.2 + up * 0.4,
        headTilt: -4 + up * 8, blink: E.blink(f, 3), ...E.idle(f, 3), tear: X.span(f, 48, 85), talk: 0 } }] };
  }
  if (sh.name === "sing") {
    const cam = E.camAt(f, [{ f: 86, pos: [0.4, 1.6, 6.2], look: [0, 1.5, 0], fov: 40 }, { f: 135, pos: [-0.2, 1.65, 5.6], look: [0, 1.55, 0] }]);
    const sing = (s) => SING[Math.floor((f + s) / 5) % SING.length];
    return { cam, light: "candle", dof: { focus: [0, 1.5, 0], amount: 6 }, overlay: snow(f), caption: false,
      actors: [
        { id: "pal1", pos: [-0.95, 0, -0.25], st: { face: "happy", arms: "hang", vis: sing(0), blink: E.blink(f, 5), ...E.idle(f, 5) } },
        { id: "tommy", pos: [0, 0, 0], st: { face: "happy", arms: "hang", vis: sing(9), tear: 1, blink: E.blink(f, 3), ...E.idle(f, 3) } },
        { id: "pal2", pos: [0.95, 0, -0.2], st: { face: "happy", arms: "hang", vis: sing(17), blink: E.blink(f, 7), ...E.idle(f, 7) } }] };
  }
  const cam = E.camAt(f, [{ f: 136, pos: [0.1, 1.65, 5.4], look: [0.05, 1.5, 0.7], fov: 34 }, { f: 191, pos: [0.05, 1.65, 4.8], look: [0.05, 1.52, 0.7] }]);
  return { cam, light: "candle", dof: { focus: [0, 1.55, 0.7], amount: 7 }, overlay: snow(f), caption: false,
    actors: [
      { id: "tommy", pos: [-0.38, 0, 0], st: { face: "happy", arms: f > 140 ? "wave" : "hang", vis: E.lips(f, TOMMY_LINE, 4.5), blink: E.blink(f, 3), ...E.idle(f, 3) } },
      { id: "fritz", pos: [0.3, 0, 1.5], st: { face: "happy", arms: "hang", blink: E.blink(f, 9), ...E.idle(f, 9) } }] };
}
