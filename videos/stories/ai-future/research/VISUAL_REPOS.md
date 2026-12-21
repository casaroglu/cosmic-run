# Free repos and assets for a richer cizgi look (research 2026-12-21)

Research only. Nothing was cloned, installed or downloaded. Sources: GitHub API (`gh api` for licence, LICENSE file text,
README, package.json, last push), Hugging Face model API (weight licence tags), and the web pages linked in each row.

**Baseline.** Engine read at 21:55 today: `~/cizgi/ai-future-lab/engine/engine.js`, 461 lines, "v2" look, being edited live.
It already has:
- passes: 4x MSAA colour pass; normal+linear-depth (ND) pass; ink from depth and normal jumps; DOF (40 taps)
- "v2" depth passes: 16-tap SSAO with a 4-tap blur; bright-pass bloom; 48-step screen-space light rays; distance haze; scene fog
- colour: split-toning, saturation, contrast, warmth, chromatic aberration, vignette, hash grain
- cards: shadows from the card alpha (`customDepthMaterial`), PCFSoft shadow maps, blob shadows, 10 cardboard slices + bevel,
  per-card key light
So this file proposes upgrades to those, not duplicates.

**Legend.**
- Licence: ✔ = the repo's LICENSE (GitHub's licence detection or the text read), the README licence section, the site's licence page, or the official model card's licence field. (s) = only a third-party source (search snippet, forum). ⚠ = sources conflict. ✗ = not usable for monetised video.
- Items marked "unverified" came from memory and were not checked today.
- Effort: L ≈ under 3 h, M ≈ half a day to a day, H = more than that.
- Cost: an estimate, not measured. Given in full-screen passes and texture taps per pixel, next to the existing 40-tap DOF pass.

## 1. Post-processing for depth

| Item | Licence | What it adds | Effort | Cost (est.) | Risks / notes |
|---|---|---|---|---|---|
| three.js r160 `GTAOPass` + `GTAOShader` + `PoissonDenoiseShader` — github.com/mrdoob/three.js/tree/r160/examples/jsm | MIT ✔ | Horizon-based AO with a depth-aware denoise; replaces our noisy 16-tap AO + box blur. Darker creases, under-table contact. | L–M | 1 AO pass + 1 denoise pass, each roughly the DOF pass | The shaders are plain GLSL strings. Feed them our `tND` (view normal + linear depth) and rewrite `getViewPosition`. Don't use the pass's own MeshNormalMaterial: it ignores card alpha, so cards would get rectangular AO halos |
| N8AO — github.com/N8python/n8ao (v2.1.2, pushed 2026-12-17) | CC0 ✔ | The best-looking open AO; supports alpha clipping; quality presets from 8 to 64 samples; optional colour AO | M | Medium preset: 16 AO + 8 denoise samples | `dist/N8AO.js` imports `postprocessing` and `three/examples/jsm/postprocessing/Pass.js`, so the importmap needs a stub plus a vendored r160 Pass.js. It replaces RenderPass, so our colour-RT flow changes. Its `frame` uniform stays 0 while `accumulate` is off (keep it off). A `time` uniform also exists and I did not trace its use, so render one frame twice and diff before adopting |
| pmndrs/postprocessing — github.com/pmndrs/postprocessing | Zlib ✔ | More than 30 effects: SSAO, GodRays, LUT3D, TiltShift, Bloom, SMAA, Noise, Vignette | L (copy one shader) / M (whole lib) | per effect | v6.39 needs three ≥0.168; v6.34–6.36 accept r160. The `.frag` files use a `mainImage(inputColor, uv, out outputColor)` wrapper, so they need a few lines of adapter. Zlib: mark changed files |
| three.js contact shadows (`webgl_shadow_contact.html`, r160) | MIT ✔ | Soft, grounded shadow pools under props and cards, the "miniature on a table" cue | L–M | 1 small extra render (512²) + 2 blur passes | Frame-pure. Better than the blob for odd shapes. Its depth override ignores card alpha, so cards would come out as rectangles: hide cards in that pass and keep their blobs |
| three.js PCSS (`webgl_shadowmap_pcss.html`, r160); `VSMShadowMap` is in core | MIT ✔ | Shadows that are sharp at the feet and soft further away, a strong diorama cue | L | Blocker search + filter, about 2×16–32 shadow taps per lit pixel | I confirmed the example exists but did not open it. From memory (unverified), it patches `ShaderChunk.shadowmap_pars_fragment`. The engine uses `PCFSoftShadowMap`, so check which shadow-type branch it replaces. Copy the r160 file, not a newer one |
| Bloom upgrade: three.js `UnrealBloomPass` (r160) | MIT ✔ | Mip-chain bloom: wider, softer glow than our single blur | L | 5 mip levels of blur ≈ 1–2× DOF | Imports CopyShader, LuminosityHighPassShader and Pass, so vendor 4 files |
| Light-ray upgrade: three-good-godrays — github.com/Ameobea/three-good-godrays | Zlib ✔ | Shafts occluded by the real shadow map (ours are screen-space, so they vanish when the light is off-screen) | M | Raymarch per pixel (heavier than DOF) | Needs pmndrs postprocessing ^6.33.4, and three <0.188 |
| Height / ground fog — github.com/simondevyoutube/ThreeJS_Tutorial_Fog | MIT ✔ (2021, stale) | Low mist pooled in valleys and streets: layered depth that distance haze can't give | L | About 0 (a few ALU ops in comp) | Or about 10 own lines: world-y from `tND` + inverse view matrix, `exp(-y·k)` |
| LUT grading: three.js `LUTPass` + `LUTCubeLoader` (r160) | MIT ✔ (code) | One grade per series or episode, a filmic, unified palette | L | 1 3D-texture lookup | The `.CUBE` files in `examples/luts` are © RocketStock and other third parties, so don't ship them. Make our own: identity LUT → grade in DaVinci Resolve (free) or GIMP → `.cube` |
| Film grain — github.com/mattdesl/glsl-film-grain; noise — github.com/stegu/webgl-noise | MIT ✔ both | Organic grain instead of hash noise; noise for paper, fog and hatching | L | 1 noise eval | Seed it from the frame number, not wall-clock time |
| Tilt-shift: three.js `Horizontal/VerticalTiltShiftShader` | MIT ✔ | The miniature look | L | 0 if we reuse our DOF: CoC from screen-y instead of depth | Simplest: a `dof.mode:"tilt"` preset in our own DOF_FRAG |
| In-frame AA: three.js `SSAARenderPass` (r160), or render at `scale` 1.5–2 and downscale | MIT ✔ | Clean ink lines (the ND/ink pass has no MSAA, colour has 4×) | L | 2.25–4× pixels, or N jittered renders | Frame-pure. Check that the capture uses `rw/rh` |
| Sub-frame motion blur (own code) | n/a | Smooth fast moves and whip pans | L–M | N× the whole frame | Average renders at f + k/N inside one frame. Needs story functions that accept a fractional f, and the card canvas redraw key must include the sub-step |
| realism-effects — github.com/0beqz/realism-effects | MIT ✔ | SSGI, TRAA, motion blur | — | — | Skip: last push 2024-02, and it relies on temporal reprojection across frames |

