// Lançamento de moeda em corretora descentralizada de memecoin (pump.fun / letsbonk via PumpPortal)
// e simulador da curva de lançamento (para treinar antes de gastar).
import { Keypair, VersionedTransaction, Connection } from '@solana/web3.js';

// ---------- simulador da curva da pump.fun (produto constante com reservas virtuais) ----------
export const CURVA = { solVirtual: 30, tokenVirtual: 1_073_000_000, aVenda: 793_100_000, total: 1_000_000_000, taxa: 0.01 };
export interface EstadoCurva { sol: number; tokens: number; vendidos: number; arrecadado: number; formou: boolean }
export const curvaInicial = (): EstadoCurva => ({ sol: CURVA.solVirtual, tokens: CURVA.tokenVirtual, vendidos: 0, arrecadado: 0, formou: false });
export const precoCurva = (e: EstadoCurva) => e.sol / e.tokens; // SOL por token
export function comprar(e: EstadoCurva, sol: number): number {
  if (e.formou || sol <= 0) return 0;
  const liquido = sol * (1 - CURVA.taxa), k = e.sol * e.tokens;
  let out = e.tokens - k / (e.sol + liquido);
  const resta = CURVA.aVenda - e.vendidos;
  let pago = liquido;
  if (out >= resta) { out = resta; pago = k / (e.tokens - out) - e.sol; e.formou = true; }
  e.sol += pago; e.tokens -= out; e.vendidos += out; e.arrecadado += pago;
  return out;
}
export function vender(e: EstadoCurva, tokens: number): number {
  if (e.formou || tokens <= 0) return 0;
  tokens = Math.min(tokens, e.vendidos);
  const k = e.sol * e.tokens, solOut = e.sol - k / (e.tokens + tokens);
  e.sol -= solOut; e.tokens += tokens; e.vendidos -= tokens; e.arrecadado -= solOut;
  return solOut * (1 - CURVA.taxa);
}
export interface Simulacao { formou: number; arrecadadoMedio: number; mcapMedioUsd: number; lucroDevMedio: number; exemplo: { passo: number; mcapUsd: number }[]; rodadas: number; tempoMedioFormar: number }
// Monte Carlo: cada rodada simula compradores e vendedores chegando, com interesse que esfria ou esquenta.
export function simular(o: { devSol: number; interesse: number; rodadas?: number; solUsd: number; passos?: number }): Simulacao {
  const R = o.rodadas ?? 400, N = o.passos ?? 600;
  let formou = 0, arr = 0, mcap = 0, lucro = 0, tForm = 0;
  let exemplo: Simulacao['exemplo'] = [];
  for (let r = 0; r < R; r++) {
    const e = curvaInicial();
    const devTokens = comprar(e, o.devSol);
    let calor = o.interesse * (0.4 + Math.random() * 1.2);
    const carteiras: number[] = [];
    const serie: Simulacao['exemplo'] = [];
    let passo = 0;
    for (; passo < N && !e.formou; passo++) {
      calor *= 0.985 + Math.random() * 0.025; // o interesse esfria com o tempo, às vezes reacende
      if (Math.random() < Math.min(0.9, calor)) carteiras.push(comprar(e, Math.exp(Math.log(0.05) + Math.random() * Math.log(60)))); // 0,05 a 3 SOL
      if (carteiras.length && Math.random() < 0.35) { const i = Math.floor(Math.random() * carteiras.length); vender(e, carteiras[i] * (0.3 + Math.random() * 0.7)); carteiras.splice(i, 1); }
      if (r === 0 && passo % 5 === 0) serie.push({ passo, mcapUsd: precoCurva(e) * CURVA.total * o.solUsd });
    }
    if (r === 0) exemplo = serie;
    if (e.formou) { formou++; tForm += passo; }
    arr += e.arrecadado; mcap += precoCurva(e) * CURVA.total * o.solUsd;
    // dev vende tudo no fim (pior caso para a comunidade); mede o lucro dele
    const devVolta = e.formou ? devTokens * precoCurva(e) * 0.97 : vender(e, devTokens);
    lucro += devVolta - o.devSol;
  }
  return { formou: formou / R, arrecadadoMedio: arr / R, mcapMedioUsd: mcap / R, lucroDevMedio: lucro / R, exemplo, rodadas: R, tempoMedioFormar: formou ? tForm / formou : 0 };
}

