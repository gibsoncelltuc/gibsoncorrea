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
