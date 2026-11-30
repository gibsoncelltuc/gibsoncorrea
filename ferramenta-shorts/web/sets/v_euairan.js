// CENARIOS EXCLUSIVOS do video euairan - EUA x Ira (1979-2026). Fonte: referencias/euairan/folha4_pesquisa.md
// Teera 1979 (embaixada dos EUA e Torre Azadi), Golfo Persico 1988 (plataforma, fragata iraniana, destroier americano), estrada do aeroporto de Bagda 2020,
// base aerea americana no deserto (Al Asad / Al Udeid), montanha de Fordow, Teera 2026 (Torre Milad), Estreito de Ormuz (petroleiros, porta-avioes, minas),
// sala de negociacao (mediacao do Paquistao e do Catar, junho de 2026).
(globalThis.SET_ASSETS = globalThis.SET_ASSETS || {});
const _ir = (n) => 'kit/v_euairan_' + n;
SET_ASSETS.v_euairan_teera79 = ['embaixada', 'azadi', 'predio2'].map(_ir);
SET_ASSETS.v_euairan_golfo = ['plataforma', 'fragata_ira', 'destroier'].map(_ir);
SET_ASSETS.v_euairan_bagda = ['tamareira', 'torre_aeroporto'].map(_ir);
SET_ASSETS.v_euairan_base = ['hangar', 'patriot', 'bunker', 'tamareira'].map(_ir);
SET_ASSETS.v_euairan_fordow = ['fordow'].map(_ir);
SET_ASSETS.v_euairan_teera26 = ['milad', 'predio', 'predio2'].map(_ir);
SET_ASSETS.v_euairan_ormuz = ['petroleiro', 'porta_avioes', 'mina'].map(_ir);
SET_ASSETS.v_euairan_paz = ['mesa_paz'].map(_ir);
const _irchao = (X, z, w, d, col, rep = 8) => groundPlane(X, z, w, d, toon({ color: col }), DECK, rep);
const _irmar = (X, z, w, d, col = '#2f7f9a', y = -1.5) => { groundPlane(X, z - d / 2, w, d, toon({ color: col }), DECK + y, 8);
  for (let i = 0; i < 40; i++) { const m = add(box(4 + (i % 3) * 2, 0.04, 0.12), toon({ color: '#d8ecf5' }), X - 100 + (i * 41) % 200, DECK + y + 0.05, z - 3 - (i * 13) % (d * 0.7), world, { cast: false }); m.userData.wv = i + 900; } };
const _irmontes = (X, z, cols, n = 9, h0 = 18, hv = 22) => { const r = P.rng(z * 7 + n); for (let i = 0; i < n; i++) { const m = add(new THREE.ConeGeometry(1, 1, 7), toon({ color: cols[i % cols.length] }), X - 300 + i * 600 / n + r() * 30, DECK - 2, z - 80 - r() * 50, world, { cast: false }); m.scale.set(50 + r() * 40, h0 + r() * hv, 40); m.position.y += m.scale.y / 2; } };
const _irfum = (X, pts, col = '#3a3a3e') => { for (const [x, z, h] of pts) for (let k = 0; k < 6; k++) { const m = add(new THREE.SphereGeometry(1, 10, 7), toon({ color: k % 2 ? col : '#55555a' }), X + x + Math.sin(k) * 1.5 + k * 0.8, DECK + 2 + k * h / 6, z, world, { cast: false }); m.scale.setScalar(2 + k * 0.7); } };

