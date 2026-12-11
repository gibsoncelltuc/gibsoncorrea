// Player do episodio 3D: modelos vem do Blender (scene.glb); TODA a animacao e' avaliada aqui, em codigo, quadro a quadro
// (curvas em tracks.bin). Sombreamento toon igual ao do Blender: luz -> tons em degrau, contorno em casca invertida, aro de luz.
import * as THREE from './lib/three.module.js';
import { GLTFLoader } from './lib/GLTFLoader.js';

const P = new URLSearchParams(location.search);
const W = +(P.get('w') || 540), H = +(P.get('h') || 960);
const renderer = new THREE.WebGLRenderer({ antialias: P.get('aa') !== '0', preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
renderer.sortObjects = true; renderer.shadowMap.enabled = P.get('nosh') !== '1'; renderer.shadowMap.type = THREE.PCFShadowMap;
document.body.appendChild(renderer.domElement); window.R = renderer;
const scene = new THREE.Scene(); window.S = scene;
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 3000); camera.up.set(0, 0, 1); scene.add(camera);
const SUN = new THREE.DirectionalLight(0xffffff, 1); SUN.castShadow = true; SUN.shadow.mapSize.set(+(P.get('shm') || 2048), +(P.get('shm') || 2048));
SUN.shadow.bias = -0.0006; SUN.shadow.normalBias = 0.03; scene.add(SUN); scene.add(SUN.target);

const G = {   // uniforms globais (luz, cor da cena)
  sunDirV: { value: new THREE.Vector3(0, 0, 1) }, sunE: { value: 3 }, sunCol: { value: new THREE.Color(1, 1, 1) },
  amb: { value: 0.19 }, gain: { value: new THREE.Vector3(1, 1, 1) }, sat: { value: 1 },
  plPos: { value: [new THREE.Vector3(), new THREE.Vector3()] }, plCol: { value: [new THREE.Color(), new THREE.Color()] }, plE: { value: [0, 0] },
  frame: { value: 0 },
};
const hex = (h) => new THREE.Color(h);  // r160: a cor em hex ja' entra convertida para linear
const COMMON_V = `
#include <common>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
uniform float uWaveH; uniform float frame;
varying vec3 vN; varying vec3 vV; varying vec3 vO; varying vec3 vON;
float wvh(vec2 p, float t){ float h = 0.42 * sin(dot(p, vec2(0.9, 0.15)) + t * 0.08) + 0.28 * sin(dot(p, vec2(-0.35, 1.25)) - t * 0.065)
  + 0.17 * sin(dot(p, vec2(1.7, -0.9)) + t * 0.11 + 1.3) + 0.1 * sin(dot(p, vec2(-2.6, -1.9)) + t * 0.15 + 2.1) + 0.05 * sin(dot(p, vec2(4.1, 2.7)) + t * 0.21);
  return h + 0.3 * max(h, 0.0) * max(h, 0.0); }
void main(){
  #include <beginnormal_vertex>
  #include <morphnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <morphtarget_vertex>
  #include <skinning_vertex>
  #ifdef OUTLINE
    transformed += normalize(objectNormal) * uOl;
  #endif
  #ifdef WAVE
    vec4 wp = modelMatrix * vec4(transformed, 1.0);
    transformed.z += uWaveH * 0.75 * wvh(wp.xy, frame);
  #endif
  vec4 mv = modelViewMatrix * vec4(transformed, 1.0);
  vN = normalize(normalMatrix * objectNormal); vV = -mv.xyz;
  gl_Position = projectionMatrix * mv;
}`;
const TOON_V = `
#include <common>
#include <morphtarget_pars_vertex>
#include <shadowmap_pars_vertex>
#include <skinning_pars_vertex>
uniform float uWaveH; uniform float frame;
varying vec3 vN; varying vec3 vV; varying vec3 vO; varying vec3 vON; varying float vWH; varying vec3 vWP;
float wvh(vec2 p, float t){ float h = 0.42 * sin(dot(p, vec2(0.9, 0.15)) + t * 0.08) + 0.28 * sin(dot(p, vec2(-0.35, 1.25)) - t * 0.065)
  + 0.17 * sin(dot(p, vec2(1.7, -0.9)) + t * 0.11 + 1.3) + 0.1 * sin(dot(p, vec2(-2.6, -1.9)) + t * 0.15 + 2.1) + 0.05 * sin(dot(p, vec2(4.1, 2.7)) + t * 0.21);
  return h + 0.3 * max(h, 0.0) * max(h, 0.0); }
void main(){
  #include <beginnormal_vertex>
  #include <morphnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <defaultnormal_vertex>
  #include <begin_vertex>
  #include <morphtarget_vertex>
  #include <skinning_vertex>
  #ifdef WAVE
    vec4 wp0 = modelMatrix * vec4(transformed, 1.0);
    float h0 = wvh(wp0.xy, frame); float A = uWaveH * 0.75; transformed.z += A * h0;
    float hx = (wvh(wp0.xy + vec2(0.2, 0.0), frame) - h0) * 5.0 * A, hy = (wvh(wp0.xy + vec2(0.0, 0.2), frame) - h0) * 5.0 * A;
    transformedNormal = normalize((viewMatrix * vec4(normalize(vec3(-hx, -hy, 1.0)), 0.0)).xyz);   // luz acompanha a onda
    vWH = h0; vWP = wp0.xyz;
  #endif
  #include <worldpos_vertex>
  #include <shadowmap_vertex>
  vec4 mv = modelViewMatrix * vec4(transformed, 1.0);
  vN = normalize(transformedNormal); vV = -mv.xyz; vO = transformed; vON = objectNormal;
  gl_Position = projectionMatrix * mv;
}`;
const GRADE_F = `
uniform vec3 gain; uniform float sat;
vec3 l2s(vec3 c){ c = max(c, 0.0); return mix(c * 12.92, 1.055 * pow(c, vec3(1.0/2.4)) - 0.055, step(0.0031308, c)); }
vec3 s2l(vec3 c){ c = max(c, 0.0); return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(0.04045, c)); }
vec3 rgb2hsv(vec3 c){ vec4 K = vec4(0.0, -1.0/3.0, 2.0/3.0, -1.0); vec4 p = mix(vec4(c.bg, K.wz), vec4(c.gb, K.xy), step(c.b, c.g));
  vec4 q = mix(vec4(p.xyw, c.r), vec4(c.r, p.yzx), step(p.x, c.r)); float d = q.x - min(q.w, q.y); return vec3(abs(q.z + (q.w - q.y) / (6.0 * d + 1e-10)), d / (q.x + 1e-10), q.x); }
vec3 hsv2rgb(vec3 c){ vec3 p = abs(fract(c.xxx + vec3(1.0, 2.0/3.0, 1.0/3.0)) * 6.0 - 3.0); return c.z * mix(vec3(1.0), clamp(p - 1.0, 0.0, 1.0), c.y); }
vec3 grade(vec3 c){ c = s2l(l2s(c) * gain); vec3 h = rgb2hsv(max(c, 0.0)); h.y = clamp(h.y * sat, 0.0, 1.0); c = hsv2rgb(h);
  return l2s(clamp(c, 0.0, 1.0)); }`;
const TOON_F = `
#include <common>
#include <packing>
#include <shadowmap_pars_fragment>
uniform bool receiveShadow;
uniform vec3 uBase; uniform vec3 uShadeC; uniform vec3 uHi; uniform float uSpec; uniform float uFlat; uniform float uRim; uniform float uA; uniform float uEmit;
uniform vec3 sunDirV; uniform float sunE; uniform vec3 sunCol; uniform float amb;
uniform vec3 plPos[2]; uniform vec3 plCol[2]; uniform float plE[2];
varying vec3 vN; varying vec3 vV;
${GRADE_F}
uniform float uTex; varying vec3 vO; varying vec3 vON; varying float vWH; varying vec3 vWP;
#ifdef WAVE
uniform float uWaveH; uniform float frame;
#endif

float th(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float tn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(th(i), th(i + vec2(1, 0)), f.x), mix(th(i + vec2(0, 1)), th(i + vec2(1, 1)), f.x), f.y); }
float fbm(vec2 p){ return 0.5 * tn(p) + 0.25 * tn(p * 2.03 + 7.1) + 0.125 * tn(p * 4.01 + 3.3) + 0.0625 * tn(p * 8.1 + 1.7); }
float vor(vec2 p){ vec2 i = floor(p), f = fract(p); float d = 9.0, d2 = 9.0;
  for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) { vec2 g = vec2(x, y); vec2 o = vec2(th(i + g), th(i + g + 17.0)); float e = length(g + o - f);
    if (e < d) { d2 = d; d = e; } else if (e < d2) d2 = e; } return d2 - d; }
// textura procedural no espaco do objeto (escala em metros): devolve multiplicador de cor
vec3 texMul(float id, vec3 p, vec3 nn){
  vec3 a = abs(nn); vec2 uv = a.z > a.x && a.z > a.y ? p.xy : (a.x > a.y ? p.yz : p.xz);
  bool top = a.z > a.x && a.z > a.y;
  if (id < 0.5) return vec3(1.0);
  if (id < 1.5) {  // madeira: tabuas com veio e emenda
    vec2 q = top ? uv : uv.yx; float pl = floor(q.y / 0.16); float gr = fbm(vec2(q.x * 1.5, q.y * 22.0 + pl * 7.0));
    float ring = 0.5 + 0.5 * sin(q.y * 90.0 + gr * 9.0 + pl * 3.0); float seam = smoothstep(0.012, 0.0, abs(fract(q.y / 0.16) - 0.5) - 0.488);
    float end = smoothstep(0.01, 0.0, abs(fract(q.x / 1.3 + th(vec2(pl, 3.0))) - 0.5) - 0.495);
    return vec3(0.86 + 0.16 * gr + 0.06 * ring + 0.06 * (th(vec2(pl, 1.0)) - 0.5)) * (1.0 - 0.38 * max(seam, end));
  }
  if (id < 2.5) {  // tijolo
    vec2 q = uv / vec2(0.24, 0.09); q.x += 0.5 * mod(floor(q.y), 2.0); vec2 f = fract(q); vec2 b = floor(q);
    float mort = 1.0 - smoothstep(0.0, 0.06, min(min(f.x, 1.0 - f.x) * 2.6, min(f.y, 1.0 - f.y)));
    vec3 bc = vec3(0.88 + 0.22 * th(b)) * (0.92 + 0.12 * fbm(uv * 30.0));
    return mix(bc, vec3(1.25, 1.2, 1.12), mort);
  }
  if (id < 3.5) {  // pedra / rocha
    float v = vor(uv * 3.2); float c = smoothstep(0.0, 0.07, v); return vec3((0.7 + 0.35 * fbm(uv * 6.0)) * (0.62 + 0.38 * c));
  }
  if (id < 4.5) {  // areia: grao + ondinhas do vento
    float g = th(floor(uv * 260.0)); float rip = 0.5 + 0.5 * sin(uv.x * 9.0 + fbm(uv * 1.5) * 6.0);
    return vec3(0.9 + 0.12 * g + 0.07 * rip + 0.08 * (fbm(uv * 0.7) - 0.5));
  }
  if (id < 5.5) {  // asfalto / concreto: grao fino + manchas
    float g = th(floor(uv * 180.0)); return vec3(0.88 + 0.16 * g + 0.14 * (fbm(uv * 0.9) - 0.5));
  }
  if (id < 6.5) {  // pista emborrachada
    float g = th(floor(uv * 300.0)); return vec3(0.9 + 0.12 * g + 0.06 * (fbm(uv * 2.0) - 0.5));
  }
  if (id < 7.5) {  // tecido: trama + dobras macias
    float w = 0.5 + 0.25 * sin(uv.x * 380.0) * sin(uv.y * 380.0); float fold = fbm(uv * 3.0);
    return vec3(0.9 + 0.08 * w + 0.16 * (fold - 0.5));
  }
  if (id < 8.5) {  // metal escovado com manchas
    float br = fbm(vec2(uv.x * 2.0, uv.y * 60.0)); float sp = smoothstep(0.62, 0.8, fbm(uv * 5.0));
    return vec3(0.9 + 0.14 * br) * (1.0 - 0.18 * sp);
  }
  if (id < 9.5) {  // grama cortada em faixas
    float band = step(0.5, fract(uv.x / 6.0)); float bl = th(floor(uv * vec2(90.0, 30.0)));
    return vec3(0.9 + 0.1 * band + 0.1 * bl + 0.1 * (fbm(uv * 0.5) - 0.5));
  }
  if (id < 10.5) { // telha: fileiras de telhas curvas
    vec2 q = uv / vec2(0.2, 0.16); q.x += 0.5 * mod(floor(q.y), 2.0); vec2 f = fract(q);
    float cur = 0.75 + 0.3 * sin(f.x * 3.14159); float sh = smoothstep(0.0, 0.18, f.y); return vec3(cur * (0.75 + 0.25 * sh) * (0.92 + 0.12 * th(floor(q))));
  }
  if (id < 11.5) { // reboco / parede pintada
    return vec3(0.93 + 0.1 * fbm(uv * 4.0) + 0.04 * th(floor(uv * 120.0)));
  }
  return vec3(1.0);
}
void main(){
  vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
  vec3 c;
  if (uFlat > 0.5) c = uBase;
  else {
    float shd = 1.0;
    #if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
      if (receiveShadow) shd = getShadow(directionalShadowMap[0], directionalLightShadows[0].shadowMapSize, directionalLightShadows[0].shadowBias, directionalLightShadows[0].shadowRadius, vDirectionalShadowCoord[0]);
    #endif
    vec3 L = (sunCol * sunE * shd * max(dot(n, sunDirV), 0.0) / 3.14159) + vec3(amb);
    for (int i = 0; i < 2; i++) { vec3 d = plPos[i] + vV; float r2 = max(dot(d, d), 0.05);
      L += 0.8 * plCol[i] * plE[i] / (4.0 * 3.14159 * 3.14159 * r2) * max(dot(n, normalize(d)), 0.0); }
    float bw = dot(L, vec3(0.2126, 0.7152, 0.0722));
    c = bw < 0.42 ? uShadeC : ((uSpec > 0.5 && bw > 0.86) ? uHi : uBase);
    if (uRim > 0.5) { float f; f = 1.0 - pow(abs(dot(n, normalize(vV))), 0.36); if (f >= 0.72) c += vec3(0.09, 0.09, 0.11); }
  }
  if (uTex > 0.5) c *= texMul(uTex, vO, normalize(vON));
  #ifdef WAVE   // espuma nas cristas (mais no temporal) + reflexo quebrado
    float fo = smoothstep(0.6, 0.95, vWH + 0.45 * (fbm(vWP.xy * 0.9 + vec2(frame * 0.012, -frame * 0.009)) - 0.5)) * clamp(uWaveH * 2.2, 0.0, 1.0);
    float st = smoothstep(0.62, 0.7, fbm(vWP.xy * 2.3 + vec2(frame * 0.02, 0.0))) * 0.12;
    c = mix(c, vec3(0.88, 0.93, 0.97), clamp(fo + st * (0.4 + uWaveH), 0.0, 0.92));
  #endif
  gl_FragColor = vec4(grade(c * uEmit), uA);
}`;
const OUT_F = `uniform vec3 uBase; uniform float uA; ${GRADE_F}
void main(){ gl_FragColor = vec4(grade(uBase), uA); }`;


const SKY_V = `varying vec3 vP; varying vec3 vG; uniform vec3 bmin; uniform vec3 bsz;
void main(){ vP = position; vG = (position - bmin) / bsz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;
const SKY_F = `uniform vec3 uTop; uniform vec3 uBot; uniform float uStars; varying vec3 vP; varying vec3 vG;
${GRADE_F}
vec3 h3(vec3 p){ p = vec3(dot(p, vec3(127.1, 311.7, 74.7)), dot(p, vec3(269.5, 183.3, 246.1)), dot(p, vec3(113.5, 271.9, 124.6))); return fract(sin(p) * 43758.5453); }
void main(){
  float t = clamp(-normalize(vP).z / 0.4, 0.0, 1.0); vec3 c = mix(uBot, uTop, t);
  if (uStars > 0.5) { vec3 q = vG * 180.0; vec3 i = floor(q); float d = 9.0;
    for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) for (int z = -1; z <= 1; z++) { vec3 g = vec3(x, y, z); d = min(d, length(g + h3(i + g) - fract(q))); }
    c += vec3(clamp(1.0 - d / 0.035, 0.0, 1.0)); }
  gl_FragColor = vec4(grade(c), 1.0);
}`;
function skyMat(x, geo) {
  geo.computeBoundingBox(); const bb = geo.boundingBox; const sz = bb.max.clone().sub(bb.min);
  return new THREE.ShaderMaterial({ uniforms: { ...G, uTop: { value: hex(x.tsky_top) }, uBot: { value: hex(x.tsky_bot) }, uStars: { value: x.tstars ? 1 : 0 },
    bmin: { value: bb.min.clone() }, bsz: { value: sz } }, vertexShader: SKY_V, fragmentShader: SKY_F, side: THREE.DoubleSide, depthWrite: true });
}
function toonMat(x, alpha) {
  const base = hex(x.tcol || '#888888'); const sh = base.clone().multiplyScalar(x.tshade ?? 0.62);
  if (x.tcool ?? 1) { sh.r *= 0.88; sh.g *= 0.93; sh.b = Math.min(1, sh.b * 1.12 + 0.025); }
  const hi = new THREE.Color(Math.min(1, base.r * 1.45 + 0.16), Math.min(1, base.g * 1.45 + 0.16), Math.min(1, base.b * 1.45 + 0.16));
  const m = new THREE.ShaderMaterial({
    uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.lights), ...G, uWaveH: { value: 0 }, uBase: { value: base }, uShadeC: { value: sh }, uHi: { value: hi }, uSpec: { value: x.tspec ? 1 : 0 },
      uFlat: { value: x.tflat ? 1 : 0 }, uRim: { value: (x.trim ?? 1) ? 1 : 0 }, uA: { value: (x.talpha > 0 && x.talpha < 1) ? x.talpha : (x.talpha ? 0.5 : 1) }, uEmit: { value: x.temit ?? 1 }, uTex: { value: x.ttex ?? 0 } },
    vertexShader: TOON_V, fragmentShader: TOON_F, lights: true, side: THREE.DoubleSide, transparent: !!alpha, depthWrite: !alpha,
  });
  return m;
}
function outlineMat(col, ol) {
  return new THREE.ShaderMaterial({ uniforms: { ...G, uWaveH: { value: 0 }, uBase: { value: hex(col || '#1d1418') }, uA: { value: 1 }, uOl: { value: ol } },
    vertexShader: COMMON_V.replace('uniform float uWaveH;', 'uniform float uWaveH; uniform float uOl;'), fragmentShader: OUT_F, side: THREE.BackSide, defines: { OUTLINE: 1 } });
}

// ---------- curvas
let META, BIN, CURV = [];
function evalCurve(cv, f) {
  const n = cv.c, co = cv.co, it = cv.it;
  if (f <= co[0]) return co[1];
  if (f >= co[2 * (n - 1)]) return co[2 * (n - 1) + 1];
  let lo = 0, hi = n - 1;
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (co[2 * m] <= f) lo = m; else hi = m; }
  if (it[lo] === 0) return co[2 * lo + 1];
  const x0 = co[2 * lo], x1 = co[2 * hi], t = (f - x0) / (x1 - x0);
  return co[2 * lo + 1] + (co[2 * hi + 1] - co[2 * lo + 1]) * t;
}

const NODES = {}; const ALPHA = {}; const WAVE = []; const ROOTS = []; const BILL = []; const FLY = []; const DRIFT = []; const BOB = []; let WAVE_CURVE = false;
async function load() {
  const base = P.get('d') || 'data/';
  META = await (await fetch(base + 'tracks.json')).json();
  BIN = await (await fetch(base + 'tracks.bin')).arrayBuffer();
  const gl = await new GLTFLoader().loadAsync(base + 'scene.glb');
  const root = gl.scene; scene.add(root);
  root.traverse((o) => { if (o.name) NODES[o.name] = o; });
  // quem tem transparencia animada ganha material proprio
  const alphaObj = new Set(META.curves.filter(c => c.k === 'obj' && c.p === 'color' && c.i === 3).map(c => c.n));
  const cache = {};
  const special = (name) => { const u = NODES[name].userData || {}; return !!(u.ol || u.wave || alphaObj.has(name)); };
  const meshesOf = (node, name) => node.isMesh ? [node] : (special(name) ? node.children.filter(c => c.isMesh) : []);
  // PELE NO ESQUELETO: malhas com 'skin' viram SkinnedMesh presas aos ossos (os empties animados)
  const SKINNED = [];
  for (const name of Object.keys(NODES)) {
    const nd = NODES[name]; const u = nd.userData || {}; if (!u.skin) continue;
    const m = nd.isMesh ? nd : nd.children.find(c => c.isMesh); if (!m) continue;
    const bones = u.skin.split(',').map(n => NODES[n]); if (bones.some(b => !b)) continue;
    const geo = m.geometry, pos = geo.attributes.position, N = pos.count, zs = u.skz, bw = u.skw;
    const si = new Uint16Array(4 * N), sw = new Float32Array(4 * N);
    for (let i = 0; i < N; i++) {
      const z = pos.getZ(i); let k = 0; for (let j = 1; j < zs.length; j++) if (Math.abs(z - zs[j]) < Math.abs(z - zs[k])) k = j;
      let t = (zs[k] + bw - z) / (2 * bw); t = Math.min(1, Math.max(0, t)); t = t * t * (3 - 2 * t);   // 0 = osso de cima, 1 = de baixo
      si[4 * i] = k; si[4 * i + 1] = k + 1; sw[4 * i] = 1 - t; sw[4 * i + 1] = t;
    }
    geo.setAttribute('skinIndex', new THREE.Uint16BufferAttribute(si, 4)); geo.setAttribute('skinWeight', new THREE.Float32BufferAttribute(sw, 4));
    const inv = bones.map((b, i) => new THREE.Matrix4().makeTranslation(-u.skp[3 * i], -u.skp[3 * i + 1], -u.skp[3 * i + 2]));
    const skel = new THREE.Skeleton(bones, inv);
    const x = (m.material && m.material.userData) || {};
    const k = JSON.stringify(x); const mat = cache[k] || (cache[k] = toonMat(x, x.talpha));
    const sm = new THREE.SkinnedMesh(geo, mat); sm.name = name; sm.userData = u; sm.userData.__done = true;
    sm.bind(skel, new THREE.Matrix4()); sm.frustumCulled = false; sm.castShadow = true; sm.receiveShadow = false;
    if (u.ol) { const om = outlineMat(u.olc, u.ol); const o2 = new THREE.SkinnedMesh(geo, om); o2.bind(skel, new THREE.Matrix4()); o2.frustumCulled = false; sm.add(o2); }
    const par = nd.parent; par.add(sm); sm.position.copy(nd.position); sm.quaternion.copy(nd.quaternion); sm.scale.copy(nd.scale); par.remove(nd);
    NODES[name] = sm; SKINNED.push(sm);
  }
  console.log('SKINNED', SKINNED.length);
  const ORDER = Object.keys(NODES).sort((a, b) => special(b) - special(a));
  root.traverse((o) => { if (o.isMesh) o.userData.__m = true; });
  for (const name of ORDER) {
    const node = NODES[name]; const ud = node.userData || {};
    const ms = meshesOf(node, name); if (!ms.length || ms[0].userData.__done) continue;
    const isA = alphaObj.has(name);
    for (const m of ms) {
      if (m.userData.__done) continue; m.userData.__done = true;
      const x = (m.material && m.material.userData) || {};
      if (x.tout) { m.visible = false; continue; }   // slot do contorno do Blender: o contorno e' desenhado aqui
      let mat;
      if (x.tsky) { m.material = skyMat(x, m.geometry); continue; }
      if (isA || ud.wave) mat = toonMat(x, isA || x.talpha);
      else { const k = JSON.stringify(x); mat = cache[k] || (cache[k] = toonMat(x, x.talpha)); }
      if (ud.wave) { mat.defines = { WAVE: 1 }; WAVE.push(mat); mat.uniforms.uWaveH.value = ud.wh ?? 0.16; }
      let isChar = false; for (let q = m; q; q = q.parent) if (/root$/.test(q.name || '')) { isChar = true; break; }
      m.material = mat; m.frustumCulled = true; m.receiveShadow = !isChar; m.castShadow = !(isA || x.talpha || /^rain\d+$/.test(name));
      if (isA) (ALPHA[name] = ALPHA[name] || []).push(mat);
      if (ud.ol && !x.talpha) {
        const om = outlineMat(ud.olc, ud.ol); const o2 = new THREE.Mesh(m.geometry, om);
        o2.morphTargetInfluences = m.morphTargetInfluences; o2.morphTargetDictionary = m.morphTargetDictionary;
        m.add(o2); if (isA) ALPHA[name].push(om);
      }
    }
  }
  for (const name in NODES) { const n = NODES[name]; n.rotation.setFromQuaternion(n.quaternion, 'ZYX'); n.rotation.order = 'ZYX'; }
  for (const name in NODES) { const s0 = (NODES[name].userData || {}).s0; if (s0) NODES[name].scale.set(...s0); }
  // chuva presa a camera
  for (const name in NODES) if (/^rain\d+$/.test(name)) camera.add(NODES[name]);
  for (const name in NODES) if ((NODES[name].userData || {}).bill) BILL.push(NODES[name]);
  // aves em voo (procedural, deterministico por quadro): fly = 'cx,cy,cz,rx,ry,w,ph'; asas = filhos *_wl / *_wr
  for (const name in NODES) { const u = NODES[name].userData || {};
    if (u.fly) { const n = NODES[name]; const q = u.fly.split(',').map(Number); const wl = [], wr = [];
      n.traverse(o => { if (/_wl$/.test(o.name)) wl.push(o); if (/_wr$/.test(o.name)) wr.push(o); });
      FLY.push({ n, q, wl, wr, fs: u.flap || 0.55 }); }
    if (u.bob) { const n = NODES[name]; BOB.push({ n, v: u.bob.split(',').map(Number), z0: n.position.z, rx0: n.rotation.x, ry0: n.rotation.y }); }
    if (u.drift) DRIFT.push({ n: NODES[name], v: u.drift.split(',').map(Number), p0: NODES[name].position.clone() }); }
  // curvas
  for (const c of META.curves) {
    const co = new Float32Array(BIN, c.o, 2 * c.c); const it = new Uint8Array(BIN, c.o + 8 * c.c, c.c);
    const cv = { ...c, co, it, node: NODES[c.n] }; if (c.p && c.p.startsWith('modifiers["wave"]')) WAVE_CURVE = true;
    if (c.k === 'obj' && !cv.node && c.n !== META.cam) continue;
    CURV.push(cv);
  }
  // sombra de contato (disco escuro sob cada personagem)
  const sm = new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.28, depthWrite: false });
  for (const c of CURV) if (c.k === 'obj' && c.p === '["gz"]') {
    const d = new THREE.Mesh(new THREE.CircleGeometry(0.32, 24), sm); d.renderOrder = 1; scene.add(d); ROOTS.push({ node: c.node, cv: c, disc: d });
  }
  const wc = META.world.map(v => v * META.world_strength);
  scene.background = new THREE.Color(...wc);
  { let no = 0, nol = 0; for (const name in NODES) { const u = NODES[name].userData || {}; if (u.ol) nol++; } scene.traverse(o => { if (o.material && o.material.defines && o.material.defines.OUTLINE) no++; }); console.log('OUTLINES', nol, no); }
  window.ready = true;
}

const tmpV = new THREE.Vector3();
const camPos = new THREE.Vector3(), tgtPos = new THREE.Vector3();
window.renderFrame = (f) => {
  G.frame.value = f; let lens = META.lens; const gain = [1, 1, 1]; let sat = 1; const LE = {};
  for (const n in ALPHA) for (const m of ALPHA[n]) m.uniforms.uA.value = 1;
  for (const cv of CURV) {
    const v = evalCurve(cv, f); const n = cv.node;
    if (cv.k === 'obj') {
      if (cv.n === META.cam) { camPos.setComponent(cv.i, v); continue; }
      if (cv.p === 'location') n.position.setComponent(cv.i, v);
      else if (cv.p === 'rotation_euler') n.rotation[['x', 'y', 'z'][cv.i]] = v;
      else if (cv.p === 'scale') n.scale.setComponent(cv.i, v);
      else if (cv.p === 'color' && cv.i === 3) { for (const m of ALPHA[cv.n] || []) m.uniforms.uA.value = v; }
      else if (cv.p === '["gz"]') cv.gz = v;
      else if (cv.p.startsWith('modifiers["wave"]')) for (const m of WAVE) m.uniforms.uWaveH.value = v;
    } else if (cv.k === 'shape') {
      const key = cv.p.match(/"(.+)"/)[1];
      n.traverse((o) => { if (o.morphTargetDictionary && key in o.morphTargetDictionary) o.morphTargetInfluences[o.morphTargetDictionary[key]] = v; });
    } else if (cv.k === 'camdata') lens = v;
    else if (cv.k === 'light') LE[cv.n] = v;
    else if (cv.k === 'comp') { if (cv.p.includes('gain')) gain[cv.i] = v; else sat = v; }
  }
  for (const b of FLY) { const [cx, cy, cz, rx, ry, w, ph] = b.q; const a = w * f + ph;
    b.n.position.set(cx + rx * Math.cos(a), cy + ry * Math.sin(a), cz + 0.35 * Math.sin(2.3 * a + ph));
    b.n.rotation.set(0.0, 0.0, Math.atan2(w * ry * Math.cos(a), -w * rx * Math.sin(a)) - Math.PI / 2, 'ZYX');
    const fl = Math.sin(f * b.fs + ph * 3.0); const g = 0.15 + 0.85 * Math.max(0, Math.sin(f * 0.05 + ph * 5));   // bate asas e plana
    for (const o of b.wl) o.rotation.y = -0.75 * fl * g; for (const o of b.wr) o.rotation.y = 0.75 * fl * g; }
  for (const b of BOB) { const [A, sp, ph] = b.v; b.n.position.z = b.z0 + A * Math.sin(f * sp + ph); b.n.rotation.x = b.rx0 + A * 0.35 * Math.sin(f * sp * 0.8 + ph + 1.1); b.n.rotation.y = b.ry0 + A * 0.5 * Math.sin(f * sp * 1.1 + ph + 2.3); }
  for (const d of DRIFT) { d.n.position.set(d.p0.x + d.v[0] * f, d.p0.y + d.v[1] * f, d.p0.z); }
  for (const name in NODES) { const n = NODES[name]; n.visible = !(Math.abs(n.scale.x) < 1e-4 || Math.abs(n.scale.y) < 1e-4 || Math.abs(n.scale.z) < 1e-4); }
  if (P.get('nocrowd') === '1') for (const name in NODES) if (name.startsWith('crowd')) NODES[name].visible = false;
  // camera
  tgtPos.copy(NODES[META.tgt].position);
  camera.position.copy(camPos); camera.lookAt(tgtPos); camera.updateMatrixWorld(true);
  camera.fov = 2 * Math.atan(META.sensor / 2 / lens) * 180 / Math.PI; camera.updateProjectionMatrix();
  camera.updateMatrixWorld(); for (const b of BILL) b.quaternion.copy(camera.quaternion);
  { const sl = META.lights.find(l => l.type === 'SUN'); if (sl) {
    const d = new THREE.Vector3(...sl.dir).normalize(); const dist = camPos.distanceTo(tgtPos); const R = +(P.get("sr") || 0) || Math.min(70, Math.max(12, dist * 1.3 + 8));
    const c = tgtPos.clone().addScaledVector(camPos.clone().sub(tgtPos).normalize(), -R * 0.35);   // centro um pouco alem do alvo
    SUN.target.position.copy(c); SUN.position.copy(c).addScaledVector(d, -150); SUN.target.updateMatrixWorld();
    const sc = SUN.shadow.camera; sc.left = -R; sc.right = R; sc.top = R; sc.bottom = -R; sc.near = 1; sc.far = 400; sc.up.set(0, 0, 1); sc.updateProjectionMatrix(); } }
  scene.updateMatrixWorld(true); camera.updateMatrixWorld(true);
  // luzes (em espaco de camera)
  let pi = 0;
  for (const l of META.lights) {
    const e = LE[l.name] ?? l.energy;
    if (l.type === 'SUN') { G.sunDirV.value.set(-l.dir[0], -l.dir[1], -l.dir[2]).transformDirection(camera.matrixWorldInverse); G.sunE.value = e; G.sunCol.value.setRGB(...l.color); }
    else if (pi < 2) { G.plPos.value[pi].set(...l.pos).applyMatrix4(camera.matrixWorldInverse); G.plCol.value[pi].setRGB(...l.color); G.plE.value[pi] = e; pi++; }
  }
  G.gain.value.set(...gain); G.sat.value = sat;
  { const sr = x => { x = Math.max(0, x); return x < 0.0031308 ? x * 12.92 : 1.055 * Math.pow(x, 1 / 2.4) - 0.055; };
    const c = new THREE.Color(...META.world.map((v, i) => Math.min(1, sr(v * META.world_strength) * gain[i]))); const hsl = {}; c.getHSL(hsl);
    c.setHSL(hsl.h, hsl.s * sat, hsl.l); scene.background.setRGB(c.r, c.g, c.b, THREE.LinearSRGBColorSpace); }
  for (const r of ROOTS) {
    r.node.getWorldPosition(tmpV); const vis = r.node.visible && r.node.parent && r.node.parent.visible !== false && tmpV.z > -100;
    r.disc.visible = vis; if (!vis) continue;
    r.node.getWorldPosition(tmpV); const h = Math.max(0, tmpV.z - (r.cv.gz ?? 0));
    r.disc.position.set(tmpV.x, tmpV.y, (r.cv.gz ?? 0) + 0.012); const s = Math.max(0.3, 1 - h * 0.35) * Math.abs(r.node.scale.x); r.disc.scale.set(s, s, s);
  }
  renderer.render(scene, camera);
};
window.getFrameDataURL = (q) => renderer.domElement.toDataURL('image/jpeg', q);
load().catch((e) => { console.log('ERRO ' + e.stack); window.err = String(e); });
window.pick = (x, y) => { const rc = new THREE.Raycaster(); rc.setFromCamera(new THREE.Vector2(2 * x / W - 1, 1 - 2 * y / H), camera);
  return rc.intersectObjects(scene.children, true).filter(h => h.object.visible).slice(0, 4).map(h => { let o = h.object, s = []; while (o && s.length < 4) { s.push(o.name || '?'); o = o.parent; } return s.join('<') + ' d=' + h.distance.toFixed(2); }); };

window.dbg = () => ({ gain: G.gain.value.toArray(), sat: G.sat.value, sunE: G.sunE.value, plE: G.plE.value });
window.dbg2 = () => { const out = {}; for (const n of ['sky_hs', 'sky_st', 'sky_h', 'sky_hd']) { const o = NODES[n]; if (!o) continue; let m = o.isMesh ? o : o.children[0]; m.geometry.computeBoundingBox();
  out[n] = { pos: o.position.toArray().map(v => +v.toFixed(1)), sc: o.scale.toArray(), bb: [m.geometry.boundingBox.min.toArray().map(v => +v.toFixed(1)), m.geometry.boundingBox.max.toArray().map(v => +v.toFixed(1))], top: m.material.uniforms && m.material.uniforms.uTop.value.toArray(), vis: o.visible }; } return out; };
