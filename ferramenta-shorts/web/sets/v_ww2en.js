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
