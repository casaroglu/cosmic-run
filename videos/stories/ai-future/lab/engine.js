// cizgi-short · render motoru. three.js r160, headless Chromium'da kare kare çalışır.
// Geçişler: renk (MSAA) → normal+derinlik → mürekkep + renk düzeltme → alan derinliği → 2D katman (altyazı).
// Her şey karenin saf fonksiyonudur: renderFrame(f) aynı f için hep aynı kareyi verir. (c) Burak Özer · MIT
import * as THREE from "three";
import { drawChar, drawFx, INK } from "./cast.js";
import { T } from "./paint.js";

// ---------------- karton kabartma: siluetin içine alt-sağ gölge, üst-sol ışık ----------------
let _bv = null;
function bevel(g, w, h) {
  if (!_bv) { _bv = document.createElement("canvas"); }
  _bv.width = w; _bv.height = h; const b = _bv.getContext("2d");
  const pass = (dx, dy, col, blur, alpha) => {
    b.clearRect(0, 0, w, h); b.globalCompositeOperation = "source-over"; b.fillStyle = col; b.fillRect(0, 0, w, h);
    b.globalCompositeOperation = "destination-out"; b.drawImage(g.canvas, dx, dy);            // inverted silhouette, shifted
    g.save(); g.globalCompositeOperation = "source-atop"; g.globalAlpha = alpha; g.filter = `blur(${blur}px)`; g.drawImage(_bv, 0, 0); g.restore();
  };
  pass(-9, -9, "#000000", 10, 0.38);   // shadow along the lower-right inner edge
  pass(7, 7, "#fff4dc", 7, 0.28);      // light along the upper-left inner edge
}