**Copy as plain GLSL (no bundler):**
- the three r160 shader files (`GTAOShader`, `PoissonDenoiseShader`, tilt-shift, `SobelOperatorShader`, `VignetteShader`, `FilmShader`)
- pmndrs `.frag` files, with a `mainImage` adapter
- glsl-film-grain and webgl-noise
- the Unity Kuwahara/DoG shaders, after an HLSL→GLSL port

**Need vendored modules or importmap entries:** N8AO, `UnrealBloomPass`, `LUTPass` (+ `ShaderPass`), three-good-godrays (+ pmndrs postprocessing), `SSAARenderPass`.

## 2. Stylised / NPR, "paper cut-out diorama"

| Item | Licence | What it adds | Effort | Cost (est.) | Risks / notes |
|---|---|---|---|---|---|
| Surface-ID outlines — github.com/OmarShehata/webgl-outlines (`threejs-outlines-minimal/CustomOutlinePass.js`) | MIT ✔ (last push 2022) | Ink where two cards or props overlap at similar depth. Our ND pass writes every card normal as (0,0,1), so card-on-card edges get no line today | L–M | +1 ID render (or MRT) + 8 taps | Give each mesh/card an ID uniform. Sobel on depth + normal + ID |
| Hatching in shadow — github.com/spite/sketch (code); glsl-crosshatch-filter (npm) | MIT ✔ (code) / MIT (s) | Pen hatching in dark and AO areas: an illustrated look | L–M | A few taps | spite/sketch's paper textures come from maxpacks.com and are not covered by MIT, so don't copy them |
| Kuwahara / painterly — github.com/GarrettGunnell/Post-Processing (Basic, Generalized and Anisotropic Kuwahara; Extended DoG; Halftone) | MIT ✔ (Unity HLSL) | A painted gouache backdrop | M (port HLSL to GLSL) | Anisotropic: structure tensor + blur + 8-sector filter, roughly 3–4× DOF | Kuwahara "swims" on moving shots, so use it on backdrops/sky only |
| Maxime Heckel, "On Crafting Painterly Shaders" / "Moebius-style post-processing" (blog.maximeheckel.com) | Blog code MIT ✔, article content CC BY-NC 4.0 ✔ | The best explanation of Kuwahara and Moebius lines | — | — | Read for ideas only. Don't paste the article snippets |
| Paper and cardboard textures — ambientCG Paper001–006, Cardboard001–004 | CC0 ✔ | Paper fibre multiplied in screen space ("printed") or in card UV space ("real cardboard"); cardboard on the slice edges | L | 1 tap | Low-amplitude multiply (5–12%) so it doesn't read as dirt |
| Rim light (own code) | n/a | Separates cards and props from the backdrop | L | About 0 | Props: fresnel via `onBeforeCompile`. Cards: a light rim from the depth edge in comp. The card key light (`uL`) already exists |
| True card edge: `ExtrudeGeometry` from the card's alpha contour (three core) | MIT ✔ | A real lit edge instead of 10 flat slices; edges catch the sun | M | More triangles only | Write marching squares ourselves; if you use a tracing library, check its licence first. The contour changes per pose, so cache it per pose key |
| lygia — github.com/patriciogonzalezvivo/lygia | Prosperity 3.0 ✔ = non-commercial + 30-day commercial trial; Patron licence via GitHub Sponsors | Huge GLSL library | — | — | ✗ unless paid: lowest patron tier is $8/month; a one-time per-version licence starts at $600. Use the MIT originals instead (stegu noise, Acerola) |
| craftzdog/ghibli-style-shader | No licence ✗ | Ghibli toon example | — | — | Look only |
| github.com/abhishekmill/R3FSketchMaterial | MIT ✔ | Ballpoint sketch material | M | — | React Three Fiber; use as an idea source |
| github.com/badbadbadbadbad/shader-playground | AGPL-3.0 ✔ | Kuwahara demos | — | — | ✗ Avoid copying |