// ---------- lançamento de verdade (PumpPortal, transação assinada no aparelho) ----------
export interface Lancar { nome: string; simbolo: string; uri: string; devSol: number; plataforma: 'pump' | 'bonk'; slippage?: number; prioridade?: number }
export async function subirMetadadosPinata(jwt: string, m: { nome: string; simbolo: string; descricao: string; imagem: string; site?: string; x?: string; telegram?: string }): Promise<string> {
  const corpo = { pinataContent: { name: m.nome, symbol: m.simbolo, description: m.descricao, image: m.imagem, showName: true, createdOn: 'https://pump.fun', ...(m.site ? { website: m.site } : {}), ...(m.x ? { twitter: m.x } : {}), ...(m.telegram ? { telegram: m.telegram } : {}) }, pinataMetadata: { name: `${m.simbolo}.json` } };
  const r = await fetch('https://api.pinata.cloud/pinning/pinJSONToIPFS', { method: 'POST', headers: { 'content-type': 'application/json', authorization: `Bearer ${jwt.trim()}` }, body: JSON.stringify(corpo) });
  if (!r.ok) throw new Error('Pinata recusou (' + r.status + '). Confira a chave.');
  const d = await r.json();
  return `https://gateway.pinata.cloud/ipfs/${d.IpfsHash}`;
}
// envia um arquivo (logo) para o IPFS pela Pinata e devolve o link público
export async function subirImagemPinata(jwt: string, arquivo: Blob, nome: string): Promise<string> {
  const fd = new FormData();
  fd.append('file', arquivo, nome);
  fd.append('pinataMetadata', JSON.stringify({ name: nome }));
  const r = await fetch('https://api.pinata.cloud/pinning/pinFileToIPFS', { method: 'POST', headers: { authorization: `Bearer ${jwt.trim()}` }, body: fd });
  if (!r.ok) throw new Error('Pinata recusou a imagem (' + r.status + '). Confira a chave.');
  return `https://gateway.pinata.cloud/ipfs/${(await r.json()).IpfsHash}`;
}
export async function subirFichaPinata(jwt: string, ficha: Record<string, unknown>, nome: string): Promise<string> {
  const r = await fetch('https://api.pinata.cloud/pinning/pinJSONToIPFS', { method: 'POST', headers: { 'content-type': 'application/json', authorization: `Bearer ${jwt.trim()}` }, body: JSON.stringify({ pinataContent: ficha, pinataMetadata: { name: nome } }) });
  if (!r.ok) throw new Error('Pinata recusou (' + r.status + '). Confira a chave.');
  return `https://gateway.pinata.cloud/ipfs/${(await r.json()).IpfsHash}`;
}
export async function montarLancamento(l: Lancar, dono: Keypair): Promise<{ tx: VersionedTransaction; mint: Keypair }> {
  const mint = Keypair.generate();
  const r = await fetch('https://pumpportal.fun/api/trade-local', {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ publicKey: dono.publicKey.toBase58(), action: 'create', tokenMetadata: { name: l.nome, symbol: l.simbolo, uri: l.uri }, mint: mint.publicKey.toBase58(), denominatedInSol: 'true', amount: l.devSol, slippage: l.slippage ?? 10, priorityFee: l.prioridade ?? 0.0005, pool: l.plataforma }),
  });
  if (r.status !== 200) throw new Error('PumpPortal: ' + (await r.text()).slice(0, 160));
  const tx = VersionedTransaction.deserialize(new Uint8Array(await r.arrayBuffer()));
  tx.sign([mint, dono]);
  return { tx, mint };
}
export async function lancar(l: Lancar, dono: Keypair, con: Connection): Promise<{ mint: string; assinatura: string }> {
  const { tx, mint } = await montarLancamento(l, dono);
  const sim = await con.simulateTransaction(tx, { sigVerify: true });
  if (sim.value.err) throw new Error('A rede recusou na simulação: ' + JSON.stringify(sim.value.err) + ' ' + (sim.value.logs || []).slice(-2).join(' '));
  const assinatura = await con.sendRawTransaction(tx.serialize(), { skipPreflight: true, maxRetries: 3 });
  await con.confirmTransaction(assinatura, 'confirmed');
  return { mint: mint.publicKey.toBase58(), assinatura };
}
export const linkPlataforma = (mint: string, p: 'pump' | 'bonk') => (p === 'pump' ? `https://pump.fun/coin/${mint}` : `https://letsbonk.fun/token/${mint}`);
