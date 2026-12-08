// Monitor de hype e estilo Hype: classificação, filtros de fraude e funil de decisão.
import { temperatura, vetoRadar, ehMeme, type Hype } from '../src/core/diario';
import { decidir, ESTILOS, type Moeda } from '../src/core/scalp';
let falhas = 0;
const ok = (c: boolean, t: string) => { console.log((c ? 'ok ' : 'FALHOU ') + t); if (!c) falhas++; };
ok(temperatura(300_000, 2000) === 'quente' && temperatura(50_000, 400) === 'morno' && temperatura(10_000, 50) === 'frio', 'temperatura quente / morno / frio');
ok(ehMeme('Abc123pump', 'XYZ') && ehMeme('So1', 'BONK') && !ehMeme('JUPyiw', 'JUP'), 'só memecoin entra');
const base: Hype = { mint: 'a', simbolo: 'A', nome: 'A', temp: 'morno', vol1h: 80_000, vol24h: 1e6, txns1h: 900, compras1h: 500, vendas1h: 400, var1h: 3, var24h: 10, liqUsd: 200_000, mcapUsd: 2e6, idadeH: 50, dex: 'raydium', url: '', fontes: [], radar: false, motivo: '' };
ok(vetoRadar(base) === '', 'moeda saudável entra no radar');
ok(vetoRadar({ ...base, liqUsd: 10_000 }).includes('liquidez'), 'liquidez baixa fica fora');
ok(vetoRadar({ ...base, mcapUsd: 50_000, vol1h: 3e6 }).length > 0, 'volume artificial fica fora');
ok(vetoRadar({ ...base, compradores: 2000, vendedores: 10 }).includes('venda'), 'venda travada (poucos vendedores) fica fora');
ok(vetoRadar({ ...base, imitacao: true }).includes('imitação'), 'imitação fica fora');
ok(vetoRadar({ ...base, idadeH: 10, mcapUsd: 2e9 }).includes('irreal'), 'valor irreal fica fora');
// funil do estilo Hype
const e = ESTILOS.find((x) => x.id === 'hype')!;
const agora = Date.now();
const precos = [1, 1.02, 1.05, 1.08, 1.1, 1.06, 1.02, 0.99, 1.0]; // topo 1,10, agora 1,00 = recuo de 9%, subindo de novo
const m = { mint: 'm', simbolo: 'M', nome: 'M', nasceu: agora - 86400000, dex: 'raydium', liqUsd: 300_000, preco: 1e-6, mcapSol: 1e4, picoMcapSol: 1e4, amostras: precos.map((p, i) => ({ t: agora - (precos.length - 1 - i) * 60000, preco: p * 1e-6, mcapSol: 1e4, compras: i, vendas: 0, volUsd: 0 })), negocios: [], carteiras: {}, devPct: null, devVendeu: false, blocoInicial: null, topo10: null, checagens: [], nota: 0, estado: 'nova', fonte: 'radar diário', analisada: 0, rugEm: 0, vistaDex: true,
  radar: { temp: 'morno', desde: agora, vol1h: 1e5, txns1h: 800, var1h: 2, var5m: 1, compras5m: 60, vendas5m: 40 } } as unknown as Moeda;
const d = decidir(m, e, 150, agora, 0.1);
ok(d.ok, 'Hype entra no recuo com compras voltando: ' + d.motivo);
ok(!decidir({ ...m, radar: { ...m.radar!, compras5m: 10, vendas5m: 50 } }, e, 150, agora, 0.1).ok, 'Hype não entra com vendas vencendo');
ok(!decidir({ ...m, radar: undefined }, e, 150, agora, 0.1).ok, 'Hype não entra fora do radar');
ok(!decidir({ ...m, radar: { ...m.radar!, temp: 'frio' } }, e, 150, agora, 0.1).ok, 'Hype não entra em moeda fria');
ok(!decidir({ ...m, liqUsd: 5000 }, e, 150, agora, 0.1).ok, 'Hype não entra com liquidez baixa');
console.log(falhas ? `\n${falhas} FALHAS` : '\nTUDO OK');
process.exit(falhas ? 1 : 0);