## 3. Free asset libraries and glTF loading

| Item | Licence | What it adds | Effort | Risks / notes |
|---|---|---|---|---|
| Kenney — kenney.nl/assets | CC0 (s): kenney.nl/support returned 403 to my fetch. Search snippet + godot forum + pack pages say CC0 | Low-poly props, buildings, vehicles (formats per pack, unverified) | L per pack | Re-read the `License.txt` inside each pack. Asset Forge output has its own licence |
| Quaternius — quaternius.com | CC0 or QAL ✔ (license page). QAL allows commercial use in "film, video", no credit; forbids reselling the assets | Stylised nature, animals, characters, city kits | L | FAQ lists FBX/.blend (convert to GLB in Blender). Check which licence each kit has |
| KayKit (Kay Lousberg) — kaylousberg.itch.io | CC0 ✔ (Medieval Hexagon pack page) | Cute low-poly sets with a matching palette (GLTF/FBX/OBJ) | L | The free tier is a subset; the paid "Extra" tier is $4.99+ |
| Poly Pizza — poly.pizza | Per model: CC-BY (Google Poly archive) or CC0 (s). Press page: "creative commons and public domain models"; no primary licence page read | 10,800+ low-poly models, GLB, has an API | L | Check each model page and log a credit line for every CC-BY model |
| Poly Haven — polyhaven.com | CC0 ✔ | HDRIs, PBR textures, models | L | With `MeshToonMaterial`, HDRI lighting adds little. Use HDRIs as painted sky backdrops, textures as detail maps |
| ambientCG — ambientcg.com | CC0 ✔ | Paper, cardboard, wood, fabric, ground materials | L | — |
| GLTFLoader without a bundler (three r160) | MIT ✔ | Loads all of the above | L | ✔ `GLTFLoader.js` imports only `three` and `../utils/BufferGeometryUtils.js`. Vendor both as `vendor/addons/loaders/` and `vendor/addons/utils/`; our importmap already maps `three`. `RGBELoader.js` imports only `three`. Avoid Draco/Meshopt files (they need decoders + wasm) |

Integration risks for glTF in cizgi:
1. `ND_VERT` has no skinning or morph targets. Rigged characters would draw ink at bind pose; static props are fine.
2. Swap glTF PBR materials to our toon material (keep `map`).
3. Await all loads before `window.ready = true`.
4. Normalise scale per pack (fit the bounding box to a target height).

## 4. 2.5D depth for photo backdrops

Weight licences (HF API tag + README):

