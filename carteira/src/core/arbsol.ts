// Robô de arbitragem na Solana, com proteção atômica.
// Compra um token numa corretora descentralizada (DEX) e vende na outra DENTRO DA MESMA transação.
// A venda só aceita receber, no mínimo, o que você gastou + taxas + lucro mínimo.
// Se não der lucro, a rede recusa a transação inteira: o dinheiro não sai da carteira.
import {
  Connection, Keypair, PublicKey, TransactionInstruction, TransactionMessage, VersionedTransaction,
  AddressLookupTableAccount, ComputeBudgetProgram,
} from '@solana/web3.js';

const JUP = 'https://lite-api.jup.ag/swap/v1';
export const RPC = 'https://solana-rpc.publicnode.com';
export const USDC = 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v';

export interface TokenArb { simbolo: string; mint: string; dec: number }
export const TOKENS: TokenArb[] = [
  { simbolo: 'SOL', mint: 'So11111111111111111111111111111111111111112', dec: 9 },
  { simbolo: 'USDT', mint: 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB', dec: 6 },
  { simbolo: 'JUP', mint: 'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', dec: 6 },
  { simbolo: 'BONK', mint: 'DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263', dec: 5 },
  { simbolo: 'WIF', mint: 'EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm', dec: 6 },
  { simbolo: 'JTO', mint: 'jtojtomepa8beP8AuQc6eXt5FriJwfFMwQx2v2f9mCL', dec: 9 },
  { simbolo: 'RAY', mint: '4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R', dec: 6 },
  { simbolo: 'PYTH', mint: 'HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3', dec: 6 },
  { simbolo: 'POPCAT', mint: '7GCihgDB8fe6KNjn2MYtkzZcRjQy3t9GHdC8uHYmW2hr', dec: 9 },
  { simbolo: 'TRUMP', mint: '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN', dec: 6 },
];
export const DEXES = ['Raydium', 'Raydium CLMM', 'Raydium CP', 'Whirlpool', 'Meteora DLMM', 'Meteora DAMM v2', 'SolFi'];

// Se a Jupiter pedir calma (limite de consultas), o robô espera antes de tentar de novo.
export let esperarAte = 0;

// Custo de rede por tentativa: taxa base + prioridade (microlamports × unidades).
export const UNIDADES = 700_000;
export const PRIORIDADE_MICRO = 50_000; // 0,05 lamport por unidade → 35.000 lamports ≈ US$ 0,002
export const custoRedeLamports = () => 5000 + Math.ceil((UNIDADES * PRIORIDADE_MICRO) / 1e6);

interface Cota { inAmount: string; outAmount: string; otherAmountThreshold: string; slippageBps: number; routePlan: { swapInfo: { label?: string } }[]; [k: string]: unknown }

async function cota(de: string, para: string, qtd: bigint, dex?: string, slip = 0): Promise<Cota | null> {
  const u = `${JUP}/quote?inputMint=${de}&outputMint=${para}&amount=${qtd}&slippageBps=${slip}&onlyDirectRoutes=true${dex ? '&dexes=' + encodeURIComponent(dex) : ''}`;
  try {
    if (Date.now() < esperarAte) return null;
    const r = await fetch(u);
    if (r.status === 429) { esperarAte = Date.now() + 15_000; return null; }
    const d = await r.json();
    return r.ok && d.outAmount ? d : null;
  } catch { return null; }
}

export interface Chance {
  token: TokenArb; compraDex: string; vendeDex: string;
  gasto: number; volta: number; custoRede: number; lucro: number; lucroPct: number; // em USDC
  c1: Cota; c2: Cota; t: number;
}

let precoSolUsd = 0;
async function solUsd(): Promise<number> {
  if (precoSolUsd) return precoSolUsd;
  const c = await cota(TOKENS[0].mint, USDC, 1_000_000_000n);
  precoSolUsd = c ? Number(c.outAmount) / 1e6 : 150;
  setTimeout(() => (precoSolUsd = 0), 60_000);
  return precoSolUsd;
}

// Procura, para um token, a DEX que vende mais barato e a que compra mais caro.
export async function procurar(token: TokenArb, usdc: number, dexes = DEXES): Promise<Chance | null> {
  const gastoU = BigInt(Math.round(usdc * 1e6));
  const compras = (await Promise.all(dexes.map(async (d) => ({ d, c: await cota(USDC, token.mint, gastoU, d) })))).filter((x) => x.c) as { d: string; c: Cota }[];
  if (!compras.length) return null;
  compras.sort((a, b) => Number(BigInt(b.c.outAmount) - BigInt(a.c.outAmount)));
  const melhor = compras[0];
  const vendas = (await Promise.all(dexes.filter((d) => d !== melhor.d).map(async (d) => ({ d, c: await cota(token.mint, USDC, BigInt(melhor.c.outAmount), d) })))).filter((x) => x.c) as { d: string; c: Cota }[];
  if (!vendas.length) return null;
  vendas.sort((a, b) => Number(BigInt(b.c.outAmount) - BigInt(a.c.outAmount)));
  const v = vendas[0];
  const volta = Number(v.c.outAmount) / 1e6;
  const custoRede = (custoRedeLamports() / 1e9) * (await solUsd());
  const lucro = volta - usdc - custoRede;
  return { token, compraDex: melhor.d, vendeDex: v.d, gasto: usdc, volta, custoRede, lucro, lucroPct: (lucro / usdc) * 100, c1: melhor.c, c2: v.c, t: Date.now() };
}

// ---------- Montagem da transação única (compra + venda) ----------
interface IxJup { programId: string; accounts: { pubkey: string; isSigner: boolean; isWritable: boolean }[]; data: string }
interface Instrucoes { setupInstructions: IxJup[]; swapInstruction: IxJup; otherInstructions?: IxJup[]; addressLookupTableAddresses: string[]; error?: string }

const paraIx = (i: IxJup) => new TransactionInstruction({
  programId: new PublicKey(i.programId),
  keys: i.accounts.map((a) => ({ pubkey: new PublicKey(a.pubkey), isSigner: a.isSigner, isWritable: a.isWritable })),
  data: Buffer.from(i.data, 'base64'),
});

async function instrucoes(c: Cota, dono: string): Promise<Instrucoes> {
  const r = await fetch(`${JUP}/swap-instructions`, {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ quoteResponse: c, userPublicKey: dono, wrapAndUnwrapSol: false, useSharedAccounts: false }),
  });
  const d = await r.json();
  if (!r.ok || d.error) throw new Error(d.error || 'Jupiter não montou a troca');
  return d;
}

