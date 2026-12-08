// Vyx Scalp: caça memecoins recém-lançadas e faz operações rápidas (entra, tira poucos dólares, sai).
// Três braços trabalham ao mesmo tempo:
//   1) Radar     — recebe cada moeda nova da pump.fun no segundo em que nasce (PumpPortal ao vivo) e as migrações;
//   2) Analista  — confere o projeto: redes sociais, site, criador (quantas moedas já lançou e como terminaram),
//                  contrato (RugCheck), concentração das carteiras, compras em bloco no nascimento, imitação de nome;
//   3) Operador  — acompanha cada negócio ao vivo, entra quando a compra está forte e sai rápido (alvo, stop, tempo,
//                  criador vendendo ou virada de pressão). Vários "estilos" rodam juntos em conta demo e o placar
//                  mostra qual está ganhando; o modo real usa o estilo escolhido, com limites de perda.
// Roda no app (enquanto aberto) e no servidor 24 h (servidor/scalp24h.mts) com o mesmo código.

export const WS = 'wss://pumpportal.fun/api/data';
// Todos os negócios da pump.fun ao vivo, de graça, direto da rede Solana (eventos do programa da pump.fun nos logs)
// a oficial é mais completa mas recusa navegador; a PublicNode aceita navegador (commitment confirmed)
export const RPC_WS: { url: string; nivel: 'processed' | 'confirmed' }[] = [{ url: 'wss://api.mainnet-beta.solana.com', nivel: 'processed' }, { url: 'wss://solana-rpc.publicnode.com', nivel: 'confirmed' }];
export const PROGRAMA_PUMP = '6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P';
const DISC_TRADE = 'bddb7fd34ee661ee', DISC_COMPLETO = '5f72619cd42e9808';
const B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
export function base58(b: Uint8Array): string {
  let n = 0n; for (const x of b) n = n * 256n + BigInt(x);
  let s = ''; while (n > 0n) { s = B58[Number(n % 58n)] + s; n /= 58n; }
  for (const x of b) { if (x !== 0) break; s = '1' + s; }
  return s;
}
const hex = (b: Uint8Array) => Array.from(b, (x) => x.toString(16).padStart(2, '0')).join('');
export interface EventoPump { tipo: 'negocio' | 'completo'; mint: string; sol: number; tokens: number; compra: boolean; carteira: string; vSol: number; vTok: number }
// decodifica uma linha "Program data: ..." do log
export function lerEventoPump(linha: string): EventoPump | null {
  if (!linha.startsWith('Program data: ')) return null;
  let b: Uint8Array;
  try { const bin = atob(linha.slice(14)); b = Uint8Array.from(bin, (c) => c.charCodeAt(0)); } catch { return null; }
  if (b.length < 113) { if (b.length >= 40 && hex(b.subarray(0, 8)) === DISC_COMPLETO) return { tipo: 'completo', mint: base58(b.subarray(40, 72)), sol: 0, tokens: 0, compra: false, carteira: base58(b.subarray(8, 40)), vSol: 0, vTok: 0 }; return null; }
  const d = hex(b.subarray(0, 8));
  if (d === DISC_COMPLETO) return { tipo: 'completo', mint: base58(b.subarray(40, 72)), sol: 0, tokens: 0, compra: false, carteira: base58(b.subarray(8, 40)), vSol: 0, vTok: 0 };
  if (d !== DISC_TRADE) return null;
  const v = new DataView(b.buffer, b.byteOffset, b.byteLength);
  const u64 = (o: number) => Number(v.getBigUint64(o, true));
  return { tipo: 'negocio', mint: base58(b.subarray(8, 40)), sol: u64(40) / 1e9, tokens: u64(48) / 1e6, compra: b[56] === 1, carteira: base58(b.subarray(57, 89)), vSol: u64(97) / 1e9, vTok: u64(105) / 1e6 };
}
const GATEWAY = 'https://pump.mypinata.cloud/ipfs/';

