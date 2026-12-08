// Solana: saldo, tokens (inclusive memecoins), envio, troca e ordens limite (Jupiter)
import {
  Connection, Keypair, PublicKey, SystemProgram, Transaction, VersionedTransaction, LAMPORTS_PER_SOL,
} from '@solana/web3.js';
import {
  getAssociatedTokenAddressSync, createAssociatedTokenAccountIdempotentInstruction, createTransferCheckedInstruction,
  TOKEN_PROGRAM_ID, TOKEN_2022_PROGRAM_ID,
} from '@solana/spl-token';
import { REDES, SOL_RPC_RESERVA } from './redes';
import { taxaDaTroca } from './taxas';

let con = new Connection(REDES.sol.rpc!, 'confirmed');
let usandoReserva = false;

async function comReserva<T>(f: (c: Connection) => Promise<T>): Promise<T> {
  try {
    return await f(con);
  } catch (e) {
    if (usandoReserva) throw e;
    usandoReserva = true;
    con = new Connection(SOL_RPC_RESERVA, 'confirmed');
    return f(con);
  }
}

export const par = (priv: Uint8Array) => Keypair.fromSeed(priv);

export async function saldoSol(endereco: string): Promise<bigint> {
  return BigInt(await comReserva((c) => c.getBalance(new PublicKey(endereco))));
}

export interface TokenSol { mint: string; quantidade: bigint; decimais: number; programa: string }

export async function tokensSol(endereco: string): Promise<TokenSol[]> {
  // 1º: Jupiter (rápido, sem chave). 2º: RPC direto.
  try {
    const r = await fetch(`https://lite-api.jup.ag/ultra/v1/holdings/${endereco}`);
    if (r.ok) {
      const d = (await r.json()) as { tokens?: Record<string, { amount: string; decimals: number; programId: string }[]> };
      const l: TokenSol[] = [];
      for (const [mint, contas] of Object.entries(d.tokens || {})) {
        const q = contas.reduce((s, c) => s + BigInt(c.amount), 0n);
        if (q > 0n) l.push({ mint, quantidade: q, decimais: contas[0].decimals, programa: contas[0].programId });
      }
      return l;
    }
  } catch {
    /* tenta pelo RPC */
  }
  const dono = new PublicKey(endereco);
  const lista: TokenSol[] = [];
  for (const prog of [TOKEN_PROGRAM_ID, TOKEN_2022_PROGRAM_ID]) {
    const r = await comReserva((c) => c.getParsedTokenAccountsByOwner(dono, { programId: prog }));
    for (const a of r.value) {
      const info = (a.account.data as { parsed: { info: { mint: string; tokenAmount: { amount: string; decimals: number } } } }).parsed.info;
      const q = BigInt(info.tokenAmount.amount);
      if (q > 0n) lista.push({ mint: info.mint, quantidade: q, decimais: info.tokenAmount.decimals, programa: prog.toBase58() });
    }
  }
  return lista;
}

async function programaDoMint(mint: PublicKey): Promise<PublicKey> {
  const info = await comReserva((c) => c.getAccountInfo(mint));
  if (!info) throw new Error('Token não encontrado');
  return info.owner.equals(TOKEN_2022_PROGRAM_ID) ? TOKEN_2022_PROGRAM_ID : TOKEN_PROGRAM_ID;
}

async function mandar(tx: Transaction | VersionedTransaction, kp: Keypair): Promise<string> {
  if (tx instanceof Transaction) {
    const { blockhash, lastValidBlockHeight } = await comReserva((c) => c.getLatestBlockhash());
    tx.recentBlockhash = blockhash;
    tx.feePayer = kp.publicKey;
    tx.sign(kp);
    const sig = await comReserva((c) => c.sendRawTransaction(tx.serialize(), { maxRetries: 3 }));
    await comReserva((c) => c.confirmTransaction({ signature: sig, blockhash, lastValidBlockHeight }, 'confirmed'));
    return sig;
  }
  tx.sign([kp]);
  const sig = await comReserva((c) => c.sendRawTransaction(tx.serialize(), { maxRetries: 3 }));
  const { blockhash, lastValidBlockHeight } = await comReserva((c) => c.getLatestBlockhash());
  const r = await comReserva((c) => c.confirmTransaction({ signature: sig, blockhash, lastValidBlockHeight }, 'confirmed'));
  if (r.value.err) throw new Error('A operação falhou na rede: ' + JSON.stringify(r.value.err));
  return sig;
}

