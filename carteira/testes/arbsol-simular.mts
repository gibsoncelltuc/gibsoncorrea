// Prova na rede real (simulação, sem transmitir) que a compra+venda numa transação só funciona
// e que a proteção cancela tudo quando não há lucro. Usa uma carteira pública grande (tem USDC e SOL).
(globalThis as any).localStorage = { getItem: () => null, setItem() {} };
const A = await import('../src/core/arbsol.ts');
const { Connection } = await import('@solana/web3.js');
const con = new Connection(A.RPC, 'confirmed');
const DONO = 'AC5RDfQFmDS1deWZos921JfqscXdByf8BKHs5ACWjtW2'; // carteira pública com USDC livre e SOL
let falhas = 0; const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'FALHA ') + m); if (!c) falhas++; };
for (const simb of ['USDT', 'SOL']) {
  const ch = await A.procurar(A.TOKENS.find((t) => t.simbolo === simb)!, 100);
  if (!ch) { ok(false, simb + ': sem cotação'); continue; }
  console.log(`${simb}: compra ${ch.compraDex}, vende ${ch.vendeDex}, lucro ${ch.lucro.toFixed(4)} USDC`);
  // 1) Sem lucro: nem monta
  let recusou = false; try { await A.montar(ch, DONO, 0.01, con); } catch (e) { recusou = /Sem lucro/.test((e as Error).message); }
  ok(ch.lucro > 0.01 || recusou, `${simb}: sem lucro o robô nem monta a transação`);
  // 2) Mínimo abaixo do esperado: a transação única roda inteira na rede
  const m1 = await A.montar(ch, DONO, 0, con, ch.volta * 0.995);
  const s1 = await con.simulateTransaction(m1.tx, { sigVerify: false, replaceRecentBlockhash: true });
  ok(!s1.value.err, `${simb}: compra (${ch.compraDex}) + venda (${ch.vendeDex}) na MESMA transação executa na rede ` + (s1.value.err ? JSON.stringify(s1.value.err) + ' ' + (s1.value.logs || []).slice(-4).join(' | ') : `(${s1.value.unitsConsumed} unidades, ${m1.tx.serialize().length} bytes)`));
  // 3) Mínimo impossível: a proteção cancela tudo
  const m2 = await A.montar(ch, DONO, 0, con, ch.gasto + 1);
  const s2 = await con.simulateTransaction(m2.tx, { sigVerify: false, replaceRecentBlockhash: true });
  ok(!!s2.value.err, `${simb}: exigindo lucro que não existe, a rede recusa → ` + A.explicar(s2.value.err, s2.value.logs || []));
}
// 4) Caminho completo com uma chave de verdade (carteira nova, vazia): assina, simula e NÃO envia.
const { derivarChaves, novaFrase } = await import('../src/core/keys.ts');
const k = derivarChaves(novaFrase()); // carteira nova, vazia
const ch4 = await A.procurar(A.TOKENS[1], 5);
if (ch4) {
  const m4 = await A.montar(ch4, k.sol.endereco, 0, con, ch4.volta * 0.99);
  const r4 = await A.executar(m4, k.sol.priv, con);
  ok(!r4.ok && !r4.assinatura, 'executar(): assina com a chave, simula, vê que não tem saldo e não transmite → ' + r4.motivo);
}
console.log(falhas ? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas ? 1 : 0);
