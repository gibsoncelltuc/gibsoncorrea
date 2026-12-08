// Fábrica de token: cria a SUA moeda na Solana (padrão Token-2022, com nome, símbolo e imagem gravados na própria moeda).
// Tudo assinado no aparelho com a sua chave. Modo teste (devnet) é grátis para treinar.
import {
  Connection, Keypair, PublicKey, SystemProgram, Transaction, LAMPORTS_PER_SOL,
} from '@solana/web3.js';
import {
  TOKEN_2022_PROGRAM_ID, ExtensionType, getMintLen, createInitializeMetadataPointerInstruction, createInitializeMintInstruction,
  createInitializeTransferFeeConfigInstruction, getAssociatedTokenAddressSync, createAssociatedTokenAccountIdempotentInstruction,
  createMintToInstruction, createSetAuthorityInstruction, AuthorityType, createTransferCheckedInstruction, createBurnCheckedInstruction,
  getMint, getTokenMetadata, TOKEN_PROGRAM_ID, TYPE_SIZE, LENGTH_SIZE, createWithdrawWithheldTokensFromAccountsInstruction,
} from '@solana/spl-token';
import { createInitializeInstruction, createUpdateFieldInstruction, pack, type TokenMetadata } from '@solana/spl-token-metadata';

export type Rede = 'devnet' | 'mainnet';
export const RPCS: Record<Rede, string> = { devnet: 'https://api.devnet.solana.com', mainnet: 'https://solana-rpc.publicnode.com' };
const trocadas: Partial<Record<Rede, Connection>> = {};
export const conexao = (r: Rede): Connection => trocadas[r] || new Connection(RPCS[r], 'confirmed');
/** Para testes: troca a conexão de uma rede (ex.: máquina Solana local). */
export function usarConexao(r: Rede, con: Connection) { trocadas[r] = con; }

// Assina e envia; espera a confirmação. Erro da rede vira mensagem em português.
async function enviar(con: Connection, tx: Transaction, assinantes: Keypair[]): Promise<string> {
  const { blockhash, lastValidBlockHeight } = await con.getLatestBlockhash('confirmed');
  tx.recentBlockhash = blockhash; tx.feePayer = assinantes[0].publicKey;
  tx.sign(...assinantes);
  const sig = await con.sendRawTransaction(tx.serialize(), { skipPreflight: false });
  const c = await con.confirmTransaction({ signature: sig, blockhash, lastValidBlockHeight }, 'confirmed');
  if (c.value.err) throw new Error('A rede recusou: ' + JSON.stringify(c.value.err));
  return sig;
}

export interface NovoToken {
  nome: string; simbolo: string; descricao?: string; imagem?: string; uri?: string;
  decimais: number; quantidade: number; // quantidade total a criar (ex.: 1.000.000.000)
  taxaBps?: number; // taxa automática em cada transferência (0 = sem taxa). 100 = 1%
  travarQuantidade: boolean; // revoga a autoridade de criar mais (quantidade fixa para sempre)
}
export interface TokenCriado { mint: string; rede: Rede; nome: string; simbolo: string; decimais: number; quantidade: number; assinatura: string; t: number; travado: boolean; taxaBps: number }

export function validar(t: NovoToken): string | null {
  if (!t.nome.trim() || t.nome.length > 32) return 'Nome de 1 a 32 letras';
  if (!/^[A-Z0-9]{2,10}$/.test(t.simbolo)) return 'Símbolo de 2 a 10 letras/números maiúsculos (ex.: GIB)';
  if (!(t.decimais >= 0 && t.decimais <= 9)) return 'Casas decimais de 0 a 9';
  if (!(t.quantidade > 0) || t.quantidade * 10 ** t.decimais > 1.8e19) return 'Quantidade inválida (grande demais para essas casas decimais)';
  if ((t.taxaBps || 0) < 0 || (t.taxaBps || 0) > 1000) return 'Taxa de 0% a 10%';
  return null;
}