export const TAXA_SOL = 5000n; // lamports por assinatura
export const RESERVA_CONTA_TOKEN = 2_039_280n; // aluguel de conta de token nova

export async function enviarSol(priv: Uint8Array, destino: string, lamports: bigint): Promise<string> {
  const kp = par(priv);
  const tx = new Transaction().add(SystemProgram.transfer({ fromPubkey: kp.publicKey, toPubkey: new PublicKey(destino.trim()), lamports }));
  return mandar(tx, kp);
}

export async function enviarToken(priv: Uint8Array, mintTxt: string, decimais: number, destino: string, quantidade: bigint): Promise<string> {
  const kp = par(priv);
  const mint = new PublicKey(mintTxt);
  const prog = await programaDoMint(mint);
  const dest = new PublicKey(destino.trim());
  const de = getAssociatedTokenAddressSync(mint, kp.publicKey, false, prog);
  const para = getAssociatedTokenAddressSync(mint, dest, true, prog);
  const tx = new Transaction()
    .add(createAssociatedTokenAccountIdempotentInstruction(kp.publicKey, para, dest, mint, prog))
    .add(createTransferCheckedInstruction(de, mint, para, kp.publicKey, quantidade, decimais, [], prog));
  return mandar(tx, kp);
}

export function enderecoSolValido(e: string): boolean {
  try {
    const t = e.trim();
    return t.length >= 32 && t.length <= 44 && new PublicKey(t).toBytes().length === 32;
  } catch {
    return false;
  }
}

export const lamportsParaSol = (l: bigint) => Number(l) / LAMPORTS_PER_SOL;

// ---------- Troca (Jupiter) ----------
const JUP = 'https://lite-api.jup.ag';

export interface Cotacao {
  inputMint: string;
  outputMint: string;
  inAmount: string;
  outAmount: string;
  priceImpactPct: string;
  routePlan: { swapInfo: { label?: string } }[];
  platformFee?: { amount: string; feeBps: number } | null;
  [k: string]: unknown;
}

export async function cotar(de: string, para: string, quantidade: bigint, slippageBps = 100): Promise<Cotacao> {
  const tx = await taxaDaTroca(de, para); // taxa de operação do app (0 se o dono não configurou)
  const r = await fetch(`${JUP}/swap/v1/quote?inputMint=${de}&outputMint=${para}&amount=${quantidade}&slippageBps=${slippageBps}&restrictIntermediateTokens=true${tx ? `&platformFeeBps=${tx.bps}` : ''}`);
  const d = await r.json();
  if (!r.ok || d.error) throw new Error(d.error || 'Sem rota para essa troca');
  return d;
}

export async function trocar(priv: Uint8Array, cot: Cotacao): Promise<string> {
  const kp = par(priv);
  const r = await fetch(`${JUP}/swap/v1/swap`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({
      quoteResponse: cot,
      userPublicKey: kp.publicKey.toBase58(),
      ...(cot.platformFee ? { feeAccount: (await taxaDaTroca(cot.inputMint, cot.outputMint))?.conta } : {}),
      dynamicComputeUnitLimit: true,
      dynamicSlippage: true,
      prioritizationFeeLamports: { priorityLevelWithMaxLamports: { maxLamports: 1_000_000, priorityLevel: 'high' } },
    }),
  });
  const d = await r.json();
  if (!r.ok || !d.swapTransaction) throw new Error(d.error || 'Não foi possível montar a troca');
  const tx = VersionedTransaction.deserialize(Uint8Array.from(atob(d.swapTransaction), (c) => c.charCodeAt(0)));
  return mandar(tx, kp);
}