SETDEF['v_euairan_teera79'] = (X) => {   // Teera, 04/11/1979: rua em frente ao muro da embaixada americana, Torre Azadi ao fundo, Alborz nevados
  groundPlane(X, 2, 300, 50, toon({ color: '#6a6a6c' }), DECK, 8);   // asfalto liso em frente ao muro (sem a calcada automatica de 25 cm, onde a multidao afundava)
  libInst(_ir('embaixada'), X + 2, DECK, -12, 0, 1.0);
  libInst(_ir('azadi'), X - 30, DECK, -70, 0.3, 1.2);
  for (let i = 0; i < 4; i++) libInst(_ir('predio2'), X + 24 + i * 13, DECK, -22 - (i % 2) * 4, 0, 0.9);
  makeFlag('iran', X - 10, DECK + 6, -8, 2.2, 1.2, 6); _irmontes(X, -170, ['#8a8a9a', '#9a9aaa']);
  for (let i = 0; i < 8; i++) add(new THREE.ConeGeometry(4, 3, 7), toon({ color: '#f4f4f8' }), X - 260 + i * 70, DECK + 20, -280, world, { cast: false });
};
SETDEF['v_euairan_golfo'] = (X) => {   // Golfo Persico, 18/04/1988 (Operacao Praying Mantis): mar aberto, plataforma de petroleo, fragata iraniana em chamas, destroier americano
  groundPlane(X, 4, 300, 20, toon({ color: '#8a8a86' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#6a6a66' }), X, DECK - 0.5, -6.2, world); _irmar(X, -7, 500, 300);
  libInst(_ir('plataforma'), X - 26, DECK - 1.5, -50, 0, 1.2); libInst(_ir('fragata_ira'), X + 14, DECK - 1.5, -36, 0.3, 1.1); libInst(_ir('destroier'), X - 6, DECK - 1.5, -70, -0.2, 1.1);
  _irfum(X, [[14, -36, 26]], '#1f1f22');
};
SETDEF['v_euairan_bagda'] = (X) => {   // estrada do aeroporto de Bagda, noite de 03/01/2020: asfalto, tamareiras, torre de controle, postes
  _irchao(X, 0, 300, 120, '#c8b48a'); groundPlane(X, -4, 300, 7, toon({ color: '#4a4a4c' }), DECK + 0.01, 8);
  for (let i = 0; i < 30; i++) add(box(2.2, 0.01, 0.18), toon({ color: '#e8e8e0' }), X - 120 + i * 8, DECK + 0.02, -4, world, { cast: false });
  for (let i = 0; i < 14; i++) libInst(_ir('tamareira'), X - 60 + i * 9, DECK, -9.5 - (i % 2) * 2, i, 1 + (i % 3) * 0.1);
  libInst(_ir('torre_aeroporto'), X + 20, DECK, -40, 0, 1.0);
  for (let i = 0; i < 10; i++) { add(box(0.12, 5, 0.12), toon({ color: '#6a6a6a' }), X - 50 + i * 11, DECK + 2.5, -7.8, world); add(box(0.6, 0.3, 0.4), toon({ color: '#ffe8a0' }), X - 50 + i * 11, DECK + 5, -7.8, world); }
};
SETDEF['v_euairan_base'] = (X) => {   // base aerea americana no deserto (Al Asad, Iraque 2020 / Al Udeid, Catar 2025): hangares em arco, bunkers, bateria Patriot, bandeira dos EUA
  _irchao(X, 0, 300, 120, '#d8c49a'); groundPlane(X, -6, 200, 10, toon({ color: '#9a9488' }), DECK + 0.01, 8);
  for (let i = 0; i < 4; i++) libInst(_ir('hangar'), X - 36 + i * 24, DECK, -26, 0, 0.8);
  for (const [x, z] of [[-18, -10], [16, -12]]) libInst(_ir('bunker'), X + x, DECK, z, 0, 1);
  libInst(_ir('patriot'), X + 26, DECK, -8, -0.6, 1.2); libInst(_ir('patriot'), X - 28, DECK, -9, 0.5, 1.2);
  for (let i = 0; i < 6; i++) libInst(_ir('tamareira'), X - 50 + i * 20, DECK, -44, i, 1.1);
  makeFlag('us', X + 4, DECK + 7, -9, 2.4, 1.3, 7); _irmontes(X, -170, ['#c8b48a', '#d4c098'], 7, 6, 8);
};
SETDEF['v_euairan_fordow'] = (X) => {   // Fordow (perto de Qom): usina de enriquecimento escavada dentro da montanha, entradas de tunel, cerca, defesa antiaerea
  _irchao(X, 0, 300, 120, '#c8ae84'); libInst(_ir('fordow'), X, DECK - 2, -58, 0, 1.4);
  for (let i = 0; i < 26; i++) add(box(0.1, 2.2, 0.1), toon({ color: '#6a6a6a' }), X - 50 + i * 4, DECK + 1.1, -12, world);
  add(box(104, 0.06, 0.04), toon({ color: '#8a8a8a' }), X, DECK + 2.0, -12, world); add(box(104, 0.06, 0.04), toon({ color: '#8a8a8a' }), X, DECK + 1.2, -12, world);
  _irmontes(X, -150, ['#b39a78', '#a88e6c', '#c0a684'], 9, 30, 30);
};
SETDEF['v_euairan_teera26'] = (X) => {   // Teera, 2026: avenida moderna, Torre Milad ao fundo, predios de concreto, fumaca no horizonte, montanhas Alborz
  groundPlane(X, 2, 300, 50, toon({ color: '#5a5a5c' }), DECK, 8); groundPlane(X, 8, 300, 6, toon({ color: '#a8a29a' }), DECK + 0.02, 8);
  libInst(_ir('milad'), X + 16, DECK, -110, 0, 1.0);
  for (let i = 0; i < 8; i++) libInst(_ir(i % 2 ? 'predio' : 'predio2'), X - 56 + i * 15, DECK, -22 - (i % 3) * 6, 0, 1.0);
  _irfum(X, [[-30, -60, 30], [40, -70, 26]], '#2e2e32'); _irmontes(X, -170, ['#8a8a9a', '#9a9aaa']);
};
SETDEF['v_euairan_ormuz'] = (X) => {   // Estreito de Ormuz, 2026: mar com petroleiros parados, porta-avioes americano, minas boiando, costa arida do Ira
  groundPlane(X, 4, 300, 20, toon({ color: '#8a8a86' }), DECK, 8); add(box(300, 1.4, 1), toon({ color: '#6a6a66' }), X, DECK - 0.5, -6.2, world); _irmar(X, -7, 500, 300, '#2a7a92');
  for (const [x, z, r] of [[-30, -50, 0.1], [24, -64, -0.2]]) libInst(_ir('petroleiro'), X + x, DECK - 1.5, z, r, 0.9);
  libInst(_ir('porta_avioes'), X - 4, DECK - 1.5, -120, 0.15, 1.0);
  for (const [x, z] of [[-12, -20], [6, -26], [18, -18], [-22, -30]]) libInst(_ir('mina'), X + x, DECK - 1.2, z, x, 0.9);
  _irmontes(X, -200, ['#b8a07a', '#c4ac86'], 9, 10, 14);
};
SETDEF['v_euairan_paz'] = (X) => {   // sala de negociacao (mediacao do Paquistao e do Catar, junho de 2026): mesa redonda, bandeiras, cortinas
  groundPlane(X, -2, 50, 30, MW.marble, DECK, 10); groundPlane(X, -4, 12, 8, toon({ color: '#7a1f2a' }), DECK + 0.01, 2);
  add(box(50, 11, 0.4), toon({ color: '#ece4d4' }), X, DECK + 5.5, -9, world); add(box(50, 0.4, 30), toon({ color: '#ddd2bc' }), X, DECK + 11, -2, world);
  for (const s of [-1, 1]) add(box(0.4, 11, 30), toon({ color: '#ece4d4' }), X + s * 18, DECK + 5.5, -2, world);
  for (let i = 0; i < 4; i++) { const x = X - 12 + i * 8; for (const s of [-1, 1]) add(box(0.9, 8, 0.2), toon({ color: '#3a5a3a' }), x + s * 1.9, DECK + 5, -8.6, world); add(box(2.8, 6, 0.1), toon({ color: '#c8dbe6' }), x, DECK + 5.4, -8.75, world); }
  libInst(_ir('mesa_paz'), X, DECK, -4.4, 0, 1.4);
  for (const [k, x] of [['us', -9], ['pakistan', -3], ['qatar', 3], ['iran', 9]]) makeFlag(k, X + x, DECK + 4.4, -8.2, 1.8, 1.0, 4.4);
};