// Custo aproximado em SOL (aluguel da moeda + conta + taxas de rede).
export async function custoEstimado(t: NovoToken, r: Rede): Promise<number> {
  const con = conexao(r);
  const { espaco, total } = tamanhos(t, PublicKey.default, PublicKey.default);
  void espaco;
  const aluguelMint = await con.getMinimumBalanceForRentExemption(total);
  const aluguelConta = await con.getMinimumBalanceForRentExemption(182);
  return (aluguelMint + aluguelConta + 15000) / LAMPORTS_PER_SOL;
}

function metadados(t: NovoToken, mint: PublicKey, dono: PublicKey): TokenMetadata {
  const extra: [string, string][] = [];
  if (t.descricao) extra.push(['descricao', t.descricao.slice(0, 200)]);
  if (t.imagem) extra.push(['imagem', t.imagem]);
  return { mint, updateAuthority: dono, name: t.nome.trim(), symbol: t.simbolo, uri: t.uri || t.imagem || '', additionalMetadata: extra };
}
function tamanhos(t: NovoToken, mint: PublicKey, dono: PublicKey) {
  const exts = [ExtensionType.MetadataPointer, ...(t.taxaBps ? [ExtensionType.TransferFeeConfig] : [])];
  const espaco = getMintLen(exts);
  const total = espaco + TYPE_SIZE + LENGTH_SIZE + pack(metadados(t, mint, dono)).length;
  return { exts, espaco, total };
}

export async function criarToken(t: NovoToken, priv: Uint8Array, r: Rede): Promise<TokenCriado> {
  const erro = validar(t); if (erro) throw new Error(erro);
  const con = conexao(r);
  const dono = Keypair.fromSeed(priv);
  const mintKp = Keypair.generate();
  const mint = mintKp.publicKey;
  const { espaco, total } = tamanhos(t, mint, dono.publicKey);
  const md = metadados(t, mint, dono.publicKey);
  const unidades = BigInt(Math.round(t.quantidade)) * 10n ** BigInt(t.decimais);
  const ata = getAssociatedTokenAddressSync(mint, dono.publicKey, false, TOKEN_2022_PROGRAM_ID);

  const tx = new Transaction().add(
    SystemProgram.createAccount({ fromPubkey: dono.publicKey, newAccountPubkey: mint, space: espaco, lamports: await con.getMinimumBalanceForRentExemption(total), programId: TOKEN_2022_PROGRAM_ID }),
    createInitializeMetadataPointerInstruction(mint, dono.publicKey, mint, TOKEN_2022_PROGRAM_ID),
    ...(t.taxaBps ? [createInitializeTransferFeeConfigInstruction(mint, dono.publicKey, dono.publicKey, t.taxaBps, unidades, TOKEN_2022_PROGRAM_ID)] : []),
    createInitializeMintInstruction(mint, t.decimais, dono.publicKey, null, TOKEN_2022_PROGRAM_ID), // sem poder de congelar (mais confiança)
    createInitializeInstruction({ programId: TOKEN_2022_PROGRAM_ID, metadata: mint, updateAuthority: dono.publicKey, mint, mintAuthority: dono.publicKey, name: md.name, symbol: md.symbol, uri: md.uri }),
    ...md.additionalMetadata.map(([field, value]) => createUpdateFieldInstruction({ programId: TOKEN_2022_PROGRAM_ID, metadata: mint, updateAuthority: dono.publicKey, field, value })),
    createAssociatedTokenAccountIdempotentInstruction(dono.publicKey, ata, dono.publicKey, mint, TOKEN_2022_PROGRAM_ID),
    createMintToInstruction(mint, ata, dono.publicKey, unidades, [], TOKEN_2022_PROGRAM_ID),
    ...(t.travarQuantidade ? [createSetAuthorityInstruction(mint, dono.publicKey, AuthorityType.MintTokens, null, [], TOKEN_2022_PROGRAM_ID)] : []),
  );
  const assinatura = await enviar(con, tx, [dono, mintKp]);
  const criado: TokenCriado = { mint: mint.toBase58(), rede: r, nome: md.name, simbolo: md.symbol, decimais: t.decimais, quantidade: t.quantidade, assinatura, t: Date.now(), travado: t.travarQuantidade, taxaBps: t.taxaBps || 0 };
  salvarMeu(criado);
  return criado;
}