// ---------- Ordem limite (fica na rede e executa mesmo com o app fechado) ----------
export async function criarOrdem(priv: Uint8Array, de: string, para: string, vendo: bigint, recebo: bigint): Promise<string> {
  const kp = par(priv);
  const r = await fetch(`${JUP}/trigger/v1/createOrder`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({
      inputMint: de, outputMint: para, maker: kp.publicKey.toBase58(), payer: kp.publicKey.toBase58(),
      params: { makingAmount: vendo.toString(), takingAmount: recebo.toString() }, computeUnitPrice: 'auto',
    }),
  });
  const d = await r.json();
  if (!r.ok || !d.transaction) throw new Error(d.error || d.cause || 'Ordem recusada');
  const tx = VersionedTransaction.deserialize(Uint8Array.from(atob(d.transaction), (c) => c.charCodeAt(0)));
  tx.sign([kp]);
  const ex = await fetch(`${JUP}/trigger/v1/execute`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ signedTransaction: btoa(String.fromCharCode(...tx.serialize())), requestId: d.requestId }),
  });
  const e = await ex.json();
  if (e.status !== 'Success') throw new Error(e.error || 'A rede não confirmou a ordem');
  return e.signature;
}

export interface Ordem { orderKey: string; inputMint: string; outputMint: string; makingAmount: string; takingAmount: string; createdAt: string }

export async function minhasOrdens(endereco: string): Promise<Ordem[]> {
  const r = await fetch(`${JUP}/trigger/v1/getTriggerOrders?user=${endereco}&orderStatus=active`);
  const d = await r.json();
  return (d.orders || []).map((o: Ordem & { rawMakingAmount?: string; rawTakingAmount?: string }) => ({ ...o }));
}

export async function cancelarOrdem(priv: Uint8Array, ordem: string): Promise<string> {
  const kp = par(priv);
  const r = await fetch(`${JUP}/trigger/v1/cancelOrder`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ maker: kp.publicKey.toBase58(), computeUnitPrice: 'auto', order: ordem }),
  });
  const d = await r.json();
  if (!d.transaction) throw new Error(d.error || 'Não foi possível cancelar');
  const tx = VersionedTransaction.deserialize(Uint8Array.from(atob(d.transaction), (c) => c.charCodeAt(0)));
  tx.sign([kp]);
  const ex = await fetch(`${JUP}/trigger/v1/execute`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ signedTransaction: btoa(String.fromCharCode(...tx.serialize())), requestId: d.requestId }),
  });
  const e = await ex.json();
  if (e.status !== 'Success') throw new Error(e.error || 'Cancelamento não confirmado');
  return e.signature;
}

// Info de tokens (nome, ícone, preço em dólar)
export interface InfoToken { id: string; name: string; symbol: string; icon?: string; decimals: number; usdPrice?: number; mcap?: number; liquidity?: number; isVerified?: boolean; stats24h?: { priceChange?: number }; organicScoreLabel?: string; audit?: { mintAuthorityDisabled?: boolean; freezeAuthorityDisabled?: boolean; topHoldersPercentage?: number } }

export async function buscarTokens(q: string): Promise<InfoToken[]> {
  const r = await fetch(`${JUP}/tokens/v2/search?query=${encodeURIComponent(q)}`);
  return r.ok ? r.json() : [];
}

export async function emAlta(limite = 30): Promise<InfoToken[]> {
  const r = await fetch(`${JUP}/tokens/v2/toptrending/1h?limit=${limite}`);
  return r.ok ? r.json() : [];
}

export async function infoMints(mints: string[]): Promise<InfoToken[]> {
  if (!mints.length) return [];
  const out: InfoToken[] = [];
  for (let i = 0; i < mints.length; i += 90) {
    const r = await fetch(`${JUP}/tokens/v2/search?query=${mints.slice(i, i + 90).join(',')}`);
    if (r.ok) out.push(...(await r.json()));
  }
  return out;
}
