import * as THREE from './lib/three.module.js';
import * as T from './toon.js';
import * as P from './paint.js';
import { GLTFLoader } from './lib/GLTFLoader.js';
import { SHOTS, TOTAL, shotAt, camAt, dofAt, LIGHTS, lightFor, actorsAt, worldAt, fxAt, fxList, ASSETS, SETS_USED, SETX, HEROES } from './story.js';

const W = (typeof window !== 'undefined' && window.RENDER_W) || 1080, H = (typeof window !== 'undefined' && window.RENDER_H) || 1920;   // previews may render smaller
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.08, 1500);
const rx = (a) => a * Math.PI / 180;

// ---------- materials ----------
const grad = (() => { const d = new Uint8Array([90, 90, 90, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 2, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();

// ---- PAINTED 3D look: world-space brush-stroke pigment variation on every toon material ----
THREE.MeshToonMaterial.prototype.customProgramCacheKey = function () { return this.userData && this.userData.noPaint ? 'liso' : 'pintado'; };   // sem isto o three reaproveitava o shader pintado e o noPaint nao valia
THREE.MeshToonMaterial.prototype.onBeforeCompile = function (sh) {
  if (this.userData && this.userData.noPaint) return;
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; varying vec3 vWN;').replace('#include <begin_vertex>', '#include <begin_vertex>\n{ vec4 wp_ = modelMatrix * vec4(transformed,1.0);\n#ifdef USE_INSTANCING\n wp_ = modelMatrix * instanceMatrix * vec4(transformed,1.0);\n#endif\n vWP = wp_.xyz; vWN = normalize(mat3(modelMatrix) * objectNormal); }');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWP; varying vec3 vWN;
float h21(vec2 p){ vec3 p3 = fract(vec3(p.xyx)*.1031); p3 += dot(p3, p3.yzx+33.33); return fract((p3.x+p3.y)*p3.z); }
float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x), mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x), f.y); }
float stroke(vec2 p, float ang, float len){ float c=cos(ang), s=sin(ang); vec2 q = vec2(c*p.x+s*p.y, -s*p.x+c*p.y); q.x /= len; return vn(q*vec2(3.2,3.9))*.6 + vn(q*vec2(7.,8.)+7.)*.4; }
vec3 paintMod(vec3 col, vec3 p, vec3 n){
  vec3 w = pow(abs(n), vec3(4.)); w /= (w.x+w.y+w.z+1e-4);
  float a = stroke(p.zy*.7, .55, 1.0)*w.x + stroke(p.xz*.7, -.35, 1.0)*w.y + stroke(p.xy*.7, .2, 1.0)*w.z;
  float b = vn(p.xz*.25+p.y*.11)*w.y + vn(p.zy*.25)*w.x + vn(p.xy*.25)*w.z;
  col *= .965 + .055*a;                        // visible brush strokes
  col += (b-.5) * vec3(.014,.005,-.013);       // pigment drift warm<->cool
  float g = vn(p.xz*9.+p.y*5.)*w.y + vn(p.zy*9.)*w.x + vn(p.xy*9.)*w.z; col *= .993 + .012*g; // fine grain (canal: campos chapados, ruido < 2%)
  return col; }
float hgt(vec3 p, vec3 n){ vec3 w = pow(abs(n), vec3(4.)); w /= (w.x+w.y+w.z+1e-4);
  float h = 0.; vec2 a = p.xz, b = p.zy, c = p.xy;
  h += (vn(a*3.1)*.5 + vn(a*8.7)*.3 + vn(a*23.)*.2)*w.y; h += (vn(b*3.1)*.5 + vn(b*8.7)*.3 + vn(b*23.)*.2)*w.x; h += (vn(c*3.1)*.5 + vn(c*8.7)*.3 + vn(c*23.)*.2)*w.z; return h; }`).replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = paintMod(diffuseColor.rgb, vWP, normalize(vWN));').replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 { float h0 = hgt(vWP, normalize(vWN)); float dhx = dFdx(h0), dhy = dFdy(h0); vec3 q0 = dFdx(vViewPosition), q1 = dFdy(vViewPosition); vec3 R1 = cross(q1, normal), R2 = cross(normal, q0); float fDet = dot(q0, R1);
   float fade = 1. / (1. + .035*length(vViewPosition)); vec3 grad = sign(fDet) * (dhx*R1 + dhy*R2); normal = normalize(abs(fDet)*normal - 0.18*fade*grad); }`);
};
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const texM = (c, rx_ = 1, ry_ = 1, color = '#ffffff') => toon({ map: P.tex(c, rx_, ry_), color });
const M = {
  plank: texM(P.planks(1), 1, 6), beam: texM(P.beam(2), 1, 2), beamDark: texM(P.beam(3, [28, 36, 30]), 1, 2),
  rot: texM(P.rotten(4), 1, 1), rotB: texM(P.rotten(14), 1, 1),
  stone: texM(P.stone(4), 1, 1), stoneMoss: texM(P.mossy(P.stone(4), 5, 1.2), 1, 1),
  grass: texM(P.grass(6), 40, 40), dirt: texM(P.dirt(7), 6, 30), plaster: texM(P.plaster(8), 1, 1), plaster2: texM(P.plaster(18, 28), 1, 1),
  roof: texM(P.roof(9), 2, 2), marble: texM(P.marble(10), 1, 1), marbleTop: toon({ color: '#ece2cf' }),
  trunk: toon({ color: '#6a4a32' }), cypress: toon({ color: '#3f6b36' }), pine: toon({ color: '#5c8a3c' }), bush: toon({ color: '#6c9a42' }),
  hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#86ad60' }), mount: toon({ color: '#8fa7b8' }), snow: toon({ color: '#f4f6fa' }),
  iron: toon({ color: '#5c5a57' }), bronze: toon({ color: '#b08a4a' }), wood: toon({ color: '#7a5434' }), door: toon({ color: '#5a3a24' }),
  window: toon({ color: '#2b2430' }), red: toon({ color: '#b8282b' }),
};
M.banner = new THREE.MeshToonMaterial({ gradientMap: grad, map: P.tex(P.banner()), alphaTest: 0.5, side: THREE.DoubleSide });
// helmet
const helmetIn = P.tex(P.helmetInside()); helmetIn.wrapS = helmetIn.wrapT = THREE.ClampToEdgeWrapping;
M.helmIn = new THREE.MeshToonMaterial({ gradientMap: grad, map: helmetIn, side: THREE.BackSide });
M.helmOut = toon({ color: '#8f8a7e' });

// ---------- ink / normal-depth contract ----------
const NOINK = 'noink'; // userData flag: never outlined (cards, fx, water handled specially)
const ndMat = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vN; varying float vD; void main(){ vN = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); vD = -mv.z; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; gl_FragColor = vec4(n*.5+.5, vD); }`,
  side: THREE.DoubleSide,
});
const cardNd = (map) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map } },
  vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }`,
  side: THREE.DoubleSide,
});
const waterNd = new THREE.ShaderMaterial({
  vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(.5,1.,.5,vD); }`,
});

// ---------- helpers ----------
const add = (geo, mat, x = 0, y = 0, z = 0, parent = scene, opts = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true; parent.add(m); return m;
};
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const uvScale = (geo, su, sv) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * su, uv.getY(i) * sv); return geo; };
/** box with world-scaled UVs per face (texel density 1 tile per `t` metres) */
const tbox = (w, h, d, t = 2) => {
  const g = box(w, h, d), uv = g.attributes.uv;
  const dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0] / t, uv.getY(i) * dims[f][1] / t); }
  return g;
};

// ---------- sky ----------
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 }, stars: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 top, hor, sunDir, sunCol; uniform float sunSize, stars; varying vec3 vP;
    void main(){ float h = clamp(vP.y,0.,1.); vec3 c = mix(hor, top, pow(h, .42)); if(vP.y<0.) c = hor;
      float s = dot(normalize(vP), normalize(sunDir)); c += sunCol * (smoothstep(1.-sunSize, 1.-sunSize*.6, s) + .35*pow(max(s,0.), 24.)*step(.001,sunSize));
      if (stars > 0.) { vec3 d = normalize(vP); vec2 uv = vec2(atan(d.z, d.x) * 70., d.y * 140.); vec2 g = floor(uv); float r = fract(sin(dot(g, vec2(12.9898, 78.233))) * 43758.5453);   /* CEU ESTRELADO a noite (19/11) */
        vec2 f = fract(uv) - .5; float st = step(.982, r) * smoothstep(.22, .0, length(f)) * smoothstep(.04, .22, d.y); c += vec3(1., .97, .88) * st * stars * (.55 + .45 * fract(r * 91.)); }
      gl_FragColor = vec4(c,1.); }`,
}));
sky.userData.sky = true; scene.add(sky);

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
scene.fog = new THREE.Fog('#ffffff', 40, 600);

// ---------- CORE: shared world helpers for every story (assets, flags, sea, sky decor, prop pool, wind grass, set registry) ----------
const DECK = 6;
const world = new THREE.Group(); scene.add(world);
const cvs = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const rnd = P.rng(2024);
const UPD = [];                       // per-frame updaters registered by sets: (W, f, t) => {}
const SETS_BUILT = new Set();
// ---- GLB assets (library + legacy), re-skinned with toon materials ----
const gltf = new GLTFLoader(); const LIBA = {};
async function loadLib(names) { await Promise.all(names.map(async (n) => { if (LIBA[n]) return; const g = await gltf.loadAsync(n.startsWith('mk/') ? 'assets/library/megakit/' + n.slice(3) + '.gltf' : n.startsWith('megakit/') ? 'assets/library/' + n + '.gltf' : (n.includes('/') ? 'assets/library/' : 'assets/') + n + '.glb'); LIBA[n] = g.scene;
  g.scene.traverse((o) => { if (o.isMesh) { const c = o.material.color ? o.material.color.clone() : new THREE.Color('#aaaaaa'); const mp = o.material.map || null; const _ANIM3D = ['bear', 'horse', 'horse_sela', 'dog', 'cat', 'cow', 'deer', 'donkey', 'elephant', 'fox', 'goat', 'lion', 'rabbit', 'sheep', 'wolf', 'pig', 'kit/rato', 'kit/dog_sit', 'kit/cod', 'kit/finch', 'kit/monkey_pong', 'kit/cobra', 'kit/abelha', 'kit/elefante'].includes(n);
    if (_ANIM3D && (n === 'elephant' || n === 'kit/elefante') && c.r + c.g + c.b < 1.9 && Math.abs(c.r - c.b) < 0.25) c.set('#a3a3ad');   /* 21/11: elefante SEMPRE cinza claro (nao marrom/escuro) */
    const em = _ANIM3D ? { emissive: c.clone().multiplyScalar(0.42), emissiveIntensity: 1 } : (o.material.emissive && o.material.emissive.getHex() ? { emissive: o.material.emissive.clone(), emissiveIntensity: 2.6 } : {});   /* 21/11: animal mantem a COR NATURAL em qualquer luz (interior, noite, sombra) */ o.material = toon({ color: c, ...(mp ? { map: mp } : {}), ...em, side: o.name.startsWith('sail') || n.startsWith('mk/') ? THREE.DoubleSide : THREE.FrontSide }); o.castShadow = true; o.receiveShadow = true; o.userData.c0 = c.clone(); if (n === 'bear' || n.startsWith('vehicles/')) o.material.userData.noPaint = true; /* lataria lisa como no canal */ } }); })); }
const _rgN = (n, x, z) => { const R = globalThis.REGMAP && globalThis.REGMAP[n]; return R ? R[Math.abs(Math.round(x * 0.37 + z * 0.73)) % R.length] : n; };   // CIDADE DA REGIAO: troca o predio de fundo pelo do pais/epoca da historia
const libInst = (n, x, y, z, ry = 0, s = 1, parent = world, tint = null) => { n = _rgN(n, x, z); const o = LIBA[n].clone(true); o.position.set(x, y, z); o.rotation.y = ry; o.scale.setScalar(s);
  o.traverse((m) => { if (m.isMesh) { m.material = m.material.clone(); if (tint) m.material.color.set(tint); } }); parent.add(o); return o; };
// ---- materials ----
const MW = {
  grass: texM(P.grass(11), 30, 30), dirt: texM(P.dirt(5), 8, 8), sand: toon({ color: '#e9d7a4' }), rock: toon({ color: '#8d8a86' }), snow: toon({ color: '#6a92f6' }), ice: toon({ color: '#cfe8f5' }),
  pine: toon({ color: '#2f6a3c' }), pine2: toon({ color: '#3d8248' }), trunk: toon({ color: '#6a4a32' }), plank: texM(P.planks(3), 1, 1), plaster: texM(P.plaster(6, 38), 1, 1), roof: texM(P.roof(7), 2, 2),
  red: toon({ color: '#c8402f' }), white: toon({ color: '#f1ece0' }), floor: texM(P.planks(9), 1, 1), marble: texM(P.marble(10), 1, 1), stone: texM(P.stone(4), 1, 1), cobble: texM(P.stone(8, 36, 12, 58, 64, 64), 1, 1),
  flame: toon({ color: '#ff8a1f' }), flame2: toon({ color: '#ffd23a' }), log: toon({ color: '#5c3c24' }), gold: toon({ color: '#d8a93a' }), glass: toon({ color: '#9fd6e8' }), wood: toon({ color: '#8b5a34' }), dark: toon({ color: '#2b2430' }),
};
// ---- flags ----
const flagTexCache = {};
function flagTex(kind) {
  if (flagTexCache[kind]) return flagTexCache[kind]; const [c, g] = cvs(380, 200); const F = (col, x, y, w, h) => { g.fillStyle = col; g.fillRect(x, y, w, h); };
  const tri = (a, b, d, v) => { if (v) { F(a, 0, 0, 127, 200); F(b, 127, 0, 126, 200); F(d, 253, 0, 127, 200); } else { F(a, 0, 0, 380, 67); F(b, 0, 67, 380, 66); F(d, 0, 133, 380, 67); } };
  const K = {
    us: () => { for (let i = 0; i < 13; i++) F(i % 2 ? '#fff' : '#c8282f', 0, i * 200 / 13, 380, 200 / 13 + 1); F('#26397a', 0, 0, 160, 108); g.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let k = 0; k < 6; k++) { g.beginPath(); g.arc(14 + k * 26, 14 + r * 20, 4.2, 0, 7); g.fill(); } },
    uk: () => { F('#1f3d8a', 0, 0, 380, 200); g.strokeStyle = '#fff'; g.lineWidth = 34; g.beginPath(); g.moveTo(0, 0); g.lineTo(380, 200); g.moveTo(380, 0); g.lineTo(0, 200); g.stroke(); g.strokeStyle = '#c8282f'; g.lineWidth = 12; g.stroke(); g.strokeStyle = '#fff'; g.lineWidth = 56; g.beginPath(); g.moveTo(190, 0); g.lineTo(190, 200); g.moveTo(0, 100); g.lineTo(380, 100); g.stroke(); g.strokeStyle = '#c8282f'; g.lineWidth = 32; g.stroke(); },
    france: () => tri('#2a4a9a', '#ffffff', '#d8282f', true), italy: () => tri('#2f8a4a', '#ffffff', '#d8282f', true), mexico: () => { tri('#1f7a4a', '#ffffff', '#d8282f', true); g.fillStyle = '#9a7a3a'; g.beginPath(); g.arc(190, 100, 22, 0, 7); g.fill(); },
    germany: () => tri('#1b1b1b', '#d8282f', '#f0c030', false), germany_imp: () => tri('#1b1b1b', '#f4f4f0', '#d8282f', false), austria_hu: () => { F('#1b1b1b', 0, 0, 380, 100); F('#f2c230', 0, 100, 380, 100); }, russia: () => tri('#f4f4f0', '#1f4aa8', '#d8282f', false), serbia: () => tri('#c8282f', '#26397a', '#f4f4f0', false), ukraine: () => { F('#2a5bb8', 0, 0, 380, 100); F('#f6d22e', 0, 100, 380, 100); }, iran: () => tri('#239f40', '#f4f4f0', '#da0000', false), israel: () => { F('#f4f4f0', 0, 0, 380, 200); F('#1f4fa8', 0, 24, 380, 26); F('#1f4fa8', 0, 150, 380, 26); g.strokeStyle = '#1f4fa8'; g.lineWidth = 9; g.beginPath(); g.moveTo(190, 62); g.lineTo(226, 124); g.lineTo(154, 124); g.closePath(); g.moveTo(190, 138); g.lineTo(154, 76); g.lineTo(226, 76); g.closePath(); g.stroke(); }, pakistan: () => { F('#f4f4f0', 0, 0, 95, 200); F('#01411c', 95, 0, 285, 200); g.fillStyle = '#f4f4f0'; g.beginPath(); g.arc(235, 100, 52, 0, 7); g.fill(); g.fillStyle = '#01411c'; g.beginPath(); g.arc(255, 88, 48, 0, 7); g.fill(); }, qatar: () => { F('#f4f4f0', 0, 0, 120, 200); F('#8a1538', 120, 0, 260, 200); }, ussr: () => { F('#cc1f1f', 0, 0, 380, 200); g.fillStyle = '#f2c230'; g.fillRect(40, 30, 40, 40); }, japan_old: () => { F('#f4f4f0', 0, 0, 380, 200); g.fillStyle = '#c8282f'; g.beginPath(); g.arc(190, 100, 60, 0, 7); g.fill(); }, poland: () => { F('#ffffff', 0, 0, 380, 100); F('#d8282f', 0, 100, 380, 100); }, spain: () => { F('#d8282f', 0, 0, 380, 50); F('#f0c030', 0, 50, 380, 100); F('#d8282f', 0, 150, 380, 50); },
    denmark: () => { F('#d8282f', 0, 0, 380, 200); F('#fff', 110, 0, 36, 200); F('#fff', 0, 82, 380, 36); }, canada: () => { F('#d8282f', 0, 0, 95, 200); F('#fff', 95, 0, 190, 200); F('#d8282f', 285, 0, 95, 200); g.fillStyle = '#d8282f'; g.beginPath(); g.moveTo(190, 40); g.lineTo(212, 90); g.lineTo(250, 80); g.lineTo(220, 118); g.lineTo(232, 160); g.lineTo(190, 135); g.lineTo(148, 160); g.lineTo(160, 118); g.lineTo(130, 80); g.lineTo(168, 90); g.fill(); },
    japan: () => { F('#fff', 0, 0, 380, 200); g.fillStyle = '#d8282f'; g.beginPath(); g.arc(190, 100, 56, 0, 7); g.fill(); }, honduras: () => { F('#2a7ad8', 0, 0, 380, 67); F('#fff', 0, 67, 380, 66); F('#2a7ad8', 0, 133, 380, 67); g.fillStyle = '#2a7ad8'; for (const x of [150, 190, 230]) { g.beginPath(); g.arc(x, 100, 9, 0, 7); g.fill(); } },
    salvador: () => { F('#1f4aa8', 0, 0, 380, 67); F('#fff', 0, 67, 380, 66); F('#1f4aa8', 0, 133, 380, 67); g.fillStyle = '#6aa84a'; g.beginPath(); g.arc(190, 100, 20, 0, 7); g.fill(); }, red: () => F('#c8282f', 0, 0, 380, 200), white: () => F('#ffffff', 0, 0, 380, 200), blue: () => F('#2a4a9a', 0, 0, 380, 200),
    zanzibar: () => F('#c8282f', 0, 0, 380, 200), modena: () => { F('#ffffff', 0, 0, 380, 200); F('#d8282f', 0, 0, 380, 100); }, bologna: () => { F('#d8282f', 0, 0, 380, 200); F('#fff', 0, 0, 190, 200); }, black: () => F('#1b1b1b', 0, 0, 380, 200),
    jolly: () => { F('#1b1b1b', 0, 0, 380, 200); g.fillStyle = '#fff'; g.beginPath(); g.arc(190, 90, 36, 0, 7); g.fill(); F('#1b1b1b', 175, 86, 12, 10); F('#1b1b1b', 195, 86, 12, 10); F('#fff', 150, 150, 80, 10); },
  };
  (K[kind] || K.white)(); return (flagTexCache[kind] = c);
}
const flags = [];
function makeFlag(kind, x, y, z, w = 2.4, h = 1.26, pole = 0, ry = 0, mirror = false) {
  const g = new THREE.PlaneGeometry(w, h, 14, 8); g.translate(w / 2, 0, 0);
  const fm = new THREE.MeshToonMaterial({ gradientMap: grad, map: P.tex(flagTex(kind)), side: THREE.DoubleSide }); fm.userData.noPaint = true; const m = add(g, fm, x, y, z, world, { cast: true }); m.rotation.y = ry; if (mirror) m.scale.x = -1; m.userData.base = Float32Array.from(g.attributes.position.array); m.userData.w = w; flags.push(m);
  if (pole) m.userData.pole = add(new THREE.CylinderGeometry(0.06, 0.08, pole, 8), toon({ color: '#6b4226' }), x - 0.05, y - h / 2 - pole / 2 + h * 0.5, z, world); return m; }
