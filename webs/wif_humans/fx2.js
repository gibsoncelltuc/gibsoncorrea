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
