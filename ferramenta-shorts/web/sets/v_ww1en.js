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