// ---------------- matematik / hareket ----------------
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
export const easeOut = (t) => 1 - Math.pow(1 - clamp(t), 3);
export const easeIn = (t) => Math.pow(clamp(t), 3);
export const back = (t) => { t = clamp(t); const c = 1.70158; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
export const spring = (t) => { t = clamp(t); return 1 - Math.exp(-6 * t) * Math.cos(10 * t); };
export const span = (f, f0, f1) => clamp((f - f0) / Math.max(1, f1 - f0));
const lerpV = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const nz = (x, s) => Math.sin(x * 1.7 + s) * 0.5 + Math.sin(x * 2.9 + s * 1.3) * 0.3 + Math.sin(x * 5.3 + s * 0.7) * 0.2;
/** anahtar kare: keys = [[f, değer], ...] (değer sayı veya dizi) */
export function keyed(f, keys, ease = smooth) {
  if (f <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [f0, v0] = keys[i], [f1, v1] = keys[i + 1];
    if (f <= f1) { const t = ease((f - f0) / Math.max(1, f1 - f0)); return Array.isArray(v0) ? lerpV(v0, v1, t) : lerp(v0, v1, t); }
  }
  return keys[keys.length - 1][1];
}

const GRAD = (() => { const d = new Uint8Array([105, 105, 105, 255, 180, 180, 180, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 3, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();

const GRAD2 = (() => { const d = new Uint8Array([78, 78, 78, 255, 140, 140, 140, 255, 205, 205, 205, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 4, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
// ---------------- ışık ön ayarları ----------------
export const LIGHTS = {
  day: { sun: "#fff0d8", sunI: 1.55, az: -35, el: 50, sky: "#bcd8ff", ground: "#9a8a66", hemiI: 0.9, amb: 0.2, top: "#3f8fe0", bot: "#cfe7ff", fog: "#cfe2f4", fogNear: 45, fogFar: 190, card: "#ffffff", sat: 1.12, warm: 0.0, con: 1.06, vig: 0.28 },
  golden: { sun: "#ffb27a", sunI: 1.5, az: -70, el: 16, sky: "#ffc8a6", ground: "#6a4a5a", hemiI: 0.7, amb: 0.15, top: "#e8835a", bot: "#ffe0b0", fog: "#f3c49c", fogNear: 40, fogFar: 170, card: "#ffe6cf", sat: 1.15, warm: 0.06, con: 1.08, vig: 0.36 },
  candle: { sun: "#ffd9a8", sunI: 0.95, az: 200, el: 35, sky: "#33457f", ground: "#2a2230", hemiI: 0.85, amb: 0.3, top: "#0b1a48", bot: "#3a4f8a", fog: "#243463", fogNear: 30, fogFar: 140, card: "#ffe6c8", sat: 1.05, warm: 0.04, con: 1.05, vig: 0.4 },
  night: { sun: "#9fb4ff", sunI: 0.5, az: 220, el: 40, sky: "#3a4c96", ground: "#1a1a2e", hemiI: 0.6, amb: 0.14, top: "#081338", bot: "#2a3f7a", fog: "#1c2a55", fogNear: 30, fogFar: 140, card: "#a9b8f0", sat: 1.05, warm: -0.06, con: 1.1, vig: 0.46 },
  interior: { sun: "#fff1dc", sunI: 0.9, az: -30, el: 60, sky: "#ffe8c8", ground: "#5a4030", hemiI: 1.0, amb: 0.3, top: "#f3e2c4", bot: "#f3e2c4", fog: "#e9d6b5", fogNear: 30, fogFar: 120, card: "#fff6ea", sat: 1.08, warm: 0.03, con: 1.06, vig: 0.34 },
  dramatic: { sun: "#ffd3a0", sunI: 1.4, az: -80, el: 25, sky: "#7a5a8a", ground: "#2a1a2a", hemiI: 0.45, amb: 0.1, top: "#2a1f45", bot: "#a0607a", fog: "#4a3050", fogNear: 25, fogFar: 120, card: "#f0d4c4", sat: 1.1, warm: 0.04, con: 1.14, vig: 0.5 },
};
const mixLight = (a, b, t) => {
  const o = {};
  for (const k in a) {
    if (typeof a[k] === "number") o[k] = lerp(a[k], b[k], t);
    else o[k] = "#" + new THREE.Color(a[k]).lerp(new THREE.Color(b[k]), t).getHexString();
  }
  return o;
};

// ---------------- shaderlar ----------------
const ND_VERT = `
varying vec3 vN; varying float vZ; varying vec2 vUv;
void main(){ vUv = uv; vec3 objectNormal = normal; vec3 transformed = position;
  vec4 mv = modelViewMatrix * vec4(transformed,1.0); vN = normalize(normalMatrix*objectNormal); vZ = -mv.z; gl_Position = projectionMatrix*mv; }`;
const ND_FRAG = `
uniform float uFar; uniform sampler2D map; uniform float uCard; varying vec3 vN; varying float vZ; varying vec2 vUv;
void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n;
  if(uCard>0.5){ vec4 c = texture2D(map, vUv); if(c.a<0.5) discard; n = vec3(0.0,0.0,1.0); }
  gl_FragColor = vec4(n*0.5+0.5, clamp(vZ/uFar,0.0,1.0)); }`;
const FS_VERT = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy,0.0,1.0); }`;
const COMP_FRAG = `
uniform sampler2D tColor; uniform sampler2D tND; uniform vec2 uRes; uniform float uInk; uniform vec3 uInkCol;
uniform float uSat; uniform float uCon; uniform float uWarm; uniform float uVig; uniform float uFlash; uniform vec3 uFlashCol; uniform float uFar; uniform float uTime; uniform float uFade;
uniform sampler2D tAO; uniform sampler2D tBloom; uniform sampler2D tRays; uniform float uAO; uniform float uBloom; uniform float uRays; uniform vec3 uRayCol;
uniform float uHaze; uniform float uHazeNear; uniform float uHazeFar; uniform vec3 uHazeCol; uniform float uSplit; uniform vec3 uShT; uniform vec3 uHiT; uniform float uCA; uniform float uDbg;
varying vec2 vUv;
vec3 toSRGB(vec3 c){ c = max(c, 0.0); return mix(c*12.92, 1.055*pow(c, vec3(1.0/2.4))-0.055, step(0.0031308, c)); }
float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
void main(){
  vec3 col = texture2D(tColor, vUv).rgb;
  if(uCA > 0.0){ vec2 cd = (vUv - 0.5) * uCA / uRes * 6.0; col.r = texture2D(tColor, vUv + cd).r; col.b = texture2D(tColor, vUv - cd).b; }
  vec4 c0 = texture2D(tND, vUv); float d0 = c0.a; vec3 n0 = c0.rgb*2.0-1.0;
  float edge = 0.0; vec2 px = uInk / uRes;
  for(int i=0;i<8;i++){
    float a = float(i)*0.785398; vec2 o = vec2(cos(a), sin(a))*px;
    vec4 c1 = texture2D(tND, vUv+o); float d1 = c1.a; vec3 n1 = c1.rgb*2.0-1.0;
    float zd = (d1 - d0) * uFar; float rel = zd / max(d0*uFar, 0.5);
    float de = smoothstep(0.035, 0.09, rel);                        // yakın taraf: arkada derinlik sıçraması
    float ne = smoothstep(0.55, 0.25, dot(n0, n1)) * step(abs(rel), 0.25); // kıvrım
    edge = max(edge, max(de, ne));
  }
  float fade = 1.0 - smoothstep(140.0, 420.0, d0*uFar);
  edge *= fade * step(d0, 0.999);
  if(uAO > 0.0 && d0 < 0.999){
    vec2 t = 1.0 / uRes; float ao = 0.25*(texture2D(tAO, vUv + vec2(-t.x,-t.y)).r + texture2D(tAO, vUv + vec2(t.x,-t.y)).r + texture2D(tAO, vUv + vec2(-t.x,t.y)).r + texture2D(tAO, vUv + vec2(t.x,t.y)).r);
    col *= mix(1.0, ao, uAO);
    if(uDbg > 0.5){ gl_FragColor = vec4(vec3(ao), 1.0); return; }
  }
  col += texture2D(tBloom, vUv).rgb * uBloom;
  col += texture2D(tRays, vUv).rgb * uRays * uRayCol;
  col = toSRGB(col);
  float l = dot(col, vec3(0.299,0.587,0.114));
  col = mix(vec3(l), col, uSat);
  col = (col - 0.5) * uCon + 0.5;
  col += vec3(uWarm, uWarm*0.25, -uWarm);
  float lz = dot(col, vec3(0.299,0.587,0.114));
  col += (uShT - 0.5) * 0.22 * uSplit * (1.0 - smoothstep(0.0, 0.55, lz)) + (uHiT - 0.5) * 0.16 * uSplit * smoothstep(0.45, 1.0, lz);
  float hz = smoothstep(uHazeNear, uHazeFar, d0*uFar) * uHaze * step(d0, 0.999);
  col = mix(col, uHazeCol, hz);
  col = mix(col, uInkCol, edge*0.92);
  vec2 q = vUv - 0.5; q.x *= uRes.x/uRes.y; float v = smoothstep(0.85, 0.2, length(q)*1.25); col *= mix(1.0, v, uVig);
  col += (hash(vUv*uRes + uTime) - 0.5) * 0.025;
  col = mix(col, uFlashCol, uFlash);
  col *= uFade;
  gl_FragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}`;
const DOF_FRAG = `
uniform sampler2D tImg; uniform sampler2D tND; uniform vec2 uRes; uniform float uFocus; uniform float uAmt; uniform float uFar; uniform float uRange;
varying vec2 vUv;
float coc(float d){ float z = d*uFar; if(d>0.999) z = 400.0; return clamp(abs(z-uFocus)/max(uRange,0.01), 0.0, 1.0) * uAmt; }
void main(){
  float c0 = coc(texture2D(tND, vUv).a);
  if(uAmt < 0.5){ gl_FragColor = texture2D(tImg, vUv); return; }
  vec3 acc = texture2D(tImg, vUv).rgb; float w = 1.0;
  const int N = 40; float ga = 2.39996;
  for(int i=1;i<N;i++){
    float r = sqrt(float(i)/float(N)); float a = float(i)*ga;
    vec2 o = vec2(cos(a), sin(a)) * r * max(c0, 0.0) / uRes;
    vec2 uv = vUv + o;
    float cs = coc(texture2D(tND, uv).a);
    float ws = step(r*c0*0.9, cs + 0.5) ;
    acc += texture2D(tImg, uv).rgb * ws; w += ws;
  }
  gl_FragColor = vec4(acc / w, 1.0);
}`;
const SKY_VERT = `varying vec3 vP; void main(){ vP = position; vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.0); gl_Position = p.xyww; }`;
const SKY_FRAG = `uniform vec3 uTop; uniform vec3 uBot; varying vec3 vP; void main(){ float h = normalize(vP).y; gl_FragColor = vec4(mix(uBot, uTop, smoothstep(-0.05, 0.55, h)), 1.0); }`;

// ---------------- v2: derinlik geçişleri (AO, parlama, huzme) ----------------
const AO_FRAG = `
uniform sampler2D tND; uniform vec2 uRes; uniform vec2 uTan; uniform float uFar; uniform float uRad; uniform float uFocal;
varying vec2 vUv;
vec3 vpos(vec2 uv, float d){ float z = d*uFar; return vec3((uv*2.0-1.0)*uTan*z, -z); }
void main(){
  vec4 c0 = texture2D(tND, vUv); float d0 = c0.a;
  if(d0 > 0.999){ gl_FragColor = vec4(1.0); return; }
  vec3 n = normalize(c0.rgb*2.0-1.0); vec3 p = vpos(vUv, d0);
  float rpx = min(uRad * uFocal / max(-p.z, 0.1), 160.0);
  vec2 ip = mod(floor(gl_FragCoord.xy), 4.0); float rot = (ip.x*4.0+ip.y)*0.3927;
  float occ = 0.0; const int N = 16;
  for(int i=0;i<N;i++){
    float fi = float(i); float r = (fi+0.5)/float(N); float a = fi*2.39996 + rot;
    vec2 uv = vUv + vec2(cos(a), sin(a)) * r * rpx / uRes;
    float ds = texture2D(tND, uv).a; if(ds > 0.999) continue;
    vec3 v = vpos(uv, ds) - p; float len = length(v) + 1e-4;
    float fall = clamp(1.0 - (len*len)/(uRad*uRad*4.0), 0.0, 1.0);
    occ += max(0.0, dot(v/len, n) - 0.12) * fall;
  }
  float ao = pow(clamp(1.0 - occ/float(N)*2.6, 0.0, 1.0), 1.4);
  gl_FragColor = vec4(vec3(ao), 1.0);
}`;
const BRIGHT_FRAG = `
uniform sampler2D tColor; uniform float uThr; varying vec2 vUv;
void main(){ vec3 c = texture2D(tColor, vUv).rgb; float l = max(c.r, max(c.g, c.b)); float w = smoothstep(uThr, uThr + 0.7, l); gl_FragColor = vec4(c * w, 1.0); }`;
const BLUR_FRAG = `
uniform sampler2D tImg; uniform vec2 uDir; varying vec2 vUv;
void main(){
  vec3 a = texture2D(tImg, vUv).rgb * 0.2270270270;
  a += texture2D(tImg, vUv + uDir*1.3846153846).rgb * 0.3162162162; a += texture2D(tImg, vUv - uDir*1.3846153846).rgb * 0.3162162162;
  a += texture2D(tImg, vUv + uDir*3.2307692308).rgb * 0.0702702703; a += texture2D(tImg, vUv - uDir*3.2307692308).rgb * 0.0702702703;
  gl_FragColor = vec4(a, 1.0); }`;
const RAYS_FRAG = `
uniform sampler2D tImg; uniform sampler2D tND; uniform float uMinD; uniform float uThr; uniform vec2 uLight; uniform float uLen; varying vec2 vUv;
void main(){
  vec2 d = (vUv - uLight) * uLen / 48.0; vec2 uv = vUv; vec3 acc = vec3(0.0); float dec = 1.0;
  for(int i=0;i<48;i++){ uv -= d; vec2 cu = clamp(uv, 0.0, 1.0); vec3 c = texture2D(tImg, cu).rgb; acc += c * smoothstep(uThr, uThr + 0.35, max(c.r, max(c.g, c.b))) * step(uMinD, texture2D(tND, cu).a) * dec; dec *= 0.955; }
  gl_FragColor = vec4(acc / 18.0, 1.0); }`;

// ---------------- motor ----------------
export class Engine {
  constructor(opt = {}) {
    this.W = opt.w || 1080; this.H = opt.h || 1920; this.fps = opt.fps || 30; this.scale = opt.scale || 1;
    this.rw = Math.round(this.W * this.scale); this.rh = Math.round(this.H * this.scale);
    this.far = 600;
    const cv = document.createElement("canvas"); cv.width = this.rw; cv.height = this.rh;
    this.gl = new THREE.WebGLRenderer({ canvas: cv, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance" });
    this.gl.setPixelRatio(1); this.gl.setSize(this.rw, this.rh, false);
    this.gl.outputColorSpace = THREE.LinearSRGBColorSpace;
    this.gl.shadowMap.enabled = true; this.gl.shadowMap.type = THREE.PCFSoftShadowMap;
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(40, this.W / this.H, 0.1, this.far);
    this.THREE = THREE; this.T = T; this.INK = INK;
    // ışıklar
    this.sun = new THREE.DirectionalLight(0xffffff, 3); this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048); this.sun.shadow.bias = -0.0006; this.sun.shadow.normalBias = 0.03;
    const sc = this.sun.shadow.camera; sc.left = -18; sc.right = 18; sc.top = 18; sc.bottom = -18; sc.near = 1; sc.far = 160;
    this.scene.add(this.sun, this.sun.target);
    this.hemi = new THREE.HemisphereLight(0xffffff, 0x888888, 1); this.scene.add(this.hemi);
    this.amb = new THREE.AmbientLight(0xffffff, 0.2); this.scene.add(this.amb);
    // gökyüzü
    this.skyMat = new THREE.ShaderMaterial({ vertexShader: SKY_VERT, fragmentShader: SKY_FRAG, uniforms: { uTop: { value: new THREE.Color() }, uBot: { value: new THREE.Color() } }, side: THREE.BackSide, depthWrite: false });
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(500, 32, 16), this.skyMat); this.sky.userData.noink = true; this.sky.renderOrder = -1; this.sky.frustumCulled = false;
    this.scene.add(this.sky);
    this.scene.fog = new THREE.Fog(0xcfe2f4, 45, 190);
    // render hedefleri
    const rt = (s) => new THREE.WebGLRenderTarget(this.rw, this.rh, { type: THREE.HalfFloatType, samples: s, depthBuffer: true });
    this.rtColor = rt(4); this.rtND = rt(0); this.rtComp = rt(0);
    this.look = opt.look || "v2";
    const q4 = (k) => new THREE.WebGLRenderTarget(Math.round(this.rw / k), Math.round(this.rh / k), { type: THREE.HalfFloatType, depthBuffer: false });
    this.rtAO = new THREE.WebGLRenderTarget(this.rw, this.rh, { depthBuffer: false }); this.rtB1 = q4(4); this.rtB2 = q4(4); this.rtR = q4(4); this.rtBlack = q4(64);
    this.ndMat = new THREE.ShaderMaterial({ vertexShader: ND_VERT, fragmentShader: ND_FRAG, uniforms: { uFar: { value: this.far }, map: { value: null }, uCard: { value: 0 } }, side: THREE.DoubleSide });
    this.fsScene = new THREE.Scene(); this.fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.compMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: COMP_FRAG, uniforms: {
      tColor: { value: this.rtColor.texture }, tND: { value: this.rtND.texture }, uRes: { value: new THREE.Vector2(this.rw, this.rh) }, uInk: { value: 2.4 * this.scale * (this.H / 1920) * 1.0 },
      uInkCol: { value: new THREE.Color(0x1d1622) }, uSat: { value: 1.1 }, uCon: { value: 1.05 }, uWarm: { value: 0 }, uVig: { value: 0.3 }, uFlash: { value: 0 }, uFlashCol: { value: new THREE.Color(1, 1, 1) }, uFar: { value: this.far }, uTime: { value: 0 }, uFade: { value: 1 } } });
    this.dofMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: DOF_FRAG, uniforms: {
      tImg: { value: this.rtComp.texture }, tND: { value: this.rtND.texture }, uRes: { value: new THREE.Vector2(this.rw, this.rh) }, uFocus: { value: 5 }, uAmt: { value: 0 }, uFar: { value: this.far }, uRange: { value: 4 } } });
    this.aoMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: AO_FRAG, uniforms: { tND: { value: this.rtND.texture }, uRes: { value: new THREE.Vector2(this.rw, this.rh) }, uTan: { value: new THREE.Vector2(1, 1) }, uFar: { value: this.far }, uRad: { value: 0.55 }, uFocal: { value: 1000 } } });
    this.brightMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: BRIGHT_FRAG, uniforms: { tColor: { value: this.rtColor.texture }, uThr: { value: 1.25 } } });
    this.blurMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: BLUR_FRAG, uniforms: { tImg: { value: null }, uDir: { value: new THREE.Vector2() } } });
    this.raysMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, fragmentShader: RAYS_FRAG, uniforms: { tImg: { value: this.rtColor.texture }, tND: { value: this.rtND.texture }, uMinD: { value: 0.02 }, uThr: { value: 0.7 }, uLight: { value: new THREE.Vector2(0.5, 0.8) }, uLen: { value: 0.6 } } });
    Object.assign(this.compMat.uniforms, { tAO: { value: this.rtAO.texture }, tBloom: { value: this.rtB2.texture }, tRays: { value: this.rtR.texture }, uAO: { value: 0 }, uBloom: { value: 0 }, uRays: { value: 0 }, uRayCol: { value: new THREE.Color(1, 0.9, 0.75) },
      uHaze: { value: 0 }, uHazeNear: { value: 3 }, uHazeFar: { value: 30 }, uHazeCol: { value: new THREE.Color() }, uSplit: { value: 0 }, uShT: { value: new THREE.Color(0.32, 0.48, 0.62) }, uHiT: { value: new THREE.Color(0.66, 0.54, 0.38) }, uCA: { value: 0 }, uDbg: { value: 0 } });
    this.fsQuad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.compMat); this.fsScene.add(this.fsQuad);
    // 2D çıktı katmanı
    this.out = document.createElement("canvas"); this.out.width = this.rw; this.out.height = this.rh; this.og = this.out.getContext("2d");
    this.actors = new Map(); this.fxPool = []; this.mats = new Map();
    this.words = []; this.captions = true; this.capStyle = {};
    this.setLight("day");
  }

  // ---------- malzeme + geometri ----------
  mat(color = "#cccccc", o = {}) {
    const key = color + JSON.stringify(o, (k, v) => (v && v.uuid ? v.uuid : v));
    if (this.mats.has(key)) return this.mats.get(key);
    const m = new THREE.MeshToonMaterial({ color: new THREE.Color(color), gradientMap: this.look === "v1" ? GRAD : GRAD2, map: o.map || null, side: o.side || THREE.FrontSide, transparent: !!o.transparent, opacity: o.opacity ?? 1, emissive: new THREE.Color(o.emissive || "#000000"), emissiveIntensity: o.glow ?? 1 });
    if (o.map) m.color.set(o.tint || "#ffffff");
    this.mats.set(key, m); return m;
  }
  flat(color = "#ffffff", o = {}) { return new THREE.MeshBasicMaterial({ color: new THREE.Color(color), map: o.map || null, transparent: !!o.transparent, opacity: o.opacity ?? 1, side: o.side || THREE.FrontSide, fog: o.fog ?? true, toneMapped: false }); }
  add(mesh, parent) { mesh.castShadow = mesh.receiveShadow = true; (parent || this.scene).add(mesh); return mesh; }
  group(parent, pos = [0, 0, 0], rotY = 0) { const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rotY; (parent || this.scene).add(g); return g; }
  /** kutu: dokuyu dünyadaki boyuta göre tekrarlar (texel = metre başına tekrar) */
  box(w, h, d, mat, pos = [0, 0, 0], o = {}) {
    const geo = new THREE.BoxGeometry(w, h, d);
    if (o.texel) { const uv = geo.attributes.uv, nrm = geo.attributes.normal; for (let i = 0; i < uv.count; i++) { const ax = Math.abs(nrm.getX(i)), ay = Math.abs(nrm.getY(i)); const su = ax > 0.5 ? d : w, sv = ay > 0.5 ? d : h; uv.setXY(i, uv.getX(i) * su * o.texel, uv.getY(i) * sv * o.texel); } }
    const m = new THREE.Mesh(geo, Array.isArray(mat) ? mat : (typeof mat === "string" ? this.mat(mat) : mat));
    m.position.set(pos[0], pos[1] + (o.center ? 0 : h / 2), pos[2]); if (o.rot) m.rotation.set(...o.rot);
    if (o.noShadow) { this.add(m, o.parent); m.castShadow = false; return m; }
    return this.add(m, o.parent);
  }
  cyl(rt, rb, h, mat, pos = [0, 0, 0], o = {}) { const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, o.seg || 20), typeof mat === "string" ? this.mat(mat) : mat); m.position.set(pos[0], pos[1] + (o.center ? 0 : h / 2), pos[2]); if (o.rot) m.rotation.set(...o.rot); return this.add(m, o.parent); }
  sphere(r, mat, pos = [0, 0, 0], o = {}) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, o.seg || 24, 16), typeof mat === "string" ? this.mat(mat) : mat); m.position.set(...pos); if (o.scale) m.scale.set(...o.scale); return this.add(m, o.parent); }
  cone(r, h, mat, pos = [0, 0, 0], o = {}) { const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, o.seg || 20), typeof mat === "string" ? this.mat(mat) : mat); m.position.set(pos[0], pos[1] + h / 2, pos[2]); if (o.rot) m.rotation.set(...o.rot); return this.add(m, o.parent); }
  plane(w, h, mat, pos = [0, 0, 0], o = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), typeof mat === "string" ? this.mat(mat) : mat); m.position.set(...pos); if (o.rot) m.rotation.set(...o.rot); if (o.noink) m.userData.noink = true; this.add(m, o.parent); if (o.noShadow) m.castShadow = false; return m; }
  /** yer düzlemi: texture + metre başına tekrar */
  ground(tex, size = 200, perM = 0.25, pos = [0, 0, 0]) { const t = tex.clone(); t.needsUpdate = true; t.repeat.set(size * perM, size * perM); const m = this.plane(size, size, this.mat("#ffffff", { map: t }), pos, { rot: [-Math.PI / 2, 0, 0] }); m.castShadow = false; return m; }
  /** metinli düz yüzey (tabela, poster, gazete) — dünyada w x h metre */
  label(tex, w, h, pos, o = {}) { const m = this.plane(w, h, o.lit === false ? this.flat("#ffffff", { map: tex }) : this.mat("#ffffff", { map: tex, side: THREE.DoubleSide }), pos, o); return m; }
  cloud(x, y, z, s = 1, seed = 1) { const m = new THREE.Mesh(new THREE.PlaneGeometry(16 * s, 8 * s), this.flat("#ffffff", { map: T.cloud(seed), transparent: true, fog: false })); m.position.set(x, y, z); m.material.alphaTest = 0.5; m.userData.noink = true; m.userData.bill = true; this.scene.add(m); return m; }

  // ---------- ışık ----------
  setLight(a, b = null, t = 0) {
    const A = typeof a === "string" ? LIGHTS[a] : a, B = b ? (typeof b === "string" ? LIGHTS[b] : b) : null;
    const L = B ? mixLight(A, B, t) : A; this.L = L;
    this.sun.color.set(L.sun); this.sun.intensity = L.sunI;
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI; this.amb.intensity = L.amb;
    this.skyMat.uniforms.uTop.value.set(L.top); this.skyMat.uniforms.uBot.value.set(L.bot);
    this.scene.fog.color.set(L.fog); this.scene.fog.near = L.fogNear; this.scene.fog.far = L.fogFar;
    const u = this.compMat.uniforms; u.uSat.value = L.sat; u.uWarm.value = L.warm; u.uCon.value = L.con; u.uVig.value = L.vig;
    this.cardTint = L.card;
  }

  // ---------- karakterler (karton kart) ----------
  /** id ile karakter tanımla; spec = cast.js drawChar spec'i; h = boy (m) */
  actor(id, spec, o = {}) {
    const wide = o.wide || 1, cw = Math.round(720 * wide), ch = 1200, c = document.createElement("canvas"); c.width = cw; c.height = ch;
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const h = o.h || (spec.build === "kid" ? 1.7 : 2.2), w = h * 0.6 * wide;
    const geo = new THREE.PlaneGeometry(w, h); geo.translate(0, h * 0.475, 0);
    const mat = new THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.5, side: THREE.DoubleSide, color: new THREE.Color("#ffffff") });
    mat.userData.uL = { value: new THREE.Vector3(0, 0, 0) }; mat.userData.uLC = { value: new THREE.Color(1, 1, 1) };
    mat.onBeforeCompile = (sh) => { sh.uniforms.uL = mat.userData.uL; sh.uniforms.uLC = mat.userData.uLC;
      sh.fragmentShader = "uniform vec3 uL; uniform vec3 uLC;\n" + sh.fragmentShader.replace("#include <map_fragment>", `#include <map_fragment>
        vec2 cq = (vMapUv - vec2(0.5, 0.5)) * vec2(1.6, 1.0); float side = clamp(dot(cq, uL.xy) * 2.4, -1.0, 1.0);
        diffuseColor.rgb *= 1.0 + uL.z * side; diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * uLC * 1.25, uL.z * 1.6 * max(side, 0.0));`); };
    const mesh = new THREE.Mesh(geo, mat); mesh.castShadow = true; mesh.userData.card = true;
    mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5 });
    const blob = new THREE.Mesh(new THREE.PlaneGeometry(h * 0.54, h * 0.24), new THREE.MeshBasicMaterial({ map: T.blob(), transparent: true, depthWrite: false, fog: false })); blob.rotation.x = -Math.PI / 2; blob.userData.noink = true; blob.renderOrder = 1;
    const slices = [], th = o.thick ?? 0.11, ns = 10;
    for (let i = 1; i <= ns; i++) {  // karton kalınlığı: arkaya doğru koyulaşan kopyalar
      const sm = new THREE.Mesh(geo, new THREE.ShaderMaterial({ side: THREE.DoubleSide,
        uniforms: { map: { value: tex }, col: { value: new THREE.Color(i === ns ? "#7a6040" : i % 3 === 0 ? "#b89464" : "#cfae7a") } },
        vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }",
        fragmentShader: "uniform sampler2D map; uniform vec3 col; varying vec2 vUv; void main(){ if (texture2D(map, vUv).a < 0.5) discard; gl_FragColor = vec4(col, 1.0); }" }));
      sm.position.z = -th * i / ns; sm.userData.card = true; sm.userData.noink = true; mesh.add(sm); slices.push(sm);
    }
    this.scene.add(mesh, blob); mesh.visible = blob.visible = false;
    const a = { id, spec, c, g: c.getContext("2d"), tex, mesh, blob, h, wide, key: "", slices }; this.actors.set(id, a); return a;
  }
  _placeActor(a, s, cam) {
    const st = s.st || {}, pos = s.pos || [0, 0, 0];
    const key = JSON.stringify(st, (k, v) => (typeof v === "number" ? Math.round(v * 100) / 100 : v));
    if (key !== a.key) { a.g.clearRect(0, 0, a.c.width, a.c.height); a.g.save(); a.g.scale(a.c.height / 1000, a.c.height / 1000); a.g.translate((a.wide - 1) * 300, 0); drawChar(a.g, a.spec, st); a.g.restore(); bevel(a.g, a.c.width, a.c.height); a.tex.needsUpdate = true; a.key = key; }
    a.mesh.visible = a.blob.visible = true;
    a.mesh.position.set(pos[0], pos[1], pos[2]);
    const yaw = s.yaw ?? (Math.atan2(cam.position.x - pos[0], cam.position.z - pos[2]) + (s.turn ?? 0.28));
    a.mesh.rotation.set(0, yaw, 0); a.mesh.rotateZ(-(s.roll || 0));
    const sc = s.scale || 1; a.mesh.scale.set((s.flip ? -1 : 1) * sc, sc, sc);
    a.mesh.material.color.set(s.tint || this.cardTint);
    const uL = a.mesh.material.userData.uL.value;
    if (this.look !== "v1") {
      const K = this.key || null, sun = this.sun.position.clone().sub(this.sun.target.position).normalize();
      const L = K ? new THREE.Vector3(...K.pos).sub(new THREE.Vector3(pos[0], pos[1] + a.h * 0.6, pos[2])).normalize() : sun;
      const sx = s.flip ? -1 : 1, right = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw));
      const d2 = new THREE.Vector2(L.dot(right) * sx, L.y); if (d2.length() > 1e-3) d2.normalize();
      uL.set(d2.x, d2.y, (K ? K.amount ?? 0.3 : 0.2)); a.mesh.material.userData.uLC.value.set(K ? K.color || "#ffd9a0" : this.L.sun);
    } else uL.set(0, 0, 0);
    a.blob.position.set(pos[0], pos[1] + 0.02, pos[2]); a.blob.scale.setScalar(sc); a.blob.visible = s.blob !== false && pos[1] < 50;
  }
  _fx(i, s, cam) {
    let m = this.fxPool[i];
    if (!m) {
      const c = document.createElement("canvas"); c.width = c.height = 512;
      const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
      m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.4, side: THREE.DoubleSide, fog: false }));
      m.userData = { card: true, c, g: c.getContext("2d"), tex, key: "" }; this.scene.add(m); this.fxPool[i] = m;
    }
    const key = s.kind + (Math.round((s.t || 0) * 30)) + JSON.stringify(s.opt || {});
    if (key !== m.userData.key) { m.userData.g.clearRect(0, 0, 512, 512); drawFx(m.userData.g, s.kind, s.t || 0, s.opt || {}); m.userData.tex.needsUpdate = true; m.userData.key = key; }
    m.visible = true; m.position.set(...s.pos); const sz = s.size || 1; m.scale.set(sz, sz, sz);
    m.lookAt(cam.position); if (s.rot) m.rotateZ(s.rot);
  }

  // ---------- kamera ----------
  /** keys = [{f, pos:[x,y,z], look:[x,y,z], fov}] ; yumuşak geçiş + duruşlarda hafif süzülme */
  camAt(f, keys, o = {}) {
    let i = 0; while (i < keys.length - 1 && f > keys[i + 1].f) i++;
    const A = keys[i], B = keys[Math.min(i + 1, keys.length - 1)];
    const t = A === B ? 0 : (o.ease || smooth)((f - A.f) / Math.max(1, B.f - A.f));
    const pos = lerpV(A.pos, B.pos, t), look = lerpV(A.look, B.look, t), fov = lerp(A.fov || 40, B.fov || 40, t), roll = lerp(A.roll || 0, B.roll || 0, t);
    const cr = o.creep ?? 0.12, s = f / this.fps;
    pos[0] += nz(s * 0.6, 1) * cr; pos[1] += nz(s * 0.5, 2) * cr * 0.6; pos[2] += nz(s * 0.4, 3) * cr;
    return { pos, look, fov, roll };
  }
  shake(f, f0, amp = 0.15, dur = 8) { const t = (f - f0) / dur; if (t < 0 || t > 1) return [0, 0, 0]; const k = amp * (1 - t); return [Math.sin(f * 2.7) * k, Math.cos(f * 3.3) * k, 0]; }
  idle(f, seed = 1) { const s = f / this.fps; return { bob: 6 * Math.sin(s * 2.2 + seed), tilt: 1.5 * Math.sin(s * 1.3 + seed * 2), headTilt: 3 * Math.sin(s * 0.9 + seed * 3) }; }
  blink(f, seed = 1) { const p = 3.1 + (seed % 5) * 0.37, s = (f / this.fps + seed * 0.71) % p; return s < 0.12 ? 1 : 0; }
  /** konuşan karakter için ağız açıklığı (seslendirme kelimelerinden) */
  /** Rhubarb cues -> viseme letter at frame f (t0 = cue offset in seconds) */
  lips(f, cues, t0 = 0) { const t = f / this.fps - t0; for (const c of cues) if (t >= c.start && t < c.end) return c.value; return "X"; }
  talk(f, from = 0, to = 1e9) { const t = f / this.fps; for (const w of this.words) { if (w.s * this.fps < from || w.s * this.fps > to) continue; if (t >= w.s && t <= w.e) return 0.35 + 0.65 * Math.abs(Math.sin((t - w.s) * 22)); } return 0; }
  /** n. kelimenin başladığı kare (0'dan) */
  W(n) { const w = this.words[clamp(n, 0, this.words.length - 1)]; return w ? Math.round(w.s * this.fps) : 0; }
  /** metin geçen ilk kelimenin karesi (k. tekrar) */
  at(text, k = 0) { const q = text.toLocaleLowerCase("tr"); let n = 0; for (const w of this.words) if (w.w.toLocaleLowerCase("tr").replace(/[^\p{L}\p{N}]/gu, "").startsWith(q)) { if (n++ === k) return Math.round(w.s * this.fps); } return -1; }

  // ---------- kare ----------
  render(f, S) {
    const cam = this.camera, c = S.cam;
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); if (c.roll) cam.rotateZ(c.roll); cam.fov = c.fov || 40; cam.updateProjectionMatrix();
    if (S.light) { if (Array.isArray(S.light)) this.setLight(S.light[0], S.light[1], S.light[2]); else this.setLight(S.light); }
    // güneş + gölge kamerası aksiyona ortalı
    const L = this.L, az = (L.az * Math.PI) / 180, el = (L.el * Math.PI) / 180;
    const tgt = new THREE.Vector3(...(S.focusPt || c.look));
    this.sun.target.position.copy(tgt); this.sun.position.set(tgt.x + Math.cos(el) * Math.sin(az) * 60, tgt.y + Math.sin(el) * 60, tgt.z + Math.cos(el) * Math.cos(az) * 60);
    this.sky.position.copy(cam.position);
    this.key = S.key || null;
    // aktörler
    for (const a of this.actors.values()) a.mesh.visible = a.blob.visible = false;
    for (const s of S.actors || []) { const a = this.actors.get(s.id); if (a) this._placeActor(a, s, cam); }
    this.fxPool.forEach((m) => (m.visible = false));
    (S.fx || []).forEach((s, i) => this._fx(i, s, cam));
    this.scene.traverse((o) => { if (o.userData.bill) o.lookAt(cam.position.x, o.position.y, cam.position.z); });
    if (S.update) S.update();
    // 1) renk
    const gl = this.gl;
    gl.setRenderTarget(this.rtColor); gl.setClearColor(0x000000, 1); gl.clear(); gl.render(this.scene, cam);
    // 2) normal + derinlik
    const saved = [];
    this.scene.traverse((o) => {
      if (!o.isMesh && !o.isSprite) return;
      if (o.userData.noink || !o.visible) { if (o.visible) { saved.push([o, o.material, true]); o.visible = false; } return; }
      let m = this.ndMat;
      if (o.userData.card) { if (!o.userData.nd) { o.userData.nd = this.ndMat.clone(); o.userData.nd.uniforms.uCard.value = 1; } m = o.userData.nd; m.uniforms.map.value = o.material.map; }
      saved.push([o, o.material, false]); o.material = m;
    });
    const fog = this.scene.fog; this.scene.fog = null; const shadows = gl.shadowMap.enabled; gl.shadowMap.enabled = false;
    gl.setRenderTarget(this.rtND); gl.setClearColor(new THREE.Color(0.5, 0.5, 1.0), 1); gl.setClearAlpha(1); gl.clear(); gl.render(this.scene, cam);
    for (const [o, m, hid] of saved) { if (hid) o.visible = true; else o.material = m; }
    this.scene.fog = fog; gl.shadowMap.enabled = shadows;
    // 2b) v2 derinlik geçişleri
    const u = this.compMat.uniforms, V2 = this.look !== "v1", lk = { ao: 0.85, bloom: 0.4, haze: 0.16, split: 1, ca: 0.35, ...(this.lookOpt || {}), ...(S.look || {}) };
    const fsr = (mat, target) => { this.fsQuad.material = mat; gl.setRenderTarget(target); gl.render(this.fsScene, this.fsCam); };
    if (V2) {
      const th = Math.tan((cam.fov * Math.PI) / 360); this.aoMat.uniforms.uTan.value.set(th * cam.aspect, th); this.aoMat.uniforms.uFocal.value = this.rh / (2 * th); this.aoMat.uniforms.uRad.value = lk.aoRad ?? 0.7;
      fsr(this.aoMat, this.rtAO);
      this.brightMat.uniforms.uThr.value = lk.thr ?? 1.25; fsr(this.brightMat, this.rtB1);
      const bw = this.rtB1.width, bh = this.rtB1.height, bu = this.blurMat.uniforms;
      for (const [src, dst, dx, dy] of [[this.rtB1, this.rtB2, 1, 0], [this.rtB2, this.rtR, 0, 1], [this.rtR, this.rtB2, 2.5, 0], [this.rtB2, this.rtR, 0, 2.5]]) { bu.tImg.value = src.texture; bu.uDir.value.set(dx / bw, dy / bh); fsr(this.blurMat, dst); }
      // rtR now holds bloom; copy pointer
      [this.rtR, this.rtB2] = [this.rtB2, this.rtR];
      u.tBloom.value = this.rtB2.texture;
      if (S.rays) {
        const r = S.rays, lp = new THREE.Vector3(...r.pos).project(cam); this.raysMat.uniforms.uLight.value.set(lp.x * 0.5 + 0.5, lp.y * 0.5 + 0.5); this.raysMat.uniforms.uLen.value = r.len ?? 0.65; this.raysMat.uniforms.uMinD.value = (r.minDist ?? 8) / this.far; this.raysMat.uniforms.uThr.value = r.thr ?? 0.7;
        fsr(this.raysMat, this.rtR); u.tRays.value = this.rtR.texture; u.uRays.value = r.amount ?? 0.6; u.uRayCol.value.set(r.color || "#ffe6bf");
      } else u.uRays.value = 0;
      u.uAO.value = lk.ao; u.uBloom.value = lk.bloom; u.uHaze.value = lk.haze; u.uSplit.value = lk.split; u.uCA.value = lk.ca; u.uDbg.value = lk.dbg ? 1 : 0;
      u.uHazeNear.value = lk.hazeNear ?? 2.5; u.uHazeFar.value = lk.hazeFar ?? 40; u.uHazeCol.value.set(lk.hazeCol || this.L.fog);
    } else { u.uAO.value = u.uBloom.value = u.uRays.value = u.uHaze.value = u.uSplit.value = u.uCA.value = 0; }
    // 3) mürekkep + renk u.uFlash.value = S.flash || 0; u.uFlashCol.value.set(S.flashCol || "#ffffff"); u.uTime.value = f * 0.37; u.uFade.value = S.fade ?? 1;
    if (S.grade) for (const k in S.grade) if (u[k]) u[k].value = S.grade[k];
    this.fsQuad.material = this.compMat; gl.setRenderTarget(this.rtComp); gl.render(this.fsScene, this.fsCam);
    // 4) alan derinliği
    const dof = S.dof || {}, du = this.dofMat.uniforms;
    let focus = dof.focus ?? 6; if (Array.isArray(focus)) focus = cam.position.distanceTo(new THREE.Vector3(...focus));
    du.uFocus.value = focus; du.uAmt.value = (dof.amount ?? 0) * this.scale * (this.H / 1920); du.uRange.value = dof.range ?? Math.max(1.5, focus * 0.35);
    this.fsQuad.material = this.dofMat; gl.setRenderTarget(null); gl.render(this.fsScene, this.fsCam);
    // 5) 2D katman
    const g = this.og; g.drawImage(gl.domElement, 0, 0);
    if (V2 && S.motes) this._motes(f, S.motes, cam, focus, du.uRange.value, du.uAmt.value);
    if (S.overlay) S.overlay(g, this.rw, this.rh, this.scale);
    if (this.captions && S.caption !== false) this._caption(f, g);
    return this.out;
  }
  /** toz zerreleri: odak dışındakiler büyük ve yumuşak (bokeh), derinlik hissi verir */
  _motes(f, m, cam, focus, range, amt) {
    const g = this.og, n = m.count ?? 70, c = new THREE.Vector3(...(m.center || [0, 1.5, 0])), sz = m.size || [6, 2.5, 6], t = f / this.fps;
    const col = new THREE.Color(m.color || "#ffe9c4"), rgb = `${Math.round(col.r * 255)},${Math.round(col.g * 255)},${Math.round(col.b * 255)}`;
    const th = Math.tan((cam.fov * Math.PI) / 360), focal = this.rh / (2 * th), v = new THREE.Vector3();
    g.save(); g.globalCompositeOperation = "lighter";
    for (let i = 0; i < n; i++) {
      const h1 = Math.sin(i * 127.1) * 43758.5453 % 1, h2 = Math.sin(i * 311.7) * 24634.6345 % 1, h3 = Math.sin(i * 74.7) * 9631.123 % 1;
      const fx = Math.abs(h1), fy = Math.abs(h2), fz = Math.abs(h3);
      v.set(c.x + (fx - 0.5) * sz[0] + Math.sin(t * 0.31 + i) * 0.25, c.y + (fy - 0.5) * sz[1] + ((t * 0.05 + fy) % 1) * 0.3, c.z + (fz - 0.5) * sz[2] + Math.cos(t * 0.27 + i * 1.7) * 0.25);
      const d = v.distanceTo(cam.position); const p = v.clone().project(cam); if (p.z > 1 || Math.abs(p.x) > 1.1 || Math.abs(p.y) > 1.1) continue;
      const x = (p.x * 0.5 + 0.5) * this.rw, y = (0.5 - p.y * 0.5) * this.rh;
      const r0 = Math.max(1.2, ((m.r ?? 0.012) * focal) / d), coc = Math.min(60, (Math.abs(d - focus) / Math.max(range, 0.01)) * Math.max(amt, 4) * 1.5), R = r0 + coc;
      const a = (m.alpha ?? 0.55) * Math.min(1, (r0 * r0) / (R * R) * 3 + 0.08) * (0.6 + 0.4 * Math.sin(t * 1.3 + i * 2.1));
      const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, `rgba(${rgb},${a})`); gr.addColorStop(coc > 3 ? 0.75 : 0.35, `rgba(${rgb},${a * 0.8})`); gr.addColorStop(1, `rgba(${rgb},0)`);
      g.fillStyle = gr; g.beginPath(); g.arc(x, y, R, 0, Math.PI * 2); g.fill();
    }
    g.restore();
  }
  _caption(f, g) {
    const t = f / this.fps; let w = null;
    for (let i = 0; i < this.words.length; i++) { const x = this.words[i], nx = this.words[i + 1]; const end = nx ? Math.min(nx.s, x.e + 0.35) : x.e + 0.4; if (t >= x.s && t < end) { w = x; break; } }
    if (!w) return;
    const st = { size: 88, y: 0.655, fill: "#ffffff", stroke: INK, ...this.capStyle };
    const k = Math.min(this.rw, this.rh) / 1080, age = t - w.s, pop = 1 + 0.18 * Math.exp(-age * 18) * Math.cos(age * 30);
    const txt = w.w.replace(/^[^\p{L}\p{N}]+|[,;:]+$/gu, "");
    g.save(); g.translate(this.rw / 2, this.rh * st.y); g.scale(pop, pop);
    g.font = `900 ${st.size * k}px CizgiFont, Nunito, Arial, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
    g.lineJoin = "round"; g.lineWidth = 16 * k; g.strokeStyle = st.stroke; g.strokeText(txt, 0, 0);
    g.fillStyle = st.fill; g.fillText(txt, 0, 0); g.restore();
  }
}
