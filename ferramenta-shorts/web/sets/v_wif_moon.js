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