export interface Montada { tx: VersionedTransaction; minimo: number; chance: Chance }

// lucroMinimo em USDC: a venda exige receber gasto + custo de rede + lucroMinimo, senão a transação é recusada.
export async function montar(ch: Chance, dono: string, lucroMinimo: number, con = new Connection(RPC, 'confirmed'), forcarMinimo?: number): Promise<Montada> {
  const c1 = { ...ch.c1, slippageBps: 0, otherAmountThreshold: ch.c1.outAmount }; // compra exata: se vier menos, a venda falha e tudo volta
  const minimo = forcarMinimo ?? ch.gasto + ch.custoRede + lucroMinimo;
  const minU = BigInt(Math.ceil(minimo * 1e6));
  const out2 = BigInt(ch.c2.outAmount);
  if (forcarMinimo == null && out2 < minU) throw new Error('Sem lucro suficiente agora');
  // A Jupiter grava na instrução o valor cotado e a tolerância; o programa calcula o mínimo = cotado × (1 − tolerância).
  // Arredondamos a tolerância para baixo, então o mínimo efetivo nunca fica abaixo de minU.
  const cotado = out2 >= minU ? out2 : minU; // (só no teste forçado o mínimo passa do cotado)
  const slip = Number(((cotado - minU) * 10000n) / cotado);
  const c2 = { ...ch.c2, outAmount: cotado.toString(), slippageBps: slip, otherAmountThreshold: minU.toString() };
  const [i1, i2] = await Promise.all([instrucoes(c1, dono), instrucoes(c2, dono)]);
  const vistos = new Set<string>();
  const setup = [...i1.setupInstructions, ...i2.setupInstructions].filter((i) => { const k = i.programId + i.data + i.accounts.map((a) => a.pubkey).join(); if (vistos.has(k)) return false; vistos.add(k); return true; });
  const ixs = [
    ComputeBudgetProgram.setComputeUnitLimit({ units: UNIDADES }),
    ComputeBudgetProgram.setComputeUnitPrice({ microLamports: PRIORIDADE_MICRO }),
    ...setup.map(paraIx),
    ...(i1.otherInstructions || []).map(paraIx), paraIx(i1.swapInstruction),
    ...(i2.otherInstructions || []).map(paraIx), paraIx(i2.swapInstruction),
  ];
  const alts = [...new Set([...i1.addressLookupTableAddresses, ...i2.addressLookupTableAddresses])];
  const tabelas = (await Promise.all(alts.map((a) => con.getAddressLookupTable(new PublicKey(a)).then((r) => r.value)))).filter(Boolean) as AddressLookupTableAccount[];
  const { blockhash } = await con.getLatestBlockhash('confirmed');
  const msg = new TransactionMessage({ payerKey: new PublicKey(dono), recentBlockhash: blockhash, instructions: ixs }).compileToV0Message(tabelas);
  return { tx: new VersionedTransaction(msg), minimo, chance: ch };
}