// ---- sea, far hills, clouds ----
const waterU = { t: { value: 0 }, deep: { value: new THREE.Color('#2f6f8f') }, shal: { value: new THREE.Color('#5fa8bf') }, glint: { value: new THREE.Color('#e9f6ff') } };
const waterMat = new THREE.ShaderMaterial({ uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...waterU }, fog: true,
  vertexShader: `#include <fog_pars_vertex>
    varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vec4 mvPosition = viewMatrix*w; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `#include <fog_pars_fragment>
    uniform float t; uniform vec3 deep, shal, glint; varying vec3 vW;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }
    void main(){ vec2 p = vW.xz*vec2(.22,.22) + vec2(t*.12, -t*.2); float n = noise(p) * .55 + noise(p*2.1 + 7.) * .3 + noise(p*4.3 - t*.3) * .15; vec3 c = mix(deep, shal, .25 + .55*n);
      float streak = smoothstep(.70, .76, noise(vW.xz*vec2(.55,.35) + vec2(t*.3, -t*.5))); float foam = smoothstep(.82, .9, noise(vW.xz*vec2(.9,.9) + t*.4)); c = mix(c, glint, streak*.55 + foam*.5); gl_FragColor = vec4(c,1.);
      #include <fog_fragment>
    }` });
const water = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), waterMat); water.rotation.x = -Math.PI / 2; water.position.set(0, DECK - 1.4, 0); water.userData.nd = waterNd; scene.add(water);
function farHills(cx, cz, col1 = '#6f87ad', col2 = '#7d94b8', n = 14, d0 = 300) { for (let i = 0; i < n; i++) { const a = -2.9 + i * (5.8 / n), d = d0 + (i % 3) * 50, r = 70 + (i * 29) % 70, hh = 12 + (i * 13) % 26; const m = add(new THREE.SphereGeometry(1, 18, 9), toon({ color: i % 2 ? col1 : col2 }), cx + Math.cos(a) * d * 0.9, DECK - 3, cz - Math.abs(Math.sin(a)) * d - 60, world, { cast: false }); m.scale.set(r, hh, r * 0.6); } }
const clouds = [];
{ const r = P.rng(90); for (let i = 0; i < 12; i++) { const c = document.createElement('canvas'); c.width = 600; c.height = 400; const pen = new T.Pen(c.getContext('2d')); pen.ol = 0; pen.g.translate(300, 200); pen.g.scale(1.4, 1.2); pen.g.translate(-300, -200); T.fxCloud(pen, i + 1); { const cg = c.getContext('2d'); cg.save(); cg.globalCompositeOperation = 'source-atop'; const gr = cg.createLinearGradient(0, 120, 0, 330); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(190,176,236,0.55)'); cg.fillStyle = gr; cg.fillRect(0, 0, 600, 400); cg.restore(); }
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.667), new THREE.MeshBasicMaterial({ map: P.tex(c), transparent: true, fog: false, depthWrite: false })); const a = -1.2 + r() * 2.4 - Math.PI / 2, d = 420 + r() * 300; m.position.set(Math.cos(a) * d, 90 + r() * 170, Math.sin(a) * d); m.scale.setScalar(70 + r() * 90); m.userData.x0 = m.position.x; m.userData.sp = 0.5 + r() * 0.9; m.userData.ndSkip = true; m.renderOrder = -1; scene.add(m); clouds.push(m); } }
// ---- helpers for sets ----
const _rgChao = {}; let _asfFeito = false; const groundPlane = (cx, cz, w, d, mat, y = DECK, rep = 8) => { if (globalThis.ASFALTO && mat === MW.cobble) { mat = _rgChao.a || (_rgChao.a = toon({ color: '#56575d' })); if (!_asfFeito) { _asfFeito = true; for (let i = -12; i <= 12; i++) add(box(3.2, 0.02, 0.28), toon({ color: '#f2f0e6' }), cx + i * 7, y + 0.012, cz + 6.5, world); add(box(w, 0.25, 2.6), toon({ color: '#a9a8a2' }), cx, y + 0.12, cz - 9.5, world); } } else if (globalThis.REGCHAO && (mat === MW.cobble || mat === MW.marble)) { const k = mat === MW.cobble ? 'c' : 'm'; mat = _rgChao[k] || (_rgChao[k] = mat.clone()); mat.color.set(globalThis.REGCHAO); } const g = new THREE.PlaneGeometry(w, d); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * w / rep, uv.getY(i) * d / rep); const m = add(g, mat, cx, y, cz, world, { cast: false }); m.rotation.x = -Math.PI / 2; return m; };
const pineAt = (x, y, z, s = 1, parent = world) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); add(new THREE.CylinderGeometry(0.18 * s, 0.26 * s, 1.4 * s, 7), MW.trunk, 0, 0.7 * s, 0, g);
  for (let i = 0; i < 4; i++) add(new THREE.ConeGeometry((1.7 - i * 0.32) * s, 1.9 * s, 9), i % 2 ? MW.pine2 : MW.pine, 0, (1.7 + i * 1.05) * s, 0, g); g.userData.sw = rnd() * 6; trees.push(g); return g; };
const trees = [];
const tufts = []; let tuftMeshes = [];
function makeTufts(cx, cz, w, d, N, cols, keep = () => true, h = 0.5) {
  const geo = new THREE.ConeGeometry(0.045, h, 4); geo.translate(0, h / 2, 0); const mesh = new THREE.InstancedMesh(geo, toon({ color: '#ffffff' }), N); mesh.castShadow = false; mesh.receiveShadow = true; world.add(mesh); const rg = P.rng(31 + N); const list = [];
  for (let i = 0; i < N; i++) { let x, z, k = 0; do { x = cx - w / 2 + rg() * w; z = cz - d / 2 + rg() * d; k++; } while (!keep(x, z) && k < 20); list.push({ x, z, s: 0.7 + rg() * 1.0, ph: rg() * 6.28, ry: rg() * 6.28 }); mesh.setColorAt(i, new THREE.Color(cols[i % cols.length])); } mesh.instanceColor.needsUpdate = true; tuftMeshes.push({ mesh, list }); }
const _tm = new THREE.Matrix4(), _tq = new THREE.Quaternion(), _te = new THREE.Euler(), _tp = new THREE.Vector3(), _ts = new THREE.Vector3();
function updateTufts(t) { for (const { mesh, list } of tuftMeshes) { for (let i = 0; i < list.length; i++) { const u = list[i]; const wv = windAt(u.x, u.z, t); _te.set(Math.sin(t * 1.6 + u.ph) * 0.1 * (0.5 + wv) + wv * 0.55 * WX.dz, u.ry, Math.cos(t * 1.3 + u.ph) * 0.1 * (0.5 + wv) - wv * 0.55 * WX.dx); _tq.setFromEuler(_te); _tp.set(u.x, DECK, u.z); _ts.set(u.s, u.s, u.s); _tm.compose(_tp, _tq, _ts); mesh.setMatrixAt(i, _tm); } mesh.instanceMatrix.needsUpdate = true; } }
// ---- dynamic props pool (3D library objects driven by worldAt(f).props) ----
const propPool = {};
function placeProps(list) {
  for (const k in propPool) for (const o of propPool[k]) o.visible = false;
  const used = {};
  for (const p of list || []) { const n = p.asset; used[n] = (used[n] || 0); const i = used[n]++; propPool[n] = propPool[n] || []; if (!propPool[n][i]) { const o = libInst(n, 0, 0, 0); o.traverse((m) => { if (m.isMesh) m.userData.c0 = m.material.color.clone(); }); propPool[n][i] = o; }
    const o = propPool[n][i]; o.visible = n !== 'kit/fire'; /* 30/11: o fogo VIVO do fx2 (labaredas que tremem, fumaca, brasas, luz) substitui o cone parado do modelo */ o.position.set(p.x, p.y ?? DECK, p.z); o.rotation.set(p.rx || 0, p.ry || 0, p.rz || 0); o.scale.set(p.s || 1, (p.s || 1) * (p.sy ?? 1), p.s || 1);
    o.traverse((m) => { if (m.isMesh) { if (p.tint) m.material.color.set(p.tint); else if (m.userData.c0) m.material.color.copy(m.userData.c0); } });
    const t = p.t || 0; o.traverse((c) => { const nm = c.name || '';
      if (nm.startsWith('wheel')) c.rotation.x = -(p.dist || 0) / 0.45; if (nm === 'propeller' || nm === 'blades') c.rotation.z = t * 28; if (nm === 'rotor') c.rotation.y = t * 24; if (nm === 'turret') c.rotation.y = p.turret || 0; if (nm === 'barrel') { c.rotation.y = p.turret || 0; c.rotation.x = p.pitch || 0; c.position.z = (p.recoil || 0) * 0.4; } if (nm === 'body' && p.bob) c.position.y = Math.sin(t * 9) * p.bob; if (p.walk) { if (nm === 'legL') c.rotation.x = Math.sin(t * p.walk) * 0.7; if (nm === 'legR') c.rotation.x = -Math.sin(t * p.walk) * 0.7; if (nm === 'head') c.rotation.x = 0.12 * Math.sin(t * p.walk * 2); } if (p.peck && nm === 'head') c.rotation.x = 0.9 * Math.max(0, Math.sin(t * 3.2 + (p.t0 || 0)));
      // emu novo (blender/make_emu.py): joelho, pescoco que balanca/bica, corpo que sacode
      if (nm === 'shinL' && p.walk) c.rotation.x = 0.85 * Math.max(0, -Math.cos(t * p.walk)); if (nm === 'shinR' && p.walk) c.rotation.x = 0.85 * Math.max(0, Math.cos(t * p.walk));
      if (nm === 'neckp') { const w = p.walk ? 1 : 0; c.rotation.x = -0.12 * w * Math.abs(Math.sin(t * p.walk)) + 0.1 * w * Math.sin(t * p.walk * 2) + (p.peck ? 0.8 * Math.max(0, Math.sin(t * 3.2 + (p.t0 || 0))) : 0.05 * Math.sin(t * 1.7 + (p.t0 || 0))); c.rotation.z = 0.12 * Math.sin(t * (p.walk ? p.walk * 0.5 : 1.3) + (p.t0 || 0)); }
      /* removido: mexer na posicao do no 'body' descolava o corpo do pescoco/pernas */ }); }
}
// ---- main per-frame world hook ----
function worldState(W, f) {
  const t = f / 30; waterU.t.value = t;
  flags.forEach((m, i) => { const b = m.userData.base, p = m.geometry.attributes.position, w = m.userData.w; const wd = windAt(m.position.x, m.position.z, t);
    for (let k = 0; k < p.count; k++) { const x = b[k * 3], y = b[k * 3 + 1]; p.setZ(k, Math.sin((x / w) * 5.0 - t * (3 + 5 * wd) + i) * (0.12 + 0.34 * wd) * (x / w)); p.setY(k, y - Math.abs(Math.sin((x / w) * 3 - t * (2 + 3 * wd) + i)) * (0.03 + 0.08 * wd) * (x / w)); } p.needsUpdate = true; m.geometry.computeVertexNormals(); });
  trees.forEach((g) => { const wd = windAt(g.position.x, g.position.z, t); g.rotation.z = Math.sin(t * 1.1 + g.userData.sw) * 0.012 * (0.5 + wd) - wd * 0.035 * WX.dx; g.rotation.x = Math.cos(t * 0.9 + g.userData.sw) * 0.01 * (0.5 + wd) + wd * 0.035 * WX.dz; });
  clouds.forEach((c) => { const sp = c.userData.sp * (0.8 + WX.wind * 0.6); let x = c.userData.x0 + f * sp * 0.33; x = ((x + 700) % 1400 + 1400) % 1400 - 700; c.userData.rx = x; if (c.userData.rz === undefined) c.userData.rz = c.position.z; c.material.opacity = 0.96; });
  updateTufts(t); for (const u of UPD) u(W, f, t); placeProps(W.props);
}
function sceneryUpdate() {}
const rx2 = 0;
const SETDEF = {};
// SET countryside: meadows, dirt road, hedgerows, forest backdrop, a hill, a river with a pontoon bridge, a village, haystacks. Flat ground at DECK.
SETDEF.countryside = (X) => {
  const G = (cx, cz, w, d, mat, y = DECK, rep = 8) => groundPlane(X + cx, cz, w, d, mat, y, rep);
  G(0, 20, 220, 60, MW.grass); G(0, -22, 220, 56, MW.grass); G(0, -76, 220, 52, MW.grass);            // south bank | middle | north bank (river gap between z -50..-62 -> see water below)
  G(0, 14, 220, 6.5, MW.dirt, DECK + 0.03, 6);                                                         // road
  for (const s of [-1, 1]) add(box(220, 1.6, 1.2), toon({ color: '#6b5a3a' }), X, DECK - 0.8, -50.6 - (s > 0 ? 12.2 : 0), world, { cast: false });   // river banks
  // pontoon bridge across the river (along z) at x = +10
  for (let i = 0; i < 12; i++) add(box(4.6, 0.25, 1.05), MW.plank, X + 10, DECK + 0.05, -50.2 - i * 1.0, world); for (let i = 0; i < 6; i++) add(new THREE.CylinderGeometry(0.7, 0.7, 5, 10), toon({ color: '#6a6e5a' }), X + 10, DECK - 0.35, -51 - i * 2.2, world).rotation.z = Math.PI / 2;
  // hill with trees for the spy
  const hill = add(new THREE.SphereGeometry(1, 20, 12), MW.grass, X - 22, DECK - 0.2, -30, world); hill.scale.set(9, 3.4, 8);
  // hedgerows + oaks + pines
  for (let i = 0; i < 34; i++) { const x = -52 + i * 3.1; add(new THREE.SphereGeometry(1.1 + (i % 3) * 0.2, 9, 7), toon({ color: ['#4a8a38', '#3f7a32', '#5a9a40'][i % 3] }), X + x, DECK + 0.6, -36, world).scale.y = 0.8; }
  const rf = P.rng(66); for (let i = 0; i < 26; i++) { const x = -70 + rf() * 140, z = -80 - rf() * 40; pineAt(X + x, DECK, z, 1.1 + rf() * 0.9); }
  for (let i = 0; i < 14; i++) { const sgn = i % 2 ? 1 : -1, x = sgn * (50 + rf() * 40), z = 20 + rf() * 40; const o = libInst('nature/tree_oak', X + x, DECK, z, rf() * 6, 1.1 + rf() * 0.5); o.userData.sw = rf() * 6; trees.push(o); }
  for (const [x, z, n] of [[22, -44, 'buildings/house_small'], [30, -46, 'buildings/house_two'], [40, -45, 'buildings/church'], [-50, -90, 'buildings/barn'], [-42, -92, 'buildings/windmill']]) libInst(n, X + x, DECK, z, 0.2, 1.4);
  for (let i = 0; i < 5; i++) libInst('nature/haybale', X + 30 + i * 2.6, DECK, 4 + (i % 2) * 3, rf() * 6, 1.2);
  makeTufts(X, -10, 180, 100, 2600, ['#6fae43', '#5fa03a', '#86c456', '#7ab648'], (x, z) => !(z > 10.5 && z < 17.5) && !(z < -49 && z > -63), 0.5);
  farHills(X, -150, '#7d93b8', '#8aa0c4', 14, 260);
  // inflation yard: compressor + hose, tire tracks layer
  const yard = new THREE.Group(); world.add(yard); const comp = new THREE.Group(); comp.position.set(X + 3.4, DECK, 3.4); yard.add(comp); add(box(1.3, 0.9, 0.9), toon({ color: '#d9822b' }), 0, 0.7, 0, comp); add(new THREE.CylinderGeometry(0.28, 0.28, 0.16, 12), MW.dark, 0.6, 0.3, 0.5, comp).rotation.z = Math.PI / 2; add(new THREE.CylinderGeometry(0.28, 0.28, 0.16, 12), MW.dark, -0.6, 0.3, 0.5, comp).rotation.z = Math.PI / 2; add(box(0.9, 0.18, 0.5), MW.dark, 0, 1.25, 0, comp);
  const hose = (x0, z0, x1, z1) => { const a = new THREE.Vector3(x0, 0.2, z0), b = new THREE.Vector3(x1, 1.0, z1), d = b.clone().sub(a), len = d.length(); const m = add(new THREE.CylinderGeometry(0.07, 0.07, len, 6), toon({ color: '#2b2b30' }), 0, 0, 0, world, { cast: false }); m.position.copy(a.clone().add(b).multiplyScalar(0.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); m.position.y += DECK; yard.add(m); return m; };
  hose(X + 3.4, 3.4, X + 0.8, 1.0);
  const trk = []; for (const dx of [-0.95, 0.95]) { const m = add(box(0.5, 0.03, 1), toon({ color: '#4a3b2a' }), X + dx, DECK + 0.05, 8, world, { cast: false }); trk.push(m); }
  SETDEF._cs = { X, trk, yard };
  UPD.push((W, f, t) => { const k = SETDEF._cs; k.yard.visible = !!W.yard; const tr = W.tracks || 0; k.trk.forEach((m) => { m.scale.z = Math.max(0.001, tr * 14); m.position.z = 8 - 0 - tr * 7 + 7; m.visible = tr > 0.01; }); });
};
// SET harbor: wooden pier over open sea (the water plane shows), crates, a ship, lighthouse.
SETDEF.harbor = (X) => {
  groundPlane(X, -80, 600, 340, toon({ color: '#2f86b8' }), DECK - 1.2, 8); for (let i = 0; i < 24; i++) { const w = add(box(5 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#e8f6ff' }), X - 40 + (i * 7) % 90, DECK - 1.15, -6 - (i * 13) % 70, world, { cast: false }); w.userData.wv = i; }
  if (globalThis.PRAIA) {   /* PRAIA DE AREIA (desembarque, batalha na praia): areia ate a agua, espuma das ondas, dunas atras; sem pier */
    groundPlane(X, 12, 600, 64, toon({ color: '#ead6a0' }), DECK, 8); groundPlane(X, -21.5, 600, 3, toon({ color: '#d8c084' }), DECK - 0.02, 8);
    for (let i = 0; i < 30; i++) { const w = add(box(6 + (i % 4) * 2, 0.05, 0.35), toon({ color: '#f4fbff' }), X - 60 + i * 4.3, DECK - 0.6, -23.5 - (i % 3) * 1.2, world, { cast: false }); w.userData.wv = i; }
    for (let i = 0; i < 12; i++) { const d = add(new THREE.SphereGeometry(1, 16, 10), toon({ color: i % 2 ? '#e2cc92' : '#dcc489' }), X - 60 + i * 11, DECK - 2.2, 34 + (i % 3) * 6, world); d.scale.set(9, 4, 6); }
    for (let i = 0; i < 9; i++) libInst('nature/tree_palm', X - 56 + i * 14, DECK, 30 + (i % 2) * 8, i, 1.3);
    farHills(X, -150, '#7d93b8', '#8aa0c4', 12, 300); return; }
  for (let i = 0; i < 40; i++) add(box(3.2, 0.25, 7), MW.plank, X - 38 + i * 3.25, DECK - 0.05, 4, world);
  add(box(130, 1.4, 22), toon({ color: '#b9b3a6' }), X + 26, DECK - 0.75, -10.4, world); add(box(130, 0.3, 0.6), toon({ color: '#8f897c' }), X + 26, DECK + 0.1, -21.2, world);   /* cais de pedra atras do pier: tropa e multidao nao pisam na agua */
  for (let i = 0; i < 14; i++) add(new THREE.CylinderGeometry(0.3, 0.3, 3.0, 8), MW.trunk, X - 36 + i * 5.6, DECK - 1.6, 7.2, world);
  for (let i = 0; i < 6; i++) libInst('crate', X - 30 + i * 11, DECK, -3 - (i % 2) * 1.5, 0.1 * i, 1.1);
  if (!globalThis.SEM_NAVIO) libInst('ship', X + 4, DECK - 1.2, -26, 0.1, 0.8);   /* 19/11: historia moderna sem navio na narracao nao ganha navio de guerra no cais */ libInst('buildings/lighthouse', X - 48, DECK - 0.3, -10, 0, 1.4);
  farHills(X, -150, '#7d93b8', '#8aa0c4', 12, 300);
};
UPD.push((W, f, t) => { world.children.forEach((m) => { if (m.userData && m.userData.wv !== undefined) { m.position.x += Math.sin(t * 0.6 + m.userData.wv) * 0.01; m.scale.x = 1 + 0.25 * Math.sin(t * 1.3 + m.userData.wv * 2); } }); });
// More sets: arctic, palace (Zanzibar shore), jungle, medieval, street, hall, stadium.
SETDEF.arctic = (X) => {
  groundPlane(X, 0, 300, 220, MW.snow, DECK, 8); groundPlane(X, -30, 120, 60, toon({ color: '#a9c2f2' }), DECK + 0.02, 8);
  const rf = P.rng(21); for (let i = 0; i < 22; i++) libInst('nature/rocks', X + (rf() - 0.5) * 180, DECK, -10 - rf() * 70, rf() * 6, 1.6 + rf() * 2.2);
  const h = add(new THREE.SphereGeometry(1, 20, 12), toon({ color: '#92aee6' }), X, DECK - 1, -80, world); h.scale.set(60, 14, 30);
  if (typeof SPEC_FLAGS !== 'undefined' && SPEC_FLAGS) { makeFlag('canada', X - 9, DECK + 3.4, -3, 2.2, 1.2, 3.4, 0); makeFlag('denmark', X + 9, DECK + 3.4, -3, 2.2, 1.2, 3.4, 0); }   /* bandeiras so' quando o roteiro pede (elas apareciam em qualquer cena de neve) */ makeTufts(X, 0, 200, 120, 500, ['#e8f0f8', '#d6e4f0'], () => true, 0.2); farHills(X, -150, '#a9bfd8', '#b9cde4', 18, 300);
};
SETDEF.palace = (X) => {
  groundPlane(X, 0, 300, 220, MW.sand, DECK, 8); groundPlane(X, 40, 300, 60, toon({ color: '#d4bd88' }), DECK + 0.02, 8);
  const rf = P.rng(33); for (let i = 0; i < 16; i++) libInst('nature/tree_palm', X + (rf() - 0.5) * 160, DECK, -30 - rf() * 40, rf() * 6, 1.6);
  libInst('buildings/castle_tower', X - 12, DECK, -55, 0, 1.6); libInst('buildings/house_two', X + 6, DECK, -56, 0, 1.3); libInst('buildings/house_two', X + 22, DECK, -58, 0, 1.2);
  libInst('buildings/church', X - 34, DECK, -60, 0.2, 1.2); farHills(X, -150, '#9ab8b0', '#aac8c0', 10, 300);
};
SETDEF.jungle = (X) => {
  groundPlane(X, 0, 300, 220, toon({ color: '#3a6a2e' }), DECK, 8); groundPlane(X, 10, 300, 8, toon({ color: '#6a5a3a' }), DECK + 0.03, 6);
  const rf = P.rng(44);
  for (let i = 0; i < 44; i++) { const g = new THREE.Group(); const x = (rf() - 0.5) * 140, z = -10 - rf() * 80 + (i % 6 === 0 ? 46 : 0); g.position.set(X + x, DECK, z); world.add(g); const s = 1.1 + rf() * 1.0;
    add(new THREE.CylinderGeometry(0.22 * s, 0.34 * s, 5 * s, 7), toon({ color: '#6a4a32' }), 0, 2.5 * s, 0, g);
    for (let k = 0; k < 4; k++) add(new THREE.SphereGeometry((1.5 + (k % 2) * 0.5) * s, 9, 7), toon({ color: ['#2f7a30', '#3f8a3a', '#25702c', '#4a9a40'][k] }), (k - 1.5) * 1.1 * s, 5.4 * s + (k % 2) * 0.7 * s, (k % 3 - 1) * 0.8 * s, g); }
  for (let i = 0; i < 28; i++) libInst('nature/bush', X + (rf() - 0.5) * 120, DECK, -10 - rf() * 40 + (i % 3 === 0 ? 30 : 0), rf() * 6, 1.6 + rf());
  makeTufts(X, 0, 200, 140, 2600, ['#3f8a3a', '#2f7a30', '#52a044'], () => true, 0.6); farHills(X, -150, '#5a8a6a', '#6a9a7a', 16, 300);
};
SETDEF.medieval = (X) => {
  const cobW = MW.cobble.clone(); cobW.color.set('#ffd9bd');   // warm the grey cobbles (the square was the least colourful ground)
  groundPlane(X, 0, 300, 220, cobW, DECK, 10); groundPlane(X, -60, 300, 100, MW.grass, DECK + 0.01, 10); makeFlag('modena', X - 10, DECK + 3.4, -6, 2.2, 1.2, 3.4, 0); makeFlag('bologna', X + 10, DECK + 3.4, -6, 2.2, 1.2, 3.4, 0); libInst('nature/fountain', X + 12, DECK, 2, 0, 0.8);
  for (let i = 0; i < 9; i++) libInst('buildings/house_small', X - 70 + i * 17, DECK, -50 - (i % 2) * 6, 0.1 * i, 1.0);
  libInst('buildings/castle_tower', X - 34, DECK, -80, 0, 1.0); libInst('buildings/castle_tower', X + 40, DECK, -84, 0, 1.0); libInst('buildings/church', X + 4, DECK, -78, 0, 1.0);
  for (let i = 0; i < 16; i++) libInst('nature/tree_oak', X + (i % 2 ? 1 : -1) * (30 + (i * 7) % 40), DECK, -20 - (i * 5) % 30, i, 1.2);
  makeTufts(X, -60, 200, 60, 600, ['#6fae43', '#5fa03a'], () => true, 0.45); farHills(X, -150, '#7d93b8', '#8aa0c4', 14, 300);
};
SETDEF.street = (X) => {
  groundPlane(X, 0, 300, 220, MW.cobble, DECK, 10);
  for (let i = 0; i < 9; i++) { libInst(i % 3 === 0 ? 'buildings/shop' : 'buildings/house_two', X - 60 + i * 14, DECK, -36 - (i % 2) * 4, 0, 1.0); libInst(i % 2 ? 'buildings/apartment' : 'buildings/house_blue', X - 60 + i * 14, DECK, -70, 0, 1.0); }
  for (let i = 0; i < 6; i++) libInst('nature/lamppost', X - 30 + i * 12, DECK, -14, 0, 1.2);
  farHills(X, -150, '#9aa4b8', '#aab4c8', 8, 300);
};
SETDEF.hall = (X) => {
  groundPlane(X, 0, 120, 100, MW.marble, DECK, 8);
  for (const sx of [-1, 1]) for (let i = 0; i < 6; i++) { add(new THREE.CylinderGeometry(0.6, 0.6, 9, 14), MW.stone, X + sx * 12, DECK + 4.5, 8 - i * 9, world); }
  add(box(120, 14, 1), MW.stone, X, DECK + 7, -44, world); add(box(1, 14, 100), MW.stone, X - 24, DECK + 7, 0, world); add(box(1, 14, 100), MW.stone, X + 24, DECK + 7, 0, world);
  for (let i = 0; i < 6; i++) { add(box(8, 0.3, 2.2), MW.wood, X - 16 + (i % 2) * 28 - 6, DECK + 0.6, -6 - Math.floor(i / 2) * 5, world); }
  add(box(6, 0.4, 3), MW.wood, X, DECK + 0.6, -18, world); add(box(6, 6, 0.5), toon({ color: '#7a1c1c' }), X, DECK + 4, -22, world);
};
SETDEF.stadium = (X) => {
  groundPlane(X, 0, 200, 140, MW.grass, DECK, 4);
  /* CAMPO DE FUTEBOL DE VERDADE (ordem do Gibson 21/11): gramado listrado, linhas brancas oficiais (limite, meio de campo, circulo central, areas, marca do penalti, meia-lua), dois gols. Proporcao 105x68 (aqui 80x52), eixo maior no X. */
  if (globalThis.CAMPO_FUTEBOL) { const PL = 80, PW = 52, PZ = 10, Y1 = DECK + 0.02, Y2 = DECK + 0.045, LW = 0.32, white = MW.white;
    for (let i = 0; i < 10; i++) add(box(PL / 10, 0.02, PW), toon({ color: i % 2 ? '#4aa63a' : '#5cb848' }), X - PL / 2 + PL / 20 + i * PL / 10, Y1, PZ, world);   /* faixas do gramado */
    const L = (cx, cz, w, d) => add(box(w, 0.03, d), white, X + cx, Y2, cz, world);
    L(0, PZ - PW / 2, PL, LW); L(0, PZ + PW / 2, PL, LW); L(-PL / 2, PZ, LW, PW); L(PL / 2, PZ, LW, PW); L(0, PZ, LW, PW);   /* limite + linha do meio */
    const ring = (cx, cz, r0, r1, a0, a1) => { const m = new THREE.Mesh(new THREE.RingGeometry(r0, r1, 56, 1, a0, a1 - a0), white); m.rotation.x = -Math.PI / 2; m.position.set(X + cx, Y2, cz); world.add(m); return m; };
    ring(0, PZ, 7.0 - LW / 2, 7.0 + LW / 2, 0, Math.PI * 2); { const dot = new THREE.Mesh(new THREE.CircleGeometry(0.45, 20), white); dot.rotation.x = -Math.PI / 2; dot.position.set(X, Y2, PZ); world.add(dot); }   /* circulo central */
    for (const sx of [-1, 1]) {
      const gx = sx * PL / 2, ax = gx - sx * 12.7 / 2, bx = gx - sx * 4.2 / 2;
      L(sx * (PL / 2 - 12.7), PZ, LW, 31); L(ax * 0 + sx * (PL / 2 - 12.7 / 2), PZ - 15.5, 12.7, LW); L(sx * (PL / 2 - 12.7 / 2), PZ + 15.5, 12.7, LW);   /* grande area */
      L(sx * (PL / 2 - 4.2), PZ, LW, 14); L(sx * (PL / 2 - 4.2 / 2), PZ - 7, 4.2, LW); L(sx * (PL / 2 - 4.2 / 2), PZ + 7, 4.2, LW);   /* pequena area */
      { const dot = new THREE.Mesh(new THREE.CircleGeometry(0.4, 16), white); dot.rotation.x = -Math.PI / 2; dot.position.set(X + sx * (PL / 2 - 8.5), Y2, PZ); world.add(dot); }   /* marca do penalti */
      ring(sx * (PL / 2 - 8.5), PZ, 7.0 - LW / 2, 7.0 + LW / 2, sx > 0 ? Math.PI * 0.5 + 0.9 : -Math.PI * 0.5 + 0.9, sx > 0 ? Math.PI * 1.5 - 0.9 : Math.PI * 0.5 - 0.9);   /* meia-lua */
      /* GOL: duas traves, travessao e rede */
      for (const dz of [-3.7, 3.7]) add(new THREE.CylinderGeometry(0.1, 0.1, 2.6, 10), white, X + gx, DECK + 1.3, PZ + dz, world);
      add(box(0.2, 0.2, 7.5), white, X + gx, DECK + 2.6, PZ, world);
      add(box(2.2, 0.03, 7.5), toon({ color: '#e8e8e8' }), X + gx + sx * 1.1, DECK + 0.05, PZ, world);
      for (let k = 0; k < 8; k++) add(box(0.04, 2.5, 0.04), toon({ color: '#e8e8e8' }), X + gx + sx * 2.2, DECK + 1.25, PZ - 3.5 + k, world);
    }
  }
  const NR = 8, Z0 = -18, DZ = 2.7, DY = 1.8;   /* ARQUIBANCADA LOTADA (ordem do Gibson 19/11): 9 degraus altos e perto do campo */
  for (let r = 0; r < NR; r++) add(box(170, DY, DZ + 0.05), toon({ color: r % 2 ? '#8e8e96' : '#9a9aa2' }), X, DECK + DY / 2 + r * DY, Z0 - r * DZ, world);
  add(box(170, 3.5, 1), toon({ color: '#c8c8d0' }), X, DECK + 0.6, Z0 + DZ / 2 + 0.6, world);   /* mureta na beira do campo */
  add(box(170, 2.2, 0.6), toon({ color: '#27408b' }), X, DECK + NR * DY + 1.6, Z0 - NR * DZ, world);   /* faixa do alto */
  for (const sx of [-1, 1]) { add(new THREE.CylinderGeometry(0.1, 0.1, 3, 8), MW.white, X + sx * 24, DECK + 1.5, 0, world); add(new THREE.CylinderGeometry(0.1, 0.1, 3, 8), MW.white, X + sx * 24, DECK + 3, 3, world).rotation.x = Math.PI / 2; }
  /* TORCIDA: atlas com 10 torcedores x 2 quadros (bracos para cima / acenando, gritando, rindo) desenhados com o MESMO tracado dos personagens; centenas de copias na GPU pulando fora de fase */
  const NV = 10, CWp = 300, CHp = 500, cv = document.createElement('canvas'); cv.width = NV * CWp; cv.height = 2 * CHp; const g = cv.getContext('2d');
  const camis = ['#d8282f', '#27408b', '#f1ece0', '#e8c45a', '#2f8a4a', '#7b5ac9', '#e07a2a', '#1f2f5c', '#c25a7a', '#3aa0c8'], cab = ['#2b2018', '#5a3a24', '#e8c45a', '#1b1b1f', '#8a4f1c'];
  for (let v = 0; v < NV; v++) for (let q = 0; q < 2; q++) {
    const o = { jacket: camis[v], pants: ['#3b3f52', '#2a2a30', '#4a5a7a'][v % 3], boots: '#2a2a30', skin: T.SKINS[v % T.SKINS.length], hat: v % 4 === 3 ? 'cap' : 'hair', hair: cab[v % 5], hatColor: camis[(v + 3) % NV] };
    g.setTransform(CWp / 600, 0, 0, CHp / 1000, v * CWp, q * CHp);
    try { T.bodyFront(new T.Pen(g), o, { blink: false, mode: 'stand', phase: 0, expr: q ? (v % 2 ? 'shout' : 'laugh') : (v % 2 ? 'laugh' : 'grin'), gest: q ? 'wave2' : 'up', gk: 1, gt: v * 0.3, tilt: (v % 3 - 1) * 5 }); } catch (e) { console.warn('torcida', e); }
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const FH = 2.5, geo = new THREE.PlaneGeometry(FH * 0.6, FH); geo.translate(0, FH / 2, 0);
  const pos = [], cell = [], ph = []; const rf = P.rng(77);
  for (let r = 0; r < NR; r++) for (let x = -84; x <= 84; x += 0.95) { pos.push(X + x + (rf() - 0.5) * 0.3, DECK + (r + 1) * DY - 0.15, Z0 - r * DZ + 0.2 + (rf() - 0.5) * 0.3); cell.push(Math.floor(rf() * NV)); ph.push(rf() * 6.283); }
  const N = cell.length, ig = new THREE.InstancedBufferGeometry(); ig.index = geo.index; ig.setAttribute('position', geo.attributes.position); ig.setAttribute('uv', geo.attributes.uv);
  ig.setAttribute('ofs', new THREE.InstancedBufferAttribute(new Float32Array(pos), 3)); ig.setAttribute('cell', new THREE.InstancedBufferAttribute(new Float32Array(cell), 1)); ig.setAttribute('ph', new THREE.InstancedBufferAttribute(new Float32Array(ph), 1)); ig.instanceCount = N;
  const uT = { value: 0 }, VS = `attribute vec3 ofs; attribute float cell, ph; uniform float tt; varying vec2 vUv; varying float vD;
    void main(){ float k = step(.5, fract(tt * .9 + ph / 6.283)); vUv = vec2((cell + uv.x) / ${NV}.0, (uv.y + (1. - k)) / 2.);
      vec3 p = position; float sw = sin(tt * 5. + ph) * .09; p.x += sw * p.y * .25;
      vec4 mv = modelViewMatrix * vec4(ofs + vec3(0., abs(sin(tt * 7. + ph)) * .32, 0.), 1.); mv.xy += p.xy; vD = -mv.z; gl_Position = projectionMatrix * mv; }`;
  const mat = new THREE.ShaderMaterial({ uniforms: { map: { value: tex }, tt: uT }, vertexShader: VS, side: THREE.DoubleSide,
    fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ vec4 c = texture2D(map, vUv); if (c.a < .5) discard; gl_FragColor = vec4(c.rgb * .96, 1.); }` });
  mat.toneMapped = false;
  const nd = new THREE.ShaderMaterial({ uniforms: { map: { value: tex }, tt: uT }, vertexShader: VS, side: THREE.DoubleSide,
    fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if (texture2D(map, vUv).a < .5) discard; gl_FragColor = vec4(0., 0., 0., vD); }` });
  const crowd = new THREE.Mesh(ig, mat); crowd.frustumCulled = false; crowd.userData.nd = nd; crowd.castShadow = false; world.add(crowd);
  UPD.push((W, f, t) => { uT.value = t; });
  makeTufts(X, 0, 190, 130, 1800, ['#4f9a3e', '#5aa844'], () => true, 0.2); farHills(X, -150, '#8a96b8', '#9aa6c8', 8, 300);
};
// SET mountain: rocky war-torn slope (Monte Cassino): grey-brown rock ground, boulders, dead trees, ruins, sandbags, smoke-grey sky.
SETDEF.mountain = (X) => {
  groundPlane(X, 0, 300, 220, toon({ color: '#8c8478' }), DECK, 8); groundPlane(X, 12, 300, 10, toon({ color: '#7a6e5e' }), DECK + 0.03, 6);
  const rf = P.rng(55); makeTufts(X, 0, 240, 160, 900, ['#7f8a5a', '#6e7a4e', '#8c9660'], () => true, 0.3);
  for (let i = 0; i < 70; i++) libInst('nature/rocks', X + (rf() - 0.5) * 120, DECK, -12 - rf() * 50 + (i % 3 === 0 ? 40 : 0), rf() * 6, 0.7 + rf() * 1.6);
  for (let i = 0; i < 18; i++) { const w = add(box(1.6 + rf(), 0.5 + rf() * 0.6, 0.5), toon({ color: '#9a9488' }), X + (rf() - 0.5) * 70, DECK + 0.3, -6 - rf() * 22, world); w.rotation.y = rf() * 3; }
  for (let i = 0; i < 14; i++) { const g = new THREE.Group(); g.position.set(X + (rf() - 0.5) * 160, DECK, -16 - rf() * 40); world.add(g); add(new THREE.CylinderGeometry(0.1, 0.2, 2.6, 6), toon({ color: '#4a3a30' }), 0, 1.3, 0, g); }
  for (let i = 0; i < 6; i++) libInst('war/sandbags', X - 14 + i * 5, DECK, 8 + (i % 2) * 2, 0, 1.4);
  const hill = add(new THREE.SphereGeometry(1, 20, 12), toon({ color: '#8f8576' }), X, DECK - 1, -90, world); hill.scale.set(70, 26, 40);
  libInst('buildings/castle_tower', X + 8, DECK + 20, -86, 0, 1.6); libInst('buildings/church', X - 12, DECK + 18, -88, 0.3, 1.4);
  farHills(X, -170, '#8a8c92', '#9a9ca2', 18, 300);
};
// SET outback: red dirt, wheat fields (wind), eucalyptus, fences, rocks, windmill pump, farm, distant red ranges.
SETDEF.outback = (X) => {
  const red = toon({ color: '#b87a52' }), red2 = toon({ color: '#a86a44' });
  groundPlane(X, 0, 300, 220, red, DECK, 8);
  groundPlane(X, -22, 90, 34, toon({ color: '#d8a640' }), DECK + 0.02, 8);                         // wheat field bed
  groundPlane(X, 22, 300, 8, red2, DECK + 0.03, 6);                                                // dirt track
  const rf = P.rng(88);
  makeTufts(X, -22, 90, 34, 5200, ['#e8c14a', '#f0cd5a', '#d9a93a', '#f3d96e'], () => true, 0.9);   // wheat, wind-driven
  makeTufts(X, 10, 240, 60, 1800, ['#b9a25a', '#a8934e', '#c9b36a'], (x, z) => !(z > 18 && z < 26), 0.45);
  for (let i = 0; i < 16; i++) { const sg = i % 2 ? 1 : -1, x = sg * (14 + rf() * 70), z = -50 - rf() * 40 + (rf() > 0.7 ? 80 : 0); const g = new THREE.Group(); g.position.set(X + x, DECK, z); world.add(g); const s = 1 + rf() * 0.8;
    add(new THREE.CylinderGeometry(0.2 * s, 0.32 * s, 3.4 * s, 7), toon({ color: '#9a8a78' }), 0, 1.7 * s, 0, g);
    for (let k = 0; k < 3; k++) add(new THREE.SphereGeometry(1.2 * s, 9, 7), toon({ color: ['#7d9a6a', '#6f8c5e', '#8aa874'][k] }), (k - 1) * 1.0 * s, 3.8 * s + (k % 2) * 0.5, (k % 2) * 0.6, g); }
  for (let i = 0; i < 14; i++) { const o = libInst('nature/rocks', X + (rf() - 0.5) * 200, DECK, -40 - rf() * 40 + (i % 3 ? 70 : 0), rf() * 6, 1.4 + rf() * 1.6); o.userData.c0 = o.userData.c0; }
  for (let i = 0; i < 24; i++) libInst('nature/picket_fence', X - 46 + i * 3.8, DECK, -5.6, 0, 1.6);
  for (const [x, z, n] of [[-30, -60, 'buildings/barn'], [-18, -62, 'buildings/windmill'], [34, -58, 'buildings/house_small']]) libInst(n, X + x, DECK, z, 0.2, 1.5);
  for (let i = 0; i < 10; i++) libInst('nature/bush', X + (rf() - 0.5) * 160, DECK, 28 + rf() * 20, rf() * 6, 1.1);
  farHills(X, -140, '#c8845a', '#d49a6a', 16, 280);
};
// CENARIOS EXCLUSIVOS do video euairan - EUA x Ira (1979-2026). Fonte: referencias/euairan/folha4_pesquisa.md
// Teera 1979 (embaixada dos EUA e Torre Azadi), Golfo Persico 1988 (plataforma, fragata iraniana, destroier americano), estrada do aeroporto de Bagda 2020,
// base aerea americana no deserto (Al Asad / Al Udeid), montanha de Fordow, Teera 2026 (Torre Milad), Estreito de Ormuz (petroleiros, porta-avioes, minas),
// sala de negociacao (mediacao do Paquistao e do Catar, junho de 2026).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _ir = (n) => 'kit/v_euairan_' + n;
SET_ASSETS.v_euairan_teera79 = ['embaixada', 'azadi', 'predio2'].map(_ir);
SET_ASSETS.v_euairan_golfo = ['plataforma', 'fragata_ira', 'destroier'].map(_ir);
SET_ASSETS.v_euairan_bagda = ['tamareira', 'torre_aeroporto'].map(_ir);
SET_ASSETS.v_euairan_base = ['hangar', 'patriot', 'bunker', 'tamareira'].map(_ir);
SET_ASSETS.v_euairan_fordow = ['fordow'].map(_ir);
SET_ASSETS.v_euairan_teera26 = ['milad', 'predio', 'predio2'].map(_ir);
SET_ASSETS.v_euairan_ormuz = ['petroleiro', 'porta_avioes', 'mina'].map(_ir);
SET_ASSETS.v_euairan_paz = ['mesa_paz'].map(_ir);
const _irchao = (X, z, w, d, col, rep = 8) => groundPlane(X, z, w, d, toon({ color: col }), DECK, rep);
const _irmar = (X, z, w, d, col = '#2f7f9a', y = -1.5) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 40; i++) { const m = add(box(4 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#d8ecf5' }), X - 100 + (i * 41) % 200, DECK + y + 0.05, z - 3 - (i * 13) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 900; } };
const _irmontes = (X, z, cols, n = 9, h0 = 18, hv = 22) => { const r = P.rng(z * 7 + n); for (let i = 0; i < n; i++) { const m = add(new THREE.ConeGeometry(1, 1, 7), toon({ color: cols[i % cols.length] }), X - 300 + i * 600 / n + r() * 30, DECK - 2, z - 80 - r() * 50, world, { cast: false }); m.scale.set(50 + r() * 40, h0 + r() * hv, 40); m.position.y += m.scale.y / 2; } };
const _irfum = (X, pts, col = '#3a3a3e') => { for (const [x, z, h] of pts) for (let k = 0; k < 6; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: k % 2 ? col : '#55555a' }), X + x + Math.sin(k) * 1.5 + k * 0.8, DECK + 2 + k * h / 6, z, world, { cast: false }); m.scale.setScalar(2 + k * 0.7); } };

SETDEF['v_euairan_teera79'] = (X) => {   // Teera, 04/11/1979: rua em frente ao muro da embaixada americana, Torre Azadi ao fundo, Alborz nevados
  groundPlane(X, 2, 300, 50, toon({ color: '#6a6a6c' }), DECK, 8);   // asfalto liso em frente ao muro (sem a calcada automatica de 25 cm, onde a multidao afundava)
  libInst(_ir('embaixada'), X + 2, DECK, -12, 0, 1.0);
  libInst(_ir('azadi'), X - 30, DECK, -70, 0.3, 1.2);
  for (let i = 0; i < 4; i++) libInst(_ir('predio2'), X + 24 + i * 13, DECK, -22 - (i % 2) * 4, 0, 0.9);
  makeFlag('iran', X - 10, DECK + 6, -8, 2.2, 1.2, 6); _irmontes(X, -170, ['#8a8a9a', '#9a9aaa']);
  for (let i = 0; i < 8; i++) add(new THREE.ConeGeometry(4, 3, 7), toon({ color: '#f4f4f8' }), X - 260 + i * 70, DECK + 20, -280, world, { cast: false });
};
SETDEF['v_euairan_golfo'] = (X) => {   // Golfo Persico, 18/04/1988 (Operacao Praying Mantis): mar aberto, plataforma de petroleo, fragata iraniana em chamas, destroier americano
  groundPlane(X, 4, 300, 20, toon({ color: '#8a8a86' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#6a6a66' }), X, DECK - 0.5, -6.2, world); _irmar(X, -7, 500, 300);
  libInst(_ir('plataforma'), X - 26, DECK - 1.5, -50, 0, 1.2); libInst(_ir('fragata_ira'), X + 14, DECK - 1.5, -36, 0.3, 1.1); libInst(_ir('destroier'), X - 6, DECK - 1.5, -70, -0.2, 1.1);
  _irfum(X, [[14, -36, 26]], '#1f1f22');
};
SETDEF['v_euairan_bagda'] = (X) => {   // estrada do aeroporto de Bagda, noite de 03/01/2020: asfalto, tamareiras, torre de controle, postes
  _irchao(X, 0, 300, 120, '#c8b48a'); groundPlane(X, -4, 300, 7, toon({ color: '#4a4a4c' }), DECK + 0.01, 8);
  for (let i = 0; i < 30; i++) add(box(2.2, 0.01, 0.18), toon({ color: '#e8e8e0' }), X - 120 + i * 8, DECK + 0.02, -4, world, { cast: false });
  for (let i = 0; i < 14; i++) libInst(_ir('tamareira'), X - 60 + i * 9, DECK, -9.5 - (i % 2) * 2, i, 1 + (i % 3) * 0.1);
  libInst(_ir('torre_aeroporto'), X + 20, DECK, -40, 0, 1.0);
  for (let i = 0; i < 10; i++) { add(box(0.12, 5, 0.12), toon({ color: '#6a6a6a' }), X - 50 + i * 11, DECK + 2.5, -7.8, world); add(box(0.6, 0.3, 0.4), toon({ color: '#ffe8a0' }), X - 50 + i * 11, DECK + 5, -7.8, world); }
};
SETDEF['v_euairan_base'] = (X) => {   // base aerea americana no deserto (Al Asad, Iraque 2020 / Al Udeid, Catar 2025): hangares em arco, bunkers, bateria Patriot, bandeira dos EUA
  _irchao(X, 0, 300, 120, '#d8c49a'); groundPlane(X, -6, 200, 10, toon({ color: '#9a9488' }), DECK + 0.01, 8);
  for (let i = 0; i < 4; i++) libInst(_ir('hangar'), X - 36 + i * 24, DECK, -26, 0, 0.8);
  for (const [x, z] of [[-18, -10], [16, -12]]) libInst(_ir('bunker'), X + x, DECK, z, 0, 1);
  libInst(_ir('patriot'), X + 26, DECK, -8, -0.6, 1.2); libInst(_ir('patriot'), X - 28, DECK, -9, 0.5, 1.2);
  for (let i = 0; i < 6; i++) libInst(_ir('tamareira'), X - 50 + i * 20, DECK, -44, i, 1.1);
  makeFlag('us', X + 4, DECK + 7, -9, 2.4, 1.3, 7); _irmontes(X, -170, ['#c8b48a', '#d4c098'], 7, 6, 8);
};
SETDEF['v_euairan_fordow'] = (X) => {   // Fordow (perto de Qom): usina de enriquecimento escavada dentro da montanha, entradas de tunel, cerca, defesa antiaerea
  _irchao(X, 0, 300, 120, '#c8ae84'); libInst(_ir('fordow'), X, DECK - 2, -58, 0, 1.4);
  for (let i = 0; i < 26; i++) add(box(0.1, 2.2, 0.1), toon({ color: '#6a6a6a' }), X - 50 + i * 4, DECK + 1.1, -12, world);
  add(box(104, 0.06, 0.04), toon({ color: '#8a8a8a' }), X, DECK + 2.0, -12, world); add(box(104, 0.06, 0.04), toon({ color: '#8a8a8a' }), X, DECK + 1.2, -12, world);
  _irmontes(X, -150, ['#b39a78', '#a88e6c', '#c0a684'], 9, 30, 30);
};
SETDEF['v_euairan_teera26'] = (X) => {   // Teera, 2026: avenida moderna, Torre Milad ao fundo, predios de concreto, fumaca no horizonte, montanhas Alborz
  groundPlane(X, 2, 300, 50, toon({ color: '#5a5a5c' }), DECK, 8); groundPlane(X, 8, 300, 6, toon({ color: '#a8a29a' }), DECK + 0.02, 8);
  libInst(_ir('milad'), X + 16, DECK, -110, 0, 1.0);
  for (let i = 0; i < 8; i++) libInst(_ir(i % 2 ? 'predio' : 'predio2'), X - 56 + i * 15, DECK, -22 - (i % 3) * 6, 0, 1.0);
  _irfum(X, [[-30, -60, 30], [40, -70, 26]], '#2e2e32'); _irmontes(X, -170, ['#8a8a9a', '#9a9aaa']);
};
SETDEF['v_euairan_ormuz'] = (X) => {   // Estreito de Ormuz, 2026: mar com petroleiros parados, porta-avioes americano, minas boiando, costa arida do Ira
  groundPlane(X, 4, 300, 20, toon({ color: '#8a8a86' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#6a6a66' }), X, DECK - 0.5, -6.2, world); _irmar(X, -7, 500, 300, '#2a7a92');
  for (const [x, z, r] of [[-30, -50, 0.1], [24, -64, -0.2]]) libInst(_ir('petroleiro'), X + x, DECK - 1.5, z, r, 0.9);
  libInst(_ir('porta_avioes'), X - 4, DECK - 1.5, -120, 0.15, 1.0);
  for (const [x, z] of [[-12, -20], [6, -26], [18, -18], [-22, -30]]) libInst(_ir('mina'), X + x, DECK - 1.2, z, x, 0.9);
  _irmontes(X, -200, ['#b8a07a', '#c4ac86'], 9, 10, 14);
};
SETDEF['v_euairan_paz'] = (X) => {   // sala de negociacao (mediacao do Paquistao e do Catar, junho de 2026): mesa redonda, bandeiras, cortinas
  groundPlane(X, -2, 50, 30, MW.marble, DECK, 10); groundPlane(X, -4, 12, 8, toon({ color: '#7a1f2a' }), DECK + 0.01, 2);
  add(box(50, 11, 0.4), toon({ color: '#ece4d4' }), X, DECK + 5.5, -9, world); add(box(50, 0.4, 30), toon({ color: '#ddd2bc' }), X, DECK + 11, -2, world);
  for (const s of [-1, 1]) add(box(0.4, 11, 30), toon({ color: '#ece4d4' }), X + s * 18, DECK + 5.5, -2, world);
  for (let i = 0; i < 4; i++) { const x = X - 12 + i * 8; for (const s of [-1, 1]) add(box(0.9, 8, 0.2), toon({ color: '#3a5a3a' }), x + s * 1.9, DECK + 5, -8.6, world); add(box(2.8, 6, 0.1), toon({ color: '#c8dbe6' }), x, DECK + 5.4, -8.75, world); }
  libInst(_ir('mesa_paz'), X, DECK, -4.4, 0, 1.4);
  for (const [k, x] of [['us', -9], ['pakistan', -3], ['qatar', 3], ['iran', 9]]) makeFlag(k, X + x, DECK + 4.4, -8.2, 1.8, 1.0, 4.4);
};
// CENARIOS EXCLUSIVOS do video porco30 - Guerra do Porco, Ilha de San Juan (Territorio de Washington), 1859. Fonte: referencias/porco30/folha4_pesquisa.md
// Pradarias abertas do sul da ilha, florestas de pinheiro-de-douglas, carvalhos de Garry, Estreito de Juan de Fuca e as Montanhas Olimpicas nevadas ao sul.
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _vp = (n) => 'kit/v_porco30_' + n;
SET_ASSETS.v_porco30_fazenda = ['cabana', 'cerca', 'batatas', 'abeto', 'carvalho'].map(_vp);
SET_ASSETS.v_porco30_campo = ['barraca', 'mastro', 'abeto', 'carvalho', 'cerca'].map(_vp);
SET_ASSETS.v_porco30_baia = ['fragata', 'abeto', 'carvalho'].map(_vp);
SET_ASSETS.v_porco30_ingles = ['blockhouse', 'abeto', 'carvalho', 'fragata'].map(_vp);
function _vpOlimpicas(X, z0) {   // Montanhas Olimpicas ao fundo: picos azulados com neve
  for (let i = 0; i < 11; i++) { const x = X - 260 + i * 52 + (i % 3) * 9, h = 55 + (i * 37) % 40, r = 40 + (i * 23) % 22;
    add(new THREE.ConeGeometry(r, h, 7), toon({ color: i % 2 ? '#7f8fae' : '#8a9ab8' }), x, DECK - 2 + h / 2, z0 - (i % 3) * 25, world, { cast: false });
    const c = add(new THREE.ConeGeometry(r * .36, h * .36, 7), toon({ color: '#f4f7fb' }), x, DECK - 2 + h * .82, z0 - (i % 3) * 25 + .5, world, { cast: false }); }
}
function _vpMar(X, z, w = 700, d = 260) {   // Estreito de Juan de Fuca / baia: agua com espuma que se mexe (vida no fundo)
  groundPlane(X, z - d / 2, w, d, toon({ color: '#3d7fa3' }), DECK - 1.2, 8);
  for (let i = 0; i < 30; i++) { const m = add(box(5 + (i % 3) * 2, .04, .14), toon({ color: '#d8ecf5' }), X - 120 + (i * 37) % 240, DECK - 1.15, z - 4 - (i * 17) % (d * .6), world, { cast: false }); m.userData.wv = i + 100; }
}
function _vpFloresta(X, z0, n, larg, seed) { const r = P.rng(seed); for (let i = 0; i < n; i++) libInst(_vp('abeto'), X - larg / 2 + r() * larg, DECK, z0 - r() * 30, r() * 6, 1.1 + r() * .9); }
function _vpPradaria(X, cols, seed) {
  groundPlane(X, -30, 420, 200, toon({ color: cols[0] }), DECK, 8);
  makeTufts(X, -8, 160, 90, 2400, cols, () => true, 0.55);
}
SETDEF['v_porco30_fazenda'] = (X) => {   // fazenda de Lyman Cutlar: horta de batatas, cabana de toras, cerca em zigue-zague, pradaria e mata
  _vpPradaria(X, ['#c8ad62', '#bfa257', '#d4ba70', '#b39a50'], 11);   // pradaria dourada de verao (fotos do sul da ilha, folha 4)
  groundPlane(X + 3, -4.5, 9, 6.5, toon({ color: '#5e412a' }), DECK + .02, 4); libInst(_vp('batatas'), X + 3, DECK, -4.5, 0, 1.0);
  libInst(_vp('cabana'), X - 11, DECK, -12, .35, 1.0);
  for (let i = 0; i < 6; i++) { libInst(_vp('cerca'), X - 26 + i * 8.6, DECK, -9.5, 0, 1); libInst(_vp('cerca'), X + 14 + (i % 2) * .3, DECK, 6 - i * 8.6, Math.PI / 2, 1); }
  for (const [x, z, s] of [[-24, -22, 1.2], [20, -26, 1.4], [33, -14, 1.1], [-34, -6, 1.3]]) libInst(_vp('carvalho'), X + x, DECK, z, x * .1, s);
  _vpFloresta(X, -38, 26, 160, 3); _vpMar(X, -90); _vpOlimpicas(X, -260);
};
SETDEF['v_porco30_campo'] = (X) => {   // American Camp (capitao George Pickett, 1859): fileiras de barracas na pradaria, mastro com a bandeira de 32 estrelas, reduto de terra
  _vpPradaria(X, ['#cfb066', '#c3a35a', '#dbbf78', '#b89c52'], 21);
  for (let r = 0; r < 3; r++) for (let k = 0; k < 6; k++) libInst(_vp('barraca'), X - 15 + k * 5.6 + (r % 2) * 2.4, DECK, -10 - r * 6.5, 0, 1.0);
  libInst(_vp('mastro'), X + 7, DECK, -5, 0, 1.0);
  for (let i = 0; i < 12; i++) { const m = add(new THREE.SphereGeometry(1, 14, 8), toon({ color: '#8d8a55' }), X - 30 + i * 5.5, DECK - .3, -32, world); m.scale.set(3.6, 1.6, 2.2); }   // reduto de terra
  _vpFloresta(X, -46, 18, 200, 5); _vpMar(X - 120, -70, 300, 200); _vpOlimpicas(X, -250);
};
SETDEF['v_porco30_baia'] = (X) => {   // Griffin Bay: praia de seixos com troncos trazidos pelo mar; fragatas britanicas ancoradas (HMS Tribune, Satellite, Plumper...)
  groundPlane(X, 10, 420, 44, toon({ color: '#b6a684' }), DECK, 8); groundPlane(X, -12.6, 420, 3, toon({ color: '#9d8f70' }), DECK - .02, 6);
  const rf = P.rng(31); for (let i = 0; i < 9; i++) { const m = add(new THREE.CylinderGeometry(.35, .45, 6 + rf() * 4, 8), toon({ color: '#c9bba0' }), X - 26 + i * 6.4, DECK + .3, -9 + rf() * 3, world); m.rotation.z = Math.PI / 2; m.rotation.y = rf() * .8 - .4; }
  _vpMar(X, -14, 700, 300);
  for (const [x, z, s, r] of [[-36, -46, 1.0, .2], [-10, -60, .95, -.1], [16, -50, 1.0, .15], [40, -70, .9, -.2], [64, -54, .95, .1]]) libInst(_vp('fragata'), X + x, DECK - 1.2, z, r, s);
  _vpFloresta(X - 120, -30, 16, 70, 7); _vpFloresta(X + 120, -30, 16, 70, 8); _vpOlimpicas(X, -280);
};
SETDEF['v_porco30_ingles'] = (X) => {   // English Camp (Garrison Bay, a partir de 1860): blockhouse, quartel branco, jardim formal, baia ao fundo
  groundPlane(X, -6, 300, 60, toon({ color: '#6f9a45' }), DECK, 8); makeTufts(X, -4, 120, 40, 900, ['#6f9a45', '#7aa84d', '#638c3d'], () => true, .4);
  libInst(_vp('blockhouse'), X + 11, DECK, -9, .2, 1.0);
  const q = add(box(14, 3.2, 5), toon({ color: '#f1ede2' }), X - 12, DECK + 1.6, -15, world); for (const s of [-1, 1]) add(box(14.6, .18, 3.2), toon({ color: '#7a3b2e' }), X - 12, DECK + 3.9, -15 + s * 1.35, world).rotation.x = -s * .55;
  for (let i = 0; i < 6; i++) add(box(1, 1.2, .1), toon({ color: '#3f5f7f' }), X - 17.5 + i * 2.2, DECK + 1.8, -12.45, world);
  for (let i = 0; i < 8; i++) add(box(2.2, .7, .7), toon({ color: '#3d6b2e' }), X - 6 + (i % 4) * 3.2, DECK + .35, -5 - Math.floor(i / 4) * 2.6, world);
  groundPlane(X, -36, 700, 20, toon({ color: '#8e8a6a' }), DECK - .4, 8); _vpMar(X, -44, 700, 300); libInst(_vp('fragata'), X + 30, DECK - 1.2, -80, .3, .9);
  _vpFloresta(X, -110, 30, 300, 9); _vpOlimpicas(X, -280);
};
SET_ASSETS.v_porco30_bellevue = ['cerca', 'abeto', 'carvalho'].map(_vp);
SETDEF['v_porco30_bellevue'] = (X) => {   // Belle Vue Sheep Farm (Companhia da Baia de Hudson), onde Charles Griffin criava ovelhas e porcos: casas caiadas, pasto de ovelhas
  _vpPradaria(X, ['#c4ab63', '#b8a05a', '#cfb872', '#a8954f'], 41);
  for (const [x, z, w, d] of [[-12, -14, 9, 5.5], [9, -18, 7, 5]]) { add(box(w, 2.8, d), toon({ color: '#f3efe4' }), X + x, DECK + 1.4, z, world); for (const s of [-1, 1]) add(box(w + .6, .16, d * .62), toon({ color: '#6a4a33' }), X + x, DECK + 3.3, z + s * d * .26, world).rotation.x = -s * .6;
    add(box(.9, 1.9, .1), toon({ color: '#5a3d26' }), X + x, DECK + .95, z + d / 2 + .02, world); for (const dx of [-2.4, 2.4]) add(box(.9, .9, .1), toon({ color: '#3f5f7f' }), X + x + dx, DECK + 1.7, z + d / 2 + .02, world); }
  for (let i = 0; i < 5; i++) libInst(_vp('cerca'), X - 22 + i * 8.6, DECK, -7.5, 0, 1);
  for (const [x, z, s] of [[-28, -24, 1.3], [24, -10, 1.2]]) libInst(_vp('carvalho'), X + x, DECK, z, x * .1, s);
  _vpFloresta(X, -40, 22, 180, 13); _vpMar(X, -92); _vpOlimpicas(X, -260);
};
// CENARIOS EXCLUSIVOS do video ruaen - guerra Russia x Ucrania (1994-2026). Fonte: referencias/ruaen/folha4_pesquisa.md
// Budapeste 1994 (sala do memorando), Crimeia 2014 (ponte e mar), estrada da invasao com campo de girassol (24/02/2022), Kyiv (Maidan, cupulas douradas,
// predios de paineis, barricadas), Mariupol em ruinas e Azovstal, Kherson libertada (margem do Dnipro), trincheira moderna com drones, Mar Negro.
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _ru = (n) => 'kit/v_ruaen_' + n;
SET_ASSETS.v_ruaen_budapeste = ['mesa_budapeste'].map(_ru);
SET_ASSETS.v_ruaen_crimeia = ['ponte_crimeia'].map(_ru);
SET_ASSETS.v_ruaen_estrada = ['girassois', 'trigo', 't72_set', 'caminhao_set'].map(_ru);
SET_ASSETS.v_ruaen_kyiv = ['bloco', 'bloco2', 'cupulas', 'maidan', 'barricada'].map(_ru);
SET_ASSETS.v_ruaen_mariupol = ['ruina', 'azovstal', 'bloco2'].map(_ru);
SET_ASSETS.v_ruaen_kherson = ['bloco', 'bloco2', 'girassois'].map(_ru);
SET_ASSETS.v_ruaen_front = ['trincheira', 'trigo'].map(_ru);
SET_ASSETS.v_ruaen_mar = ['corveta'].map(_ru);
const _ruchao = (X, z, w, d, col, rep = 8) => groundPlane(X, z, w, d, toon({ color: col }), DECK, rep);
const _rumar = (X, z, w, d, col = '#3d7092', y = -1.5) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 40; i++) { const m = add(box(4 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#d8ecf5' }), X - 100 + (i * 41) % 200, DECK + y + 0.05, z - 3 - (i * 13) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 700; } };
const _rucol = (X, z, cols, n = 10, h0 = 10, hv = 14) => { const r = P.rng(z * 5 + n); for (let i = 0; i < n; i++) { const m = add(new THREE.SphereGeometry(1, 14, 8), toon({ color: cols[i % cols.length] }), X - 300 + i * 600 / n + r() * 20, DECK - 4, z - 80 - r() * 40, world, { cast: false }); m.scale.set(60 + r() * 50, h0 + r() * hv, 30); } };
const _rufum = (X, pts, col = '#4a4a4e') => { for (const [x, z, h] of pts) for (let k = 0; k < 6; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: k % 2 ? col : '#5c5c60' }), X + x + Math.sin(k) * 1.5 + k * 0.8, DECK + 2 + k * h / 6, z, world, { cast: false }); m.scale.setScalar(2 + k * 0.7); } };
const _ruarv = (X, z, n, w, seed, cols) => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const x = X + (r() - 0.5) * w, zz = z - r() * 25, h = 4 + r() * 4; add(new THREE.CylinderGeometry(0.2, 0.32, h, 7), toon({ color: '#5e4a3a' }), x, DECK + h / 2, zz, world);
  for (let k = 0; k < 3; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: cols[(i + k) % cols.length] }), x + (k - 1) * 1.2, DECK + h + 0.5 + (k % 2), zz, world); m.scale.setScalar(1.9 + r() * 1.1); } } };

SETDEF['v_ruaen_budapeste'] = (X) => {   // Budapeste, 05/12/1994: sala de conferencia com mesa do memorando, bandeiras, cortinas, janelas altas
  groundPlane(X, -2, 50, 30, MW.floor, DECK, 8); groundPlane(X, -3, 16, 8, toon({ color: '#2f3f6a' }), DECK + 0.01, 2);
  add(box(50, 11, 0.4), toon({ color: '#e8e0cc' }), X, DECK + 5.5, -9, world); add(box(50, 0.4, 30), toon({ color: '#d8ccb4' }), X, DECK + 11, -2, world);
  for (let i = 0; i < 5; i++) { const x = X - 16 + i * 8; add(box(2.6, 6, 0.1), toon({ color: '#bcd3e0' }), x, DECK + 5.5, -8.75, world); for (const s of [-1, 1]) add(box(0.8, 7.4, 0.2), toon({ color: '#8a2a2a' }), x + s * 1.8, DECK + 5.4, -8.6, world); }
  for (const s of [-1, 1]) add(box(0.4, 11, 30), toon({ color: '#e8e0cc' }), X + s * 18, DECK + 5.5, -2, world);
  libInst(_ru('mesa_budapeste'), X, DECK, -4.2, 0, 1.5);
  for (const [k, x] of [['ukraine', -9], ['russia', -3], ['us', 3], ['uk', 9]]) makeFlag(k, X + x, DECK + 4.4, -8.2, 1.8, 1.0, 4.4);
};
SETDEF['v_ruaen_crimeia'] = (X) => {   // Crimeia, 2014: costa do Mar Negro com falesias claras, a ponte de Kerch ao fundo, estrada costeira
  _ruchao(X, 2, 300, 40, '#b8a878'); makeTufts(X, 0, 120, 30, 900, ['#a8a070', '#b8b080', '#98905e'], () => true, 0.35); _rumar(X, -16, 400, 200);
  libInst(_ru('ponte_crimeia'), X + 10, DECK - 1.5, -70, 0.15, 1.0);
  for (let i = 0; i < 8; i++) { const m = add(new THREE.SphereGeometry(1, 12, 8), toon({ color: i % 2 ? '#d8d0b8' : '#c8c0a8' }), X - 60 + i * 6, DECK - 1, -16 - (i % 2) * 3, world); m.scale.set(4, 3 + (i % 3), 3); }
  makeFlag('russia', X + 6, DECK + 6, -9, 2.2, 1.2, 6); _rucol(X, -170, ['#9aa6ae', '#a8b2b8']);
};
SETDEF['v_ruaen_estrada'] = (X) => {   // fronteira, 24/02/2022 de madrugada: estrada de asfalto entre campos de girassol e trigo, coluna de tanques e caminhoes
  _ruchao(X, 0, 300, 120, '#8a7a4a'); groundPlane(X, -9, 300, 9, toon({ color: '#4a4a4c' }), DECK + 0.01, 8);   // 30/11: estrada recuada (2 faixas: a coluna parada na de tras, os veiculos andando na da frente) -- antes a tropa marchando atravessava os tanques parados
  for (let i = 0; i < 30; i++) add(box(2.2, 0.01, 0.18), toon({ color: '#e8e8e0' }), X - 120 + i * 8, DECK + 0.02, -9, world, { cast: false });
  for (let i = 0; i < 5; i++) libInst(_ru(i % 2 ? 'caminhao_set' : 't72_set'), X - 44 + i * 10, DECK, -11, Math.PI / 2, 1.05);
  const r = P.rng(5); for (let i = 0; i < 40; i++) libInst(_ru('girassois'), X - 60 + r() * 120, DECK, -15 - r() * 16, r() * 6, 1.2);
  for (let i = 0; i < 30; i++) libInst(_ru('trigo'), X - 60 + r() * 120, DECK, -30 - r() * 14, r() * 6, 1.3);
  _ruarv(X, -46, 14, 200, 7, ['#4f7a3a', '#5a8a42']); _rucol(X, -170, ['#7d9264', '#8aa070']);
};
SETDEF['v_ruaen_kyiv'] = (X) => {   // Kyiv, fevereiro-marco de 2022: Praca da Independencia (Maidan) com a coluna, cupulas douradas, predios de paineis, barricadas na rua, neve fina
  groundPlane(X, 2, 300, 60, MW.cobble, DECK, 300);
  libInst(_ru('maidan'), X - 4, DECK, -24, 0, 1.0); libInst(_ru('cupulas'), X + 18, DECK, -30, -0.2, 1.1);
  for (let i = 0; i < 6; i++) libInst(_ru(i % 2 ? 'bloco' : 'bloco2'), X - 50 + i * 20, DECK, -46 - (i % 2) * 6, 0, 1.0);
  for (const s of [-1, 1]) libInst(_ru('bloco2'), X + s * 30, DECK, -10, s * 0.3, 1.0);
  for (let i = 0; i < 3; i++) libInst(_ru('barricada'), X - 14 + i * 14, DECK, -8.5, 0, 1.1);
  makeFlag('ukraine', X - 12, DECK + 7, -12, 2.4, 1.3, 7); makeFlag('ukraine', X + 10, DECK + 7, -12, 2.4, 1.3, 7);
};
SETDEF['v_ruaen_mariupol'] = (X) => {   // Mariupol, marco-maio de 2022: predios destruidos, entulho, fumaca preta, a usina Azovstal ao fundo
  _ruchao(X, 0, 300, 120, '#8a8276'); groundPlane(X, -4, 140, 30, toon({ color: '#77706a' }), DECK + 0.01, 8);
  libInst(_ru('azovstal'), X + 8, DECK, -60, 0, 1.2);
  for (let i = 0; i < 7; i++) libInst(_ru('ruina'), X - 40 + i * 13, DECK, -16 - (i % 3) * 5, (i % 2) * 0.3, 1.0);
  libInst(_ru('bloco2'), X - 30, DECK, -38, 0.2, 1.0);
  _rufum(X, [[-24, -40, 26], [20, -48, 30], [40, -30, 20]], '#2e2e32'); _rucol(X, -170, ['#8a8e92', '#7a7e82']);
};
SETDEF['v_ruaen_kherson'] = (X) => {   // Kherson, 11/11/2022: margem do Dnipro, praca com bandeiras, predios, girassois
  _ruchao(X, 0, 300, 60, '#9aa070'); groundPlane(X, 0, 60, 18, MW.cobble, DECK + 0.01, 60); _rumar(X, -24, 400, 120, '#4a7a8a', -1.2);
  for (let i = 0; i < 5; i++) libInst(_ru(i % 2 ? 'bloco' : 'bloco2'), X - 36 + i * 18, DECK, -14, 0, 0.8);
  for (let i = 0; i < 14; i++) libInst(_ru('girassois'), X - 40 + i * 6, DECK, -9.5, i, 1.0);
  for (const x of [-16, -6, 6, 16]) makeFlag('ukraine', X + x, DECK + 6, -8, 2.2, 1.2, 6);
};
SETDEF['v_ruaen_front'] = (X) => {   // frente do Donbas, 2023-2026: trincheiras de sacos de areia com rede, campo arrasado, tocos de arvore, crateras
  _ruchao(X, 0, 300, 120, '#6b6046');
  for (let i = 0; i < 9; i++) libInst(_ru('trincheira'), X - 32 + i * 8, DECK, -3.6, 0, 1);
  for (let i = 0; i < 20; i++) { const m = add(new THREE.CircleGeometry(1, 12), toon({ color: i % 2 ? '#4f4535' : '#5a503e' }), X - 60 + (i * 37) % 120, DECK + 0.015, -14 - (i * 11) % 30, world, { cast: false }); m.rotation.x = -Math.PI / 2; m.scale.set(2 + (i % 3), 1.4 + (i % 2), 1); }
  for (let i = 0; i < 12; i++) { const h = 3 + (i % 3); add(new THREE.CylinderGeometry(0.12, 0.25, h, 6), toon({ color: '#4b3d33' }), X - 50 + i * 9, DECK + h / 2, -20 - (i * 7) % 20, world); }
  for (let i = 0; i < 10; i++) libInst(_ru('trigo'), X - 40 + i * 9, DECK, -10 - (i % 2) * 3, i, 1.1);
  _rufum(X, [[-30, -50, 20], [26, -60, 24]], '#3a3a3e'); _rucol(X, -170, ['#7a7a6a', '#868676']);
};
SETDEF['v_ruaen_mar'] = (X) => {   // Mar Negro: mar aberto, ondas, cais de concreto em primeiro plano
  groundPlane(X, 4, 300, 24, toon({ color: '#9a9a96' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#7a7a76' }), X, DECK - 0.5, -8.2, world); _rumar(X, -9, 400, 300, '#2f5f80', -1.6);
  libInst(_ru('corveta'), X + 6, DECK - 1.6, -34, -0.2, 1.1); _rucol(X, -220, ['#7d8a96', '#8a96a0']);
};
// CENARIOS EXCLUSIVOS do video wif_hole (What If EP 03 - cavar ate o outro lado da Terra). Fonte: referencias/wif_hole/folha4_pesquisa.md
// quintal de suburbio americano (o buraco e a pa), poco superprofundo de Kola (Artico russo), mina de ouro funda, caverna do nucleo, Oceano Indico.
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _wh = (n) => 'kit/v_wif_hole_' + n;
SET_ASSETS.v_wif_hole_quintal = [_wh('casa'), _wh('cerca'), _wh('buraco')];
SET_ASSETS.v_wif_hole_kola = [_wh('torre')];
SET_ASSETS.v_wif_hole_mina = [_wh('mina'), _wh('vagoneta')];
SET_ASSETS.v_wif_hole_nucleo = [_wh('nucleo')];
SET_ASSETS.v_wif_hole_oceano = [];
const _whmar = (X, z, w, d, col = '#1f6f9a', y = -1.2) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 50; i++) { const m = add(box(3 + (i % 3) * 2, 0.05, 0.14), toon({ color: '#e0f0f8' }), X - 110 + (i * 43) % 220, DECK + y + 0.05, z - 2 - (i * 13) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 1500; } };
SETDEF['v_wif_hole_quintal'] = (X) => {   // quintal de suburbio: grama, casa com varanda, cerca branca, arvores, o buraco com o monte de terra
  groundPlane(X, 0, 300, 120, toon({ color: '#6a9a4a' }), DECK, 8); makeTufts(X, -2, 60, 20, 500, ['#5a8a3a', '#7aaa5a', '#4f7a3a'], () => true, 0.3);
  libInst(_wh('casa'), X + 4, DECK, -18, 0, 1.0);
  for (let i = 0; i < 6; i++) libInst(_wh('cerca'), X - 30 + i * 10, DECK, -9, 0, 1.0);
  libInst(_wh('buraco'), X - 6, DECK, -4, 0, 1.0);
  const r = P.rng(4); for (let i = 0; i < 6; i++) { const x = X - 40 + i * 16 + r() * 4, z = -26 - r() * 10, h = 5 + r() * 3; add(new THREE.CylinderGeometry(0.3, 0.4, h, 7), toon({ color: '#6a4a32' }), x, DECK + h / 2, z, world); const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: i % 2 ? '#4f7a3a' : '#5e8a42' }), x, DECK + h + 1.5, z, world); m.scale.set(3.4, 3, 3.4); }
};
SETDEF['v_wif_hole_kola'] = (X) => {   // Peninsula de Kola (1970-1992): neve, galpao e torre do poco SG-3, tundra
  groundPlane(X, 0, 300, 120, toon({ color: '#eef2f6' }), DECK, 8); libInst(_wh('torre'), X + 4, DECK, -26, 0, 1.0);
  for (let i = 0; i < 4; i++) add(box(6, 3, 4), toon({ color: '#9a7a5a' }), X - 40 + i * 9, DECK + 1.5, -18 - (i % 2) * 4, world);
  const r = P.rng(6); for (let i = 0; i < 9; i++) { const m = add(new THREE.ConeGeometry(1, 1, 7), toon({ color: '#d8e2ec' }), X - 300 + i * 70 + r() * 20, DECK - 2, -160 - r() * 40, world, { cast: false }); m.scale.set(60 + r() * 30, 14 + r() * 10, 40); m.position.y += m.scale.y / 2; }
};
SETDEF['v_wif_hole_mina'] = (X) => {   // mina de ouro a 4 km (Mponeng): tunel de rocha, escoras, luzes, duto e ventilador gigante de resfriamento
  groundPlane(X, -2, 60, 30, toon({ color: '#5a4e44' }), DECK, 10); libInst(_wh('mina'), X, DECK, -8, 0, 1.0);
  libInst(_wh('vagoneta'), X - 8, DECK, -4.5, 0, 1.0); add(box(60, 0.4, 30), toon({ color: '#3a322c' }), X, DECK + 6.4, -2, world);
};
SETDEF['v_wif_hole_nucleo'] = (X) => {   // o centro da Terra imaginado: caverna escura com rachaduras de lava e poca incandescente
  groundPlane(X, -2, 60, 30, toon({ color: '#3a2018' }), DECK, 10); libInst(_wh('nucleo'), X, DECK, -16, 0, 1.0);   // 30/11: poca de lava atras das pessoas (antes ficavam em pe na lava)
  // 30/11: sem teto -- o plano aberto do grande momento recua e subia acima do teto (mostrava so a tampa escura)
};
SETDEF['v_wif_hole_oceano'] = (X) => {   // Oceano Indico (o outro lado dos EUA): plataforma flutuante de madeira no mar aberto
  groundPlane(X, 3, 40, 14, toon({ color: '#a8865a' }), DECK, 8); for (let i = 0; i < 20; i++) add(box(0.05, 0.02, 14), toon({ color: '#8a6a44' }), X - 20 + i * 2, DECK + 0.01, 3, world, { cast: false });
  _whmar(X, -4, 600, 400); add(box(600, 0.01, 30), toon({ color: '#1f6f9a' }), X, DECK - 1.2, 25, world, { cast: false });
};
// CENARIOS EXCLUSIVOS do video wif_humans (What If EP 04 - os humanos sumindo). Fonte: referencias/wif_humans/folha4_pesquisa.md
// avenida de cidade grande (carros parados, semaforos), metro de Nova York inundado, Pripyat/Chernobyl (roda-gigante, predios, floresta),
// cidade em ruinas tomada pelo mato com ponte de aco caida, Gize (piramides no deserto).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _wu = (n) => 'kit/v_wif_humans_' + n;
SET_ASSETS.v_wif_humans_cidade = [_wu('arranha'), _wu('carro'), _wu('semaforo')];
SET_ASSETS.v_wif_humans_metro = [_wu('metro'), _wu('vagao')];
SET_ASSETS.v_wif_humans_floresta = [_wu('roda'), _wu('predio')];
SET_ASSETS.v_wif_humans_mata = [_wu('ruina'), _wu('ponte'), _wu('carro')];
SET_ASSETS.v_wif_humans_giza = ['kit/marco_piramides'];
const _wuarv = (X, z, n, w, seed, cols) => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const x = X + (r() - 0.5) * w, zz = z - r() * 20, h = 4 + r() * 5; add(new THREE.CylinderGeometry(0.22, 0.34, h, 7), toon({ color: '#5e4a3a' }), x, DECK + h / 2, zz, world);
  for (let k = 0; k < 3; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: cols[(i + k) % cols.length] }), x + (k - 1) * 1.2, DECK + h + 0.5 + (k % 2), zz, world); m.scale.setScalar(2 + r() * 1.2); } } };
SETDEF['v_wif_humans_cidade'] = (X) => {   // avenida de cidade grande hoje: asfalto, faixa, arranha-ceus de vidro, carros e semaforos
  groundPlane(X, 2, 300, 50, toon({ color: '#4a4a4e' }), DECK, 8); groundPlane(X, -8, 300, 4, toon({ color: '#a8a29a' }), DECK + 0.02, 8);
  for (let i = 0; i < 30; i++) add(box(2.2, 0.01, 0.18), toon({ color: '#e8e8e0' }), X - 120 + i * 8, DECK + 0.02, -4.5, world, { cast: false });
  for (let i = 0; i < 9; i++) libInst(_wu('arranha'), X - 64 + i * 16, DECK, -20 - (i % 3) * 8, 0, 0.9 + (i % 3) * 0.2);
  for (const [x, z, r] of [[-22, -5.5, 1.57], [-12, -3.4, -1.57], [16, -5.5, 1.57], [26, -3.4, -1.57]]) libInst(_wu('carro'), X + x, DECK, z, r, 1.0);
  for (const x of [-16, 20]) libInst(_wu('semaforo'), X + x, DECK, -8.4, 0, 1.0);
};
SETDEF['v_wif_humans_metro'] = (X) => {   // estacao do metro de Nova York: plataforma de azulejo, pilares de aco, vagao parado, agua subindo
  groundPlane(X, 0, 60, 16, toon({ color: '#8a8478' }), DECK, 10); libInst(_wu('metro'), X, DECK, -6, 0, 1.0); libInst(_wu('vagao'), X - 4, DECK - 1.2, -8.5, 0, 1.0);
  groundPlane(X, -8.5, 60, 4, toon({ color: '#2f4a5a' }), DECK - 0.6, 8);
};
SETDEF['v_wif_humans_floresta'] = (X) => {   // Pripyat (abandonada em 1986): predios de paineis, roda-gigante amarela, floresta tomando tudo
  groundPlane(X, 0, 300, 120, toon({ color: '#6a7a4a' }), DECK, 8); makeTufts(X, -2, 80, 24, 700, ['#7a8a4a', '#8a9a5a', '#5a6a3a'], () => true, 0.5);
  libInst(_wu('roda'), X + 20, DECK, -34, 0.3, 1.0);
  for (let i = 0; i < 4; i++) libInst(_wu('predio'), X - 56 + i * 26, DECK, -56 - (i % 2) * 10, 0, 1.0);
  _wuarv(X, -14, 26, 140, 21, ['#4f7a3a', '#5e8a42', '#3f6a2e']);
};
SETDEF['v_wif_humans_mata'] = (X) => {   // a mesma cidade depois de decadas: asfalto rachado, mato, carros enferrujados, predios cobertos de verde, ponte de aco caida
  groundPlane(X, 2, 300, 50, toon({ color: '#5a5a50' }), DECK, 8); makeTufts(X, -2, 90, 24, 900, ['#5a8a3a', '#6a9a4a', '#4f7a3a'], () => true, 0.6);
  for (let i = 0; i < 6; i++) libInst(_wu('ruina'), X - 50 + i * 20, DECK, -24 - (i % 2) * 8, 0, 1.0);
  libInst(_wu('ponte'), X + 2, DECK, -15, 0, 1.0);   // 30/11: ponte a vista (antes escondida atras das arvores)
  for (const [x, z, r] of [[-18, -5, 1.4], [14, -4, -1.9]]) libInst(_wu('carro'), X + x, DECK, z, r, 1.0);
  _wuarv(X - 30, -10, 6, 40, 33, ['#4f7a3a', '#5e8a42', '#6a9a4a']); _wuarv(X + 34, -10, 6, 40, 34, ['#4f7a3a', '#5e8a42', '#6a9a4a']);
};
SETDEF['v_wif_humans_giza'] = (X) => {   // planalto de Gize: areia, as tres piramides, nenhum turista
  groundPlane(X, 0, 300, 120, toon({ color: '#dcc48e' }), DECK, 8);
  libInst('kit/marco_piramides', X + 6, DECK, -70, 0, 1.6);
  const r = P.rng(12); for (let i = 0; i < 8; i++) { const m = add(new THREE.SphereGeometry(1, 10, 6), toon({ color: '#d4b880' }), X - 120 + i * 34 + r() * 10, DECK - 1, -30 - r() * 30, world, { cast: false }); m.scale.set(14 + r() * 10, 1.6 + r(), 8); }
};
// CENARIOS EXCLUSIVOS do video wif_moon (What If EP 02 - a Lua sumindo). Fonte: referencias/wif_moon/folha4_pesquisa.md
// praia rochosa com farol (mare), vila de pescadores com barcos encalhados, observatorio por dentro (telescopio), planicie gelada (estacoes extremas).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _wm = (n) => 'kit/v_wif_moon_' + n;
SET_ASSETS.v_wif_moon_praia = [_wm('farol'), _wm('barco')];
SET_ASSETS.v_wif_moon_vila = [_wm('casa'), _wm('barco'), _wm('farol')];
SET_ASSETS.v_wif_moon_observatorio = [_wm('telescopio'), _wm('parede')];
SET_ASSETS.v_wif_moon_gelo = [_wm('cupula')];
const _wmmar = (X, z, w, d, col = '#2a6080', y = -1.2) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 40; i++) { const m = add(box(3 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#d8ecf5' }), X - 100 + (i * 41) % 200, DECK + y + 0.05, z - 2 - (i * 13) % (d * 0.6), world, { cast: false }); m.userData.wv = i + 1400; } };
const _wmpedras = (X, z, n, seed, col = '#6a6660') => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const m = add(new THREE.SphereGeometry(1, 9, 6), toon({ color: col }), X + (r() - 0.5) * 120, DECK - 0.4, z - r() * 6, world); m.scale.set(1.5 + r() * 2.5, 0.8 + r(), 1.2 + r() * 2); } };
SETDEF['v_wif_moon_praia'] = (X) => {   // praia de areia com pedras, mar com espuma, farol listrado na ponta
  groundPlane(X, 2, 300, 22, toon({ color: '#d8c8a0' }), DECK, 8); groundPlane(X, -8.5, 300, 3, toon({ color: '#b8a880' }), DECK - 0.3, 8);
  _wmmar(X, -10, 500, 300); _wmpedras(X, -9.5, 14, 3);
  libInst(_wm('farol'), X + 30, DECK - 0.5, -26, 0, 1.2); libInst(_wm('barco'), X - 18, DECK - 0.3, -8.4, 0.4, 1.0);
};
SETDEF['v_wif_moon_vila'] = (X) => {   // vila de pescadores: casas caiadas, cais de madeira, barcos encalhados na mare baixa, farol ao fundo
  groundPlane(X, 2, 300, 24, toon({ color: '#9a9080' }), DECK, 8); groundPlane(X, -10, 300, 5, toon({ color: '#7a6a58' }), DECK - 0.4, 8);
  _wmmar(X, -13, 500, 300, '#2f6f8a', -1.4);
  for (let i = 0; i < 7; i++) libInst(_wm('casa'), X - 48 + i * 15, DECK, -20 - (i % 2) * 5, 0, 1 + (i % 3) * 0.12);
  for (const [x, r] of [[-20, 0.3], [-6, -0.4], [12, 0.6]]) libInst(_wm('barco'), X + x, DECK - 0.4, -10.5, r, 1.0);
  libInst(_wm('farol'), X + 44, DECK - 1, -40, 0, 1.1);
};
SETDEF['v_wif_moon_observatorio'] = (X) => {   // observatorio por dentro: piso redondo, parede curva escura com mapa de estrelas, telescopio grande
  groundPlane(X, -2, 50, 30, toon({ color: '#8a8478' }), DECK, 10); groundPlane(X, -3, 12, 8, toon({ color: '#5a3a2a' }), DECK + 0.01, 2);
  libInst(_wm('parede'), X, DECK, -10, 0, 1.0); libInst(_wm('telescopio'), X + 7, DECK, -6.5, 0.4, 1.0);
  add(box(50, 0.4, 30), toon({ color: '#6a6e7a' }), X, DECK + 11, -2, world); for (const x of [-8, 0, 8]) add(new THREE.SphereGeometry(0.5, 10, 8), toon({ color: '#fff0c0' }), X + x, DECK + 6.5, -6, world, { cast: false });
};
SETDEF['v_wif_moon_gelo'] = (X) => {   // planicie gelada sem estacoes (eixo da Terra balancando): gelo, montes, cupula do observatorio ao longe
  groundPlane(X, 0, 300, 120, toon({ color: '#e8eef4' }), DECK, 8);
  libInst(_wm('cupula'), X + 26, DECK, -40, 0, 1.2);
  const r = P.rng(9); for (let i = 0; i < 9; i++) { const m = add(new THREE.ConeGeometry(1, 1, 14), toon({ color: i % 2 ? '#f4f8fc' : '#dfe8f2' }), X - 300 + i * 70 + r() * 20, DECK - 2, -150 - r() * 40, world, { cast: false }); m.scale.set(40 + r() * 20, 40 + r() * 30, 30); m.position.y += m.scale.y / 2; }
};
// CENARIOS EXCLUSIVOS do video wif_titanic (What If EP 01 - Titanic, 1912). Fonte: referencias/wif_titanic/folha4_pesquisa.md
// Atlantico Norte a noite (navio + iceberg), conves dos botes, cais de Nova York (Chelsea Piers), salao da conferencia de Londres (1913-14), patrulha do gelo.
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _wt = (n) => 'kit/v_wif_titanic_' + n;
SET_ASSETS.v_wif_titanic_mar = ['kit/iceberg'];
SET_ASSETS.v_wif_titanic_deck = [_wt('conves')];
SET_ASSETS.v_wif_titanic_ny = [_wt('cais'), _wt('predio'), _wt('navio')];
SET_ASSETS.v_wif_titanic_londres = [_wt('mesa')];
SET_ASSETS.v_wif_titanic_patrulha = [_wt('patrulha'), 'kit/iceberg'];
const _wtmar = (X, z, w, d, col = '#1f4a66', y = -1.5) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 46; i++) { const m = add(box(3 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#cfe2ee' }), X - 110 + (i * 43) % 220, DECK + y + 0.05, z - 3 - (i * 17) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 1300; } };
const _wtcais = (X) => { groundPlane(X, 4, 300, 20, toon({ color: '#7a746c' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#5a544c' }), X, DECK - 0.5, -6.2, world); };   // borda do cais / costado
SETDEF['v_wif_titanic_mar'] = (X) => {   // Atlantico Norte, 14/04/1912: mar calmo, navio iluminado, iceberg a frente (a camera fica num bote/pier baixo)
  _wtcais(X); _wtmar(X, -7, 500, 320);
  libInst('kit/iceberg', X + 46, DECK - 1.5, -30, 0.4, 3.2);
  for (let i = 0; i < 5; i++) libInst('kit/iceberg', X - 80 + i * 40, DECK - 1.5, -140 - (i % 2) * 30, i, 2 + (i % 3));
};
SETDEF['v_wif_titanic_deck'] = (X) => {   // conves dos botes: teca, amurada, botes nos turcos, chamines amarelo-palha
  groundPlane(X, 3, 60, 16, toon({ color: '#a8865a' }), DECK - 0.02, 12); libInst(_wt('conves'), X, DECK, -10.5, 0, 1.0);   // 30/11: recuado -- a amurada e os botes ficavam por cima dos passageiros
  _wtmar(X, -20, 500, 300, '#1a3f58', -8);
};
SETDEF['v_wif_titanic_ny'] = (X) => {   // Nova York, abril de 1912: cais de Chelsea, galpao de pedra rosada, predios de tijolo, o navio atracado
  _wtcais(X); _wtmar(X, -7, 500, 200, '#3a6a80');
  libInst(_wt('navio'), X + 10, DECK - 1.5, -26, 0, 0.9); libInst(_wt('cais'), X - 30, DECK, -14, 0, 0.8);
  for (let i = 0; i < 8; i++) libInst(_wt('predio'), X - 70 + i * 16, DECK, -70 - (i % 2) * 8, 0, 1 + (i % 3) * 0.25);
  makeFlag('us', X - 4, DECK + 6, -8, 2.2, 1.2, 6);
};
SETDEF['v_wif_titanic_londres'] = (X) => {   // Londres, 1913-14: salao da conferencia SOLAS, paineis de madeira, janelas altas, mesa de feltro verde
  groundPlane(X, -2, 50, 30, toon({ color: '#6a4a30' }), DECK, 10); groundPlane(X, -3, 14, 8, toon({ color: '#6a1f24' }), DECK + 0.01, 2);
  add(box(50, 12, 0.4), toon({ color: '#7a5a3a' }), X, DECK + 6, -9, world); add(box(50, 0.4, 30), toon({ color: '#e8e0d0' }), X, DECK + 12, -2, world);
  for (const s of [-1, 1]) add(box(0.4, 12, 30), toon({ color: '#7a5a3a' }), X + s * 18, DECK + 6, -2, world);
  for (let i = 0; i < 4; i++) { const x = X - 12 + i * 8; add(box(3, 7, 0.1), toon({ color: '#c8dbe6' }), x, DECK + 6, -8.75, world); add(box(3.4, 0.3, 0.2), toon({ color: '#c9a04a' }), x, DECK + 9.6, -8.7, world); }
  libInst(_wt('mesa'), X, DECK, -5.0, 0, 1.2);
  for (const [k, x] of [['uk', -9], ['us', -3], ['france', 3], ['germany_imp', 9]]) makeFlag(k, X + x, DECK + 4.6, -8.2, 1.8, 1.0, 4.4);
};
SETDEF['v_wif_titanic_patrulha'] = (X) => {   // Patrulha Internacional do Gelo (desde 1914): cutter branco vigiando icebergs, dia frio
  _wtcais(X); _wtmar(X, -7, 500, 320, '#2a5f7a');
  libInst(_wt('patrulha'), X - 8, DECK - 1.5, -34, 0.15, 1.1);
  for (let i = 0; i < 6; i++) libInst('kit/iceberg', X - 60 + i * 26, DECK - 1.5, -60 - (i % 3) * 25, i, 2 + (i % 2));
};
// CENARIOS EXCLUSIVOS do video ww1en - Primeira Guerra Mundial (1914-1918). Fonte: referencias/ww1en/folha4_pesquisa.md
// Sarajevo (cais Appel e Ponte Latina, 28/06/1914), gabinete imperial, estacao com trem de tropas (agosto/1914), trincheira da Frente Ocidental,
// tregua de Natal na terra de ninguem (1914), Somme (1916, primeiro tanque), porto da chegada americana (1917), vagao de Compiegne (11/11/1918),
// cemiterio de Flandres com papoulas e Galeria dos Espelhos de Versalhes (28/06/1919).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _w1 = (n) => 'kit/v_ww1en_' + n;
SET_ASSETS.v_ww1en_sarajevo = ['ponte', 'predio', 'predio2', 'minarete', 'lampiao'].map(_w1);
SET_ASSETS.v_ww1en_gabinete = ['mesa_mapa', 'retrato', 'bandeira'].map(_w1);
SET_ASSETS.v_ww1en_estacao = ['locomotiva', 'vagao_tropa', 'estacao', 'bandeira', 'predio2'].map(_w1);
SET_ASSETS.v_ww1en_trincheira = ['trincheira', 'arame', 'arvore_morta', 'passarela', 'cratera'].map(_w1);
SET_ASSETS.v_ww1en_natal = ['arame', 'cratera', 'arvore_morta', 'natal', 'trincheira'].map(_w1);
SET_ASSETS.v_ww1en_somme = ['tanque', 'canhao', 'cratera', 'arame', 'arvore_morta'].map(_w1);
SET_ASSETS.v_ww1en_porto = ['navio', 'lampiao'].map(_w1);
SET_ASSETS.v_ww1en_compiegne = ['vagao_foch'].map(_w1);
SET_ASSETS.v_ww1en_flandres = ['cruz', 'papoulas', 'arvore_morta'].map(_w1);
SET_ASSETS.v_ww1en_espelhos = ['espelho', 'lustre', 'mesa_tratado'].map(_w1);
const _w1ceu = (X, z, cols, n = 12) => { const r = P.rng(z * 7 + n); for (let i = 0; i < n; i++) { const x = X - 300 + i * 600 / n + r() * 20, h = 14 + r() * 16, w = 60 + r() * 50;   // colinas distantes
  const m = add(new THREE.SphereGeometry(1, 14, 8), toon({ color: cols[i % cols.length] }), x, DECK - 4, z - 80 - r() * 40, world, { cast: false }); m.scale.set(w, h, 30); } };
const _w1chao = (X, z, w, d, col, rep = 8) => groundPlane(X, z, w, d, toon({ color: col }), DECK, rep);
const _w1lama = (X, n, seed, cols, w = 90, z0 = -4, d = 70) => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const m = add(new THREE.CircleGeometry(1, 12), toon({ color: cols[i % cols.length] }), X + (r() - 0.5) * w, DECK + 0.015 + i * 0.0004, z0 - r() * d, world, { cast: false }); m.rotation.x = -Math.PI / 2; m.scale.set(1.5 + r() * 3.5, 1 + r() * 2.2, 1); } };
const _w1arv = (X, z, n, w, seed, folha, tronco = '#5e4a3a') => { const r = P.rng(seed); for (let i = 0; i < n; i++) { const x = X + (r() - 0.5) * w, zz = z - r() * 30, h = 5 + r() * 5;   // arvores de folha larga (faia/carvalho)
  add(new THREE.CylinderGeometry(0.25, 0.4, h, 7), toon({ color: tronco }), x, DECK + h / 2, zz, world);
  for (let k = 0; k < 3; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: folha[(i + k) % folha.length] }), x + (k - 1) * 1.3, DECK + h + 0.6 + (k % 2) * 1.2, zz + (k - 1) * 0.6, world); m.scale.setScalar(2.2 + r() * 1.2); } } };

SETDEF['v_ww1en_sarajevo'] = (X) => {   // cais Appel: rua de pedra, mureta do cais, rio Miljacka, Ponte Latina, predios austro-hungaros ocre/creme, colinas com minaretes
  _w1chao(X, 12, 300, 60, '#9d9384'); groundPlane(X, 0, 120, 14, MW.cobble, DECK + 0.01, 160);
  add(box(300, 0.9, 0.8), toon({ color: '#b9ad98' }), X, DECK + 0.45, -7.6, world);   // mureta do cais
  for (let i = 0; i < 9; i++) libInst(_w1('lampiao'), X - 28 + i * 7, DECK, -7.0, 0, 1);
  groundPlane(X, -22, 300, 28, toon({ color: '#5f8790' }), DECK - 2.5, 8);
  for (let i = 0; i < 26; i++) { const m = add(box(3 + (i % 3), 0.04, 0.12), toon({ color: '#cfe2e6' }), X - 60 + (i * 23) % 120, DECK - 2.45, -10 - (i * 7) % 12, world, { cast: false }); m.userData.wv = i + 200; }
  libInst(_w1('ponte'), X + 4, DECK - 2.6, -23.5, Math.PI / 2, 1.0);   // a ponte comeca na mureta do cais (nao invade a rua)
  _w1chao(X, -53, 300, 34, '#a89c86');
  for (let i = 0; i < 7; i++) libInst(_w1(i % 2 ? 'predio' : 'predio2'), X - 39 + i * 13, DECK, -42 - (i % 2) * 2, 0, 1);   // outra margem
  for (const [x, z] of [[-34, -60], [22, -70], [50, -58]]) libInst(_w1('minarete'), X + x, DECK + 4, z, 0, 1.1);
  _w1ceu(X, -120, ['#7d8f6a', '#8a9a74', '#6e8060']);
  for (const s of [-1, 1]) for (let i = 0; i < 2; i++) libInst(_w1(i ? 'predio' : 'predio2'), X + s * (24 + i * 13), DECK, -2 - i * 2, s * -0.15, 1);   // predios do lado de ca
  makeFlag('austria_hu', X - 12, DECK + 6.5, -8.5, 2.2, 1.2, 6.5); makeFlag('austria_hu', X + 18, DECK + 6.5, -8.5, 2.2, 1.2, 6.5);
};
SETDEF['v_ww1en_gabinete'] = (X) => {   // gabinete imperial (Viena/Berlim/S. Petersburgo, julho 1914): parede de madeira, janelas altas, retrato do imperador, mesa com o mapa da Europa
  groundPlane(X, -2, 40, 30, MW.floor, DECK, 6); groundPlane(X, -2, 14, 8, toon({ color: '#7a2a2a' }), DECK + 0.01, 2);
  add(box(40, 10, 0.4), toon({ color: '#6b4a33' }), X, DECK + 5, -9, world); add(box(40, 3.2, 0.5), toon({ color: '#4f3424' }), X, DECK + 1.6, -8.9, world);
  for (const s of [-1, 1]) { add(box(0.4, 10, 30), toon({ color: '#6b4a33' }), X + s * 14, DECK + 5, -2, world); }
  for (let i = 0; i < 4; i++) { const x = X - 10.5 + i * 7; add(box(2.4, 5.2, 0.1), toon({ color: '#b9d3e0' }), x, DECK + 5.4, -8.7, world); add(box(2.8, 0.3, 0.3), toon({ color: '#c9a84a' }), x, DECK + 8.1, -8.6, world);
    add(box(0.6, 6.4, 0.2), toon({ color: '#7a1f1f' }), x - 1.6, DECK + 5.2, -8.6, world); add(box(0.6, 6.4, 0.2), toon({ color: '#7a1f1f' }), x + 1.6, DECK + 5.2, -8.6, world); }
  libInst(_w1('retrato'), X, DECK + 1.2, -8.6, 0, 1.4);
  libInst(_w1('mesa_mapa'), X, DECK, -4.2, 0, 1.15);
  for (const x of [-12, 12]) libInst(_w1('bandeira'), X + x, DECK, -7.5, 0, 1.2);
  add(box(40, 0.3, 30), toon({ color: '#3f2c20' }), X, DECK + 10, -2, world);
};
SETDEF['v_ww1en_estacao'] = (X) => {   // estacao de trem, agosto de 1914: soldados partindo, trem de tropas com vagoes escritos a giz, bandeiras, cobertura de ferro e vidro
  groundPlane(X, 10, 300, 80, MW.cobble, DECK, 300); add(box(80, 0.5, 6), toon({ color: '#b1a691' }), X, DECK + 0.25, -10, world);
  libInst(_w1('estacao'), X, DECK, -16, 0, 1.2);
  for (const s of [-1, 1]) add(box(80, 0.12, 0.12), toon({ color: '#4a4a4a' }), X, DECK + 0.06, -15 + s * 0.75, world);
  libInst(_w1('locomotiva'), X + 20, DECK, -15, Math.PI, 1.15); for (let i = 0; i < 4; i++) libInst(_w1('vagao_tropa'), X + 8 - i * 10.4, DECK, -15, 0, 1.1);
  for (let i = 0; i < 5; i++) libInst(_w1('predio2'), X - 40 + i * 20, DECK, -34, 0, 1.25);
  for (const [k, x] of [['france', -16], ['uk', -6], ['russia', 6], ['france', 16]]) makeFlag(k, X + x, DECK + 6, -9.2, 2.2, 1.2, 6);
  for (let i = 0; i < 18; i++) { const m = add(new THREE.ConeGeometry(0.35, 0.6, 3), toon({ color: ['#2a4a9a', '#f4f4f0', '#d8282f'][i % 3] }), X - 27 + i * 3.2, DECK + 7.6 - Math.sin(i * 0.9) * 0.2, -10.4, world, { cast: false }); m.rotation.z = Math.PI; }
  _w1ceu(X, -140, ['#8fa0b8', '#9aaac0']);
};
SETDEF['v_ww1en_trincheira'] = (X) => {   // trincheira da Frente Ocidental: parapeito de sacos de areia, revestimento de tabuas, passarela, lama; atras, terra de ninguem com arame e arvores mortas
  _w1chao(X, 0, 300, 60, '#5b4a36'); _w1lama(X, 40, 3, ['#4a3b2b', '#3f4a4f', '#544433']);
  for (let i = 0; i < 9; i++) libInst(_w1('trincheira'), X - 32 + i * 8, DECK, -3.6, 0, 1);
  for (let i = 0; i < 9; i++) libInst(_w1('passarela'), X - 22 + i * 5, DECK - 0.1, -1.9, 0, 1);   // tabuas rente a lama (pe nao afunda nelas)
  _w1chao(X, -40, 300, 60, '#6a5a44');
  for (let i = 0; i < 12; i++) libInst(_w1('arame'), X - 44 + i * 8, DECK + 0.9, -12 - (i % 2) * 2.5, (i % 3) * 0.1, 1.1);
  for (let i = 0; i < 9; i++) libInst(_w1('cratera'), X - 40 + i * 10 + (i % 2) * 3, DECK + 0.2, -22 - (i * 7) % 18, i, 1 + (i % 3) * 0.3);
  for (let i = 0; i < 10; i++) libInst(_w1('arvore_morta'), X - 45 + i * 10 + (i * 3) % 5, DECK, -16 - (i * 11) % 30, i * 0.7, 0.9 + (i % 3) * 0.25);
  _w1ceu(X, -150, ['#8a8478', '#7d786e']);
};
SETDEF['v_ww1en_natal'] = (X) => {   // tregua de Natal de 1914: terra de ninguem com neve, crateras, arame, arvorezinhas com velas no parapeito alemao ao fundo
  _w1chao(X, 0, 300, 120, '#e9eef2'); _w1lama(X, 18, 9, ['#cfd8de', '#b9c4cc'], 90, -2, 50);
  for (let i = 0; i < 10; i++) libInst(_w1('trincheira'), X - 40 + i * 8, DECK + 0.3, -26, 0, 1);
  for (let i = 0; i < 7; i++) libInst(_w1('natal'), X - 24 + i * 8, DECK + 2.4, -25.6, 0, 1.1);
  for (let i = 0; i < 8; i++) libInst(_w1('arame'), X - 36 + i * 9.5, DECK + 0.9, -17 - (i % 2) * 2, 0.1 * i, 1.1);
  for (let i = 0; i < 6; i++) libInst(_w1('cratera'), X - 30 + i * 12, DECK + 0.15, -12 - (i * 5) % 6, i, 1);
  for (let i = 0; i < 6; i++) libInst(_w1('arvore_morta'), X - 34 + i * 13, DECK, -30 - (i * 7) % 14, i, 1.1);
  _w1ceu(X, -150, ['#c8d2dc', '#d6dee6']);
};
SETDEF['v_ww1en_somme'] = (X) => {   // Somme, 1916: campo arrasado de lama e crateras, arame farpado, tocos, artilharia e o primeiro tanque (Mark I)
  _w1chao(X, 0, 300, 120, '#6b5a43'); _w1lama(X, 60, 17, ['#4f4030', '#5b4a37', '#433629']);
  libInst(_w1('tanque'), X + 9, DECK, -10, -0.5, 1.15); libInst(_w1('tanque'), X - 22, DECK, -26, 0.3, 1.1);
  for (const [x, z, r] of [[-12, -14, 0.4], [20, -24, -0.3]]) libInst(_w1('canhao'), X + x, DECK, z, r, 1.3);
  for (let i = 0; i < 14; i++) libInst(_w1('cratera'), X - 50 + i * 8, DECK + 0.2, -18 - (i * 13) % 34, i, 1 + (i % 4) * 0.3);   // crateras longe de onde a tropa pisa (fisica: ninguem flutua sobre buraco)
  for (let i = 0; i < 10; i++) libInst(_w1('arame'), X - 40 + i * 9, DECK + 0.9, -18 - (i % 3) * 4, 0.2 * i, 1.1);
  for (let i = 0; i < 14; i++) libInst(_w1('arvore_morta'), X - 55 + i * 8, DECK, -22 - (i * 9) % 40, i * 0.6, 0.8 + (i % 3) * 0.3);
  _w1ceu(X, -150, ['#867b6c', '#7a7064']);
};
SETDEF['v_ww1en_porto'] = (X) => {   // porto frances (Saint-Nazaire, 1917): cais de pedra, navio de transporte camuflado "dazzle", caixotes, lampioes
  groundPlane(X, 10, 300, 42, MW.cobble, DECK, 300); add(box(300, 1.2, 1), toon({ color: '#8f8676' }), X, DECK - 0.4, -10.5, world);
  groundPlane(X, -60, 400, 100, toon({ color: '#4e7a8c' }), DECK - 1.6, 8);
  for (let i = 0; i < 30; i++) { const m = add(box(4, 0.04, 0.12), toon({ color: '#d6e6ec' }), X - 80 + (i * 37) % 160, DECK - 1.55, -14 - (i * 11) % 60, world, { cast: false }); m.userData.wv = i + 300; }
  libInst(_w1('navio'), X - 2, DECK - 1.6, -18, 0, 1.0);
  for (let i = 0; i < 8; i++) libInst(_w1('lampiao'), X - 28 + i * 8, DECK, -9.2, 0, 1);
  for (let i = 0; i < 10; i++) add(box(1.2, 1.2, 1.2), toon({ color: i % 2 ? '#8a6a45' : '#7b5c3b' }), X + 14 + (i % 4) * 1.3, DECK + 0.6 + Math.floor(i / 4) * 1.2, -7 - (i % 2) * 1.3, world);
  makeFlag('us', X - 14, DECK + 6, -9, 2.2, 1.2, 6); makeFlag('france', X + 8, DECK + 6, -9, 2.2, 1.2, 6);
  _w1ceu(X, -200, ['#8fa3b6', '#9aaec0']);
};
SETDEF['v_ww1en_compiegne'] = (X) => {   // clareira da floresta de Compiegne, 11/11/1918, 5h da manha: trilhos, vagao do marechal Foch, faias de outono
  _w1chao(X, 0, 300, 120, '#7b6b45'); makeTufts(X, -4, 120, 50, 1200, ['#8a7a4a', '#9a7a3a', '#6f6a3a'], () => true, 0.4);
  for (const s of [-1, 1]) add(box(80, 0.12, 0.12), toon({ color: '#4a4a4a' }), X, DECK + 0.06, -9 + s * 0.75, world);
  for (let i = 0; i < 40; i++) add(box(0.3, 0.08, 2.2), toon({ color: '#5a4430' }), X - 40 + i * 2, DECK + 0.02, -9, world);
  libInst(_w1('vagao_foch'), X + 2, DECK, -9, 0, 1.1);
  _w1arv(X - 30, -16, 10, 30, 4, ['#b5652a', '#c98a2e', '#8a5a2a']); _w1arv(X + 34, -16, 10, 30, 5, ['#c98a2e', '#a35a26', '#d3a040']); _w1arv(X, -32, 16, 120, 6, ['#9a5a2a', '#c07a30', '#7a6a30']);
  _w1ceu(X, -150, ['#9aa2a8', '#a8aeb2']);
};
SETDEF['v_ww1en_flandres'] = (X) => {   // Flandres: fileiras de cruzes brancas num campo de papoulas vermelhas (o simbolo da memoria da guerra)
  _w1chao(X, 0, 300, 120, '#6f8a45'); makeTufts(X, -4, 140, 60, 1600, ['#6f8a45', '#7d9a4d', '#5f7a3d'], () => true, 0.4);
  for (let r = 0; r < 7; r++) for (let i = 0; i < 16; i++) libInst(_w1('cruz'), X - 30 + i * 4 + (r % 2) * 2, DECK, -4.5 - r * 3.0, 0, 1.3);
  const rp = P.rng(19); for (let i = 0; i < 70; i++) libInst(_w1('papoulas'), X + (rp() - 0.5) * 80, DECK, 2 - rp() * 34, rp() * 6, 1.1 + rp() * 0.6);
  for (let i = 0; i < 5; i++) libInst(_w1('arvore_morta'), X - 40 + i * 20, DECK, -36 - (i % 2) * 6, i, 1.3);
  _w1ceu(X, -150, ['#8aa070', '#9ab07a']);
};
SETDEF['v_ww1en_espelhos'] = (X) => {   // Galeria dos Espelhos, Versalhes (28/06/1919): arcos espelhados com molduras douradas, lustres de cristal, piso de parque, mesa do tratado
  groundPlane(X, -2, 60, 30, MW.floor, DECK, 10);
  add(box(60, 12, 0.4), toon({ color: '#e8dcc0' }), X, DECK + 6, -9.2, world); add(box(60, 0.4, 30), toon({ color: '#d8c79c' }), X, DECK + 12, -2, world);
  for (let i = 0; i < 9; i++) libInst(_w1('espelho'), X - 24 + i * 6, DECK, -8.9, 0, 1.25);
  for (let i = 0; i < 6; i++) libInst(_w1('lustre'), X - 15 + i * 6, DECK + 8.4, -4 - (i % 2) * 2, 0, 1.3);
  for (const s of [-1, 1]) add(box(0.4, 12, 30), toon({ color: '#e8dcc0' }), X + s * 22, DECK + 6, -2, world);
  libInst(_w1('mesa_tratado'), X, DECK, -4.4, 0, 1.4);
};
// CENARIOS EXCLUSIVOS do video ww2en - Segunda Guerra Mundial (1939-1945). Fonte: referencias/ww2en/folha4_pesquisa.md
// Gleiwitz (31/08/1939, torre de radio de madeira), Polonia (01/09/1939), praia de Dunquerque (1940), Londres na Blitz (1940), Russia (1941),
// Pearl Harbor (07/12/1941), Stalingrado (1942-43, chafariz Barmaley), Normandia (06/06/1944), Berlim (maio/1945, Reichstag), dia da vitoria (08/05/1945),
// ilha do Pacifico, Hiroshima ao longe (06/08/1945) e conves do USS Missouri (02/09/1945).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _w2 = (n) => 'kit/v_ww2en_' + n;
SET_ASSETS.v_ww2en_gleiwitz = ['torre_radio', 'estacao_radio'].map(_w2);
SET_ASSETS.v_ww2en_polonia = ['casa_polonesa', 'panzer', 'betula'].map(_w2);
SET_ASSETS.v_ww2en_dunquerque = ['barquinho', 'contratorpedeiro'].map(_w2);
SET_ASSETS.v_ww2en_londres = ['predio_londres', 'stpaul', 'balao_barragem', 'holofote'].map(_w2);
SET_ASSETS.v_ww2en_russia = ['izba', 'betula'].map(_w2);
SET_ASSETS.v_ww2en_pearl = ['encouracado', 'coqueiro'].map(_w2);
SET_ASSETS.v_ww2en_stalingrado = ['ruina', 'ruina2', 'barmaley'].map(_w2);
SET_ASSETS.v_ww2en_normandia = ['lancha', 'ourico', 'contratorpedeiro'].map(_w2);
SET_ASSETS.v_ww2en_berlim = ['ruina', 'ruina2', 'reichstag'].map(_w2);
SET_ASSETS.v_ww2en_vitoria = ['coluna', 'bandeirolas', 'predio_londres'].map(_w2);
SET_ASSETS.v_ww2en_pacifico = ['coqueiro'].map(_w2);
SET_ASSETS.v_ww2en_hiroshima = ['cogumelo'].map(_w2);
SET_ASSETS.v_ww2en_missouri = ['torre_missouri', 'mesa_rendicao'].map(_w2);
const _w2chao = (X, z, w, d, col, rep = 8) => groundPlane(X, z, w, d, toon({ color: col }), DECK, rep);
const _w2mar = (X, z, w, d, col = '#3f7fa0', y = -1.4) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 40; i++) { const m = add(box(4 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#d8ecf5' }), X - 100 + (i * 41) % 200, DECK + y + 0.05, z - 3 - (i * 13) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 500; } };
const _w2col = (X, z, cols, n = 10, hmin = 10, hvar = 14) => { const r = P.rng(z * 3 + n); for (let i = 0; i < n; i++) { const m = add(new THREE.SphereGeometry(1, 14, 8), toon({ color: cols[i % cols.length] }), X - 300 + i * 600 / n + r() * 20, DECK - 4, z - 80 - r() * 40, world, { cast: false }); m.scale.set(60 + r() * 50, hmin + r() * hvar, 30); } };
const _w2fumaca = (X, pts, col = '#4a4a4e') => { for (const [x, z, h] of pts) for (let k = 0; k < 6; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: k % 2 ? col : '#5c5c60' }), X + x + Math.sin(k) * 1.5 + k * 0.8, DECK + 2 + k * h / 6, z, world, { cast: false }); m.scale.setScalar(2 + k * 0.7); } };   // colunas de fumaca
const _w2pinhos = (X, z0, n, larg, seed) => { const r = P.rng(seed); for (let i = 0; i < n; i++) pineAt(X - larg / 2 + r() * larg, DECK, z0 - r() * 25, 1.4 + r() * 0.8); };

SETDEF['v_ww2en_gleiwitz'] = (X) => {   // estacao de radio de Gleiwitz (Alta Silesia), noite de 31/08/1939: torre de madeira, casa de tijolo, pinheiros, cerca
  _w2chao(X, 0, 300, 120, '#3f5236'); makeTufts(X, -4, 120, 50, 1200, ['#3f5236', '#4a6040', '#36482e'], () => true, 0.4);
  libInst(_w2('torre_radio'), X + 10, DECK, -26, 0.3, 1.0); libInst(_w2('estacao_radio'), X - 6, DECK, -12, 0.1, 1.1);
  for (let i = 0; i < 14; i++) add(box(0.12, 1.6, 0.12), toon({ color: '#5a4a3a' }), X - 30 + i * 4.4, DECK + 0.8, -7, world);
  add(box(62, 0.08, 0.06), toon({ color: '#6a6a6a' }), X - 1, DECK + 1.3, -7, world); add(box(62, 0.08, 0.06), toon({ color: '#6a6a6a' }), X - 1, DECK + 0.8, -7, world);
  _w2pinhos(X, -34, 30, 160, 3); _w2col(X, -150, ['#2c3a30', '#334236']);
};
SETDEF['v_ww2en_polonia'] = (X) => {   // Polonia, 01/09/1939: estrada de terra entre campos de trigo colhido, casas de madeira com telhado de palha, betulas, coluna de tanques
  _w2chao(X, 0, 300, 120, '#c8b06a'); makeTufts(X, -4, 140, 60, 2200, ['#c8b06a', '#d4bc76', '#b99f5c'], () => true, 0.45);
  groundPlane(X, -6.5, 300, 5, toon({ color: '#8a7656' }), DECK + 0.01, 8);
  for (let i = 0; i < 4; i++) libInst(_w2('panzer'), X - 34 + i * 9, DECK, -7.2, 0, 1.1);   // coluna alinhada com a estrada
  for (const [x, z] of [[-24, -18], [-8, -22], [12, -19], [28, -24]]) libInst(_w2('casa_polonesa'), X + x, DECK, z, (x % 3) * 0.1, 1);
  for (let i = 0; i < 12; i++) libInst(_w2('betula'), X - 50 + i * 9, DECK, -30 - (i % 3) * 4, i, 1 + (i % 2) * 0.2);
  _w2col(X, -150, ['#8aa070', '#7d9264']);
};
SETDEF['v_ww2en_dunquerque'] = (X) => {   // praia de Dunquerque, 1940: areia, filas de soldados, barquinhos civis, contratorpedeiro, colunas de fumaca preta do porto
  _w2chao(X, 6, 300, 40, '#d9c79a'); groundPlane(X, -12, 300, 6, toon({ color: '#c2ae80' }), DECK - 0.02, 8); _w2mar(X, -15, 400, 200);
  for (const [x, z, r] of [[-20, -22, 0.2], [-6, -26, -0.3], [8, -21, 0.1], [22, -27, 0.4], [34, -23, -0.2]]) libInst(_w2('barquinho'), X + x, DECK - 1.4, z, r, 1.1);
  libInst(_w2('contratorpedeiro'), X - 10, DECK - 1.4, -60, 0.1, 1.0);
  _w2fumaca(X, [[-40, -50, 22], [30, -70, 26], [55, -45, 18]], '#2e2e32'); _w2col(X, -170, ['#8a96a0', '#97a2ab']);
};
SETDEF['v_ww2en_londres'] = (X) => {   // Londres na Blitz (setembro de 1940): rua de tijolo, cupula de St Paul ao fundo, baloes de barragem, holofotes
  groundPlane(X, 2, 300, 40, MW.cobble, DECK, 300);
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) libInst(_w2('predio_londres'), X + s * (14 + i * 10.5), DECK, -6 - i * 2, s * 0.25, 1);
  for (let i = 0; i < 5; i++) libInst(_w2('predio_londres'), X - 26 + i * 13, DECK, -30, 0, 1.1);
  libInst(_w2('stpaul'), X + 2, DECK, -60, 0, 1.0);
  for (const [x, y, z] of [[-30, 34, -70], [-8, 40, -90], [20, 36, -80], [42, 30, -60]]) libInst(_w2('balao_barragem'), X + x, DECK + y, z, x * 0.03, 1.4);
  for (const x of [-18, 16]) libInst(_w2('holofote'), X + x, DECK, -12, 0, 1.3);
  _w2fumaca(X, [[-34, -44, 24], [26, -52, 30]], '#3a3a3e');
};
SETDEF['v_ww2en_russia'] = (X) => {   // URSS, junho de 1941: campo aberto, izbas de troncos, bosque de betulas
  _w2chao(X, 0, 300, 120, '#8aa050'); makeTufts(X, -4, 140, 60, 2200, ['#8aa050', '#9ab05a', '#7a9046'], () => true, 0.45);
  for (const [x, z] of [[-26, -16], [22, -20], [40, -14]]) libInst(_w2('izba'), X + x, DECK, z, x * 0.01, 1.1);
  for (let i = 0; i < 26; i++) libInst(_w2('betula'), X - 60 + i * 4.8, DECK, -26 - (i * 7) % 12, i, 1 + (i % 3) * 0.15);
  _w2col(X, -150, ['#8aa070', '#9ab07a']);
};
SETDEF['v_ww2en_pearl'] = (X) => {   // Pearl Harbor, 07/12/1941: cais, encouracados ancorados em fila ("Battleship Row"), coqueiros, montanhas verdes de Oahu, fumaca preta
  groundPlane(X, 4, 300, 30, toon({ color: '#b9b2a0' }), DECK, 8); add(box(300, 1.2, 1), toon({ color: '#8f887a' }), X, DECK - 0.4, -10.5, world); _w2mar(X, -11, 400, 200, '#2f7aa0', -1.6);
  for (let i = 0; i < 4; i++) libInst(_w2('encouracado'), X - 36 + i * 24, DECK - 1.6, -30 - (i % 2) * 6, 0, 0.9);
  for (let i = 0; i < 10; i++) libInst(_w2('coqueiro'), X - 40 + i * 9, DECK, -7 + (i % 2) * 1.2, i, 1 + (i % 3) * 0.15);
  _w2fumaca(X, [[-30, -32, 30], [-6, -36, 34], [18, -30, 28]], '#1f1f22'); _w2col(X, -160, ['#4f7a45', '#5a8650', '#456c3c'], 8, 30, 25);
};
SETDEF['v_ww2en_stalingrado'] = (X) => {   // Stalingrado, inverno de 1942-43: predios em ruinas, entulho, neve, o chafariz Barmaley (criancas dancando)
  _w2chao(X, 0, 300, 120, '#dfe4e8'); groundPlane(X, -4, 120, 20, toon({ color: '#9a9590' }), DECK + 0.01, 8);
  libInst(_w2('barmaley'), X + 7, DECK, -9, 0.3, 1.0);
  for (let i = 0; i < 8; i++) libInst(_w2(i % 2 ? 'ruina' : 'ruina2'), X - 42 + i * 12, DECK, -18 - (i % 3) * 5, (i % 2) * 0.2, 1.1);
  _w2fumaca(X, [[-28, -40, 24], [24, -46, 28]], '#3a3a3e'); _w2col(X, -150, ['#b8c0c8', '#c4ccd2']);
};
SETDEF['v_ww2en_normandia'] = (X) => {   // praia de Omaha, 06/06/1944: areia molhada, ouricos de aco, lanchas de desembarque, navios ao largo, falesias
  _w2chao(X, 2, 300, 40, '#cbb88e'); _w2mar(X, -16, 400, 200, '#4a7f96', -1.3);
  for (let i = 0; i < 12; i++) libInst(_w2('ourico'), X - 40 + i * 7 + (i % 2) * 2, DECK, -10 - (i % 3) * 2, i, 1.2);
  for (const [x, z] of [[-22, -24], [-4, -28], [14, -23], [32, -27]]) libInst(_w2('lancha'), X + x, DECK - 1.3, z, -1.5708, 1.0);
  for (const [x, z] of [[-30, -80], [10, -95], [45, -85]]) libInst(_w2('contratorpedeiro'), X + x, DECK - 1.3, z, 0, 1.0);
};
SETDEF['v_ww2en_berlim'] = (X) => {   // Berlim, maio de 1945: Reichstag em ruinas com a bandeira sovietica, predios destruidos, entulho
  _w2chao(X, 0, 300, 120, '#9a9286'); groundPlane(X, -4, 140, 30, toon({ color: '#857d72' }), DECK + 0.01, 8);
  libInst(_w2('reichstag'), X, DECK, -42, 0, 1.0); makeFlag('ussr', X + 1, DECK + 26, -40, 3, 1.8, 6);
  for (let i = 0; i < 6; i++) libInst(_w2(i % 2 ? 'ruina' : 'ruina2'), X + (i < 3 ? -34 + i * 8 : 18 + (i - 3) * 8), DECK, -14 - (i % 3) * 4, i * 0.3, 1);
  _w2fumaca(X, [[-20, -50, 22], [30, -56, 26]], '#4a4a4e'); _w2col(X, -170, ['#9aa2a8', '#a8aeb2']);
};
SETDEF['v_ww2en_vitoria'] = (X) => {   // Dia da Vitoria na Europa (08/05/1945): praca com coluna, bandeirolas, bandeiras dos Aliados, festa
  groundPlane(X, 0, 300, 80, MW.cobble, DECK, 300);
  libInst(_w2('coluna'), X, DECK, -24, 0, 1.0);
  for (let i = 0; i < 6; i++) libInst(_w2('predio_londres'), X - 34 + i * 13.5, DECK, -36, 0, 1.1);
  for (let i = 0; i < 5; i++) libInst(_w2('bandeirolas'), X - 24 + i * 12, DECK + 7.5, -10 - (i % 2) * 3, 0, 1.3);
  for (const [k, x] of [['uk', -18], ['us', -7], ['france', 7], ['ussr', 18]]) makeFlag(k, X + x, DECK + 6, -12, 2.2, 1.2, 6);
};
SETDEF['v_ww2en_pacifico'] = (X) => {   // ilha do Pacifico: praia de areia branca, coqueiros, mata densa, mar azul
  _w2chao(X, 2, 300, 40, '#e8dcb0'); _w2mar(X, -14, 400, 200, '#2a8ab0', -1.2);
  for (let i = 0; i < 12; i++) libInst(_w2('coqueiro'), X - 50 + i * 9, DECK, -8 - (i % 2) * 2, i, 1.1);
  for (let i = 0; i < 18; i++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: i % 2 ? '#2f6a35' : '#3a7a40' }), X - 60 + i * 7, DECK + 1.2, -4 - (i % 3) * 1.4 - 6, world); m.scale.set(2.4, 1.6, 2); }
};
SETDEF['v_ww2en_hiroshima'] = (X) => {   // Hiroshima vista de longe, 06/08/1945: campo, rio, telhados baixos da cidade, a nuvem em cogumelo no horizonte
  _w2chao(X, 0, 300, 120, '#8a9a5a'); makeTufts(X, -4, 120, 50, 1400, ['#8a9a5a', '#7d8e50', '#96a664'], () => true, 0.4);
  for (let i = 0; i < 40; i++) { const x = X - 80 + (i * 37) % 160, z = -60 - (i * 13) % 30; add(box(4 + (i % 3), 2 + (i % 2), 3), toon({ color: '#6a6458' }), x, DECK + 1, z, world); add(box(4.6 + (i % 3), 0.4, 3.6), toon({ color: '#3a3a40' }), x, DECK + 2.2 + (i % 2), z, world); }
  libInst(_w2('cogumelo'), X + 6, DECK - 2, -150, 0, 2.2); _w2col(X, -170, ['#8a96a0', '#7d8a94']);
};
SETDEF['v_ww2en_missouri'] = (X) => {   // conves do USS Missouri na baia de Toquio, 02/09/1945: tabuas de teca cinza, torre de canhoes, mesa da rendicao, mar
  _w2mar(X, 60, 600, 400, '#3a6f8a', -3); groundPlane(X, -2, 60, 26, toon({ color: '#8a8478' }), DECK, 30);
  for (let i = 0; i < 30; i++) add(box(60, 0.01, 0.04), toon({ color: '#6f6a60' }), X, DECK + 0.01, -14 + i * 0.85, world, { cast: false });
  libInst(_w2('torre_missouri'), X - 10, DECK, -10, 0.3, 1.2); libInst(_w2('mesa_rendicao'), X + 1, DECK, -3.5, 0, 1.4);
  for (const s of [-1, 1]) add(box(0.1, 1.1, 26), toon({ color: '#c9c4b8' }), X + s * 28, DECK + 0.55, -2, world);
  makeFlag('us', X + 12, DECK + 7, -12, 2.2, 1.2, 7);
};
// Set dressing: scatters small foreground/mid-ground props (barrels, crates, lanterns, signs, hay, rocks, bushes) so every take has layered depth.
const DRESS = {
  countryside: ['nature/haybale', 'crate', 'barrel', 'tools/bucket', 'nature/bush', 'tools/lantern', 'nature/rocks'],
  outback: ['nature/rocks', 'crate', 'barrel', 'nature/bush', 'tools/shovel', 'nature/haybale', 'tools/bucket'],
  arctic: ['nature/rocks', 'crate', 'barrel', 'tools/lantern', 'nature/rocks'],
  palace: ['crate', 'barrel', 'tools/lantern', 'nature/bush', 'war/drum'],
  jungle: ['nature/bush', 'nature/rocks', 'crate', 'barrel', 'tools/lantern', 'tools/axe'],
  medieval: ['barrel', 'crate', 'tools/lantern', 'war/shield', 'war/sandbags', 'tools/anvil', 'nature/haybale'],
  street: ['barrel', 'crate', 'tools/lantern', 'nature/bench', 'nature/bush', 'tools/ladder'],
  hall: ['barrel', 'crate', 'tools/lantern', 'war/drum', 'mk/Bench'],
  stadium: [],
  harbor: ['crate', 'barrel', 'tools/lantern', 'war/cannonballs', 'tools/bucket'],
  mountain: ['nature/rocks', 'war/sandbags', 'crate', 'barrel', 'tools/shovel', 'tools/lantern'],
};
const SWAY = []; let _swayInit = false;
function dressSet(name, X) {
  if (!_swayInit) { _swayInit = true; UPD.push((W, f, t) => { SWAY.forEach((o) => { const wd = windAt(o.position.x, o.position.z, t); o.rotation.z = Math.sin(t * (1.6 + 1.4 * wd) + o.userData.sw) * o.userData.swA * (0.5 + WX.wind * 1.4 + wd); o.rotation.x = Math.sin(t * 1.3 + o.userData.sw * 2) * o.userData.swA * 0.5; }); }); }
  const list = DRESS[name]; if (!list) return;
  if (!['hall', 'stadium', 'harbor', 'arctic'].includes(name)) { const N = 110, g = new THREE.IcosahedronGeometry(1, 0), im = new THREE.InstancedMesh(g, toon({ color: '#ffffff' }), N), rq = P.rng(5 + name.length), mx = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    const cols = ['#8a8178', '#a39a8c', '#6f675e', '#b3a898', '#7d7468'];
    for (let i = 0; i < N; i++) { const s = 0.04 + rq() * 0.13; v.set(X + (rq() - 0.5) * 34, DECK + s * 0.3, -14 + rq() * 28); e.set(rq() * 6, rq() * 6, rq() * 6); q.setFromEuler(e); sc.set(s * (1 + rq()), s, s * (1 + rq())); mx.compose(v, q, sc); im.setMatrixAt(i, mx); im.setColorAt(i, new THREE.Color(cols[i % 5])); }
    im.castShadow = false; im.receiveShadow = true; world.add(im); } const rf = P.rng(900 + name.length * 13);
  const put = (n, x, z, s) => { if (!LIBA[n]) return; const o = libInst(n, X + x, DECK, z, rf() * 6.28, s); if (/bush|tree|lantern|haybale|scarecrow|flowerbed/.test(n)) { o.userData.sw = rf() * 6; o.userData.swA = n.includes('lantern') ? 0.09 : 0.035; SWAY.push(o); } return o; };
  const fg = list.filter((n) => !/bucket|haybale|bush|tree|palm|ladder|bench|flowerbed|sandbags/.test(n)); const fgl = fg.length ? fg : list;
  for (const k of [-1, 0, 1]) for (let i = 0; i < 5; i++) { const n = fgl[Math.floor(rf() * fgl.length)]; const side = rf() < 0.5 ? -1 : 1; const x = k * 8 + side * (2.6 + rf() * 2.8); put(n, x, 5.2 + rf() * 3.0, 0.42 + rf() * 0.3); }
  for (const k of [-1, 0, 1]) for (let i = 0; i < 4; i++) { const n = list[Math.floor(rf() * list.length)]; const side = rf() < 0.5 ? -1 : 1; const x = k * 8 + side * (3.2 + rf() * 5); put(n, x, -2.5 - rf() * 5, 0.9 + rf() * 0.6); }
}
// ---------- boot: load assets, build the sets this story uses ----------
const DRESS_ASSETS = [...new Set(SETS_USED.flatMap((s) => DRESS[s] || []))];
await loadLib([...new Set([...ASSETS, ...DRESS_ASSETS, ...SETS_USED.flatMap((s) => (globalThis.SET_ASSETS || {})[s] || []), ...Object.values(globalThis.REGMAP || {}).flat()])]);
for (const s of SETS_USED) { SETDEF[s](SETX[s] ?? 0); SETS_BUILT.add(s); if (!window.NODRESS) dressSet(s, SETX[s] ?? 0); }
// ---------- weather + lighting extras (shared by every story): rim light, sun glow, light shafts, WEATHER (wind/rain/snow/fog/leaves) ----------
const rimLight = new THREE.DirectionalLight('#8fb4ff', 0); rimLight.castShadow = false; scene.add(rimLight); scene.add(rimLight.target);
const ND_SKIP = (m) => { m.userData.ndSkip = true; return m; };

// ---- dust motes floating in the light (Ricks Clips: specks drifting in the sunbeams) ----
const MOTES = 220, moteGeo = new THREE.BufferGeometry(); moteGeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(MOTES * 3), 3));
const moteMat = new THREE.PointsMaterial({ size: 0.075, color: '#fff0c4', transparent: true, opacity: 0.6, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true, fog: false });
const motes = ND_SKIP(new THREE.Points(moteGeo, moteMat)); motes.frustumCulled = false; motes.renderOrder = 6; scene.add(motes);
const moteSeed = Array.from({ length: MOTES }, (_, i) => { const r = P.rng(700 + i); return [r(), r(), r(), r(), r(), r()]; });
function updateMotes(f, C, on) {
  motes.visible = on; if (!on) return; const px = C.pos, lk = C.look; let fx = lk[0] - px[0], fy = lk[1] - px[1], fz = lk[2] - px[2]; const fl = Math.hypot(fx, fy, fz) || 1; fx /= fl; fy /= fl; fz /= fl;
  let rx_ = fz, rz_ = -fx; const rl = Math.hypot(rx_, rz_) || 1; rx_ /= rl; rz_ /= rl; const ux = -fy * rx_, uy = fx * rz_ - fz * rx_, uz = fy * rz_; const t = f / 30; const pos = moteGeo.attributes.position;
  for (let i = 0; i < MOTES; i++) { const s = moteSeed[i], d = 2.5 + s[0] * 14, ox = (s[1] - 0.5) * d * 0.9, oy = (s[2] - 0.5) * d * 1.5;
    const dx = Math.sin(t * (0.4 + s[3]) + s[4] * 6) * 0.5, dy = Math.sin(t * (0.3 + s[5] * 0.5) + s[3] * 6) * 0.45 - ((t * 0.15 * (0.4 + s[4])) % 1.2), dz = Math.cos(t * (0.35 + s[4]) + s[1] * 6) * 0.5;
    pos.setXYZ(i, px[0] + fx * d + rx_ * ox + ux * oy + dx, px[1] + fy * d + uy * oy + dy, px[2] + fz * d + rz_ * ox + uz * oy + dz); }
  pos.needsUpdate = true; moteMat.opacity = 0.16 + 0.14 * Math.min(1, (C.moteK ?? 1)); }
// sun glow + light shafts
const glowTex = (() => { const [c, g] = cvs(256, 256); const gr = g.createRadialGradient(128, 128, 4, 128, 128, 128); gr.addColorStop(0, 'rgba(255,240,200,1)'); gr.addColorStop(0.25, 'rgba(255,220,160,.5)'); gr.addColorStop(1, 'rgba(255,200,120,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return c; })();
const sunGlow = ND_SKIP(new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: P.tex(glowTex), transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending }))); sunGlow.renderOrder = -1; scene.add(sunGlow);
const shaftTex = (() => { const [c, g] = cvs(64, 256); const gr = g.createLinearGradient(0, 0, 64, 0); gr.addColorStop(0, 'rgba(255,230,170,0)'); gr.addColorStop(0.5, 'rgba(255,230,170,.9)'); gr.addColorStop(1, 'rgba(255,230,170,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 256); const g2 = g.createLinearGradient(0, 0, 0, 256); g2.addColorStop(0, 'rgba(0,0,0,0)'); g2.addColorStop(1, 'rgba(0,0,0,1)'); g.globalCompositeOperation = 'destination-in'; g.fillStyle = g2; g.fillRect(0, 0, 64, 256); return c; })();
const shafts = []; for (let i = 0; i < 7; i++) { const m = ND_SKIP(new THREE.Mesh(new THREE.PlaneGeometry(2.6, 22), new THREE.MeshBasicMaterial({ map: P.tex(shaftTex), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.0, side: THREE.DoubleSide }))); m.renderOrder = 3; scene.add(m); shafts.push(m); }
// ---------- WEATHER SYSTEM (always on in the engine): wind, gusts, rain, snow, fog, leaves, lightning ----------
// W.weather = { wind: 0..1.5, dx, dz (wind direction), rain: 0..1, snow: 0..1, fog: 0..1, leaves: 0..1 }. Defaults: light breeze.
const WX = { wind: 0.5, dx: 1, dz: 0.25, rain: 0, snow: 0, fog: 0, leaves: 0, gust: 0 };
const WX_DEFAULT = { wind: 0.5, dx: 1, dz: 0.25, rain: 0, snow: 0, fog: 0, leaves: 0 };
const windAt = (x, z, t) => { const g = 0.5 + 0.5 * Math.sin(t * 1.3 - (x * WX.dx + z * WX.dz) * 0.09 + Math.sin(z * 0.05) * 2); return WX.wind * (0.55 + 0.9 * g * (0.4 + 0.6 * WX.wind)); };   // traveling gust wave
const RAIN_N = 3000, SNOW_N = 1500, LEAF_N = 70;
const rainMesh = new THREE.InstancedMesh(new THREE.BoxGeometry(0.016, 1.0, 0.016), new THREE.MeshBasicMaterial({ color: '#cfe4ff', transparent: true, opacity: 0.55, depthWrite: false, fog: false }), RAIN_N); rainMesh.userData.ndSkip = true; rainMesh.frustumCulled = false; rainMesh.renderOrder = 4; scene.add(rainMesh);
const snowMesh = new THREE.InstancedMesh(new THREE.SphereGeometry(0.035, 5, 4), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.95, depthWrite: false, fog: false }), SNOW_N); snowMesh.userData.ndSkip = true; snowMesh.frustumCulled = false; snowMesh.renderOrder = 4; scene.add(snowMesh);
const leafMesh = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.16, 0.1), new THREE.MeshBasicMaterial({ color: '#ffffff', side: THREE.DoubleSide, transparent: true, depthWrite: false }), LEAF_N); leafMesh.userData.ndSkip = true; leafMesh.frustumCulled = false; leafMesh.renderOrder = 4; scene.add(leafMesh);
{ const c = ['#e0a13a', '#c4572c', '#8fb54a', '#f1c85a', '#b8743a']; for (let i = 0; i < LEAF_N; i++) leafMesh.setColorAt(i, new THREE.Color(c[i % c.length])); leafMesh.instanceColor.needsUpdate = true; }
const rp = P.rng(404), RSEED = [], SSEED = [], LSEED = []; for (let i = 0; i < RAIN_N; i++) RSEED.push([rp(), rp(), rp()]); for (let i = 0; i < SNOW_N; i++) SSEED.push([rp(), rp(), rp(), rp()]); for (let i = 0; i < LEAF_N; i++) LSEED.push([rp(), rp(), rp(), rp()]);
const _qq = new THREE.Quaternion(), _ee = new THREE.Euler(), _pp = new THREE.Vector3(), _ss = new THREE.Vector3(), _mm = new THREE.Matrix4();
function weatherParticles(f, camPos) {
  const t = f / 30, R = 10;
  rainMesh.visible = WX.rain > 0.02; if (rainMesh.visible) {
    const n = Math.floor(RAIN_N * Math.min(1, WX.rain)), slant = Math.atan2(WX.wind * 0.9, 1); rainMesh.count = n;
    for (let i = 0; i < n; i++) { const r = RSEED[i]; const y = ((r[1] * 16 - t * 15 * (0.8 + r[2] * 0.4)) % 16 + 16) % 16; _pp.set(camPos.x + (r[0] - 0.5) * 2 * R + (16 - y) * 0.3 * WX.wind * WX.dx, camPos.y - 4 + y, camPos.z + (r[2] - 0.5) * 2 * R + (16 - y) * 0.3 * WX.wind * WX.dz); _ee.set(0.0, 0, -slant * WX.dx); _qq.setFromEuler(_ee); { const nr = Math.hypot(_pp.x - camPos.x, _pp.z - camPos.z) < 3.4 ? 0 : 1; _ss.set(nr, nr, nr); } /* sem riscos gigantes colados na lente */ _mm.compose(_pp, _qq, _ss); rainMesh.setMatrixAt(i, _mm); } rainMesh.instanceMatrix.needsUpdate = true; }
  snowMesh.visible = WX.snow > 0.02; if (snowMesh.visible) {
    const n = Math.floor(SNOW_N * Math.min(1, WX.snow)); snowMesh.count = n;
    for (let i = 0; i < n; i++) { const r = SSEED[i]; const y = ((r[1] * 14 - t * (1.0 + r[3] * 1.2)) % 14 + 14) % 14; _pp.set(camPos.x + (r[0] - 0.5) * 2 * R + Math.sin(t * 1.3 + r[3] * 9) * 0.6 + (14 - y) * 0.5 * WX.wind * WX.dx, camPos.y - 3 + y, camPos.z + (r[2] - 0.5) * 2 * R + Math.cos(t * 1.1 + r[3] * 7) * 0.5 + (14 - y) * 0.5 * WX.wind * WX.dz); _ss.setScalar(0.7 + r[3]); _mm.compose(_pp, _qq.identity(), _ss); snowMesh.setMatrixAt(i, _mm); } snowMesh.instanceMatrix.needsUpdate = true; }
  leafMesh.visible = WX.leaves > 0.02; if (leafMesh.visible) {
    const n = Math.floor(LEAF_N * Math.min(1, WX.leaves)); leafMesh.count = n;
    for (let i = 0; i < n; i++) { const r = LSEED[i]; const u = ((r[0] + t * (0.05 + 0.05 * WX.wind) * (0.6 + r[3])) % 1 + 1) % 1; _pp.set(camPos.x - 16 + u * 32 * WX.dx + Math.sin(t * 2 + r[1] * 9) * 0.8, camPos.y - 1.5 + r[2] * 6 + Math.sin(t * 1.5 + r[3] * 7) * 0.8, camPos.z - 14 + r[1] * 20); _ee.set(t * 3 + r[3] * 9, t * 2 + r[1] * 5, t * 4); _qq.setFromEuler(_ee); _ss.setScalar(1); _mm.compose(_pp, _qq, _ss); leafMesh.setMatrixAt(i, _mm); } leafMesh.instanceMatrix.needsUpdate = true; }
}

function setWeather(W) { const w = window.WXO || W.weather || WX_DEFAULT; WX.wind = w.wind ?? 0.5; WX.dx = w.dx ?? 1; WX.dz = w.dz ?? 0.25; WX.rain = w.rain || 0; WX.snow = w.snow || 0; WX.fog = w.fog || 0; WX.leaves = w.leaves || 0; clima2Set(w); }
function sceneryLights(L, f, C, focus) {
  if (WX.fog > 0) { scene.fog.near = Math.max(8, scene.fog.near * (1 - 0.85 * WX.fog)); scene.fog.far = Math.max(60, scene.fog.far * (1 - 0.7 * WX.fog)); scene.fog.color.lerp(new THREE.Color('#c9d2dc'), 0.6 * WX.fog); }
  if (WX.rain > 0.02) { scene.fog.color.lerp(new THREE.Color('#7f8da0'), 0.5 * WX.rain); scene.fog.far *= 1 - 0.4 * WX.rain; hemi.intensity *= 1 - 0.25 * WX.rain; sun.intensity *= 1 - 0.45 * WX.rain; }
  // rim light: opposite the sun, colored; sun glow in the sky; volumetric shafts on request
  const az = (L.az + 180) * Math.PI / 180, el = Math.max(8, L.el * 0.7) * Math.PI / 180;
  rimLight.color.set(L.rimC || '#9fc0ff'); rimLight.intensity = L.rimI ?? 0.55; rimLight.position.set(focus.x + Math.cos(el) * Math.cos(az) * 60, focus.y + Math.sin(el) * 60, focus.z + Math.cos(el) * Math.sin(az) * 60); rimLight.target.position.copy(focus);
  const sa = L.az * Math.PI / 180, se = L.el * Math.PI / 180; sunGlow.position.set(C.pos[0] + Math.cos(se) * Math.cos(sa) * 1000, C.pos[1] + Math.sin(se) * 1000, C.pos[2] + Math.cos(se) * Math.sin(sa) * 1000); sunGlow.lookAt(C.pos[0], C.pos[1], C.pos[2]); sunGlow.scale.setScalar(L.glow ? 520 : 0.0001); sunGlow.material.opacity = L.glow || 0;
  clima2Lights(f);
  updateMotes(f, C, !!L.shafts);
  shafts.forEach((m, i) => { m.visible = !!L.shafts; if (!L.shafts) return; const k = i / (shafts.length - 1) - 0.5; m.material.opacity = L.shafts * (0.35 + 0.25 * Math.sin(f * 0.03 + i)); m.position.set(C.look[0] + k * 9 + Math.sin(f * 0.01 + i) * 0.4, C.look[1] + 8, C.look[2] - 3 - Math.abs(k) * 4); m.rotation.set(0, Math.atan2(C.pos[0] - m.position.x, C.pos[2] - m.position.z), -0.35); });
}// ---------- CLIMA 2 (ordem do Gibson 29/11): chuvisco, granizo, respingos da chuva no chao, RAIOS com clarao, TERREMOTO (camera treme), INUNDACAO (agua sobe),
// BRASAS/faiscas subindo, CINZAS caindo, POEIRA/areia soprada, FUMACA de batalha e GRAO de filme. Campos em W.weather (spec "wx"):
//   hail, drizzle, splash, lightning, quake, flood, embers, ash, dust, smoke, grain (0..1)  +  _a (inicio do plano, para o horario dos raios)
const C2 = { hail: 0, splash: 0, lightning: 0, quake: 0, flood: 0, embers: 0, ash: 0, dust: 0, smoke: 0, grain: 0, a: 0 };
function clima2Set(w) { for (const k of ['hail', 'splash', 'lightning', 'quake', 'flood', 'embers', 'ash', 'dust', 'smoke', 'grain']) C2[k] = w[k] || 0; C2.a = w._a || 0; C2.pcol = w.poeira_cor || null; C2.march = w.marcha === 0 ? 0 : 1;
  if (w.drizzle) { WX.rain = Math.max(WX.rain, 0.28 * w.drizzle); C2.drizzle = w.drizzle; } else C2.drizzle = 0; if (WX.rain > 0.45 && !w.splash && w.splash !== 0) C2.splash = WX.rain; }
const _c2mk = (geo, mat, n) => { const m = new THREE.InstancedMesh(geo, mat, n); m.userData.ndSkip = true; m.frustumCulled = false; m.renderOrder = 4; m.visible = false; scene.add(m); return m; };
const HAIL_N = 900, SPL_N = 260, EMB_N = 420, ASH_N = 520, DUST_N = 700;
const hailMesh = _c2mk(new THREE.IcosahedronGeometry(0.035, 0), new THREE.MeshBasicMaterial({ color: '#f4f8ff', transparent: true, opacity: 0.95, depthWrite: false, fog: false }), HAIL_N);
const splMesh = _c2mk(new THREE.TorusGeometry(0.07, 0.01, 4, 12), new THREE.MeshBasicMaterial({ color: '#e2efff', transparent: true, opacity: 0.55, depthWrite: false }), SPL_N);
const _c2dot = P.tex(P.radial('255,255,255', 1));   /* particula REDONDA (sem textura o ponto sai quadrado) */
const _c2pts = (n, col, size, add, op) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3).fill(1), 3));
  const p = new THREE.Points(g, new THREE.PointsMaterial({ size, color: col, map: _c2dot, alphaTest: 0.01, vertexColors: true, transparent: true, opacity: op, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, sizeAttenuation: true, fog: !add }));
  p.userData.ndSkip = true; p.frustumCulled = false; p.renderOrder = 5; p.visible = false; scene.add(p); return p; };
const embPts = _c2pts(EMB_N, '#ffffff', 0.16, true, 1), ashPts = _c2pts(ASH_N, '#8f8984', 0.11, false, 0.9), dustPts = _c2pts(DUST_N, '#a98457', 1.4, false, 0.32);
const C2S = []; { const r = P.rng(2911); for (let i = 0; i < 1400; i++) C2S.push([r(), r(), r(), r(), r()]); }
// inundacao: lamina de agua barrenta em volta da camera, com ondinhas que andam
const floodTex = (() => { const [c, g] = cvs(256, 256); g.fillStyle = '#5f7f86'; g.fillRect(0, 0, 256, 256); const r = P.rng(77); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(220,235,240,${0.15 + r() * 0.3})`; g.fillRect(r() * 256, r() * 256, 6 + r() * 22, 1.5); } return c; })();
const floodT = P.tex(floodTex); floodT.wrapS = floodT.wrapT = THREE.RepeatWrapping; floodT.repeat.set(60, 60);
const floodMesh = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), new THREE.MeshBasicMaterial({ map: floodT, color: '#b9c7c4', transparent: true, opacity: 0.86, depthWrite: true }));
floodMesh.rotation.x = -Math.PI / 2; floodMesh.renderOrder = 3; floodMesh.visible = false; scene.add(floodMesh);
// raio: tronco + galhos de cilindros finos, refeito a cada descarga (semente pelo numero da descarga: mesmo raio em todo render)
const boltGrp = new THREE.Group(); boltGrp.visible = false; scene.add(boltGrp); const boltMat = new THREE.MeshBasicMaterial({ color: '#f2f6ff', transparent: true, opacity: 1, fog: false, blending: THREE.AdditiveBlending, depthWrite: false });
let boltId = -1;
function buildBolt(id, cam) { while (boltGrp.children.length) { const o = boltGrp.children.pop(); o.geometry.dispose(); } const r = P.rng(5000 + id);
  const fx = cam.look[0] - cam.pos[0], fz = cam.look[2] - cam.pos[2], fl = Math.hypot(fx, fz) || 1, d = 140 + r() * 90, side = (r() - 0.5) * 1.1 * d;
  let x = cam.pos[0] + fx / fl * d + (-fz / fl) * side, z = cam.pos[2] + fz / fl * d + (fx / fl) * side, y = DECK + 95 + r() * 30;
  const seg = (x0, y0, z0, x1, y1, z1, rad) => { const len = Math.hypot(x1 - x0, y1 - y0, z1 - z0), m = ND_SKIP(new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, len, 5, 1, true), boltMat)); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(x1 - x0, y1 - y0, z1 - z0).normalize()); m.renderOrder = 7; boltGrp.add(m); };
  const walk = (x, y, z, yEnd, rad, depth) => { while (y > yEnd) { const nx = x + (r() - 0.5) * 14, ny = y - 6 - r() * 9, nz = z + (r() - 0.5) * 6; seg(x, y, z, nx, Math.max(ny, yEnd), nz, rad); if (depth < 2 && r() < 0.28) walk(nx, ny, nz, ny - 18 - r() * 25, rad * 0.55, depth + 1); x = nx; y = ny; z = nz; } };
  walk(x, y, z, DECK, 0.55, 0); }
