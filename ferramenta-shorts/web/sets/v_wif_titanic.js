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
