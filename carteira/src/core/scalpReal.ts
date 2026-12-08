// Execução de verdade do Vyx Scalp: compra e venda pela PumpPortal (API local: a transação volta para assinarmos aqui,
// a chave nunca sai do aparelho/servidor). Funciona na curva da pump.fun e depois da migração (pool "auto").
import { Connection, Keypair, PublicKey, VersionedTransaction } from '@solana/web3.js';
import type { Executor } from './motorScalp';

export const RPC_PADRAO = 'https://solana-rpc.publicnode.com';

async function montar(dono: PublicKey, acao: 'buy' | 'sell', mint: string, quantidade: number | string, emSol: boolean, f: typeof fetch) {
  const r = await f('https://pumpportal.fun/api/trade-local', {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ publicKey: dono.toBase58(), action: acao, mint, amount: quantidade, denominatedInSol: emSol ? 'true' : 'false', slippage: 15, priorityFee: 0.0002, pool: 'auto' }),
  });
  if (r.status !== 200) throw new Error('PumpPortal: ' + (await r.text()).slice(0, 160));
  return VersionedTransaction.deserialize(new Uint8Array(await r.arrayBuffer()));
}

async function saldoToken(con: Connection, dono: PublicKey, mint: string): Promise<number> {
  const r = await con.getParsedTokenAccountsByOwner(dono, { mint: new PublicKey(mint) });
  return r.value.reduce((s, a) => s + (a.account.data.parsed.info.tokenAmount.uiAmount || 0), 0);
}

async function enviar(con: Connection, tx: VersionedTransaction, dono: Keypair) {
  tx.sign([dono]);
  const sim = await con.simulateTransaction(tx, { sigVerify: true });
  if (sim.value.err) throw new Error('rede recusou na simulação: ' + JSON.stringify(sim.value.err));
  const sig = await con.sendRawTransaction(tx.serialize(), { skipPreflight: true, maxRetries: 3 });
  const c = await con.confirmTransaction(sig, 'confirmed');
  if (c.value.err) throw new Error('transação falhou: ' + JSON.stringify(c.value.err));
  return sig;
}

export function executorReal(dono: Keypair, rpc = RPC_PADRAO, f: typeof fetch = fetch.bind(globalThis)): Executor {
  const con = new Connection(rpc, 'confirmed');
  return {
    async comprar(mint, sol) {
      const antes = await con.getBalance(dono.publicKey);
      const tAntes = await saldoToken(con, dono.publicKey, mint);
      const sig = await enviar(con, await montar(dono.publicKey, 'buy', mint, sol, true, f), dono);
      const tokens = (await saldoToken(con, dono.publicKey, mint)) - tAntes;
      const solGasto = (antes - (await con.getBalance(dono.publicKey))) / 1e9;
      return { tokens, solGasto, assinatura: sig };
    },
    async vender(mint) {
      const antes = await con.getBalance(dono.publicKey);
      const sig = await enviar(con, await montar(dono.publicKey, 'sell', mint, '100%', false, f), dono);
      return { sol: ((await con.getBalance(dono.publicKey)) - antes) / 1e9, assinatura: sig };
    },
  };
}

// para testar sem gastar: monta e simula uma compra real (sem enviar)
export async function testarCompra(dono: Keypair, mint: string, sol: number, rpc = RPC_PADRAO, f: typeof fetch = fetch.bind(globalThis)) {
  const tx = await montar(dono.publicKey, 'buy', mint, sol, true, f);
  tx.sign([dono]);
  const sim = await new Connection(rpc, 'confirmed').simulateTransaction(tx, { sigVerify: true });
  return { erro: sim.value.err, logs: sim.value.logs || [] };
}
