// Winner Stays On · object cards (billboard canvas planes, ink drawn into the canvas)
const INK = "#1a1418";
function rr(g, x, y, w, h, r, fill, lw = 8) { g.beginPath(); g.roundRect(x, y, w, h, r); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } }
function poly(g, pts, fill, lw = 8) { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.lineJoin = "round"; g.stroke(); } }
function line(g, pts, w, col = INK) { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.lineWidth = w; g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "round"; g.stroke(); }
function limb(g, pts, w, col) { line(g, pts, w + 12, INK); line(g, pts, w, col); }
function ell(g, x, y, rx, ry, fill, lw = 8) { g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 6.2832); if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = INK; g.stroke(); } }

export const DRAW = {
  vickers: (g, W, H, s) => { // water-cooled MG on tripod, side view, muzzle right
    limb(g, [[W * 0.42, H * 0.55], [W * 0.18, H * 0.97]], 14, "#4a4d55"); limb(g, [[W * 0.46, H * 0.55], [W * 0.62, H * 0.97]], 14, "#4a4d55"); limb(g, [[W * 0.44, H * 0.55], [W * 0.44, H * 0.97]], 14, "#3a3d45");
    rr(g, W * 0.2, H * 0.38, W * 0.32, H * 0.16, 14, "#5a5d66"); rr(g, W * 0.5, H * 0.4, W * 0.36, H * 0.12, 30, "#7a7f88"); // receiver + water jacket
    for (let i = 0; i < 5; i++) line(g, [[W * (0.54 + i * 0.065), H * 0.41], [W * (0.54 + i * 0.065), H * 0.51]], 4, "#5a5d66");
    rr(g, W * 0.86, H * 0.43, W * 0.08, H * 0.06, 6, "#3a3d45"); limb(g, [[W * 0.2, H * 0.46], [W * 0.1, H * 0.5]], 10, "#3a3d45");
    rr(g, W * 0.24, H * 0.22, W * 0.12, H * 0.14, 6, "#6b5a32"); // ammo box
    limb(g, [[W * 0.62, H * 0.52], [W * 0.66, H * 0.62], [W * 0.78, H * 0.66]], 6, "#3a3d45"); rr(g, W * 0.76, H * 0.62, W * 0.12, H * 0.14, 10, "#8f9aa3"); // hose + water can
    if (s.flash) poly(g, [[W * 0.94, H * 0.46], [W * 0.99, H * 0.36], [W * 0.97, H * 0.45], [W * 1.0, H * 0.46], [W * 0.97, H * 0.48], [W * 0.99, H * 0.57]], "#ffd34d", 4);
  },
  drone: (g, W, H, s) => { // FPV quadcopter front-ish view, one lens eye
    const cx = W / 2, cy = H * 0.5, sp = s.spin || 0;
    for (const sd of [-1, 1]) { limb(g, [[cx, cy], [cx + sd * W * 0.36, cy - H * 0.12]], 14, "#1f1d24"); ell(g, cx + sd * W * 0.36, cy - H * 0.16, W * 0.12, H * 0.035, "rgba(220,220,230,0.55)", 4); line(g, [[cx + sd * W * 0.36 - Math.cos(sp) * W * 0.11, cy - H * 0.16], [cx + sd * W * 0.36 + Math.cos(sp) * W * 0.11, cy - H * 0.16]], 6, "#1f1d24"); }
    rr(g, cx - W * 0.17, cy - H * 0.14, W * 0.34, H * 0.26, 26, "#e07a2a"); rr(g, cx - W * 0.12, cy + H * 0.1, W * 0.24, H * 0.1, 10, "#1f1d24");
    ell(g, cx, cy - H * 0.02, W * 0.075, W * 0.075, "#1f1d24"); ell(g, cx, cy - H * 0.02, W * 0.045, W * 0.045, "#7cc4ff", 0); ell(g, cx - W * 0.015, cy - H * 0.04, W * 0.012, W * 0.012, "#ffffff", 0);
    line(g, [[cx + W * 0.12, cy - H * 0.12], [cx + W * 0.2, cy - H * 0.32]], 5, "#1f1d24"); ell(g, cx + W * 0.2, cy - H * 0.33, 8, 8, s.led ? "#ff4040" : "#5a1a1a", 4);
  },
  wagon: (g, W, H) => { // wagon barricade with chain (Chaldiran)
    rr(g, W * 0.05, H * 0.35, W * 0.9, H * 0.32, 10, "#8a5a32"); for (let i = 1; i < 6; i++) line(g, [[W * (0.05 + i * 0.15), H * 0.36], [W * (0.05 + i * 0.15), H * 0.66]], 5, "#6b4428");
    for (const x of [0.22, 0.78]) { ell(g, W * x, H * 0.78, H * 0.17, H * 0.17, "#6b4428"); ell(g, W * x, H * 0.78, H * 0.04, H * 0.04, "#3a2a1a"); for (let a = 0; a < 6; a++) line(g, [[W * x, H * 0.78], [W * x + Math.cos(a) * H * 0.15, H * 0.78 + Math.sin(a) * H * 0.15]], 4, "#3a2a1a"); }
    for (let i = 0; i < 9; i++) ell(g, W * (0.02 + i * 0.03), H * (0.5 + 0.04 * Math.sin(i)), 9, 6, null, 5);
  },
  fence: (g, W, H) => { for (let i = 0; i < 7; i++) { const x = W * (0.06 + i * 0.145); poly(g, [[x - 18, H * 0.98], [x - 18, H * 0.2], [x, H * 0.06], [x + 18, H * 0.2], [x + 18, H * 0.98]], "#9a7a52"); } rr(g, W * 0.02, H * 0.42, W * 0.96, H * 0.06, 6, "#7a5a3a"); rr(g, W * 0.02, H * 0.72, W * 0.96, H * 0.06, 6, "#7a5a3a"); },
  sandbags: (g, W, H) => { for (let r = 0; r < 3; r++) for (let i = 0; i < 6 - (r % 2); i++) rr(g, W * (0.02 + i * 0.16 + (r % 2) * 0.08), H * (0.66 - r * 0.28), W * 0.16, H * 0.3, 30, r % 2 ? "#b8a47a" : "#a8946a", 7); },
  crate: (g, W, H, s) => { rr(g, W * 0.06, H * 0.2, W * 0.88, H * 0.76, 8, "#9a7a4a"); line(g, [[W * 0.06, H * 0.2], [W * 0.94, H * 0.96]], 8, "#6b4428"); line(g, [[W * 0.94, H * 0.2], [W * 0.06, H * 0.96]], 8, "#6b4428"); if (s.text) { g.fillStyle = INK; g.font = `900 ${H * 0.16}px CizgiFont, sans-serif`; g.textAlign = "center"; g.fillText(s.text, W / 2, H * 0.16); } },
  chair: (g, W, H) => { rr(g, W * 0.15, H * 0.5, W * 0.7, H * 0.1, 8, "#3a3d45"); limb(g, [[W * 0.5, H * 0.6], [W * 0.5, H * 0.85]], 12, "#3a3d45"); limb(g, [[W * 0.25, H * 0.95], [W * 0.75, H * 0.95]], 10, "#3a3d45"); rr(g, W * 0.15, H * 0.1, W * 0.12, H * 0.42, 8, "#3a3d45"); },
  camel: (g, W, H) => { const c = "#c89a5a"; for (const x of [0.3, 0.42, 0.62, 0.74]) limb(g, [[W * x, H * 0.55], [W * x, H * 0.96]], 16, c); ell(g, W * 0.52, H * 0.5, W * 0.3, H * 0.15, c); ell(g, W * 0.46, H * 0.36, W * 0.1, H * 0.1, c);
    limb(g, [[W * 0.78, H * 0.48], [W * 0.88, H * 0.22]], 26, c); ell(g, W * 0.92, H * 0.2, W * 0.07, H * 0.045, c); rr(g, W * 0.3, H * 0.4, W * 0.14, H * 0.16, 6, "#8a5a32"); for (let i = 0; i < 4; i++) line(g, [[W * (0.32 + i * 0.03), H * 0.4], [W * (0.33 + i * 0.03), H * 0.26]], 5, "#d8c49a"); },
  stonewall: (g, W, H) => { for (let r = 0; r < 4; r++) for (let i = 0; i < 8; i++) rr(g, W * (i * 0.125 + (r % 2) * 0.06 - 0.03), H * (0.75 - r * 0.24), W * 0.12, H * 0.24, 10, ["#9a9488", "#8a8478", "#a8a294"][(i + r) % 3], 6); },
};