// ---------- custos reais por operação (ida OU volta) ----------
export const CUSTO = {
  curva: 0.0125,        // taxa da pump.fun na curva (~0,95% a 1,25% conforme a fase) — usamos a maior
  portal: 0.005,        // taxa do PumpPortal (API local) por operação
  prioridadeSol: 0.0003, // taxa de prioridade + rede por transação, em SOL
};

// ---------- matemática da curva (produto constante com reservas virtuais) ----------
export interface Curva { vSol: number; vTok: number }
export const precoSol = (c: Curva) => c.vSol / c.vTok; // SOL por moeda
export function simCompra(c: Curva, sol: number) {
  const liq = sol * (1 - CUSTO.curva - CUSTO.portal);
  const tokens = c.vTok - (c.vSol * c.vTok) / (c.vSol + liq);
  return { tokens, depois: { vSol: c.vSol + liq, vTok: c.vTok - tokens } };
}
export function simVenda(c: Curva, tokens: number) {
  const bruto = c.vSol - (c.vSol * c.vTok) / (c.vTok + tokens);
  return { sol: bruto * (1 - CUSTO.curva - CUSTO.portal), depois: { vSol: c.vSol - bruto, vTok: c.vTok + tokens } };
}

// curva da pump.fun reconstruída só pelo preço (k constante): serve para calcular o impacto real de comprar/vender
const K_CURVA = 30 * 1_073_000_000;
export const curvaDePreco = (p: number): Curva => ({ vSol: Math.sqrt(K_CURVA * p), vTok: Math.sqrt(K_CURVA / p) });

// ---------- tipos ----------
export interface Negocio { t: number; carteira: string; compra: boolean; sol: number; tokens: number }
export interface Amostra { t: number; preco: number; mcapSol: number; compras: number; vendas: number; volUsd: number }
export interface Projeto {
  twitter?: string; telegram?: string; site?: string; descricao?: string;
  membrosTelegram?: number | null; // undefined = não conferido (app); null = não é grupo
}
export interface Criador { lancadas: number; nas24h: number; melhorMcapUsd: number; mortas: number }
export interface Checagem { nome: string; ok: boolean | null; txt: string; peso: number }
export interface Moeda {
  mint: string; nome: string; simbolo: string; criador?: string; nasceu: number; uri?: string;
  dex: string; liqUsd: number; preco: number; mcapSol: number; picoMcapSol: number; curva?: Curva; curvaEm?: number;
  amostras: Amostra[]; negocios: Negocio[]; carteiras: Record<string, number>;
  devPct: number | null; devVendeu: boolean; blocoInicial: number | null; topo10: number | null;
  projeto?: Projeto; criadorInfo?: Criador; rug?: { nota: number; perigos: string[] };
  checagens: Checagem[]; nota: number; estado: 'nova' | 'aprovada' | 'reprovada' | 'morta';
  motivo?: string; fonte: string; analisada: number; rugEm: number; vistaDex: boolean; urlDex?: string;
}
export interface Estilo {
  id: string; nome: string; desc: string;
  janelaS: number;      // janela de força de compra (segundos)
  minCompras: number; minEntradaSol: number;
  subidaMin: number; subidaMax: number; // variação de preço na janela (fração)
  alvo: number; stop: number; tempoS: number; protege: number; // saída (protege: devolve no máximo isso do pico)
  notaMin: number; mcapMin: number; mcapMax: number; idadeMaxMin: number;
}
export const ESTILOS: Estilo[] = [
  { id: 'cauteloso', nome: 'Cauteloso', desc: 'só projeto bem avaliado; alvo +10%, stop −6%, até 2 min', janelaS: 40, minCompras: 8, minEntradaSol: 1.5, subidaMin: 0.04, subidaMax: 0.30, alvo: 0.10, stop: 0.06, tempoS: 120, protege: 0.05, notaMin: 70, mcapMin: 35, mcapMax: 350, idadeMaxMin: 90 },
  { id: 'rapido', nome: 'Rápido', desc: 'alvo +7%, stop −5%, até 60 s', janelaS: 30, minCompras: 6, minEntradaSol: 1, subidaMin: 0.03, subidaMax: 0.25, alvo: 0.07, stop: 0.05, tempoS: 60, protege: 0.04, notaMin: 60, mcapMin: 32, mcapMax: 300, idadeMaxMin: 60 },
  { id: 'momento', nome: 'Momento forte', desc: 'entra em disparada com muita gente; alvo +15%, stop −8%, até 3 min', janelaS: 40, minCompras: 15, minEntradaSol: 4, subidaMin: 0.08, subidaMax: 0.45, alvo: 0.15, stop: 0.08, tempoS: 180, protege: 0.07, notaMin: 55, mcapMin: 40, mcapMax: 450, idadeMaxMin: 120 },
];
export interface Posicao { mint: string; simbolo: string; estilo: string; t0: number; solIn: number; tokens: number; precoIn: number; picoRes: number; motivoIn: string; real?: boolean; assinaturas?: string[] }
export interface Fechada extends Posicao { t1: number; solOut: number; lucroSol: number; lucroUsd: number; motivo: string }
export interface Conta { estilo: string; inicialSol: number; saldoSol: number; abertas: Posicao[]; fechadas: Fechada[] }
export interface Config { tamanhoSol: number; maxAbertas: number; contaDemoSol: number; real: boolean; estiloReal: string; perdaMaxDiaSol: number; maxOpsHora: number }
export const CONFIG_PADRAO: Config = { tamanhoSol: 0.1, maxAbertas: 3, contaDemoSol: 2, real: false, estiloReal: 'cauteloso', perdaMaxDiaSol: 0.3, maxOpsHora: 20 };