// ---------- Trabalhar com o token ----------
// Moedas criadas aqui usam Token-2022; moedas lançadas na pump.fun podem usar o programa antigo. Descobre sozinho.
const progCache: Record<string, PublicKey> = {};
async function programa(con: Connection, m: PublicKey): Promise<PublicKey> {
  const k = m.toBase58(); if (progCache[k]) return progCache[k];
  const a = await con.getAccountInfo(m);
  return (progCache[k] = a && a.owner.equals(TOKEN_PROGRAM_ID) ? TOKEN_PROGRAM_ID : TOKEN_2022_PROGRAM_ID);
}
export interface InfoToken { mint: string; nome: string; simbolo: string; decimais: number; emCirculacao: number; podeCriarMais: boolean; podeCongelar: boolean; uri: string; extra: [string, string][] }
export async function info(mint: string, r: Rede): Promise<InfoToken> {
  const con = conexao(r); const pk = new PublicKey(mint);
  const prog = await programa(con, pk);
  const m = await getMint(con, pk, 'confirmed', prog);
  const md = prog.equals(TOKEN_2022_PROGRAM_ID) ? await getTokenMetadata(con, pk, 'confirmed', prog).catch(() => null) : null;
  return {
    mint, nome: md?.name || '', simbolo: md?.symbol || '', decimais: m.decimals, emCirculacao: Number(m.supply) / 10 ** m.decimals,
    podeCriarMais: !!m.mintAuthority, podeCongelar: !!m.freezeAuthority, uri: md?.uri || '', extra: (md?.additionalMetadata || []) as [string, string][],
  };
}
export async function meuSaldo(mint: string, dono: string, r: Rede): Promise<number> {
  try {
    const con = conexao(r), m = new PublicKey(mint), prog = await programa(con, m);
    const ata = getAssociatedTokenAddressSync(m, new PublicKey(dono), false, prog);
    const b = await con.getTokenAccountBalance(ata); return Number(b.value.uiAmount || 0); } catch { return 0; }
}

// Distribuir para várias carteiras (airdrop para comunidade, prêmios do jogo, equipe...). Lotes de 6 por transação.
export async function distribuir(mint: string, decimais: number, lista: { para: string; qtd: number }[], priv: Uint8Array, r: Rede, progresso?: (feito: number) => void): Promise<string[]> {
  const con = conexao(r); const dono = Keypair.fromSeed(priv); const m = new PublicKey(mint); const prog = await programa(con, m);
  const origem = getAssociatedTokenAddressSync(m, dono.publicKey, false, prog);
  const assinaturas: string[] = [];
  for (let i = 0; i < lista.length; i += 6) {
    const tx = new Transaction();
    for (const d of lista.slice(i, i + 6)) {
      const destPk = new PublicKey(d.para);
      const destino = getAssociatedTokenAddressSync(m, destPk, true, prog);
      tx.add(
        createAssociatedTokenAccountIdempotentInstruction(dono.publicKey, destino, destPk, m, prog),
        createTransferCheckedInstruction(origem, m, destino, dono.publicKey, BigInt(Math.round(d.qtd * 10 ** decimais)), decimais, [], prog),
      );
    }
    assinaturas.push(await enviar(con, tx, [dono]));
    lembrarDestinos(mint, lista.slice(i, i + 6).map((d) => d.para));
    progresso?.(Math.min(i + 6, lista.length));
  }
  return assinaturas;
}
// Taxa automática: cada transferência retém X% na conta de quem recebeu; só o dono pode recolher para si.
const CD = 'token_destinos_';
export const destinos = (mint: string): string[] => { try { return JSON.parse(localStorage.getItem(CD + mint) || '[]'); } catch { return []; } };
function lembrarDestinos(mint: string, novos: string[]) { localStorage.setItem(CD + mint, JSON.stringify([...new Set([...destinos(mint), ...novos])])); }
export async function coletarTaxas(mint: string, priv: Uint8Array, r: Rede, carteiras = destinos(mint)): Promise<string[]> {
  const con = conexao(r); const dono = Keypair.fromSeed(priv); const m = new PublicKey(mint);
  const meu = getAssociatedTokenAddressSync(m, dono.publicKey, false, TOKEN_2022_PROGRAM_ID);
  const contas = carteiras.map((c) => getAssociatedTokenAddressSync(m, new PublicKey(c), true, TOKEN_2022_PROGRAM_ID));
  const sigs: string[] = [];
  for (let i = 0; i < contas.length; i += 20)
    sigs.push(await enviar(con, new Transaction().add(createWithdrawWithheldTokensFromAccountsInstruction(m, meu, dono.publicKey, [], contas.slice(i, i + 20), TOKEN_2022_PROGRAM_ID)), [dono]));
  return sigs;
}

