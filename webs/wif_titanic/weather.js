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