// ---------- análise do projeto ----------
const FAMOSAS = ['SOL', 'BTC', 'ETH', 'USDC', 'USDT', 'BONK', 'WIF', 'POPCAT', 'TRUMP', 'MELANIA', 'PENGU', 'FARTCOIN', 'PEPE', 'DOGE', 'SHIB', 'JUP', 'RAY', 'PNUT', 'GOAT', 'MOODENG', 'AI16Z', 'GIGA', 'MEW', 'BOME', 'SPX', 'USELESS'];
const lim = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x));
export const linkIpfs = (u?: string) => {
  if (!u) return '';
  const m = u.match(/(?:ipfs:\/\/|\/ipfs\/)([A-Za-z0-9]+)/);
  return m ? GATEWAY + m[1] : u;
};
function normalizarX(u?: string) {
  if (!u) return '';
  const m = u.match(/(?:x|twitter)\.com\/([^/?#]+)(\/status\/\d+|\/i\/communities\/\d+)?/i);
  if (!m) return u.toLowerCase();
  return (m[2] ? m[1] + m[2] : m[1]).toLowerCase();
}

export async function lerProjeto(uri: string | undefined, f: typeof fetch = fetch): Promise<Projeto> {
  const u = linkIpfs(uri);
  if (!u) return {};
  const r = await f(u, { signal: AbortSignal.timeout(8000) });
  if (!r.ok) throw new Error('metadados ' + r.status);
  const d = await r.json();
  return { twitter: d.twitter || d.extensions?.twitter, telegram: d.telegram || d.extensions?.telegram, site: d.website || d.extensions?.website, descricao: (d.description || '').slice(0, 280) };
}

// Telegram: só no servidor (o navegador não deixa ler a página do t.me)
export async function membrosTelegram(link: string, f: typeof fetch = fetch): Promise<number | null> {
  const m = link.match(/t\.me\/(?:joinchat\/)?([A-Za-z0-9_+-]+)/);
  if (!m) return null;
  const html = await (await f('https://t.me/' + m[1], { signal: AbortSignal.timeout(8000) })).text();
  const x = html.match(/tgme_page_extra">\s*([\d\s,.]+)\s*(members|subscribers|membros)/i);
  return x ? +x[1].replace(/[^\d]/g, '') : null;
}

export interface Rug { criador: Criador; criadorEnd?: string; nota: number; perigos: string[]; devSaldoPct: number | null; topo10: number | null }
export async function rugcheck(mint: string, f: typeof fetch = fetch): Promise<Rug | null> {
  const r = await f(`https://api.rugcheck.xyz/v1/tokens/${mint}/report`, { signal: AbortSignal.timeout(9000) });
  if (!r.ok) return null;
  const d = await r.json();
  const ct = ((d.creatorTokens || []) as { mint: string; marketCap: number; createdAt: string }[]).filter((x) => x.mint !== mint);
  const dia = Date.now() - 86400000;
  const supply = +d.token?.supply / 10 ** (+d.token?.decimals || 6) || 1e9;
  // maiores carteiras sem contar a curva/pool (a maior conta de longe enquanto está na curva)
  const tops = ((d.topHolders || []) as { pct: number; owner: string }[]).map((h) => h.pct).sort((a, b) => b - a);
  if (tops[0] > 40) tops.shift();
  const nomes: Record<string, string> = { 'Freeze Authority still enabled': 'dono pode congelar moedas', 'Mint Authority still enabled': 'dono pode criar moedas infinitas', 'Copycat token': 'imitação de outra moeda', 'Single holder ownership': 'uma carteira tem muito', 'High holder concentration': 'moeda concentrada', 'Top 10 holders high ownership': '10 maiores têm muito', 'Large Amount of LP Unlocked': 'liquidez destravada' };
  return {
    criador: { lancadas: ct.length, nas24h: ct.filter((x) => Date.parse(x.createdAt) > dia).length, melhorMcapUsd: Math.max(0, ...ct.map((x) => x.marketCap || 0)), mortas: ct.filter((x) => (x.marketCap || 0) < 8000).length },
    criadorEnd: d.creator,
    nota: +d.score_normalised || 0,
    perigos: ((d.risks || []) as { name: string; level: string }[]).filter((x) => x.level === 'danger').map((x) => nomes[x.name] || x.name)
      .concat(d.graphInsidersDetected ? [`${d.graphInsidersDetected} carteiras ligadas ao criador`] : []).concat(d.rugged ? ['JÁ DEU GOLPE'] : []),
    devSaldoPct: d.creatorBalance != null ? (+d.creatorBalance / supply) : null,
    topo10: tops.length ? tops.slice(0, 10).reduce((a, b) => a + b, 0) / 100 : null,
  };
}

// nota do projeto de 0 a 100 + lista do que passou e do que falhou
export function avaliar(m: Moeda, vistosX: Map<string, number>, solUsd: number): { nota: number; checagens: Checagem[] } {
  const c: Checagem[] = [];
  const p = m.projeto || {};
  const add = (nome: string, ok: boolean | null, txt: string, peso: number) => c.push({ nome, ok, txt, peso });
  const x = normalizarX(p.twitter);
  add('X / Twitter', !!x && !x.includes('/status/'), !x ? 'sem perfil no X' : x.includes('/status/') ? 'link é só um post de outra pessoa (narrativa emprestada)' : x.includes('communities') ? 'comunidade no X' : '@' + x, 12);
  const usoX = x ? (vistosX.get(x) || 0) : 0;
  if (x) add('X exclusivo', usoX <= 1, usoX > 1 ? `o mesmo X aparece em ${usoX} moedas recentes (fábrica de moedas)` : 'X não se repete em outras moedas', 10);
  add('Telegram', p.telegram ? (p.membrosTelegram === undefined ? true : (p.membrosTelegram || 0) >= 30) : false,
    !p.telegram ? 'sem grupo no Telegram' : p.membrosTelegram === undefined ? 'tem grupo (membros conferidos só no servidor)' : p.membrosTelegram === null ? 'link do Telegram não é grupo' : `${p.membrosTelegram} membros no grupo`, 8);
  const siteFraco = !p.site || /pump\.fun|x\.com|twitter\.com|t\.me|dexscreener/.test(p.site);
  add('Site', !siteFraco, siteFraco ? (p.site ? 'site é só link de rede/plataforma' : 'sem site') : p.site!.replace(/^https?:\/\//, '').slice(0, 40), 6);
  add('Descrição', (p.descricao || '').length >= 20, (p.descricao || '').length >= 20 ? 'tem descrição do projeto' : 'sem descrição', 3);
  const chaveNome = 'nome:' + m.simbolo.toUpperCase().replace(/[^A-Z0-9]/g, '');
  const usoNome = vistosX.get(chaveNome) || 0;
  add('Nome original', usoNome <= 2, usoNome > 2 ? `${usoNome} moedas com o mesmo nome nas últimas horas (enxame de cópias)` : 'nome não repetido', 8);
  const imita = FAMOSAS.includes(m.simbolo.toUpperCase().replace(/^\$/, ''));
  add('Nome próprio', !imita, imita ? `usa o símbolo de ${m.simbolo.toUpperCase()}, moeda famosa (imitação)` : 'não imita moeda famosa', 10);
  const cr = m.criadorInfo;
  if (cr) {
    const serial = cr.nas24h >= 3 || (cr.lancadas >= 5 && cr.mortas / Math.max(1, cr.lancadas) > 0.8);
    add('Criador', !serial, cr.lancadas === 0 ? 'primeira moeda deste criador' : `${cr.lancadas} moedas antes (${cr.nas24h} em 24 h, ${cr.mortas} morreram; a melhor chegou a US$ ${Math.round(cr.melhorMcapUsd).toLocaleString('pt-BR')})`, 15);
  } else add('Criador', null, 'histórico ainda não lido', 0);
  if (m.devPct != null) add('Compra do criador', m.devPct <= 0.08, `criador comprou ${(m.devPct * 100).toFixed(1)}% no nascimento${m.devPct > 0.08 ? ' (pode despejar)' : ''}`, 8);
  add('Criador segurando', !m.devVendeu, m.devVendeu ? 'CRIADOR JÁ VENDEU' : 'criador não vendeu', 15);
  if (m.topo10 != null) add('Concentração', m.topo10 <= 0.30, `10 maiores carteiras têm ${(m.topo10 * 100).toFixed(0)}%`, 10);
  if (m.blocoInicial != null) add('Robôs no nascimento', m.blocoInicial <= 4, m.blocoInicial > 4 ? `${m.blocoInicial} compras no 1º segundo (robôs/bundle do criador)` : `${m.blocoInicial} compras no 1º segundo`, 8);
  if (m.rug) add('Contrato (RugCheck)', m.rug.perigos.length === 0, m.rug.perigos.length ? m.rug.perigos.slice(0, 2).join(', ') : 'nenhum perigo no contrato', 10);
  const u = m.amostras[m.amostras.length - 1];
  const gente = Object.keys(m.carteiras).length || (u ? u.compras : 0);
  add('Gente comprando', gente >= 15, `${gente} compras · valor de mercado US$ ${Math.round(m.mcapSol * solUsd).toLocaleString('pt-BR')}`, 6);
  const pesoTot = c.reduce((s, z) => s + (z.ok === null ? 0 : z.peso), 0);
  const pontos = c.reduce((s, z) => s + (z.ok ? z.peso : 0), 0);
  let nota = pesoTot ? Math.round((pontos / pesoTot) * 100) : 0;
  if (m.devVendeu || (m.rug && m.rug.perigos.some((z) => /GOLPE|congelar|infinitas/i.test(z)))) nota = Math.min(nota, 20);
  if (cr && cr.nas24h >= 5) nota = Math.min(nota, 30);
  if (imita) nota = Math.min(nota, 40);
  if (usoNome > 2) nota = Math.min(nota, 45);
  return { nota: lim(nota, 0, 100), checagens: c };
}

// ---------- força de compra numa janela (negócios ao vivo, ou amostras da DexScreener) ----------
export function forca(m: Moeda, janelaS: number, solUsd: number, agora = Date.now()) {
  const ini = agora - janelaS * 1000;
  const a = m.amostras;
  const antes = [...a].reverse().find((x) => x.t <= ini) || a[0];
  const u = a[a.length - 1];
  const subida = antes && u ? u.preco / antes.preco - 1 : 0;
  if (m.negocios.length) {
    const l = m.negocios.filter((n) => n.t >= ini);
    const compras = l.filter((n) => n.compra);
    return { compras: compras.length, vendas: l.length - compras.length, compradores: new Set(compras.map((n) => n.carteira)).size, entradaSol: compras.reduce((s, n) => s + n.sol, 0) - l.filter((n) => !n.compra).reduce((s, n) => s + n.sol, 0), subida };
  }
  if (!antes || !u || u === antes) return { compras: 0, vendas: 0, compradores: 0, entradaSol: 0, subida: 0 };
  const dc = Math.max(0, u.compras - antes.compras), dv = Math.max(0, u.vendas - antes.vendas);
  const volSol = Math.max(0, u.volUsd - antes.volUsd) / Math.max(1, solUsd);
  return { compras: dc, vendas: dv, compradores: dc, entradaSol: dc + dv ? volSol * (dc - dv) / (dc + dv) : 0, subida };
}

export function deveEntrar(m: Moeda, e: Estilo, solUsd: number, agora = Date.now()): string | null {
  if (m.estado !== 'aprovada' || m.devVendeu || m.nota < e.notaMin) return null;
  if (m.mcapSol < e.mcapMin || m.mcapSol > e.mcapMax) return null;
  if ((agora - m.nasceu) / 60000 > e.idadeMaxMin) return null;
  if (m.amostras.length < 3) return null;
  const f = forca(m, e.janelaS, solUsd, agora);
  if (f.compras < e.minCompras || f.entradaSol < e.minEntradaSol) return null;
  if (f.subida < e.subidaMin || f.subida > e.subidaMax) return null;
  if (f.vendas > f.compras * 0.6) return null;
  return `${f.compras} compras x ${f.vendas} vendas em ${e.janelaS}s, +${f.entradaSol.toFixed(1)} SOL entrando, preço +${(f.subida * 100).toFixed(0)}%`;
}

// quanto SOL entra no bolso vendendo agora (curva da pump.fun exata; fora dela, impacto pela liquidez)
export function valorVenda(m: Moeda, tokens: number, solUsd: number): number {
  if (m.dex === 'pumpfun') return simVenda(m.curva || curvaDePreco(m.preco), tokens).sol - CUSTO.prioridadeSol;
  const bruto = tokens * m.preco;
  const impacto = Math.min(0.5, (bruto * solUsd) / Math.max(1, m.liqUsd / 2));
  return bruto * (1 - impacto - 0.003 - CUSTO.portal) - CUSTO.prioridadeSol;
}
export function tokensCompra(m: Moeda, sol: number, solUsd: number): number {
  const s = sol - CUSTO.prioridadeSol;
  if (m.dex === 'pumpfun') return simCompra(m.curva || curvaDePreco(m.preco), s).tokens;
  const impacto = Math.min(0.5, (s * solUsd) / Math.max(1, m.liqUsd / 2));
  return (s * (1 - impacto - 0.003 - CUSTO.portal)) / m.preco;
}

export function deveSair(p: Posicao, m: Moeda, e: Estilo, solUsd: number, agora = Date.now()): string | null {
  const res = valorVenda(m, p.tokens, solUsd) / p.solIn - 1;
  p.picoRes = Math.max(p.picoRes, res);
  if (m.devVendeu) return 'criador vendeu';
  if (res >= e.alvo) return 'alvo';
  if (res <= -e.stop) return 'stop';
  if (p.picoRes >= e.alvo * 0.6 && res <= p.picoRes - e.protege) return 'protegeu o lucro';
  if ((agora - p.t0) / 1000 >= e.tempoS) return 'tempo';
  const f = forca(m, 15, solUsd, agora);
  if (f.vendas >= 4 && f.vendas > f.compras * 2 && res > 0.01) return 'virou a pressão';
  return null;
}
