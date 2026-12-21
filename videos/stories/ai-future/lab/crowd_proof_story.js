// Crowd proof still: a stadium of thousands of instanced cards vs one giant AI robot (16:9).
export const meta = { fps: 30, w: 1920, h: 1080, frames: 30, captions: false };
const ME = { skin: "#f1c9a5", shirt: "#ff8a5c", pants: "#2f3e6b", hair: "long", hairCol: "#5a3520", seed: 11 };
const ROBOT = { skin: "#c9d3dc", shirt: "#8fa3b5", pants: "#5a6a7a", shoes: "#3a4450", hat: "helmet", hatCol: "#e8eef4", glasses: true, seed: 101 };
const SKINS = ["#f1c9a5", "#8d5a3c", "#e7bd98", "#c98f6a", "#f3d2b8", "#5a3a28"];
const SHIRTS = ["#ff8a5c", "#3f6fb5", "#ffcf4a", "#3fae8f", "#8e6bbf", "#e8455a", "#f4f1ea", "#5fb7a8"];
const HAIR = ["short", "long", "spiky", "bun", "part"], HCOL = ["#2a1d14", "#5a3520", "#1a1410", "#a0703a", "#d9d9d9"];
const FACES = ["happy", "laugh", "wow", "shock", "grin"], ARMS = ["cheer", "up", "hang", "point", "wave"];
const ND_FRAG = `uniform float uFar; uniform sampler2D map; uniform float uCard; varying vec3 vN; varying float vZ; varying vec2 vUv;
void main(){ vec4 c = texture2D(map, vUv); if(c.a<0.5) discard; gl_FragColor = vec4(0.5,0.5,1.0, clamp(vZ/uFar,0.0,1.0)); }`;
const ND_VERT = `attribute vec2 aOff; varying vec3 vN; varying float vZ; varying vec2 vUv;
void main(){ vUv = uv*vec2(0.25,0.25)+aOff; vec4 mv = modelViewMatrix * instanceMatrix * vec4(position,1.0); vN = vec3(0.0,0.0,1.0); vZ = -mv.z; gl_Position = projectionMatrix*mv; }`;
let rnd = 7; const R = () => ((rnd = (rnd * 16807) % 2147483647) / 2147483647);

