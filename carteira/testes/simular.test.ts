// Monta e assina transações reais SEM transmitir (simulação na rede), usando a carteira pública de teste "abandon…about".
import { derivarChaves } from '../src/core/keys';
import { cotar, par } from '../src/core/sol';
import { planejarBtc, taxasBtc, saldoBtc } from '../src/core/btc';
import { saldoEvm, taxaEvm } from '../src/core/evm';
import { MOEDAS, SOL_MINT, USDC_SOL } from '../src/core/redes';
import { Connection, VersionedTransaction, Transaction, SystemProgram, PublicKey } from '@solana/web3.js';
import * as btc from '@scure/btc-signer';

const k = derivarChaves('abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about');
let falhas = 0; const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'FALHA ') + m); if (!c) falhas++; };
const con = new Connection('https://solana-rpc.publicnode.com', 'confirmed');

// 1) Troca SOL->USDC: Jupiter monta, nós assinamos, a rede simula
const cot = await cotar(SOL_MINT, 'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', 10_000_000n);
const r = await fetch('https://lite-api.jup.ag/swap/v1/swap', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ quoteResponse: cot, userPublicKey: '5tzFkiKscXHK5ZXCGbXZxdw7gTjjD1mBwuoFbhUvuAi9', dynamicComputeUnitLimit: true }) });
const d = await r.json(); if (!d.swapTransaction) console.log('RESPOSTA', JSON.stringify(d).slice(0,400));
const tx = VersionedTransaction.deserialize(Buffer.from(d.swapTransaction, 'base64'));
const sim = await con.simulateTransaction(tx, { sigVerify: false, replaceRecentBlockhash: true });
ok(!sim.value.err, 'troca SOL→JUP montada pela Jupiter e simulada (carteira grande) na rede: ' + JSON.stringify(sim.value.err) + ' (recebe ' + Number(cot.outAmount) / 1e6 + ' JUP)');

// 2) Envio de SOL
const t2 = new Transaction().add(SystemProgram.transfer({ fromPubkey: par(k.sol.priv).publicKey, toPubkey: new PublicKey('11111111111111111111111111111112'), lamports: 1000 }));
t2.recentBlockhash = (await con.getLatestBlockhash()).blockhash; t2.feePayer = par(k.sol.priv).publicKey; t2.sign(par(k.sol.priv));
const s2 = await con.simulateTransaction(t2, undefined, true);
// a carteira pública "abandon" foi adulterada por terceiros; testamos a assinatura com uma carteira nova (sem saldo):
const k2 = derivarChaves((await import('../src/core/keys')).novaFrase());
const t3 = new Transaction().add(SystemProgram.transfer({ fromPubkey: par(k2.sol.priv).publicKey, toPubkey: new PublicKey(k.sol.endereco), lamports: 1000 }));
t3.recentBlockhash = (await con.getLatestBlockhash()).blockhash; t3.feePayer = par(k2.sol.priv).publicKey; t3.sign(par(k2.sol.priv));
ok(t3.verifySignatures(), 'assinatura Solana válida');
const s3 = await con.simulateTransaction(t3, undefined, true);
ok(['"AccountNotFound"', '"InvalidAccountForFee"'].includes(JSON.stringify(s3.value.err)), 'rede aceitou a assinatura (só recusou por falta de saldo, como esperado): ' + JSON.stringify(s3.value.err));

// 3) Bitcoin: monta e assina com UTXOs reais (não transmite)
const sb = await saldoBtc(k.btc.endereco);
console.log('saldo BTC teste', sb);
if (sb > 10000n) {
  const t = await taxasBtc();
  const plano = await planejarBtc(k.btc.endereco, 5000n, t.economica);
  const pag = btc.p2wpkh(k.btc.pub);
  const tx3 = new btc.Transaction();
  for (const u of plano.entradas) tx3.addInput({ txid: u.txid, index: u.vout, witnessUtxo: { script: pag.script, amount: BigInt(u.value) } });
  tx3.addOutputAddress('bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq', plano.valor, btc.NETWORK);
  if (plano.troco > 0n) tx3.addOutputAddress(k.btc.endereco, plano.troco, btc.NETWORK);
  tx3.sign(k.btc.priv); tx3.finalize();
  ok(tx3.isFinal && plano.valor + plano.taxa + plano.troco === plano.entradas.reduce((s, u) => s + BigInt(u.value), 0n), `BTC assinado, soma bate (taxa ${plano.taxa} sats, ${t.economica} sat/vB)`);
} else {
  const { enviarBtc } = await import('../src/core/btc');
  const pag = btc.p2wpkh(k.btc.pub);
  const plano = { entradas: [{ txid: 'aa'.repeat(32), vout: 0, value: 100000, status: { confirmed: true } }], valor: 50000n, taxa: 1000n, troco: 49000n };
  const tx3 = new btc.Transaction();
  tx3.addInput({ txid: plano.entradas[0].txid, index: 0, witnessUtxo: { script: pag.script, amount: 100000n } });
  tx3.addOutputAddress('bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq', plano.valor, btc.NETWORK);
  tx3.addOutputAddress(k.btc.endereco, plano.troco, btc.NETWORK);
  tx3.sign(k.btc.priv); tx3.finalize();
  ok(tx3.isFinal && tx3.vsize < 150, 'BTC: transação SegWit assinada e finalizada (UTXO de teste), ' + tx3.vsize + ' vB');
  void enviarBtc;
}

// 4) EVM: saldo e taxa em 4 redes
for (const ch of ['eth:ETH', 'bsc:BNB', 'polygon:POL', 'base:ETH', 'eth:USDT', 'bsc:USDT']) {
  const m = MOEDAS.find((x) => x.chave === ch)!;
  const s = await saldoEvm(k.evm.endereco, m);
  const f = await taxaEvm(m, k.evm.endereco, '0x000000000000000000000000000000000000dEaD', 1n);
  ok(f > 0n, `${ch}: saldo ${s}, taxa estimada ${f} wei`);
}
console.log(falhas ? falhas + ' FALHA(S)' : 'TUDO OK'); process.exit(falhas ? 1 : 0);