function clima2Flash(f) { if (C2.lightning < 0.05) return 0; const rel = f - C2.a - 9, per = Math.round(62 - 22 * Math.min(1, C2.lightning)); if (rel < 0) return 0; const n = Math.floor(rel / per), k = rel - n * per;
  return k === 0 ? 0.32 : k === 1 ? 0.08 : k === 3 ? 0.24 : k === 4 ? 0.1 : 0; }
function clima2Cam(f) { if (C2.quake < 0.02) return null; const t = f / 30, A = 0.13 * C2.quake * (0.75 + 0.25 * Math.sin(t * 1.7));
  return { dx: A * (Math.sin(t * 37) * 0.6 + Math.sin(t * 61 + 1) * 0.4), dy: A * 0.7 * Math.sin(t * 43 + 2), dz: A * 0.5 * Math.sin(t * 29 + 4), roll: 0.012 * C2.quake * Math.sin(t * 23) }; }
function clima2Particles(f, cp, C) {
  const t = f / 30, R = 10;
  hailMesh.visible = C2.hail > 0.02; if (hailMesh.visible) { const n = Math.floor(HAIL_N * Math.min(1, C2.hail)); hailMesh.count = n;
    for (let i = 0; i < n; i++) { const r = C2S[i]; const cyc = ((r[1] + t * (1.1 + r[2] * 0.4)) % 1 + 1) % 1; const gx = cp.x + (r[0] - 0.5) * 2 * R, gz = cp.z + (r[3] - 0.5) * 2 * R;
      const y = cyc < 0.82 ? DECK + 14 * (1 - cyc / 0.82) : DECK + 0.03 + 0.45 * Math.sin((cyc - 0.82) / 0.18 * Math.PI) * (1 - (cyc - 0.82) / 0.18);   /* cai e QUICA no chao */
      _pp.set(gx + (cyc - 0.82) * 1.2 * (r[4] - 0.5), y, gz); _ss.setScalar(0.7 + r[4] * 0.8); _mm.compose(_pp, _qq.identity(), _ss); hailMesh.setMatrixAt(i, _mm); } hailMesh.instanceMatrix.needsUpdate = true; }
  splMesh.visible = C2.splash > 0.05 || C2.hail > 0.3; if (splMesh.visible) { const n = SPL_N; splMesh.count = n; const lx = C.look[0], lz = C.look[2];
    for (let i = 0; i < n; i++) { const r = C2S[i + 300]; const ph = ((r[0] + t * (2.2 + r[1])) % 1 + 1) % 1, cycN = Math.floor(r[0] + t * (2.2 + r[1])), rr = P.rng(i * 131 + cycN)();
      _pp.set(lx + (r[2] - 0.5) * 16 + (rr - 0.5) * 3, DECK + 0.03, lz + (r[3] - 0.5) * 12); _ee.set(Math.PI / 2, 0, 0); _qq.setFromEuler(_ee); _ss.setScalar(0.2 + ph * 1.6); _mm.compose(_pp, _qq, _ss); splMesh.setMatrixAt(i, _mm); }
    splMesh.instanceMatrix.needsUpdate = true; splMesh.material.opacity = 0.5 * Math.min(1, Math.max(C2.splash, C2.hail)); }
  const pts = (P_, N_, k, fn) => { P_.visible = k > 0.02; if (!P_.visible) return; const pos = P_.geometry.attributes.position, col = P_.geometry.attributes.color, n = Math.floor(N_ * Math.min(1, k)); P_.geometry.setDrawRange(0, n);
    for (let i = 0; i < n; i++) fn(i, C2S[i + 600], pos, col); pos.needsUpdate = true; col.needsUpdate = true; };
  const lx = C.look[0], lz = C.look[2];
  /* 29/11: brasas, cinzas e poeira ficam DENTRO do quadro (2 a 16 m na frente da camera), senao somem no plano aberto */
  let fx = C.look[0] - C.pos[0], fy = C.look[1] - C.pos[1], fz = C.look[2] - C.pos[2]; const fl_ = Math.hypot(fx, fy, fz) || 1; fx /= fl_; fy /= fl_; fz /= fl_;
  let rx_ = fz, rz_ = -fx; const rl_ = Math.hypot(rx_, rz_) || 1; rx_ /= rl_; rz_ /= rl_;
  const VP = (r, d0, d1, oy) => { const d = d0 + r[0] * (d1 - d0), ox = (r[1] - 0.5) * d * 1.0; return [cp.x + fx * d + rx_ * ox, cp.y + fy * d + oy * d * 0.9, cp.z + fz * d + rz_ * ox]; };
  pts(embPts, EMB_N, C2.embers, (i, r, pos, col) => { const cyc = ((r[2] + t * (0.18 + r[3] * 0.22)) % 1 + 1) % 1, q = VP(r, 2.5, 18, 0); pos.setXYZ(i, q[0] + Math.sin(t * 2 + r[3] * 9) * 0.4 + cyc * 2.5 * WX.wind * WX.dx, Math.max(DECK + 0.1, q[1] - 2.2 * (1 - r[4])) + cyc * 6, q[2] + Math.cos(t * 1.7 + r[2] * 7) * 0.4);
    const fl = (0.6 + 0.4 * Math.sin(t * (9 + r[3] * 8) + r[4] * 20)) * Math.min(1, (1 - cyc) * 2.5) * Math.min(1, cyc * 8); col.setXYZ(i, 1.4 * fl, (0.5 + 0.3 * r[1]) * fl, 0.12 * fl); });
  pts(ashPts, ASH_N, C2.ash, (i, r, pos, col) => { const cyc = ((r[2] + t * (0.07 + r[3] * 0.05)) % 1 + 1) % 1, q = VP(r, 2, 16, 0); pos.setXYZ(i, q[0] + Math.sin(t * 0.9 + r[3] * 9) * 0.6 + (1 - cyc) * 2 * WX.wind * WX.dx, Math.max(DECK + 0.05, q[1] + 3.5 - cyc * 7 + (r[4] - 0.5) * 2), q[2] + Math.cos(t * 0.7 + r[2] * 6) * 0.5); const g = 0.7 + 0.3 * r[4]; col.setXYZ(i, g, g, g); });
  pts(dustPts, DUST_N, C2.dust, (i, r, pos, col) => { const u = ((r[2] + t * (0.06 + 0.09 * WX.wind) * (0.6 + r[3])) % 1 + 1) % 1, q = VP(r, 3, 22, 0); pos.setXYZ(i, q[0] + (u - 0.5) * 14 * WX.dx, DECK + 0.15 + r[4] * r[4] * 3.5 + Math.sin(t * 1.3 + r[3] * 8) * 0.25, q[2] + (u - 0.5) * 14 * WX.dz); const g = 0.8 + 0.2 * r[3]; col.setXYZ(i, g, g, g); });
  floodMesh.visible = C2.flood > 0.02; if (floodMesh.visible) { floodMesh.position.set(cp.x, DECK - 0.05 + 0.95 * Math.min(1, C2.flood), cp.z); floodT.offset.set(t * 0.02 * WX.dx, t * 0.012); }
  const fl = clima2Flash(f); boltGrp.visible = fl > 0.07; if (boltGrp.visible) { const per = Math.round(62 - 22 * Math.min(1, C2.lightning)), id = Math.floor((f - C2.a - 9) / per) + C2.a * 7; if (id !== boltId) { boltId = id; buildBolt(id, C); } }
}
function clima2Lights(f) {
  if (C2.smoke > 0.02) { scene.fog.color.lerp(new THREE.Color('#7d756c'), 0.4 * C2.smoke); scene.fog.near = Math.max(14, scene.fog.near * (1 - 0.4 * C2.smoke)); scene.fog.far = Math.max(120, scene.fog.far * (1 - 0.35 * C2.smoke)); sun.intensity *= 1 - 0.3 * C2.smoke; }
  if (C2.dust > 0.3) { scene.fog.color.lerp(new THREE.Color('#b8925e'), 0.6 * C2.dust); scene.fog.near = Math.max(8, scene.fog.near * (1 - 0.6 * C2.dust)); scene.fog.far = Math.max(60, scene.fog.far * (1 - 0.6 * C2.dust)); sun.intensity *= 1 - 0.25 * C2.dust; }
  if (C2.embers > 0.3) { hemi.color.lerp(new THREE.Color('#ffb070'), 0.2 * C2.embers); }
  const fl = clima2Flash(f); if (fl > 0) { hemi.intensity *= 1 + 2.2 * fl; }
}
// ---------- POEIRA DE MARCHA (ordem do Gibson 29/11): batalhao andando/correndo levanta poeira nos pes, na cor do chao ----------
// Sem estado: compara a posicao de cada ator no quadro f com f-2 e desenha um rastro de 3 idades (nova/pequena/densa -> velha/grande/rala).
const MD_LAY = [[3, 0.55, 0.5], [8, 1.0, 0.32], [15, 1.6, 0.17]], MD_N = 1400;
const mdPts = MD_LAY.map(([, sz, op]) => _c2pts(MD_N, '#ffffff', sz, false, op));
function marchDust(f, acts, prev) {
  const on = C2.march !== 0 && !window.NODUST; const col = new THREE.Color(C2.pcol || '#b39a72');
  const cnt = [0, 0, 0];
  if (on) for (let i = 0; i < acts.length && i < prev.length; i++) {
    const a = acts[i], p = prev[i]; if (!a || !p || a.outfit === undefined || a.outfit !== p.outfit || a.crop || a.fly || a.text !== undefined) continue;
    const g = a.ground ?? DECK; if (a.y > g + 0.35 || Math.abs(a.roll || 0) > 0.3) continue;
    const vx = (a.x - p.x) / 2, vz = (a.z - p.z) / 2, sp = Math.hypot(vx, vz); if (sp < 0.012 || sp > 0.9) continue;
    const k_ = Math.min(1, sp / 0.06) * (a.s || 1);
    MD_LAY.forEach(([age, , ], L) => {
      const P_ = mdPts[L], pos = P_.geometry.attributes.position, cl = P_.geometry.attributes.color;
      for (let j = 0; j < 2; j++) { if (cnt[L] >= MD_N) return; const r = P.rng(i * 977 + L * 131 + j * 17 + Math.floor((f - age) / 4) * 7)(), r2 = P.rng(i * 313 + L * 71 + j * 5 + Math.floor((f - age) / 4) * 11)();
        const ag = age + (f % 4) + j * 2; pos.setXYZ(cnt[L], a.x - vx * ag * 0.9 + (r - 0.5) * 0.7 * k_, g + 0.12 + ag * 0.025 * k_, a.z - vz * ag * 0.9 + (r2 - 0.5) * 0.5 + 0.05);
        const sh = 0.88 + 0.12 * r; cl.setXYZ(cnt[L], col.r * sh, col.g * sh, col.b * sh); cnt[L]++; } });
  }
  mdPts.forEach((P_, L) => { P_.visible = cnt[L] > 0; P_.geometry.setDrawRange(0, cnt[L]); P_.geometry.attributes.position.needsUpdate = true; P_.geometry.attributes.color.needsUpdate = true; });
}
// ---------- FX2 (ordem do Gibson 29/11: "efeitos com qualidade hollywoodiana"): FOGO VIVO, EXPLOSAO 3D, VEICULOS ANIMADOS e LUZ REAL dos efeitos ----------
// Tudo sem estado (cada quadro e' funcao do numero do quadro) para o render em paralelo continuar identico.
const FXL_N = 6, fxLights = [];   // luzes pontuais fixas (sem recompilar shader): fogo, explosao, clarao de tiro
for (let i = 0; i < FXL_N; i++) { const L = new THREE.PointLight('#ff8a3a', 0, 26, 1.6); L.castShadow = false; scene.add(L); fxLights.push(L); }
const _fxTex = (draw, w = 128, h = 256) => { const [c, g] = cvs(w, h); draw(g, w, h); const t = P.tex(c); return t; };
const flameTex = _fxTex((g, w, h) => { const gr = g.createRadialGradient(w / 2, h * 0.72, 2, w / 2, h * 0.6, h * 0.55); gr.addColorStop(0, 'rgba(255,250,215,1)'); gr.addColorStop(0.25, 'rgba(255,210,90,0.95)'); gr.addColorStop(0.55, 'rgba(255,120,30,0.75)'); gr.addColorStop(0.8, 'rgba(200,40,10,0.3)'); gr.addColorStop(1, 'rgba(120,20,0,0)');
  g.fillStyle = gr; g.beginPath(); g.moveTo(w / 2, 4); g.bezierCurveTo(w * 0.95, h * 0.45, w * 0.98, h * 0.82, w / 2, h - 4); g.bezierCurveTo(w * 0.02, h * 0.82, w * 0.05, h * 0.45, w / 2, 4); g.fill(); });