export async function queimar(mint: string, decimais: number, qtd: number, priv: Uint8Array, r: Rede): Promise<string> {
  const con = conexao(r); const dono = Keypair.fromSeed(priv); const m = new PublicKey(mint); const prog = await programa(con, m);
  const ata = getAssociatedTokenAddressSync(m, dono.publicKey, false, prog);
  return enviar(con, new Transaction().add(createBurnCheckedInstruction(ata, m, dono.publicKey, BigInt(Math.round(qtd * 10 ** decimais)), decimais, [], prog)), [dono]);
}
export async function travarQuantidade(mint: string, priv: Uint8Array, r: Rede): Promise<string> {
  const con = conexao(r); const dono = Keypair.fromSeed(priv); const prog = await programa(con, new PublicKey(mint));
  return enviar(con, new Transaction().add(createSetAuthorityInstruction(new PublicKey(mint), dono.publicKey, AuthorityType.MintTokens, null, [], prog)), [dono]);
}
export async function criarMais(mint: string, decimais: number, qtd: number, priv: Uint8Array, r: Rede): Promise<string> {
  const con = conexao(r); const dono = Keypair.fromSeed(priv); const m = new PublicKey(mint); const prog = await programa(con, m);
  const ata = getAssociatedTokenAddressSync(m, dono.publicKey, false, prog);
  return enviar(con, new Transaction().add(createMintToInstruction(m, ata, dono.publicKey, BigInt(Math.round(qtd * 10 ** decimais)), [], prog)), [dono]);
}
// SOL de teste grátis (só devnet; o servidor da Solana limita os pedidos).
export async function solDeTeste(endereco: string): Promise<string> {
  const con = conexao('devnet');
  const sig = await con.requestAirdrop(new PublicKey(endereco), LAMPORTS_PER_SOL);
  await con.confirmTransaction(sig, 'confirmed');
  return sig;
}
export const saldoSolRede = async (endereco: string, r: Rede) => (await conexao(r).getBalance(new PublicKey(endereco))) / LAMPORTS_PER_SOL;
export const explorador = (tipo: 'tx' | 'token', id: string, r: Rede) => `https://solscan.io/${tipo}/${id}${r === 'devnet' ? '?cluster=devnet' : ''}`;

// JSON padrão de metadados (para hospedar e colocar o link em "uri")
export const jsonMetadados = (t: NovoToken) => JSON.stringify({ name: t.nome, symbol: t.simbolo, description: t.descricao || '', image: t.imagem || '' }, null, 2);

const CH = 'meus_tokens';
export const meusTokens = (): TokenCriado[] => { try { return JSON.parse(localStorage.getItem(CH) || '[]'); } catch { return []; } };
function salvarMeu(t: TokenCriado) { localStorage.setItem(CH, JSON.stringify([t, ...meusTokens().filter((x) => x.mint !== t.mint)])); }
