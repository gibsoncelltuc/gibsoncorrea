// Taxa de operação do app: em cada troca feita por qualquer pessoa no Vortyx, a Jupiter separa uma fatia (padrão 0,5%)
// e deposita na carteira do dono. É o modelo oficial de "taxa de integrador" da Jupiter (platformFeeBps + feeAccount):
// o usuário assina a própria troca na carteira dele, ninguém guarda dinheiro de ninguém.
// A carteira do dono fica em public/taxas.json (vazio = app sem taxa).
import { Connection, Keypair, PublicKey, Transaction } from '@solana/web3.js';
import { getAssociatedTokenAddressSync, createAssociatedTokenAccountIdempotentInstruction, createCloseAccountInstruction } from '@solana/spl-token';
import { REDES } from './redes';

export const WSOL = 'So11111111111111111111111111111111111111112';
export interface Taxas { carteira: string; bps: number; site: string }
export const TAXAS_PADRAO: Taxas = { carteira: '', bps: 50, site: 'https://gibsoncelltuc.github.io/gibsoncorrea/' };
let memo: Promise<Taxas> | null = null;
export function lerTaxas(f: typeof fetch = fetch): Promise<Taxas> {
  memo ||= f('./taxas.json', { cache: 'no-cache' }).then((r) => r.json()).then((d) => ({ ...TAXAS_PADRAO, ...d })).catch(() => TAXAS_PADRAO);
  return memo;
}
export const validarTaxas = (t: Taxas): Taxas | null => {
  try { if (!t.carteira || new PublicKey(t.carteira).toBytes().length !== 32) return null; } catch { return null; }
  return { ...t, bps: Math.max(0, Math.min(100, Math.round(t.bps))) }; // nunca mais de 1%
};
// a taxa é recebida em SOL embrulhado (wSOL): vale para toda troca que tenha SOL de um dos lados
export const contaDeTaxa = (carteira: string) => getAssociatedTokenAddressSync(new PublicKey(WSOL), new PublicKey(carteira), true).toBase58();
export const cobravel = (de: string, para: string) => de === WSOL || para === WSOL;

const con = () => new Connection(REDES.sol.rpc!, 'confirmed');
const existe = new Map<string, boolean>();
export async function contaExiste(conta: string): Promise<boolean> {
  if (existe.get(conta)) return true;
  const ok = !!(await con().getAccountInfo(new PublicKey(conta)));
  existe.set(conta, ok);
  return ok;
}
// o que mandar para a Jupiter nesta troca (null = sem taxa)
export async function taxaDaTroca(de: string, para: string): Promise<{ bps: number; conta: string } | null> {
  const t = validarTaxas(await lerTaxas());
  if (!t || !t.bps || !cobravel(de, para)) return null;
  const conta = contaDeTaxa(t.carteira);
  try { if (!(await contaExiste(conta))) return null; } catch { return null; }
  return { bps: t.bps, conta };
}
export async function saldoTaxas(carteira: string): Promise<{ existe: boolean; sol: number }> {
  const info = await con().getAccountInfo(new PublicKey(contaDeTaxa(carteira)));
  if (!info) return { existe: false, sol: 0 };
  return { existe: true, sol: Math.max(0, info.lamports - 2_039_280) / 1e9 };
}
async function mandar(tx: Transaction, kp: Keypair) {
  const c = con();
  const { blockhash, lastValidBlockHeight } = await c.getLatestBlockhash();
  tx.recentBlockhash = blockhash; tx.feePayer = kp.publicKey; tx.sign(kp);
  const sig = await c.sendRawTransaction(tx.serialize());
  await c.confirmTransaction({ signature: sig, blockhash, lastValidBlockHeight }, 'confirmed');
  return sig;
}
// abre a conta que recebe as taxas (custa ~0,002 SOL, uma vez). Qualquer carteira pode pagar a abertura.
export function abrirContaTaxas(pagador: Keypair, carteira: string) {
  const dono = new PublicKey(carteira), mint = new PublicKey(WSOL);
  existe.delete(contaDeTaxa(carteira));
  return mandar(new Transaction().add(createAssociatedTokenAccountIdempotentInstruction(pagador.publicKey, getAssociatedTokenAddressSync(mint, dono, true), dono, mint)), pagador);
}
// só o dono: transforma as taxas acumuladas em SOL na carteira e reabre a conta para continuar recebendo
export function resgatarTaxas(dono: Keypair) {
  const mint = new PublicKey(WSOL), ata = getAssociatedTokenAddressSync(mint, dono.publicKey, true);
  return mandar(new Transaction()
    .add(createCloseAccountInstruction(ata, dono.publicKey, dono.publicKey))
    .add(createAssociatedTokenAccountIdempotentInstruction(dono.publicKey, ata, dono.publicKey, mint)), dono);
}
// quanto rende: volume x taxa
export const renda = (volumeUsdDia: number, bps: number) => ({ dia: volumeUsdDia * bps / 10000, mes: volumeUsdDia * bps / 10000 * 30 });