| Model | Code | Weights | Verdict |
|---|---|---|---|
| Depth-Anything-V2 — github.com/DepthAnything/Depth-Anything-V2 | Apache-2.0 ✔ | Small Apache ✔; Base/Large CC-BY-NC-4.0 ✔ | Small only |
| Depth Anything 3 — github.com/ByteDance-Seed/Depth-Anything-3 | Apache-2.0 ✔ | DA3-SMALL, DA3-BASE, **DA3MONO-LARGE**, DA3METRIC-LARGE Apache ✔; DA3-LARGE/GIANT/NESTED CC-BY-NC ✔ | **Best safe pick: DA3MONO-LARGE** (0.35B, predicts depth directly, has a sky mask). Mac support not checked; if it fails, use DA-V2-Small via transformers.js |
| Video-Depth-Anything — github.com/DepthAnything/Video-Depth-Anything | Apache-2.0 ✔ | Small Apache ✔; Base/Large CC-BY-NC ✔ | Small, for temporally stable depth on PD film clips |
| Depth Pro (Apple) — github.com/apple-aiml-research/ml-depth-pro | Apple sample-code licence ✔ (only the first 22 lines read) | README: "same LICENSE"; HF tag `apple-amlr` (research only) ⚠ | Avoid |
| Marigold — github.com/prs-eth/Marigold | Apache-2.0 ✔ | README: RAIL++-M (commercial OK with use restrictions; LICENSE-MODEL not read) ⚠. HF: v1-0 apache, v1-1 openrail++ | Possible, but diffusion-based and slow on a Mac |
| DepthCrafter — github.com/Tencent/DepthCrafter | Custom ✔ | "academic, research and education purposes" only ✔ | ✗ |
| MoGe — github.com/microsoft/MoGe | MIT ✔ | README: all weights CC BY-NC-SA 4.0 ✔; HF tag for v1 says MIT ⚠ | ✗ (treat as NC) |
| MiDaS v3.1 — github.com/isl-org/MiDaS | MIT ✔ | MIT (repo); DPT-hybrid on HF Apache ✔ | Safe but older; repo archived |
| Distill-Any-Depth — github.com/Westlake-AGI-Lab/Distill-Any-Depth | MIT ✔ | HF Large tag MIT (s) | Possible; check whether it was distilled from NC teachers |
| In-browser: transformers.js — github.com/huggingface/transformers.js + `onnx-community/depth-anything-v2-small` | Apache-2.0 ✔ | Apache-2.0 ✔ (HF tag) | No-Python route: bake the depth PNG once in Chromium |

Ways to use the depth (all frame-pure):
- **Displaced backdrop:** a PlaneGeometry with about 512×288 segments, vertices pushed by the depth map (three core).
  - Gives real parallax for small dollies only (untested how much travel before stretching shows).
  - Effort L. Cost: one mesh.
- **Layered cut-out diorama** (best fit for our cardboard look): split the photo into 3–5 depth bands, refine the masks, fill the holes behind, and put each band in the world as a card with our slices and bevel.
  - Masks:
    - SAM 2 (github.com/facebookresearch/sam2): Apache code ✔ + `sam2.1-hiera-large` weights Apache ✔
    - rembg (github.com/danielgatis/rembg): MIT ✔ for the code only; weights depend on the model chosen, not checked
    - BiRefNet (huggingface.co/ZhengPeng7/BiRefNet): MIT ✔ on the model card
  - Hole fill:
    - LaMa (github.com/advimman/lama): code Apache ✔; big-lama weights on a Google Drive/HF mirror, no separate weight licence found
    - IOPaint (github.com/Sanster/IOPaint): Apache ✔, archived 2025-04
    - OpenCV Telea inpaint, for thin rims
  - Effort M. Cost: 3–5 cards.
  - Avoid `briaai/RMBG-2.0` (CC BY-NC ✔).
- **Not safe:**
  - vt-vl-lab/3d-photo-inpainting: MIT code ✔, but built on EdgeConnect, which is CC BY-NC 4.0 ✔.
  - sniklaus/3d-ken-burns (Adobe): CC BY-NC-SA ✔.
  - provos/parallax-maker: AGPL-3.0 ✔ (tool only; still flag).
