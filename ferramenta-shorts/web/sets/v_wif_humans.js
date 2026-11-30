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
