// Assistente em modo local (sem chave). Rodar: NODE_USE_ENV_PROXY=1 npx tsx testes/assistente.mts
const mem: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { mem[k] = v; }, removeItem: (k: string) => { delete mem[k]; } };
const AS = await import('../src/core/assistente');
let falhas = 0; const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'FALHA ') + m); if (!c) falhas++; };
for (const [q, re] of [['o que é stop loss?', /stop/i], ['qual o melhor cartão?', /Bitget/], ['como está meu robô?', /Pacote|US\$/], ['oi', /Pergunte/], ['preço do bitcoin', /BTC.*R\$/], ['quanto está o solana?', /SOL.*R\$/], ['analisar BONK', /BONK.*nota/i], ['quais as melhores memecoins agora?', /memecoins/]] as [string, RegExp][]) {
  const r = await AS.responderLocal(q); ok(re.test(r), `"${q}" → ${r.slice(0, 110)}`);
}
console.log(falhas ? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas ? 1 : 0);
