globalThis.localStorage = { getItem: () => null, setItem() {} } as any;
const m = await import('/home/user/gibsoncorrea/carteira/src/core/arbitragem.ts');
const l = await m.lerTudo();
console.log('falhas:', l.falhas, 'ofertas:', l.ofertas.length);
for (const o of l.ofertas) console.log(o.fonte.padEnd(10), o.par.padEnd(9), o.compra, o.venda);
for (const v of [1000, 10000, 100000]) { console.log('--- R$', v); for (const o of m.calcular(l.ofertas, v)) console.log(o.par.padEnd(9), m.NOMES[o.compraEm], '->', m.NOMES[o.vendeEm], 'bruto', o.brutoPct.toFixed(3)+'%', 'custos', o.custos.toFixed(2), 'lucro', o.lucro.toFixed(2), o.lucroPct.toFixed(3)+'%', o.limitado ? 'LIMITADO '+o.limitado : ''); }
