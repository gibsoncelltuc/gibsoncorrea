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
