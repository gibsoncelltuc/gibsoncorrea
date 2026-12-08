(globalThis as any).localStorage = { getItem: () => null, setItem() {} };
const A = await import('../src/core/arbsol.ts');
const t0 = Date.now();
for (const tk of A.TOKENS) {
  const c = await A.procurar(tk, 100);
  console.log(tk.simbolo.padEnd(7), c ? `${c.compraDex} -> ${c.vendeDex}  volta ${c.volta.toFixed(4)}  rede ${c.custoRede.toFixed(4)}  lucro ${c.lucro.toFixed(4)} (${c.lucroPct.toFixed(3)}%)` : 'sem rota');
}
console.log('varredura em', ((Date.now() - t0) / 1000).toFixed(1), 's');