export interface Resultado { ok: boolean; assinatura?: string; motivo?: string; logs?: string[] }

// Simula na rede (de graça) e só transmite se a simulação passar. Falha na simulação = nada sai da carteira.
export async function executar(m: Montada, priv: Uint8Array, con = new Connection(RPC, 'confirmed')): Promise<Resultado> {
  m.tx.sign([Keypair.fromSeed(priv)]);
  const sim = await con.simulateTransaction(m.tx, { sigVerify: true });
  if (sim.value.err) { return { ok: false, motivo: explicar(sim.value.err, sim.value.logs || []), logs: sim.value.logs || [] }; }
  const assinatura = await con.sendRawTransaction(m.tx.serialize(), { skipPreflight: true, maxRetries: 2 });
  const conf = await con.confirmTransaction(assinatura, 'confirmed').catch(() => null);
  if (conf?.value.err) return { ok: false, assinatura, motivo: 'A rede recusou na hora (o preço mudou). Só a taxa de rede foi cobrada.' };
  return { ok: true, assinatura };
}

export function explicar(err: unknown, logs: string[]): string {
  const t = JSON.stringify(err) + logs.join(' ');
  if (/0x1771|6001|SlippageToleranceExceeded/i.test(t)) return 'Proteção agiu: a venda daria menos que o mínimo. Nada saiu da carteira.';
  if (/insufficient|0x1\b|InsufficientFunds/i.test(t)) return 'Saldo de USDC ou SOL insuficiente na carteira.';
  if (/AccountNotFound|InvalidAccountForFee/i.test(t)) return 'Carteira sem SOL para a taxa de rede.';
  return 'A simulação recusou a operação. Nada saiu da carteira.';
}

// Diário do robô (fica só no aparelho)
export interface Registro { t: number; token: string; compra: string; venda: string; lucro: number; ok: boolean; motivo?: string; assinatura?: string }
export const diario = (): Registro[] => JSON.parse(localStorage.getItem('arbsol_diario') || '[]');
export function anotar(r: Registro) { localStorage.setItem('arbsol_diario', JSON.stringify([r, ...diario()].slice(0, 200))); }