export function build(E) {
  const { T, THREE } = E;
  E.ground(T.grass("#4f9a46"), 160, 0.25);
  // pitch lines
  const W = E.mat("#f4f6f0"); for (const [w, d, x, z] of [[30, 0.15, 0, -9], [30, 0.15, 0, 9], [0.15, 18, -15, 0], [0.15, 18, 15, 0], [0.15, 18, 0, 0]]) E.box(w, 0.02, d, W, [x, 0.01, z]);
  // stepped bowl (lathe)
  const r0 = 18, depth = 0.8, rise = 0.5, rows = 34, pts = [new THREE.Vector2(r0, 0), new THREE.Vector2(r0, 1.4)];
  for (let i = 0; i < rows; i++) { const y = 1.4 + i * rise; pts.push(new THREE.Vector2(r0 + i * depth + depth, y)); pts.push(new THREE.Vector2(r0 + i * depth + depth, y + rise)); }
  const rTop = r0 + rows * depth + depth, yTop = 1.4 + rows * rise;
  pts.push(new THREE.Vector2(rTop + 1.5, yTop + 2.5), new THREE.Vector2(rTop + 2, 0));
  const bowl = new THREE.Mesh(new THREE.LatheGeometry(pts.map((p) => new THREE.Vector2(p.x, p.y)), 160), E.mat("#6f7684")); bowl.material.side = THREE.DoubleSide; bowl.receiveShadow = true; E.scene.add(bowl);
  // crowd atlas: 16 variants
  const cw = 192, ch = 320, atlas = document.createElement("canvas"); atlas.width = cw * 4; atlas.height = ch * 4; const g = atlas.getContext("2d");
  for (let k = 0; k < 16; k++) { const cx = k % 4, cy = (k / 4) | 0, sp = { skin: SKINS[k % 6], shirt: SHIRTS[(k * 3) % 8], pants: "#2f3440", hair: HAIR[k % 5], hairCol: HCOL[(k * 2) % 5], build: k % 7 === 3 ? "kid" : "adult", seed: 200 + k };
    g.save(); g.translate(cx * cw, cy * ch); g.scale(ch / 1000, ch / 1000); E.CAST.drawChar(g, sp, { face: FACES[k % 5], arms: ARMS[(k * 2) % 5], legs: "stand" }); g.restore(); }
  const tex = new THREE.CanvasTexture(atlas); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const cardW = 0.55, cardH = 0.92, geo = new THREE.PlaneGeometry(cardW, cardH); geo.translate(0, cardH * 0.475, 0);
  const seats = []; for (let i = 0; i < rows; i++) { const r = r0 + i * depth + depth * 0.55, y = 1.4 + i * rise, n = Math.floor((2 * Math.PI * r) / 0.6);
    for (let j = 0; j < n; j++) { if (R() < 0.04) continue; const a = (j + R() * 0.3) / n * Math.PI * 2; seats.push([Math.cos(a) * r, y, Math.sin(a) * r, a]); } }
  const mat = new THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.5, side: THREE.DoubleSide });
  mat.onBeforeCompile = (sh) => { sh.vertexShader = "attribute vec2 aOff;\n" + sh.vertexShader.replace("#include <uv_vertex>", "#include <uv_vertex>\n vMapUv = vMapUv * vec2(0.25, 0.25) + aOff;"); };
  const crowd = new THREE.InstancedMesh(geo, mat, seats.length), off = new Float32Array(seats.length * 2), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), Sc = new THREE.Vector3();
  seats.forEach(([x, y, z, a], i) => { Q.setFromAxisAngle(Y, -a - Math.PI / 2); const s = 0.9 + R() * 0.25; M.compose(P.set(x, y, z), Q, Sc.set(s, s, s)); crowd.setMatrixAt(i, M); const k = Math.floor(R() * 16); off[i * 2] = (k % 4) * 0.25; off[i * 2 + 1] = 1 - (((k / 4) | 0) + 1) * 0.25; });
  geo.setAttribute("aOff", new THREE.InstancedBufferAttribute(off, 2));
  crowd.userData.card = true; crowd.userData.nd = new THREE.ShaderMaterial({ vertexShader: ND_VERT, fragmentShader: ND_FRAG, uniforms: { uFar: { value: E.far }, map: { value: tex }, uCard: { value: 1 } }, side: THREE.DoubleSide });
  E.scene.add(crowd); E.crowdCount = seats.length; console.warn("CROWD " + seats.length);
  // floodlight towers
  for (const a of [0.6, 1.4, 2.2, 3.0, 3.8, 4.6, 5.4]) { const x = Math.cos(a) * (rTop + 1), z = Math.sin(a) * (rTop + 1); E.cyl(0.4, 0.5, yTop + 10, E.mat("#3a3f46"), [x, 0, z]); E.box(4, 2.2, 0.6, E.mat("#ffffff", { emissive: "#fff3d0", glow: 3 }), [x, yTop + 10, z], { rot: [0, -a - Math.PI / 2, 0] }); }
  // scoreboard
  E.label(T.sign("HUMANS 10,800  ·  AI 1", { bg: "#14161c", fg: "#ffcf4a", size: 90 }), 14, 3, [0, yTop + 4, -(rTop - 2)], { lit: false });
  E.actor("me", ME); E.actor("bot", ROBOT);
}
export function frame(f, E) {
  const cam = E.camAt(f, [{ f: 0, pos: [-4.5, 1.7, 17], look: [0.5, 4.2, -12], fov: 46 }, { f: 30, pos: [-4.5, 1.7, 16.8], look: [0.5, 4.2, -12], fov: 46 }]);
  return { cam, light: "day", dof: { focus: [2.5, 4, -3], amount: 3, range: 18 }, focusPt: [0, 0, 0],
    actors: [ { id: "bot", pos: [3.5, 0, -2], scale: 4.0, st: { face: "smug", arms: "cross", blink: 0, ...E.idle(f, 3) } },
              { id: "me", pos: [-6.2, 0, 10.5], st: { face: "wow", arms: "hang", look: 0.6, ...E.idle(f, 1) }, yaw: 0.35 } ],
    rays: { pos: [Math.cos(4.6) * 37, 32, Math.sin(4.6) * 37], amount: 0.6, color: "#fff0d0", len: 0.6, thr: 0.6 },
    motes: { center: [0, 6, 0], size: [30, 10, 20], count: 60, color: "#fff3dc", alpha: 0.3 }, look: { haze: 0.12 } };
}