const puffTex = _fxTex((g, w, h) => { for (let k = 0; k < 7; k++) { const x = w * (0.3 + 0.4 * ((k * 37) % 10) / 10), y = h * (0.3 + 0.4 * ((k * 53) % 10) / 10), r = w * (0.22 + 0.1 * (k % 3)); const gr = g.createRadialGradient(x, y, 1, x, y, r); gr.addColorStop(0, 'rgba(255,255,255,0.9)'); gr.addColorStop(0.6, 'rgba(255,255,255,0.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); } }, 128, 128);
const ringTex = _fxTex((g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, w * 0.3, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(255,240,200,0)'); gr.addColorStop(0.7, 'rgba(255,230,180,0.85)'); gr.addColorStop(1, 'rgba(255,230,180,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, 128, 128);
const propTex = _fxTex((g, w, h) => { g.translate(w / 2, h / 2); for (let k = 0; k < 2; k++) { g.rotate(Math.PI / 2 * k); const gr = g.createLinearGradient(-w / 2, 0, w / 2, 0); gr.addColorStop(0, 'rgba(40,40,40,0)'); gr.addColorStop(0.5, 'rgba(40,40,40,0.55)'); gr.addColorStop(1, 'rgba(40,40,40,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(0, 0, w / 2, h * 0.07, 0, 0, 7); g.fill(); } g.fillStyle = 'rgba(60,60,60,0.12)'; g.beginPath(); g.arc(0, 0, w / 2, 0, 7); g.fill(); }, 128, 128);
const _bb = (tex, add_, n, ord = 6) => { const arr = []; for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, fog: !add_, blending: add_ ? THREE.AdditiveBlending : THREE.NormalBlending })); m.userData.ndSkip = true; m.renderOrder = ord; m.visible = false; m.frustumCulled = false; scene.add(m); arr.push(m); } return arr; };
const FL = _bb(flameTex, true, 160), SM = _bb(puffTex, false, 220, 5), RG = _bb(ringTex, true, 8, 7), PR = _bb(propTex, false, 8, 7);
const FB = []; for (let i = 0; i < 48; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 14, 10), new THREE.MeshBasicMaterial({ color: '#ffb04a', transparent: true, depthWrite: false, fog: false })); m.userData.ndSkip = true; m.renderOrder = 6; m.visible = false; scene.add(m); FB.push(m); }
const DB = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(0.18, 0), new THREE.MeshBasicMaterial({ color: '#2a2420' }), 240); DB.userData.ndSkip = true; DB.frustumCulled = false; DB.count = 0; scene.add(DB);
const _fxn = (a, b) => Math.sin(a * 1.7 + b) * 0.5 + Math.sin(a * 3.1 + b * 2.3) * 0.3 + Math.sin(a * 7.3 + b * 0.7) * 0.2;   // ruido suave
const _bbFace = (m) => m.quaternion.copy(camera.quaternion);
const _bbox = {}; function _boxOf(asset) { if (_bbox[asset]) return _bbox[asset]; const o = LIBA[asset]; if (!o) return null; const b = new THREE.Box3().setFromObject(o); return (_bbox[asset] = b); }
function fx2(f, props, S) {
  const t = f / 30; let iF = 0, iS = 0, iR = 0, iP = 0, iB = 0, nD = 0; const lights = [];
  const cp = camera.position;
  const flame = (x, y, z, s, seed, life = 1) => {   // FOGO: 3 camadas de labaredas que tremem, lingua de fogo subindo, fumaca, brasas e luz
    for (let k = 0; k < 7 && iF < FL.length; k++) { const m = FL[iF++]; const ph = seed * 3.7 + k * 1.31; const hh = (1.1 + 0.35 * _fxn(t * 2.2, ph)) * s * (k < 3 ? 1.4 : k < 5 ? 1.0 : 0.65) * life; const ww = hh * (0.55 + 0.1 * _fxn(t * 3, ph + 5));
      m.visible = true; m.scale.set(ww, hh, 1); m.position.set(x + (k - 3) * 0.16 * s + 0.12 * s * _fxn(t * 2.6, ph + 9), y + hh * 0.42, z + (k % 2) * 0.05); _bbFace(m); m.material.opacity = (k < 3 ? 0.55 : 0.85) * (0.85 + 0.15 * Math.sin(t * 17 + ph)); m.material.color.setRGB(1, k < 3 ? 0.75 : 1, k < 3 ? 0.55 : 0.9); }
    for (let k = 0; k < 4 && iF < FL.length; k++) { const m = FL[iF++]; const cyc = ((t * 1.6 + k / 4 + seed * 0.13) % 1); m.visible = true; const sz = 0.5 * s * (1 - cyc) * life; m.scale.set(sz * 0.6, sz, 1); m.position.set(x + 0.3 * s * _fxn(t + k, seed), y + (0.6 + cyc * 1.9) * s, z); _bbFace(m); m.material.opacity = 0.8 * (1 - cyc); m.material.color.setRGB(1, 0.85, 0.6); }
    for (let k = 0; k < 6 && iS < SM.length; k++) { const m = SM[iS++]; const cyc = ((t * 0.22 + k / 6 + seed * 0.07) % 1); const sz = (0.8 + cyc * 3.2) * s; m.visible = true; m.scale.set(sz, sz, 1); m.position.set(x + cyc * 2.2 * s * WX.wind * WX.dx + 0.4 * _fxn(t * 0.5, k), y + (1.8 + cyc * 7) * s, z + cyc * WX.dz); _bbFace(m); m.material.opacity = 0.55 * Math.sin(cyc * Math.PI); m.material.color.set('#3a3632'); }
    lights.push({ x, y: y + 1.2 * s, z, i: (5 + 2.2 * _fxn(t * 6, seed)) * s * life, c: '#ff9a4a', r: 6 + 3 * s });
  };
  for (const p of props || []) {
    if (/fire|fogo|chama/.test(p.asset)) flame(p.x, p.y ?? DECK, p.z, (p.s || 1) * 1.1, (p.x * 7 + p.z * 3) % 17);
    const spd = p.spd || 0; const bx = spd > 0.3 && /^kit\/|vehicles\//.test(p.asset) && !/fire/.test(p.asset) ? _boxOf(p.asset) : null;
    if (!bx) continue;
    const s = p.s || 1, cy = Math.cos(p.ry || 0), sy_ = Math.sin(p.ry || 0), back = bx.min.z * s, front = bx.max.z * s, wid = (bx.max.x - bx.min.x) * s, hgt = (bx.max.y - bx.min.y) * s;
    const W2 = (lx, ly, lz) => [p.x + lx * cy + lz * sy_, (p.y ?? DECK) + ly, p.z - lx * sy_ + lz * cy];
    const air = (p.y ?? DECK) > DECK + 1.5;
    if (!air) {   // VEICULO NO CHAO: poeira levantada atras + fumaca de escapamento (puffs que sobem e somem)
      for (let k = 0; k < 8 && iS < SM.length; k++) { const m = SM[iS++]; const cyc = ((t * 1.3 + k / 8) % 1); const q = W2((k % 2 ? 0.45 : -0.45) * wid, 0.2 + cyc * 1.2, back - cyc * 3.5); const sz = (0.8 + cyc * 2.6) * Math.min(2, s);
        m.visible = true; m.scale.set(sz, sz, 1); m.position.set(q[0], q[1], q[2]); _bbFace(m); m.material.opacity = 0.5 * (1 - cyc); m.material.color.set(C2.pcol || '#b59b74'); }
      for (let k = 0; k < 4 && iS < SM.length; k++) { const m = SM[iS++]; const cyc = ((t * 0.9 + k / 4) % 1); const q = W2(0.3 * wid, hgt * 0.75 + cyc * 1.4, back - 0.2 - cyc * 1.2); const sz = (0.3 + cyc * 1.1) * Math.min(2, s);
        m.visible = true; m.scale.set(sz, sz, 1); m.position.set(q[0], q[1], q[2]); _bbFace(m); m.material.opacity = 0.45 * (1 - cyc); m.material.color.set('#4a4642'); }
    } else if (iP < PR.length) {   // AVIAO: helice girando (disco borrado) no nariz
      const m = PR[iP++]; const q = W2(0, (bx.min.y + bx.max.y) / 2 * s, front + 0.05); m.visible = true; const r = Math.min(wid, hgt) * 0.55 + 0.4; m.scale.set(r, r, 1); m.position.set(q[0], q[1], q[2]); m.rotation.set(0, p.ry || 0, t * 41); m.material.opacity = 0.9;
    }
  }
  // EXPLOSAO 3D: bola de fogo que cresce e escurece, onda de choque, destrocos, coluna de fumaca, clarao de luz
  const boom = (x, y, z, s, age, seed) => { const k0 = age / 48;
    for (let k = 0; k < 6 && iB < FB.length; k++) { const m = FB[iB++]; const ph = seed + k * 2.1; const g = Math.min(1, age / 6); if (age > 22) { m.visible = false; continue; }
      const r = s * 0.42 * (0.45 + 0.55 * g + 0.25 * k / 6) * (1 + 0.6 * k0);
      m.visible = true; m.scale.setScalar(r * (0.9 + 0.15 * Math.sin(ph))); m.position.set(x + Math.cos(ph) * 0.4 * s * g, y + 0.25 * s + Math.sin(ph * 1.3) * 0.25 * s * g + k0 * 1.6 * s, z + Math.sin(ph) * 0.25 * s);
      const u = Math.min(1, age / 14); m.material.color.setRGB(1 - 0.75 * u * u, 0.82 - 0.62 * u, 0.42 - 0.3 * u); m.material.opacity = age < 9 ? 0.95 : Math.max(0, 0.95 - (age - 9) / 13); m.material.blending = age < 9 ? THREE.AdditiveBlending : THREE.NormalBlending; }
    if (age < 14 && iR < RG.length) { const m = RG[iR++]; const r = s * 0.5 * (1 + age * 0.6); m.visible = true; m.scale.set(r * 2, r * 0.7, 1); m.position.set(x, y + 0.2, z); m.rotation.set(-Math.PI / 2 * 0.85, 0, 0); m.material.opacity = 0.8 * (1 - age / 14); }
    for (let k = 0; k < 7 && iS < SM.length; k++) { const cyc = Math.max(0, (age - 5 - k * 2) / 42); if (cyc <= 0 || cyc >= 1) continue; const m = SM[iS++]; const sz = s * (0.9 + cyc * 2.4); m.visible = true; m.scale.set(sz, sz, 1);
      m.position.set(x + (k - 3) * 0.35 * s + cyc * WX.wind * WX.dx, y + s * (0.6 + cyc * 3.2) * (k < 4 ? 1 : 0.35), z + (k % 2) * 0.3); _bbFace(m); m.material.opacity = (k < 4 ? 0.6 : 0.45) * Math.sin(cyc * Math.PI); m.material.color.set(k < 4 ? '#3a3632' : (C2.pcol || '#8a7658')); }
    for (let k = 0; k < 18 && nD < 240; k++) { const ang = (seed + k * 2.39), el = 0.4 + (k % 5) * 0.22, v = (5 + (k % 4) * 2.2) * s, tt = age / 30; const yy = y + 0.3 + v * Math.sin(el) * tt - 9.8 * tt * tt; if (yy < DECK) continue;
      _pp.set(x + Math.cos(ang) * v * Math.cos(el) * tt, yy, z + Math.sin(ang) * v * Math.cos(el) * tt); _ee.set(age * 0.3 + k, age * 0.2, k); _qq.setFromEuler(_ee); _ss.setScalar(0.6 + (k % 3) * 0.4); _mm.compose(_pp, _qq, _ss); DB.setMatrixAt(nD++, _mm); }
    lights.push({ x, y: y + 1.5, z, i: 55 * s * Math.max(0, 1 - age / 16) * (age < 2 ? 1.5 : 1), c: '#ffb860', r: 22 * s }); };
  for (const e of (S && S.fx) || []) { if ((e.k !== 'burst' && e.k !== 'flash') || !e.at) continue; const age = f - e.a; if (age < 0 || age > 48) continue; const [x, y, z] = e.at, s = (e.s || 1) * 1.1;
    if (e.k === 'flash' || (e.s || 1) < 1.5) { if (age < 5) lights.push({ x, y: Math.max(y, DECK + 1.2), z, i: 45 * (1 - age / 5), c: '#ffd890', r: 12 }); continue; }   /* tiro: so clarao de luz rapido */
    boom(x, y, z, s, age, (e.a * 13) % 97); }
  // AVIOES BOMBARDEANDO ("bombas": true) e METRALHANDO ("tiros": true): bombas caem com gravidade e explodem no chao; tracantes saem do nariz
  for (const p of props || []) { if (!(p.bombas || p.tiros) || !p.spd) continue; const ry = p.ry || 0, sy_ = Math.sin(ry), cy = Math.cos(ry), hy = (p.y ?? DECK) - DECK;
    if (p.bombas) for (let r = 0; r < 6; r++) { const tr = (p.pa || 0) + 10 + r * 14; const dt = (f - tr) / 30; if (dt < 0) continue; const tfall = Math.sqrt(2 * Math.max(0.5, hy) / 9.8);
      const bx = p.x - (p.vx || 0) * (f - tr) / 30 + (p.vx || 0) * dt * 0.9, bz = p.z - (p.vz || 0) * (f - tr) / 30 + (p.vz || 0) * dt * 0.9;   /* sai de onde o aviao estava ao soltar e segue a inercia */
      if (dt < tfall) { if (nD < 240) { _pp.set(bx, (p.y ?? DECK) - 0.6 - 4.9 * dt * dt, bz); _ee.set(Math.PI / 2 - Math.min(1.2, dt * 1.2), ry, 0); _qq.setFromEuler(_ee); _ss.set(1.1, 2.6, 1.1); _mm.compose(_pp, _qq, _ss); DB.setMatrixAt(nD++, _mm); } }
      else { const age = Math.round((dt - tfall) * 30); if (age <= 48) boom(bx, DECK, bz, 1.9, age, r * 17 + 5); } }
    if (p.tiros) { const bx_ = _boxOf(p.asset); const fr = bx_ ? bx_.max.z * (p.s || 1) : 2;
      for (let k = 0; k < 3 && iF < FL.length; k++) { const m = FL[iF++]; const u = ((f * 0.37 + k / 3) % 1); const L = 2 + u * 14; m.visible = true; m.scale.set(0.12, 1.6, 1);
        m.position.set(p.x + sy_ * (fr + L), (p.y ?? DECK) - 0.2 - L * 0.35, p.z + cy * (fr + L)); m.quaternion.setFromEuler(new THREE.Euler(0.35, ry, Math.PI / 2)); m.material.opacity = 0.9 * (1 - u); m.material.color.setRGB(1, 0.9, 0.5); }
      if (f % 4 < 2) lights.push({ x: p.x + sy_ * fr, y: p.y ?? DECK, z: p.z + cy * fr, i: 20, c: '#ffe0a0', r: 10 }); } }
  for (let i = iF; i < FL.length; i++) FL[i].visible = false; for (let i = iS; i < SM.length; i++) SM[i].visible = false; for (let i = iR; i < RG.length; i++) RG[i].visible = false; for (let i = iP; i < PR.length; i++) PR[i].visible = false; for (let i = iB; i < FB.length; i++) FB[i].visible = false;
  DB.count = nD; DB.instanceMatrix.needsUpdate = true;
  // LUZ REAL: as luzes mais fortes perto da camera acendem (fogo tremendo, clarao de explosao); o resto fica apagado
  lights.sort((a, b) => (b.i / (1 + Math.hypot(b.x - cp.x, b.z - cp.z) * 0.05)) - (a.i / (1 + Math.hypot(a.x - cp.x, a.z - cp.z) * 0.05)));
  fxLights.forEach((L, i) => { const l = lights[i]; if (!l) { L.intensity = 0; return; } L.position.set(l.x, l.y, l.z); L.color.set(l.c); L.intensity = Math.max(0, l.i); L.distance = l.r; });
}
// ---------- cards ----------
const CM = 2.25; // card height in metres (design 600x1000 -> 2.25 m)
// 29/11 CARTA COM FOLGA (bug do dinheiro cortado no porco): a carta tem 240 unidades de sobra de cada lado e 150 no topo (desenho 1080x1150),
// mao esticada, objeto na mao, arma erguida, chapeu alto e rabo do porco nao encostam mais na borda. O personagem continua do mesmo tamanho.
const CPX = 240, CPY = 150, CDW = 600 + 2 * CPX, CDH = 1000 + CPY, CWK = CDW / 600, CHK = CDH / 1000;
const CW = Math.round(1200 * CWK), CH = Math.round(2000 * CHK);
const cardGeo = new THREE.PlaneGeometry(CM * 0.6 * CWK, CM * CHK); cardGeo.translate(0, CM * CHK / 2 - CM * 0.025, 0);
const blobTex = P.tex(P.radial('20,14,30', 0.6));
const cardWind = { t: { value: 0 }, a: { value: 0.05 } }; const cardLight = { side: { value: 0 }, head: { value: 0.10 }, body: { value: 0.16 } };
class Card {
  constructor(scale = 1, idx = 0) { this.idx = idx;   // semente do vento pelo INDICE da carta (antes Math.random: cada navegador sorteava outra e os personagens/textos tremiam entre quadros)
    [this.c, this.g] = (() => { const c = document.createElement('canvas'); c.width = CW; c.height = CH; return [c, c.getContext('2d')]; })(); this.cw = CW; this.ch = CH;
    this.t = new THREE.CanvasTexture(this.c); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    this.mat = new THREE.MeshBasicMaterial({ map: this.t, transparent: true, alphaTest: 0.02, side: THREE.DoubleSide, fog: true });
    this.uFlip = { value: 1 }; this.mat.onBeforeCompile = (sh) => { sh.uniforms.wT = cardWind.t; sh.uniforms.wA = cardWind.a; sh.uniforms.wS = this.seed = { value: (this.idx * 2.399963) % 6.2832 }; sh.uniforms.cSide = cardLight.side; sh.uniforms.cHead = cardLight.head; sh.uniforms.cBody = cardLight.body; sh.uniforms.cFlip = this.uFlip;
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float cSide, cHead, cBody, cFlip;').replace('#include <aomap_fragment>', `#include <aomap_fragment>
      #ifdef USE_MAP
      { float hd = smoothstep(.565 / ${CHK.toFixed(4)}, .6 / ${CHK.toFixed(4)}, vMapUv.y); float hw = mix(.15, .2, hd) / ${CWK.toFixed(4)}; float uu = clamp((vMapUv.x - .5) / hw, -1., 1.) * cFlip; float tt = uu * cSide; float dk = smoothstep(-.15, .9, -tt); float g = mix(cBody, cHead, hd);
        reflectedLight.indirectDiffuse *= (1. - g * dk) * mix(vec3(1.), vec3(.9, .87, 1.), dk * .55); }
      #endif`);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float wT, wA, wS;').replace('#include <begin_vertex>', `#include <begin_vertex>
      float hh_ = clamp((position.y + .056) / 2.25, 0., 1.15); float top_ = hh_ * hh_; float hem_ = smoothstep(.55, .0, hh_) * smoothstep(0., .12, hh_);
      transformed.x += wA * (top_ * (.55 * sin(wT * 1.9 + wS) + .35 * sin(wT * 4.3 + wS * 2.)) + hem_ * .5 * sin(wT * 7. + hh_ * 11. + wS));
      transformed.y -= wA * top_ * .15 * (1. + sin(wT * 2.3 + wS));`); };
    this.mesh = new THREE.Mesh(cardGeo, this.mat); this.mesh.userData.card = true; this.mesh.userData.nd = cardNd(this.t); this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.t, alphaTest: 0.5 });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, fog: true }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.userData.ndSkip = true; this.blob.renderOrder = 1;
    scene.add(this.mesh); scene.add(this.blob); this.key = ''; this.mesh.visible = this.blob.visible = false;
  }
  draw(key, fn, th = CH, crop = 0) {   // crop = fracao do alto da carta que fica visivel (0 = tudo): motorista dentro do carro mostra so' cabeca e ombros
    // th = altura (px) do canvas desta carta. Escolhida pelo tamanho do ator na tela (ver cardTier): multidao distante nao precisa de 1200x2000.
    if (key === this.key && th === this.ch && crop === this.crop) return; this.key = key; this.crop = crop;
    if (th !== this.ch) { this.ch = th; this.cw = Math.round(th * CW / CH); this.c.width = this.cw; this.c.height = this.ch; this.t.dispose(); }
    const g = this.g; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, this.cw, this.ch); g.setTransform(this.cw / CDW, 0, 0, this.ch / CDH, CPX * this.cw / CDW, CPY * this.ch / CDH);
    if (crop) { g.save(); g.beginPath(); g.rect(-CPX, -CPY, CDW, CPY + 1000 * crop); g.clip(); }
    const p = new T.Pen(g); fn(p); if (crop) g.restore(); this.t.needsUpdate = true;
    this.bbox = window.INSPECT ? contentBox(this.c) : null;
  }
}
const _cb = document.createElement('canvas'); _cb.width = 120; _cb.height = 200; const _cbg = _cb.getContext('2d', { willReadFrequently: true });
function contentBox(src) { _cbg.clearRect(0, 0, 120, 200); _cbg.drawImage(src, 0, 0, 120, 200); const d = _cbg.getImageData(0, 0, 120, 200).data; let x0 = 120, x1 = 0, y0 = 200, y1 = 0;
  for (let y = 0; y < 200; y++) for (let x = 0; x < 120; x++) if (d[(y * 120 + x) * 4 + 3] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  return x1 < x0 ? null : { x0: x0 / 120, x1: (x1 + 1) / 120, y0: y0 / 200, y1: (y1 + 1) / 200 }; }
const cards = []; const getCard = (i) => cards[i] || (cards[i] = new Card(1, i));
window.__dumpCard = (i) => cards[i] ? cards[i].c.toDataURL('image/png') : '';   // depuracao: imagem da carta i (edgecheck.mjs --dump)

// ---------- render targets & post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { samples: (window.MSAA ?? 0), type: THREE.HalfFloatType });
const rtNd = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtInk = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsGeo = new THREE.PlaneGeometry(2, 2);
const fs = (mat) => { const s = new THREE.Scene(); s.add(new THREE.Mesh(fsGeo, mat)); return s; };
const inkU = { col: { value: rtColor.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 }, px: { value: 1.6 }, fogCol: { value: new THREE.Color() },
  sat: { value: 1.08 }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, vig: { value: 0.22 }, flash: { value: 0 }, grn: { value: 0 }, gsd: { value: 0 }, expo: { value: 1 }, zbl: { value: 0 }, gamt: { value: 1 }, gky: { value: [0.0345, 0.1828, 0.3812, 0.6605, 0.8814, 0.9631, 1] }, gkm: { value: [1.483, 1.404, 1.22, 0.987, 0.661, 0.435, 0.369] }, gsat: { value: new THREE.Vector3(0.983, 1.273, 1.457) }, gtS: { value: new THREE.Vector3(0.0647, -0.0137, -0.0541) }, gtM: { value: new THREE.Vector3(-0.0165, -0.0024, 0.0698) }, gtH: { value: new THREE.Vector3(-0.0075, -0.0004, 0.0267) }, gvig: { value: new THREE.Vector2(0.10, 0.45) } };
const inkScene = fs(new THREE.ShaderMaterial({ uniforms: inkU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D col, nd; uniform vec2 res; uniform float focus, cinf, near; uniform float grn, gsd; uniform float px, sat, vig, flash, expo, zbl, gamt; uniform float gky[7], gkm[7]; uniform vec3 gsat, gtS, gtM, gtH; uniform vec2 gvig; uniform vec3 fogCol, lift, gain; varying vec2 vUv;

  vec3 srgb2lin(vec3 c){ return mix(c/12.92, pow((c+.055)/1.055, vec3(2.4)), step(.04045, c)); }
  vec3 lin2srgb(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,0.), vec3(1./2.4))-.055, step(.0031308, c)); }
  vec3 rgb2lab(vec3 c){ vec3 l = srgb2lin(c); vec3 xyz = mat3(.4124,.2126,.0193, .3576,.7152,.1192, .1805,.0722,.9505) * l / vec3(.95047,1.,1.08883);
    vec3 f = mix(7.787*xyz + 16./116., pow(max(xyz,1e-5), vec3(1./3.)), step(.008856, xyz)); return vec3(116.*f.y-16., 500.*(f.x-f.y), 200.*(f.y-f.z)); }
  vec3 lab2rgb(vec3 L){ float fy = (L.x+16.)/116., fx = fy + L.y/500., fz = fy - L.z/200.; vec3 f = vec3(fx,fy,fz); vec3 t3 = f*f*f; vec3 xyz = mix((f-16./116.)/7.787, t3, step(.008856, t3)) * vec3(.95047,1.,1.08883);
    vec3 l = mat3(3.2406,-.9689,.0557, -1.5372,1.8758,-.2040, -.4986,.0415,1.0570) * xyz; return clamp(lin2srgb(l), 0., 1.); }
  // Reference-fitted display grade (tone curve through 7 knots, saturation by zone, 3-way tint, vignette) -- numbers measured on 20 reference shorts
  const float gx[7] = float[7](0., .1, .25, .5, .75, .9, 1.);
  float gradeCurve(float x){ x = clamp(x, 0., 1.); int i = 0; if (x > gx[1]) i = 1; if (x > gx[2]) i = 2; if (x > gx[3]) i = 3; if (x > gx[4]) i = 4; if (x > gx[5]) i = 5;
    float x0 = gx[i], h = gx[i+1] - x0, t = (x - x0) / h, t2 = t*t, t3 = t2*t;
    return (2.*t3 - 3.*t2 + 1.) * gky[i] + (t3 - 2.*t2 + t) * h * gkm[i] + (-2.*t3 + 3.*t2) * gky[i+1] + (t3 - t2) * h * gkm[i+1]; }
  vec3 gradeRC(vec3 src, vec2 uv){
    vec3 c = vec3(gradeCurve(src.r), gradeCurve(src.g), gradeCurve(src.b));
    float y = dot(c, vec3(.2126, .7152, .0722)); float wS = 1. - smoothstep(0., .55, y), wH = smoothstep(.45, 1., y), wM = 1. - wS - wH;
    float s = gsat.y + (gsat.x - gsat.y) * wS + (gsat.z - gsat.y) * wH; c = vec3(y) + s * (c - vec3(y));
    c += wS * gtS + wM * gtM + wH * gtH;
    float r = length(uv * 2. - 1.) * .70710678; c *= 1. - gvig.x * smoothstep(gvig.y, 1., r);
    return mix(src, clamp(c, 0., 1.), gamt); }
  float edgeAt(vec2 uv, float r){
    vec4 c = texture2D(nd, uv); if (dot(c.rgb,c.rgb) < .01) return 0.; float d = c.a; vec3 n = c.rgb*2.-1.;
    float e = 0.; float rr = r * clamp(7./d, .62, 1.25); float i0 = 1./d;
    for (int i=0;i<16;i++){ float a = float(i)*.785398 + (i>7 ? .39 : 0.); float k = i>7 ? .5 : 1.;
      vec2 o = vec2(cos(a), sin(a))*rr*k/res; vec4 s = texture2D(nd, uv+o);
      float ds = s.a; bool card = dot(s.rgb,s.rgb) < .01;
      if (card && ds > 0.) continue;            // character cards: never outlined by the world ink
      if (card) ds = 1e4;                        // sky
      vec3 ns = s.rgb*2.-1.;
      // depth jump, near side only -- measured against the local PLANE: on a flat surface 1/depth is affine on screen, so the opposite tap
      // predicts this one (2/d - 1/d2).  A plain depth ratio inked ground seen at a grazing angle as a huge black band at the horizon.
      float ip = i0; vec4 s2 = texture2D(nd, uv-o); if (dot(s2.rgb,s2.rgb) >= .01) ip = max(2.*i0 - 1./s2.a, 0.);
      e = max(e, smoothstep(.006, .02, (ip - 1./ds)/i0));
      if (!card && abs(ds-d)/d < .06) e = max(e, smoothstep(.93, .80, dot(n, ns)) * .9); // crease
    }
    return e * (1. - smoothstep(150., 450., d)*.3);
  }
  void main(){
    vec3 c = texture2D(col, vUv).rgb;
    if (zbl > .01) { vec3 acc = c; vec2 dir = (vec2(.5) - vUv); for (int i = 1; i < 9; i++) { acc += texture2D(col, vUv + dir * (float(i) / 8.) * zbl * .22).rgb; } c = acc / 9.; }
    { vec3 bl = vec3(0.); for (int i=0;i<12;i++){ float a_ = float(i)*.5236; vec2 o = vec2(cos(a_),sin(a_)) * (i<6 ? 14. : 34.) / res; vec3 s_ = texture2D(col, vUv+o).rgb; bl += max(s_ - .82, 0.); } c += bl * .07 * vec3(1.,.93,.82); }
    float e = edgeAt(vUv, px) * (1. - .75*zbl);
    c = mix(c, vec3(.012,.01,.014), e);
    if (flash < -0.5) c = vec3(e);
    c = c*gain + lift; c *= expo; c = clamp(c, 0., 1.); { vec3 d_ = gradeRC(lin2srgb(c), vUv); d_ = mix(d_, d_*d_*(3.-2.*d_), .24); c = srgb2lin(d_); }   // contraste medido no canal: mais preto profundo (4% dos pixels), mesma media
    c = mix(c, vec3(1.), flash);
    if (grn > 0.) { float h_ = fract(sin(dot(floor(vUv * res) + gsd, vec2(12.9898, 78.233))) * 43758.5453); c = clamp(c + (h_ - .5) * grn, 0., 1.); }   // grao de filme
    float dd = texture2D(nd, vUv).a; if (dd <= 0.) dd = 2000.; float kk = 1. - focus/dd; float coc_ = kk > 0. ? cinf*kk : min(-kk*cinf*near, cinf*1.4);
    gl_FragColor = vec4(c, coc_); }` }));
const dofU = { src: { value: rtInk.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 } };
const dofScene = fs(new THREE.ShaderMaterial({ uniforms: dofU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src, nd; uniform vec2 res; uniform float focus, cinf, near; varying vec2 vUv;
  // O CoC vem pronto no alfa de src (calculado no passe de tinta): 1 leitura por amostra em vez de 2. Numero de amostras proporcional a area do disco (min 8, max 48).
  void main(){
    vec4 s0 = texture2D(src, vUv); float c0 = s0.a;
    if (cinf < .5 || c0 < .6) { gl_FragColor = linearToOutputTexel(vec4(s0.rgb, 1.)); return; }
    int n = int(clamp(c0*c0*.9, 10., 48.));
    vec3 acc = vec3(0.); float wsum = 0.;
    for (int i=0;i<48;i++){ if (i >= n) break; float fi = float(i); float r = sqrt((fi+.5)/float(n)); float a = fi*2.39996;
      vec2 o = vec2(cos(a), sin(a))*r*c0/res; vec4 t = texture2D(src, vUv+o);
      float w = smoothstep(r*c0-1.5, r*c0+.5, t.a + .5);
      acc += t.rgb*w; wsum += w; }
    gl_FragColor = linearToOutputTexel(vec4(acc/max(wsum,1e-3), 1.)); }` }));
// final copy with sRGB handled by the renderer output (we render to screen with linear->sRGB in the shader chunk)
dofScene.children[0].material.toneMapped = false;

// ---------- per-frame state ----------
const tmpV = new THREE.Vector3();
function applyLight(L, f) {
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi;
  sun.color.set(L.sun); sun.intensity = L.sunI;
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0; skyU.stars.value = L.stars || 0;
  inkU.sat.value = L.sat; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000');
}
function placeSun(L, focus) {
  // sun direction from azimuth/elevation in world space
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 80); sun.target.position.copy(focus);
  const ext = L.shadowExt || 30, sc = sun.shadow.camera; sc.left = -ext; sc.right = ext; sc.top = ext; sc.bottom = -ext; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix();
}

// ---- resolucao adaptativa das cartas (otimizacao de render): altura do canvas = altura do ator na tela (+folga), em degraus de ~1.25x.
// Deterministico (depende so' do quadro, nunca do estado anterior) => shards/retomadas geram exatamente a mesma imagem. CARD_FULL=1 desliga.
const CARD_TIERS = [256, 320, 400, 500, 640, 800, 1000, 1280, 1600, 2000];
function cardTier(a, cam) {
  if (window.CARD_FULL) return CH;
  const s = a.s || 1, dx = a.x - cam.position.x, dy = a.y + 1.1 * s - cam.position.y, dz = a.z - cam.position.z;
  const d = Math.max(0.4, Math.hypot(dx, dy, dz)), px = (CM * s) / (2 * d * Math.tan(rx(cam.fov) / 2)) * H;
  const need = Math.min(CH, px * CHK * (window.CARD_HEADROOM || 1.2)); for (const t of CARD_TIERS) if (t >= need) return t; return CH;
}
const LIFT_K = 0.16;
function drawActors(list, cam) {
  cards.forEach((c) => { c.mesh.visible = c.blob.visible = false; });
  list.forEach((a, i) => {
    const c = getCard(i);
    c.draw(a.key, a.draw, cardTier(a, cam), a.crop || 0);
    const s = a.s || 1;
    c.mesh.visible = true; c.mesh.position.set(a.x, a.y + (Math.abs(a.roll || 0) > 0.3 ? Math.abs(Math.sin(a.roll)) * LIFT_K * s : 0), a.z);   /* 20/11: CAIU = deitado SOBRE o chao (antes metade do tronco ficava enterrada: a carta girava pelos pes) */ c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s); c.uFlip.value = a.flip ? -1 : 1;
    c.mesh.rotation.set(0, Math.atan2(cam.position.x - a.x, cam.position.z - a.z) + (a.yaw || 0), a.roll || 0);
    if (a.keepColor) { const gn = inkU.gain.value; c.mat.color.setRGB(Math.min(1.5, 1.06 / Math.max(0.5, gn.r)), Math.min(1.5, 1.03 / Math.max(0.5, gn.g)), Math.min(1.5, 1.3 / Math.max(0.5, gn.b))); if (c.mat.fog) { c.mat.fog = false; c.mat.needsUpdate = true; } } else { if (a.tint) c.mat.color.set(a.tint); else { const gn = inkU.gain.value, k = 0.55, f_ = (v) => 1 + k * (Math.min(1.4, 1 / Math.max(0.6, v)) - 1); c.mat.color.setRGB(f_(gn.r), f_(gn.g), f_(gn.b)); }   /* compensa 55% da cor da luz: rosto continua branco (canal), sem virar laranja no por do sol */ if (!c.mat.fog) { c.mat.fog = true; c.mat.needsUpdate = true; } }
    if (c.mat.depthTest === !!a.front) { c.mat.depthTest = !a.front; c.mat.depthWrite = !a.front; c.mat.needsUpdate = true; }
    c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false;
    c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false && !a.crop && a.y < DECK + 0.5) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? DECK) + 0.02, a.z); c.blob.scale.set(0.95 * s, 0.6 * s, 1); }
  });
}

const swapForNd = (on) => {
  scene.traverse((o) => {
    if (o.isPoints) { if (on) { o.userData.vis0 = o.visible; o.visible = false; } else if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; } return; }
    if (!o.isMesh) return;
    if (on) {
      o.userData.mat0 = o.material;
      if (o.userData.ndSkip) { o.userData.vis0 = o.visible; o.visible = false; return; }
      if (o === sky || o.userData.sky) { o.userData.vis0 = o.visible; o.visible = false; return; }
      o.material = o.userData.nd || ndMat;
    } else {
      o.material = o.userData.mat0; if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; }
    }
  });
};

window.inspectFrame = (f) => {
  window.INSPECT = true;
  const S = shotAt(f), C = window.TESTCAM ? { flash: 0, ...window.TESTCAM } : camAt(f), W_ = worldAt(f);
  setWeather(W_); worldState(W_, f); sceneryUpdate(W_, f);
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0)); camera.fov = C.fov; camera.updateProjectionMatrix(); scene.updateMatrixWorld(true); camera.updateMatrixWorld(true);
  const acts = actorsAt(f, T), out = { f, shot: S.id, cam: { pos: C.pos, look: C.look, fov: C.fov }, actors: [] };
  const occl = []; scene.traverse((o) => { if (o.isMesh && o.visible && !o.userData.ndSkip && !o.userData.card && !o.userData.sky && !o.isInstancedMesh && o !== sky && o.material !== undefined && !/gosma/.test(o.name || '')) {   /* 30/11: material que o personagem ARREMESSA nao e' obstaculo */ let v = true, p = o; while (p) { if (!p.visible) v = false; p = p.parent; } if (v && !o.userData.nd) occl.push(o); } });
  const ray = new THREE.Raycaster(), cp = camera.position.clone();
  // camera inside geometry: short rays in 6 directions
  let inside = null; for (const d of [[0, 0, -1], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]]) { const dir = new THREE.Vector3(...d).applyQuaternion(camera.quaternion); ray.set(cp, dir); ray.far = 0.35; const h = ray.intersectObjects(occl, false); if (h.length) { inside = (h[0].object.name || h[0].object.geometry.type) + '@' + h[0].distance.toFixed(2); break; } }
  if (!inside && C.pos[1] < DECK + 0.3) inside = 'below-ground@' + (C.pos[1] - DECK).toFixed(2);
  if (!inside) { // camera INSIDE a closed solid (house, truck, tank...): prefilter by the mesh's local bounding box, then confirm with double-sided rays (first hit is a back face from >=4 of 6 directions)
    const lp = new THREE.Vector3(), dirs = [[0, 0, -1], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1]], ws = new THREE.Vector3(), sz = new THREE.Vector3();
    for (const o of occl) { const m = o.material; if (!m || m.side !== THREE.FrontSide || !o.geometry) continue; const g = o.geometry; if (!g.boundingBox) g.computeBoundingBox(); const bb = g.boundingBox; lp.copy(cp); o.worldToLocal(lp);
      if (!(lp.x > bb.min.x && lp.x < bb.max.x && lp.y > bb.min.y && lp.y < bb.max.y && lp.z > bb.min.z && lp.z < bb.max.z)) continue;
      o.getWorldScale(ws); bb.getSize(sz); if (Math.min(sz.x * Math.abs(ws.x), sz.y * Math.abs(ws.y), sz.z * Math.abs(ws.z)) < 0.7) continue;
      m.side = THREE.DoubleSide; let back = 0; for (const d of dirs) { ray.set(cp, new THREE.Vector3(...d)); ray.far = 80; const hs = ray.intersectObject(o, false); if (hs.length && hs[0].face && hs[0].face.normal.clone().transformDirection(o.matrixWorld).dot(ray.ray.direction) > 0) back++; } m.side = THREE.FrontSide;
      if (back >= 4) { inside = 'inside solid ' + (o.name || o.geometry.type); break; } } }
  out.cameraInside = inside;
  acts.forEach((a, i) => {
    const c = getCard(i); c.draw(a.key, a.draw); const bb = c.bbox; if (!bb) return;
    const s = a.s || 1, top = a.y + (2.25 * CHK - 0.056) * s, hgt = 2.25 * CHK * s;
    const right = new THREE.Vector3(cp.z - a.z, 0, -(cp.x - a.x)).normalize().multiplyScalar(0.675 * CWK * s * (a.flip ? -1 : 1));
    const P = (fx, fy) => new THREE.Vector3(a.x + right.x * (2 * fx - 1), top - fy * hgt, a.z + right.z * (2 * fx - 1)).project(camera);
    const pts = [P(bb.x0, bb.y0), P(bb.x1, bb.y0), P(bb.x0, bb.y1), P(bb.x1, bb.y1)];
    const xs = pts.map((p) => (p.x + 1) / 2), ys = pts.map((p) => (1 - p.y) / 2), behind = pts.some((p) => p.z > 1 || p.z < -1);
    const bx0 = Math.min(...xs), bx1 = Math.max(...xs), by0 = Math.min(...ys), by1 = Math.max(...ys);
    const ix = Math.max(0, Math.min(1, bx1) - Math.max(0, bx0)), iy = Math.max(0, Math.min(1, by1) - Math.max(0, by0)), area = (bx1 - bx0) * (by1 - by0), vis = area > 0 ? (ix * iy) / area : 0;
    // occlusion: rays to head / chest / feet of the drawn content
    const hits = []; for (const fy of [bb.y0 + 0.12 * (bb.y1 - bb.y0), bb.y0 + 0.38 * (bb.y1 - bb.y0)]) { const tgt = new THREE.Vector3(a.x, top - fy * hgt, a.z); const dir = tgt.clone().sub(cp); const dist = dir.length(); ray.set(cp, dir.normalize()); ray.far = dist - 0.3; const h = ray.intersectObjects(occl, false); hits.push(h.length ? { by: (h[0].object.name || h[0].object.geometry.type) + '/' + (h[0].object.material.color ? '#' + h[0].object.material.color.getHexString() : '?'), d: +h[0].distance.toFixed(2) } : null); }
    /* 29/11 FISICA (ordem do Gibson): pe ENTERRADO / personagem FLUTUANDO (raio para baixo acha o chao real sob o ator) e ator DENTRO de objeto solido */
    let chao = null; if (!a.crop && Math.abs(a.roll || 0) < 0.3 && !a.fly && !a.jump) {   /* pulo de comemoracao nao e' flutuar */ ray.set(new THREE.Vector3(a.x, a.y + 2.5, a.z), new THREE.Vector3(0, -1, 0)); ray.far = 6; const gh = ray.intersectObjects(occl, false).filter((h) => h.face && Math.abs(h.face.normal.clone().transformDirection(h.object.matrixWorld).y) > 0.6); if (gh.length) { const gy = gh[0].point.y; if (a.y < gy - 0.6) chao = 'atravessando objeto (' + (gh[0].object.name || gh[0].object.geometry.type) + ' por cima dele, a ' + (gy - a.y).toFixed(1) + ' m, x' + (a.x - (S.X ?? 0)).toFixed(1) + ' z' + a.z.toFixed(1) + ')'; else if (a.y < gy - 0.1) chao = 'pe enterrado ' + (gy - a.y).toFixed(2) + ' m'; else if (a.y > gy + 0.3 && gy > DECK - 2) chao = 'flutuando ' + (a.y - gy).toFixed(2) + ' m'; } }
    let dentro = null; if (!a.crop) {   /* motorista (carta cortada) fica dentro do carro de proposito */ const pt = new THREE.Vector3(a.x, a.y + 0.9 * s, a.z), lp = new THREE.Vector3(), ws = new THREE.Vector3(), sz = new THREE.Vector3();
      for (const o of occl) { const m = o.material; if (!m || m.side !== THREE.FrontSide || !o.geometry) continue; const g = o.geometry; if (!g.boundingBox) g.computeBoundingBox(); const bx = g.boundingBox; lp.copy(pt); o.worldToLocal(lp);
        if (!(lp.x > bx.min.x && lp.x < bx.max.x && lp.y > bx.min.y && lp.y < bx.max.y && lp.z > bx.min.z && lp.z < bx.max.z)) continue;
        o.getWorldScale(ws); bx.getSize(sz); if (Math.min(sz.x * Math.abs(ws.x), sz.y * Math.abs(ws.y), sz.z * Math.abs(ws.z)) < 0.25) continue;
        m.side = THREE.DoubleSide; let back = 0; for (const d of [[0, 0, -1], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1]]) { ray.set(pt, new THREE.Vector3(...d)); ray.far = 40; const hs = ray.intersectObject(o, false); if (hs.length && hs[0].face && hs[0].face.normal.clone().transformDirection(o.matrixWorld).dot(ray.ray.direction) > 0) back++; } m.side = THREE.FrontSide;
        if (back >= 4) { dentro = 'dentro de ' + (o.name || o.parent?.name || o.geometry.type); break; } } }
    const edge = [bb.x0 <= 0.004 && 'esq', bb.x1 >= 0.996 && 'dir', bb.y0 <= 0.002 && 'topo'].filter(Boolean).join('+');   /* 29/11: desenho encostado na borda = CORTADO (dinheiro do porco) */
    out.actors.push({ chao, dentro, edge, i, id: a.id || (a.key || '').slice(0, 8), x: +a.x.toFixed(2), z: +a.z.toFixed(2), dist: +cp.distanceTo(new THREE.Vector3(a.x, a.y, a.z)).toFixed(2), box: [+bx0.toFixed(3), +by0.toFixed(3), +bx1.toFixed(3), +by1.toFixed(3)], visible: +vis.toFixed(3), heightFrac: +(by1 - by0).toFixed(3), behind, occluded: hits.filter(Boolean).length, occluder: (hits.find(Boolean) || {}).by || null });
  });
  /* PLACAS (texto em placa de madeira): entram no inspetor como 'placa' para o enquadramento garantir a placa INTEIRA no quadro */
  for (const e of fxAt(f, T)) { if (!e || typeof e.key !== 'string' || !e.key.startsWith('txb')) continue; const s = e.s || 1, top = e.y + (2.25 * CHK - 0.056) * s, hgt = 2.25 * CHK * s;
    const right = new THREE.Vector3(cp.z - e.z, 0, -(cp.x - e.x)).normalize().multiplyScalar(0.675 * CWK * s);
    const P = (fx, fy) => new THREE.Vector3(e.x + right.x * (2 * fx - 1), top - fy * hgt, e.z + right.z * (2 * fx - 1)).project(camera);
    const Pq = (fx, fy) => P((CPX + fx * 600) / CDW, (CPY + fy * 1000) / CDH), pts = [Pq(0.08, 0.2), Pq(0.92, 0.2), Pq(0.08, 0.46), Pq(0.92, 0.46)], xs = pts.map((p) => (p.x + 1) / 2), ys = pts.map((p) => (1 - p.y) / 2), behind = pts.some((p) => p.z > 1 || p.z < -1);
    const bx0 = Math.min(...xs), bx1 = Math.max(...xs), by0 = Math.min(...ys), by1 = Math.max(...ys), ix = Math.max(0, Math.min(1, bx1) - Math.max(0, bx0)), iy = Math.max(0, Math.min(1, by1) - Math.max(0, by0)), area = (bx1 - bx0) * (by1 - by0);
    out.placas = out.placas || []; out.placas.push({ box: [+bx0.toFixed(3), +by0.toFixed(3), +bx1.toFixed(3), +by1.toFixed(3)], visible: +(area > 0 ? (ix * iy) / area : 0).toFixed(3), behind }); }
  // 3D animals (props from the pool): project their world bounding boxes so the take inspector covers them too
  for (const nm of ['bear', 'horse', 'horse_sela', 'emu']) for (const o of (propPool[nm] || [])) { if (!o.visible) continue; const bb3 = new THREE.Box3().setFromObject(o); if (bb3.isEmpty()) continue;
    const cs = []; for (const x of [bb3.min.x, bb3.max.x]) for (const y of [bb3.min.y, bb3.max.y]) for (const z of [bb3.min.z, bb3.max.z]) cs.push(new THREE.Vector3(x, y, z).project(camera));
    const behind = cs.every((p) => p.z > 1 || p.z < -1), xs = cs.map((p) => (p.x + 1) / 2), ys = cs.map((p) => (1 - p.y) / 2), bx0 = Math.min(...xs), bx1 = Math.max(...xs), by0 = Math.min(...ys), by1 = Math.max(...ys);
    const ix = Math.max(0, Math.min(1, bx1) - Math.max(0, bx0)), iy = Math.max(0, Math.min(1, by1) - Math.max(0, by0)), area = (bx1 - bx0) * (by1 - by0), vis = area > 0 ? (ix * iy) / area : 0;
    out.actors.push({ i: 900, id: nm, animal3d: true, x: +o.position.x.toFixed(2), z: +o.position.z.toFixed(2), dist: +cp.distanceTo(o.position).toFixed(2), box: [+bx0.toFixed(3), +by0.toFixed(3), +bx1.toFixed(3), +by1.toFixed(3)], visible: +vis.toFixed(3), heightFrac: +(by1 - by0).toFixed(3), behind, occluded: 0, occluder: '' }); }
  return out;
};
const renderCore = (f) => {
  const S = shotAt(f), L = lightFor(S, f), C = window.TESTCAM ? { flash: 0, ...window.TESTCAM } : camAt(f);
  const W_ = worldAt(f); setWeather(W_);
  applyLight(L, f);
  sceneryLights(L, f, C, new THREE.Vector3(...C.look), null);
  weatherParticles(f, { x: C.pos[0], y: C.pos[1], z: C.pos[2] });
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  { const q_ = clima2Cam(f); if (q_) { camera.position.x += q_.dx; camera.position.y += q_.dy; camera.position.z += q_.dz; camera.rotateZ(q_.roll); } }   /* TERREMOTO: a camera treme */
  clima2Particles(f, { x: C.pos[0], y: C.pos[1], z: C.pos[2] }, C);
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  worldState(W_, f); sceneryUpdate(W_, f); fx2(f, W_.props, { fx: fxList(f) });   /* 29/11: fogo vivo, explosao 3D, veiculos (poeira, escape, helice), luz real dos efeitos */
  placeSun(L, new THREE.Vector3(...(C.shadowAt || C.look)));
  { const sd = sun.position.clone().sub(sun.target.position).normalize().transformDirection(camera.matrixWorldInverse); const ax = Math.abs(sd.x), k = Math.min(1, Math.max(0, ax / 0.35)); cardLight.side.value = Math.sign(sd.x) * k * k * (3 - 2 * k); }
  cardWind.t.value = f / 30; cardWind.a.value = (window.NOWIND ? 0 : 0.035 + 0.11 * WX.wind);
  const ACTS = actorsAt(f, T);
  drawActors([...ACTS, ...fxAt(f, T)], camera);
  marchDust(f, ACTS, f >= 2 && shotAt(f - 2) === S ? actorsAt(f - 2, T) : ACTS);   /* poeira de marcha: so dentro do mesmo plano */
  sky.position.copy(camera.position);
  clouds.forEach((c) => { c.position.x = camera.position.x + (c.userData.rx ?? 0); c.position.z = camera.position.z + (c.userData.rz ?? -400); c.visible = !L.noClouds; c.material.color.set(L.cloud || '#ffffff'); });   /* nuvem acompanha a luz (escura de noite e na chuva) */
  // pass A: colour
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  // pass B: normal + depth
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  if (window.DEBUG_ND) { const dm = new THREE.MeshBasicMaterial({ map: rtNd.texture }); const ds = fs(dm); renderer.setRenderTarget(null); renderer.render(ds, fsCam); return true; }
  // ink + grade
  const D = window.TESTCAM ? { focus: window.TESTCAM.focus || 5, cinf: window.TESTCAM.cinf || 4 } : dofAt(f);
  if (!window.TESTCAM && !(S.dof && S.dof.focus !== undefined)) {   // the lens always focuses on the NEAREST character in the middle of the frame (faces never go soft); only the background / foreground props blur
    const fw = new THREE.Vector3(); camera.getWorldDirection(fw); const cp_ = camera.position; let best = Infinity;
    const cand = [...ACTS.map((a) => [a.x, a.y + 1.1 * (a.s || 1), a.z]), ...(W_.props || []).filter((p) => p.asset === 'bear' || p.asset === 'horse' || p.asset === 'horse_sela' || p.asset === 'emu').map((p) => [p.x, p.y + 1.0, p.z])];
    for (const q of cand) { const v = new THREE.Vector3(q[0] - cp_.x, q[1] - cp_.y, q[2] - cp_.z), dep = v.dot(fw); if (dep < 0.6) continue; const pr = new THREE.Vector3(q[0], q[1], q[2]).project(camera); if (Math.abs(pr.x) > 0.85 || Math.abs(pr.y) > 0.92) continue; if (dep < best) best = dep; }
    if (best < Infinity && best < D.focus * 1.05) D.focus = best; else if (best < Infinity) D.focus = Math.min(D.focus, Math.max(best, D.focus * 0.6));
    D.near = 0.45; }
  { const G = (L.gsel ?? 0), mx = (a, b) => a + (b - a) * G;
    const D = { ky: [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1], km: [1, 1, 1, 1, 1, 1, 1], sat: [1.05, 1.2, 1.15], tS: [-0.012, -0.018, 0.04], tM: [-0.006, -0.01, 0.036], tH: [0, 0, 0], vg: [0.10, 0.45], amt: 1 };
    const Gd = { ky: [0, 0.1, 0.25, 0.5, 0.75, 0.9, 1], km: [1, 1, 1, 1, 1, 1, 1], sat: [0.98, 1.1, 1.2], tS: [-0.01, -0.03, 0.07], tM: [-0.006, -0.02, 0.05], tH: [0, 0, 0], vg: [0.16, 0.40], amt: 1 };
    inkU.gky.value = D.ky.map((v, i) => mx(v, Gd.ky[i])); inkU.gkm.value = D.km.map((v, i) => mx(v, Gd.km[i])); inkU.gsat.value.set(...D.sat.map((v, i) => mx(v, Gd.sat[i]))); inkU.gtS.value.set(...D.tS.map((v, i) => mx(v, Gd.tS[i]))); inkU.gtM.value.set(...D.tM.map((v, i) => mx(v, Gd.tM[i]))); inkU.gtH.value.set(...D.tH.map((v, i) => mx(v, Gd.tH[i]))); inkU.gvig.value.set(mx(D.vg[0], Gd.vg[0]), mx(D.vg[1], Gd.vg[1])); inkU.gamt.value = window.GRADE_OFF ? 0 : (L.gamt ?? mx(D.amt, Gd.amt)); }
  inkU.zbl.value = C.zb || 0; inkU.px.value = 3.2; inkU.expo.value = L.exp ?? 1; inkU.sat.value = Math.max((L.sat ?? 1.08) * 1.05, 1.1); inkU.flash.value = window.DEBUG_E ? -1 : Math.min(0.85, (C.flash || 0) + clima2Flash(f)); inkU.grn.value = C2.grain * 0.09; inkU.gsd.value = (f * 7.13) % 97; inkU.vig.value = L.vig ?? 0.22;
  D.cinf *= (window.DOF_K ?? 0.6);   /* canal: fundo nitido ou so' levemente desfocado em 96% dos quadros */ inkU.focus.value = D.focus; inkU.cinf.value = D.cinf; inkU.near.value = D.near ?? 1;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  // lens
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf; dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  return true;
};
// ---- transitions: cross-dissolve between shots (outgoing shot is re-rendered past its end and blended) ----
const compA = document.createElement('canvas'), compB = document.createElement('canvas'); compA.width = compB.width = canvas.width; compA.height = compB.height = canvas.height;
const cgA = compA.getContext('2d'), cgB = compB.getContext('2d'); let compOn = false;
window.renderFrame = (f) => {
  compOn = false; const si = SHOTS.findIndex((s) => f >= s.a && f <= s.b), S = SHOTS[si];
  if (S && S.tr && S.tr.type !== 'cut' && S.tr.N > 0 && si > 0 && f < S.a + S.tr.N && !window.NOTRANS && !window.TESTCAM) {
    const k = (f - S.a + 1) / (S.tr.N + 1), t = k * k * (3 - 2 * k);
    window.__force(si - 1); renderCore(f); window.__force(null); cgA.clearRect(0, 0, compA.width, compA.height); cgA.drawImage(canvas, 0, 0);
    renderCore(f); cgB.clearRect(0, 0, compB.width, compB.height); cgB.drawImage(canvas, 0, 0);
    cgA.globalAlpha = t; cgA.drawImage(compB, 0, 0); cgA.globalAlpha = 1; compOn = true; return true;
  }
  return renderCore(f);
};
window.getFrameDataURL = (q = 0.92) => (compOn ? compA : canvas).toDataURL('image/jpeg', q);
window.TOTAL = TOTAL; window.__scene = scene; window.__cam = camera;
window.ready = true;
