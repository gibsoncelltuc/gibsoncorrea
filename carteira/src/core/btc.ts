// Bitcoin: saldo, taxa e envio (SegWit nativo), usando mempool.space
import * as btc from '@scure/btc-signer';
import { hex } from '@scure/base';

const API = 'https://mempool.space/api';

interface Utxo { txid: string; vout: number; value: number; status: { confirmed: boolean } }

async function j<T>(url: string, init?: RequestInit): Promise<T> {
  const r = await fetch(url, init);
  if (!r.ok) throw new Error(`Rede Bitcoin: ${r.status} ${await r.text().catch(() => '')}`.trim());
  return r.json();
}

export async function saldoBtc(endereco: string): Promise<bigint> {
  const d = await j<{ chain_stats: { funded_txo_sum: number; spent_txo_sum: number }; mempool_stats: { funded_txo_sum: number; spent_txo_sum: number } }>(`${API}/address/${endereco}`);
  const c = d.chain_stats.funded_txo_sum - d.chain_stats.spent_txo_sum;
  const m = d.mempool_stats.funded_txo_sum - d.mempool_stats.spent_txo_sum;
  return BigInt(c + m);
}

export async function taxasBtc(): Promise<{ rapida: number; normal: number; economica: number }> {
  const f = await j<{ fastestFee: number; halfHourFee: number; hourFee: number }>(`${API}/v1/fees/recommended`);
  return { rapida: f.fastestFee, normal: f.halfHourFee, economica: f.hourFee };
}

const vbytes = (ins: number, outs: number) => Math.ceil(10.5 + 68 * ins + 31 * outs);

export interface PlanoBtc { entradas: Utxo[]; valor: bigint; taxa: bigint; troco: bigint }

export async function planejarBtc(origem: string, valor: bigint | 'tudo', satPorVb: number): Promise<PlanoBtc> {
  const utxos = (await j<Utxo[]>(`${API}/address/${origem}/utxo`)).sort((a, b) => b.value - a.value);
  if (!utxos.length) throw new Error('Sem saldo de Bitcoin');
  if (valor === 'tudo') {
    const total = utxos.reduce((s, u) => s + BigInt(u.value), 0n);
    const taxa = BigInt(vbytes(utxos.length, 1) * satPorVb);
    if (total - taxa < 546n) throw new Error('Saldo não cobre a taxa da rede');
    return { entradas: utxos, valor: total - taxa, taxa, troco: 0n };
  }
  const sel: Utxo[] = [];
  let soma = 0n;
  for (const u of utxos) {
    sel.push(u);
    soma += BigInt(u.value);
    const taxa = BigInt(vbytes(sel.length, 2) * satPorVb);
    if (soma >= valor + taxa) {
      let troco = soma - valor - taxa;
      let t = taxa;
      if (troco < 546n) { t += troco; troco = 0n; } // troco muito pequeno vira taxa
      return { entradas: sel, valor, taxa: t, troco };
    }
  }
  throw new Error('Saldo de Bitcoin insuficiente (contando a taxa)');
}

export async function enviarBtc(priv: Uint8Array, pub: Uint8Array, origem: string, destino: string, plano: PlanoBtc): Promise<string> {
  const pag = btc.p2wpkh(pub);
  const tx = new btc.Transaction();
  for (const u of plano.entradas) {
    tx.addInput({ txid: u.txid, index: u.vout, witnessUtxo: { script: pag.script, amount: BigInt(u.value) } });
  }
  tx.addOutputAddress(destino, plano.valor, btc.NETWORK);
  if (plano.troco > 0n) tx.addOutputAddress(origem, plano.troco, btc.NETWORK);
  tx.sign(priv);
  tx.finalize();
  const r = await fetch(`${API}/tx`, { method: 'POST', body: hex.encode(tx.extract()) });
  const t = await r.text();
  if (!r.ok) throw new Error('Rede recusou: ' + t);
  return t.trim();
}

export function enderecoBtcValido(e: string): boolean {
  try {
    btc.Address(btc.NETWORK).decode(e.trim());
    return true;
  } catch {
    return false;
  }
}
