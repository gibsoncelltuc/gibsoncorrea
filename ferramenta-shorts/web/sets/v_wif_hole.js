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
