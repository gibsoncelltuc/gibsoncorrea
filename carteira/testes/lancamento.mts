// Testa o simulador da curva e monta (sem enviar) um lançamento real na pump.fun pela PumpPortal.
import { Keypair, Connection } from '@solana/web3.js';
import { curvaInicial, comprar, vender, precoCurva, simular, montarLancamento, CURVA } from '../src/core/lancamento.ts';
let falhas = 0; const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'FALHA ') + m); if (!c) falhas++; };
const e = curvaInicial(); const p0 = precoCurva(e);
const t = comprar(e, 1); ok(t > 30e6 && t < 36e6, `1 SOL compra ${(t / 1e6).toFixed(1)} mi de tokens no início`);
ok(precoCurva(e) > p0, 'preço sobe depois da compra');
const volta = vender(e, t); ok(volta < 1 && volta > 0.97, `vender tudo devolve ${volta.toFixed(4)} SOL (perde só as taxas)`);
const e2 = curvaInicial(); comprar(e2, 1000); ok(e2.formou && Math.abs(e2.vendidos - CURVA.aVenda) < 1, `curva forma ao vender ${(CURVA.aVenda / 1e6).toFixed(0)} mi (arrecadou ${e2.arrecadado.toFixed(1)} SOL)`);
const s = simular({ devSol: 0.5, interesse: 0.3, solUsd: 150, rodadas: 300 });
ok(s.formou >= 0 && s.formou <= 1 && s.exemplo.length > 3, `simulação: forma em ${(s.formou * 100).toFixed(0)}% das rodadas, valor médio US$ ${Math.round(s.mcapMedioUsd)}`);
const fraco = simular({ devSol: 0.5, interesse: 0.05, solUsd: 150, rodadas: 300 });
ok(fraco.formou < s.formou || fraco.formou === 0, `pouco interesse forma menos (${(fraco.formou * 100).toFixed(0)}%)`);
try {
  const dono = Keypair.generate();
  const { tx, mint } = await montarLancamento({ nome: 'Teste Vortyx', simbolo: 'TVX', uri: 'https://example.com/m.json', devSol: 0.01, plataforma: 'pump' }, dono);
  ok(tx.message.compiledInstructions.length >= 2 && tx.signatures.length >= 2, `PumpPortal montou a transação de criação (${tx.message.compiledInstructions.length} instruções, mint ${mint.publicKey.toBase58().slice(0, 6)}…)`);
  const con = new Connection('https://solana-rpc.publicnode.com', 'confirmed');
  const sim = await con.simulateTransaction(tx, { sigVerify: true });
  const motivo = JSON.stringify(sim.value.err);
  ok(!!sim.value.err && /AccountNotFound|InsufficientFunds|InvalidAccountForFee|0x1|insufficient/i.test(motivo + (sim.value.logs || []).join(' ')), 'rede real: assinatura válida, recusa só por falta de SOL na carteira de teste (' + motivo + ')');
} catch (err) { ok(false, 'lançamento: ' + (err as Error).message); }
console.log(falhas ? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas ? 1 : 0);