- **Gaussian splats:**
  - Viewers:
    - mkkellogg/GaussianSplats3D: MIT ✔, three ≥0.160 so r160 works, but its README says it is "no longer in active development".
    - sparkjsdev/spark: MIT ✔, v2.4.0, active, but its peer dependency is three ≥0.180, so it means an r160→r180 engine upgrade.
  - Single image → splat: no commercial-safe route verified.
    - Apple SHARP (github.com/apple-aiml-research/ml-sharp): `LICENSE_MODEL` is research-only ✔.
    - DA3's Gaussian head exists only in the NC Giant/Nested models ✔.
    - TRELLIS (github.com/microsoft/TRELLIS): MIT code and weights ✔. But it is Linux + CUDA only, object-level, and its README lists submodules under other licences, one derived from the Inria rasteriser ⚠ (that line was cut off, not fully read).
  - TripoSR (github.com/VAST-AI-Research/TripoSR): MIT code + weights ✔. Turns one photo of an object into a mesh (about 6 GB VRAM by default). Possible for props; Mac speed not checked.
  - Our own phone captures → splat:
    - Brush (github.com/ArthurBrussee/brush): Apache ✔; Mac support unverified
    - gsplat (github.com/nerfstudio-project/gsplat): Apache ✔, CUDA
    - OpenSplat (github.com/WebODM/OpenSplat): AGPL ⚠

## 5. Other free tools

I found no evidence on what indie YouTube animators "widely use". These are free options only.

| Tool | Licence | Fit for us |
|---|---|---|
| Remotion + `@remotion/three` — github.com/remotion-dev/remotion | Remotion licence ✔: free, including commercial, for individuals and companies ≤3 employees | Adds a React timeline/Studio. Our engine is already frame-pure, so low value for a big rewrite |
| Theatre.js — github.com/theatre-js/theatre | core Apache-2.0 ✔, studio AGPL-3.0 ✔ (editor only, not shipped) | Visual camera-path editing → export JSON → sample by frame. Last commit 2024-04 (dormant). M effort |
| Motion Canvas — github.com/motion-canvas/motion-canvas | MIT ✔ | 2D only; not for the 3D look |
| Blender (EEVEE + Grease Pencil) — blender.org | GPL program; renders are ours | Already used by hs-motion. Diorama tricks: Images-as-Planes + Solidify = card thickness, EEVEE soft shadows/AO. A separate pipeline, not in-engine |

## Top 8 "add these first" (visible gain per hour, on top of the v2 baseline)

1. **Tilt-shift preset in our DOF** (CoC from screen-y; three's tilt-shift shaders as reference, MIT). About 1 h, no extra cost. The strongest single "miniature diorama" cue.
2. **Paper/cardboard fibre** (ambientCG CC0) multiplied on cards, slice edges and the screen. About 1–2 h, 1 tap.
3. **Soft contact-hardening shadows**: the r160 PCSS chunk (MIT) plus contact shadows under props. About 2–3 h.
4. **Depth backdrops for the B+C photo style**: DA3MONO-LARGE or DA-V2-Small (Apache) → a displaced plane first, then 3–5 cut-out layers with slices. About 4–6 h for the first. The biggest 3D gain on photo scenes.
5. **Surface-ID ink lines** (webgl-outlines, MIT): fixes the missing lines between overlapping cards. About 2–4 h.
6. **glTF props**: KayKit (CC0 ✔), Quaternius (CC0 or QAL ✔), Kenney (CC0, (s)); GLTFLoader r160 + 1 util file, toon swap. About 2–3 h for the loader, then dense sets cheaply.
7. **Own LUTs via LUTPass** (MIT; don't use the example LUTs): a per-series grade. About 1–2 h.
8. **AO upgrade to GTAO + Poisson denoise** (three r160 GTAOShader, MIT) on our ND buffer, plus ground mist from world height. About 3–4 h.

Next in line: SSAA for clean ink (scale 1.5–2), Kuwahara on backdrops only, sub-frame motion blur.
Avoid: lygia (unless the $8/month patron tier), DepthCrafter, MoGe, Depth Pro, DA-V2 Base/Large, 3D-photo-inpainting, 3D Ken Burns, and SHARP.

**Update 2026-12-21 (owner's decision):** the channels have never earned ad revenue, so non-commercial (CC BY-NC / NC-SA) tools may be used for now, with a credit line in the description and an entry in `videos/tools/NC_TOOLS_LOG.md`: DA-V2 Base/Large, DA3 Large/Giant/Nested, Video-Depth-Anything Base/Large, MoGe weights, 3d-photo-inpainting (EdgeConnect), 3D Ken Burns, RMBG-2.0. Still not usable, licence texts re-read the same day: DepthCrafter ("only for academic, research and education purposes ... refrain from using it for any commercial or production purposes"), SHARP and Depth Pro weights (Apple ML Research licence: "exclusively for Research Purposes", i.e. scientific research), the three.js example LUTs and craftzdog (no licence). lygia (Prosperity 3.0) stays borderline: its free "personal use" excludes work with an "anticipated commercial application". When a channel joins YPP, turn ads off on logged videos or re-render them with Apache tools.