/** card(E, kind, w, h): billboard (or fixed yaw) canvas plane anchored at its bottom centre */
export function card(E, kind, w, h, o = {}) {
  const px = o.px || 512, cw = Math.round(px * (w / h)), c = document.createElement("canvas"); c.width = cw; c.height = px;
  const tex = new E.THREE.CanvasTexture(c); tex.colorSpace = E.THREE.SRGBColorSpace; tex.anisotropy = 8;
  const geo = new E.THREE.PlaneGeometry(w, h); geo.translate(0, h / 2, 0);
  const mat = new E.THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.5, side: E.THREE.DoubleSide, toneMapped: false });
  const m = new E.THREE.Mesh(geo, mat); m.userData.noink = true; m.castShadow = true;
  m.customDepthMaterial = new E.THREE.MeshDepthMaterial({ depthPacking: E.THREE.RGBADepthPacking, map: tex, alphaTest: 0.5 });
  if (o.bill !== false) m.userData.bill = true;
  E.scene.add(m);
  const api = { mesh: m, key: null, set(state = {}, pos, yaw) { const k = JSON.stringify(state); if (k !== api.key) { const g = c.getContext("2d"); g.clearRect(0, 0, cw, px); DRAW[kind](g, cw, px, state); tex.needsUpdate = true; api.key = k; }
    m.visible = true; if (pos) m.position.set(...pos); if (yaw !== undefined) m.rotation.y = yaw; if (o.flip) m.scale.x = -1; return api; }, hide() { m.visible = false; } };
  api.set({}); m.visible = false; return api;
}
