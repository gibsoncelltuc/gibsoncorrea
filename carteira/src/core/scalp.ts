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
  precoBase?: number; alto?: number; altoT?: number; // primeiro preço visto e topo recente (para comprar o recuo)
  temp?: Temperatura; veto?: string;                 // temperatura do mercado da moeda e onde o funil barrou por último
  radar?: Radar;                                     // está no radar diário de moedas em alta (estilo Hype)
}
// leitura de hype de uma moeda já migrada (DexScreener/GeckoTerminal), renovada a cada leitura
export interface Radar { temp: Temperatura; desde: number; vol1h: number; txns1h: number; var1h: number; var5m: number; compras5m: number; vendas5m: number }
export type Temperatura = 'frio' | 'morno' | 'quente';
export interface Estilo {
  id: string; nome: string; desc: string;
  tipo: 'recuo' | 'cedo' | 'momento' | 'hype' | 'graduacao';
  ignoraDev?: boolean;                   // não sai só porque o criador vendeu (sai pelo stop/alvo/tempo); continua vetando a ENTRADA
  trailAtiva?: number; trail?: number;   // stop móvel: depois de +trailAtiva, sai se devolver `trail` do pico (também vale para o resto da parcial)
  idadeMinS?: number;                    // idade mínima em segundos (graduação: só moeda que já andou)
  queda?: number; alta?: number; altaMax?: number; // recuo: caiu `queda` do topo recente depois de subir entre `alta` e `altaMax` desde o primeiro preço
  compradores?: number; idadeMaxS?: number; // gente diferente que comprou; cedo: idade máxima em segundos
  janelaS: number;      // janela de força de compra (segundos)
  minCompras: number; minEntradaSol: number;
  subidaMin: number; subidaMax: number; // variação de preço na janela (fração)
  alvo: number; stop: number; tempoS: number; protege: number; // saída (protege: devolve no máximo isso do pico; 0 = desligado)
  notaMin: number; mcapMin: number; mcapMax: number; idadeMaxMin: number;
  tempMin: Temperatura; // só opera moeda com pelo menos essa temperatura
  propCompras?: number; devMax?: number; fluxoMin?: number; baleiaMax?: number; // fluxo líquido mínimo em 20 s (SOL); maior compra até essa fração do volume comprado
  parcial?: boolean; fracBanca?: number; perdaDiaFrac?: number; // vende metade no alvo e deixa o resto correr; tamanho = fração da banca; para no dia se perder essa fração
  // filtros extras: compras ≥ fração dos negócios dos últimos 20 s; criador com no máximo essa fração das moedas
}
// Regras escolhidas no teste com 505 mil negócios reais (RELATORIO_SCALP_TESTE.md): só as que deram lucro no treino E na validação.
// "Momento" (comprar o que está subindo) perdeu em 89% das regras e fica só como conta de comparação.
export const ESTILOS: Estilo[] = [
  { id: 'recuo', nome: 'Recuo rápido', desc: 'compra a queda de 20% depois de alta de 30% a 100%, em projeto aprovado; alvo +10%, stop −20%, até 3 min', tipo: 'recuo', queda: 0.2, alta: 0.3, altaMax: 1, compradores: 10, janelaS: 30, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, alvo: 0.10, stop: 0.20, tempoS: 180, protege: 0, notaMin: 55, mcapMin: 25, mcapMax: 400, idadeMaxMin: 120, tempMin: 'frio' },
  { id: 'recuolongo', nome: 'Recuo longo', desc: 'mesma entrada do recuo, deixa correr; alvo +40%, stop −20%, até 3 min (instável nos testes)', tipo: 'recuo', queda: 0.2, alta: 0.3, altaMax: 1, compradores: 10, janelaS: 30, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, alvo: 0.40, stop: 0.20, tempoS: 180, protege: 0, notaMin: 55, mcapMin: 25, mcapMax: 400, idadeMaxMin: 120, tempMin: 'frio' },
  { id: 'cedo', nome: 'Nascimento', desc: 'entra no primeiro minuto e meio de projeto aprovado com 8+ compradores; alvo +5%, stop −20%, até 20 s', tipo: 'cedo', compradores: 8, idadeMaxS: 90, janelaS: 30, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, alvo: 0.05, stop: 0.20, tempoS: 20, protege: 0, notaMin: 55, mcapMin: 25, mcapMax: 400, idadeMaxMin: 2, tempMin: 'frio' },
  { id: 'cedo2', nome: 'Nascimento evoluído', desc: 'primeiros 30 s, 5+ compradores, entrada líquida de 2+ SOL em 20 s, nenhuma compra maior que 30% do volume; vende metade a +8% e deixa o resto correr com stop no zero (até 3 min); stop −30%; 5% da banca por operação, para no dia se perder 15%. Na gravação: lucro em 3 de 4 pedaços, 31% de acerto, ganho médio +77%, perda média −14%', tipo: 'cedo', compradores: 5, idadeMaxS: 30, janelaS: 20, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, alvo: 0.08, stop: 0.30, tempoS: 60, protege: 0, notaMin: 55, mcapMin: 25, mcapMax: 400, idadeMaxMin: 2, tempMin: 'frio', fluxoMin: 2, baleiaMax: 0.3, parcial: true, fracBanca: 0.05, perdaDiaFrac: 0.15 },
  { id: 'hype', nome: 'Hype (radar diário)', desc: 'só moedas quentes ou mornas do radar diário, já na DEX com liquidez: compra o recuo de 6% a 14% do topo dos últimos 15 min quando as compras voltam a vencer as vendas; alvo +6%, stop −7%, até 15 min', tipo: 'hype', queda: 0.06, janelaS: 900, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, alvo: 0.06, stop: 0.07, tempoS: 900, protege: 0, notaMin: 0, mcapMin: 0, mcapMax: Infinity, idadeMaxMin: Infinity, tempMin: 'morno' },
  { id: 'momento', nome: 'Momento (comparação)', desc: 'compra o que está disparando; perdeu nos testes, fica só para comparar', tipo: 'momento', janelaS: 40, minCompras: 15, minEntradaSol: 4, subidaMin: 0.08, subidaMax: 0.45, alvo: 0.15, stop: 0.08, tempoS: 180, protege: 0.07, notaMin: 55, mcapMin: 40, mcapMax: 450, idadeMaxMin: 120, tempMin: 'morno' },
];
export interface Posicao { mint: string; simbolo: string; estilo: string; t0: number; solIn: number; tokens: number; tokens0?: number; recebido?: number; metade?: boolean; precoIn: number; picoRes: number; motivoIn: string; real?: boolean; assinaturas?: string[] }
export interface Fechada extends Posicao { t1: number; solOut: number; lucroSol: number; lucroUsd: number; motivo: string }
export interface Conta { estilo: string; inicialSol: number; saldoSol: number; abertas: Posicao[]; fechadas: Fechada[] }
export interface Config { tamanhoSol: number; maxAbertas: number; contaDemoSol: number; real: boolean; estiloReal: string; perdaMaxDiaSol: number; maxOpsHora: number }
export const CONFIG_PADRAO: Config = { tamanhoSol: 0.1, maxAbertas: 3, contaDemoSol: 2, real: false, estiloReal: 'recuo', perdaMaxDiaSol: 0.3, maxOpsHora: 20 };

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
  // nos 505 mil negócios gravados, 86% das moedas não tinham rede social nenhuma e isso não mudou o resultado de operações de segundos:
  // não barra o scalp, mas fica avisado que não é projeto para segurar
  if (m.projeto && !p.twitter && !p.telegram && !p.site) add('Solidez', null, 'sem nenhuma rede social: serve só para operação de segundos, não para segurar', 0);
  else if (m.projeto && p.twitter && p.telegram && p.site) add('Solidez', null, 'tem X, Telegram e site: confira os links antes de segurar por mais tempo', 0);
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

// ---------- registro de cada negócio (o MESMO código no app, no servidor e no teste com gravação) ----------
export function aplicarNegocio(m: Moeda, t: number, carteira: string, compra: boolean, sol: number, tokens: number, vSol: number, vTok: number, solUsd: number) {
  m.negocios.push({ t, carteira, compra, sol, tokens });
  if (m.negocios.length > 600) m.negocios.splice(0, 100);
  m.carteiras[carteira] = Math.max(0, (m.carteiras[carteira] || 0) + (compra ? tokens : -tokens));
  if (!compra && carteira === m.criador) m.devVendeu = true;
  if (vSol && vTok) { m.curva = { vSol, vTok }; m.curvaEm = t; m.preco = vSol / vTok; m.mcapSol = m.preco * 1e9; if (!m.dex) m.dex = 'pumpfun'; }
  m.picoMcapSol = Math.max(m.picoMcapSol, m.mcapSol);
  if (m.preco) {
    if (!m.precoBase) m.precoBase = m.preco;
    if (!m.alto || m.preco > m.alto || t - (m.altoT || 0) > 120000) { m.alto = m.preco; m.altoT = t; }
  }
  const u = m.amostras[m.amostras.length - 1];
  m.amostras.push({ t, preco: m.preco, mcapSol: m.mcapSol, compras: (u?.compras || 0) + (compra ? 1 : 0), vendas: (u?.vendas || 0) + (compra ? 0 : 1), volUsd: (u?.volUsd || 0) + sol * solUsd });
  if (m.amostras.length > 600) m.amostras.splice(0, 150);
}

// ---------- leitura de fluxo: o que dá para medir numa curva da pump.fun (não existe livro de ofertas) ----------
export interface Fluxo { negocios: number; volSol: number; compradores: number; ofi: number; aceleracao: number; volatilidade: number; temp: Temperatura }
const ORDEM_TEMP: Temperatura[] = ['frio', 'morno', 'quente'];
export function fluxo(m: Moeda, agora = Date.now()): Fluxo {
  const l = m.negocios.filter((n) => n.t >= agora - 60000);
  let c = 0, v = 0, rec = 0, ant = 0;
  const gente = new Set<string>();
  for (const n of l) { if (n.compra) { c += n.sol; gente.add(n.carteira); } else v += n.sol; if (n.t >= agora - 15000) rec += n.sol; else if (n.t >= agora - 30000) ant += n.sol; }
  const a = m.amostras.filter((x) => x.t >= agora - 60000);
  let soma = 0;
  for (let i = 1; i < a.length; i++) soma += Math.abs(a[i].preco / a[i - 1].preco - 1);
  const volSol = c + v;
  const temp: Temperatura = volSol >= 15 && l.length >= 25 ? 'quente' : volSol >= 3 && l.length >= 8 ? 'morno' : 'frio';
  return { negocios: l.length, volSol, compradores: gente.size, ofi: volSol ? (c - v) / volSol : 0, aceleracao: ant ? rec / ant : rec ? 9 : 0, volatilidade: a.length > 1 ? soma / (a.length - 1) : 0, temp };
}
// custo de ida e volta para um tamanho (taxas + impacto na curva + prioridade), em fração do valor
export function custoIdaVolta(m: Moeda, sol: number, solUsd: number): number {
  const tk = tokensCompra(m, sol, solUsd);
  return tk > 0 ? 1 - valorVenda(m, tk, solUsd) / sol : 1;
}

// ---------- funil de decisão: cada etapa pode barrar a operação ----------
export interface Decisao { ok: boolean; etapa: string; motivo: string }
const nao = (etapa: string, motivo: string): Decisao => ({ ok: false, etapa, motivo });
export function decidir(m: Moeda, e: Estilo, solUsd: number, agora = Date.now(), tamanhoSol = 0.1): Decisao {
  if (e.tipo === 'hype') return decidirHype(m, e, solUsd, agora, tamanhoSol);
  // 1) dados: só decide com preço ao vivo da rede
  if (!m.curvaEm || agora - m.curvaEm > 20000) return nao('dados', 'preço parado há mais de 20 s');
  // 2) integridade: tique anormal (um negócio só moveu o preço demais)
  const a = m.amostras, u = a[a.length - 1], pen = a[a.length - 2];
  if (!u || a.length < 3) return nao('integridade', 'poucos dados');
  if (pen && Math.abs(u.preco / pen.preco - 1) > 0.5) return nao('integridade', 'salto anormal de preço');
  // 3) projeto: o analista tem poder de veto
  if (m.estado !== 'aprovada') return nao('projeto', m.estado === 'nova' ? 'ainda em análise' : 'reprovado pelo analista');
  if (m.devVendeu) return nao('projeto', 'criador vendeu');
  if (m.nota < e.notaMin) return nao('projeto', `nota ${m.nota} abaixo de ${e.notaMin}`);
  // 4) regime: valor de mercado, idade e temperatura
  if (m.mcapSol < e.mcapMin || m.mcapSol > e.mcapMax) return nao('regime', 'fora da faixa de valor');
  if (m.nasceu && (agora - m.nasceu) / 60000 > e.idadeMaxMin) return nao('regime', 'moeda velha demais para este estilo');
  const fx = fluxo(m, agora);
  m.temp = fx.temp;
  if (ORDEM_TEMP.indexOf(fx.temp) < ORDEM_TEMP.indexOf(e.tempMin)) return nao('regime', `mercado ${fx.temp}`);
  // 5) sinal
  const gente = Object.keys(m.carteiras).length;
  let motivo = '';
  if (e.tipo === 'recuo') {
    if (!m.alto || !m.precoBase) return nao('sinal', 'sem topo');
    const subiu = m.alto / m.precoBase - 1, caiu = 1 - m.preco / m.alto;
    if (subiu < e.alta!) return nao('sinal', `só subiu ${(subiu * 100).toFixed(0)}%`);
    // nos dados gravados, comprar a queda de moeda que já mais que dobrou perdeu nas duas metades; até +100% ganhou nas duas
    if (e.altaMax && subiu > e.altaMax) return nao('sinal', `já subiu ${(subiu * 100).toFixed(0)}%: queda de moeda que mais que dobrou costuma continuar`);
    if (caiu < e.queda! || caiu > e.queda! + 0.1) return nao('sinal', `recuo de ${(caiu * 100).toFixed(0)}% (quer ${(e.queda! * 100).toFixed(0)}-${((e.queda! + 0.1) * 100).toFixed(0)}%)`);
    if (gente < e.compradores!) return nao('sinal', 'pouca gente');
    motivo = `recuou ${(caiu * 100).toFixed(0)}% depois de subir ${(subiu * 100).toFixed(0)}%, ${gente} carteiras, mercado ${fx.temp}`;
  } else if (e.tipo === 'cedo') {
    if (!m.nasceu || m.fonte !== 'pump.fun ao vivo') return nao('sinal', 'não vi nascer');
    if ((agora - m.nasceu) / 1000 > e.idadeMaxS!) return nao('sinal', 'passou da hora');
    if (gente < e.compradores!) return nao('sinal', 'pouca gente');
    if (e.devMax != null && (m.devPct == null || m.devPct > e.devMax)) return nao('sinal', 'criador com moedas demais');
    if (e.fluxoMin != null) { const fl = m.negocios.filter((n) => n.t >= agora - 20000).reduce((a, n) => a + (n.compra ? n.sol : -n.sol), 0); if (fl < e.fluxoMin) return nao('sinal', `entrada líquida de ${fl.toFixed(1)} SOL em 20 s (quer ${e.fluxoMin})`); }
    if (e.baleiaMax) { const cs = m.negocios.filter((n) => n.compra); const vol = cs.reduce((a, n) => a + n.sol, 0), maior = Math.max(0, ...cs.map((n) => n.sol)); if (maior > vol * e.baleiaMax) return nao('sinal', `uma compra é ${Math.round(maior / vol * 100)}% do volume (baleia)`); }
    if (e.propCompras) { const l = m.negocios.filter((n) => n.t >= agora - 20000); const c = l.filter((n) => n.compra).length; if (!l.length || c / l.length < e.propCompras) return nao('sinal', `compras só ${l.length ? Math.round(c / l.length * 100) : 0}% dos negócios em 20 s`); }
    motivo = `${Math.round((agora - m.nasceu) / 1000)} s de vida, ${gente} carteiras, mercado ${fx.temp}`;
  } else if (e.tipo === 'graduacao') {
    // "completion rider": moeda ainda na curva, já perto de se formar (mcap alto), com dinheiro entrando agora
    if (m.dex !== 'pumpfun' || !m.curva) return nao('sinal', 'fora da curva');
    if (e.idadeMinS && m.nasceu && (agora - m.nasceu) / 1000 < e.idadeMinS) return nao('sinal', 'nova demais');
    const fl = m.negocios.filter((n) => n.t >= agora - 30000).reduce((a, n) => a + (n.compra ? n.sol : -n.sol), 0);
    if (fl < (e.fluxoMin ?? 1)) return nao('sinal', `entrada líquida de ${fl.toFixed(1)} SOL em 30 s`);
    if (gente < (e.compradores ?? 0)) return nao('sinal', 'pouca gente');
    const pen2 = a[a.length - 2];
    if (pen2 && u.preco < pen2.preco) return nao('sinal', 'caindo neste negócio');
    motivo = `curva em ${Math.round(m.mcapSol)} SOL de valor (perto de se formar), +${fl.toFixed(1)} SOL em 30 s, ${gente} carteiras`;
  } else {
    const f = forca(m, e.janelaS, solUsd, agora);
    if (f.compras < e.minCompras || f.entradaSol < e.minEntradaSol) return nao('sinal', 'pouca força de compra');
    if (f.subida < e.subidaMin || f.subida > e.subidaMax) return nao('sinal', 'subida fora da faixa');
    if (f.vendas > f.compras * 0.6) return nao('sinal', 'muita venda');
    motivo = `${f.compras} compras x ${f.vendas} vendas em ${e.janelaS}s, +${f.entradaSol.toFixed(1)} SOL entrando, preço +${(f.subida * 100).toFixed(0)}%`;
  }
  // 6) custo: se taxas + impacto + prioridade comem demais, não sai ordem (tamanho pequeno demais cai aqui)
  const custo = custoIdaVolta(m, tamanhoSol, solUsd);
  if (custo > 0.08) return nao('custo', `ida e volta custa ${(custo * 100).toFixed(1)}%`);
  return { ok: true, etapa: 'ok', motivo: `${motivo}, custo ${(custo * 100).toFixed(1)}%` };
}
// estilo Hype: moeda grande e já migrada; preço vem da DexScreener a cada 4 s (não há curva da pump.fun)
function decidirHype(m: Moeda, e: Estilo, solUsd: number, agora: number, tamanhoSol: number): Decisao {
  const a = m.amostras, u = a[a.length - 1], pen = a[a.length - 2];
  if (!u || agora - u.t > 25000) return nao('dados', 'preço parado há mais de 25 s');
  if (a.length < 6) return nao('integridade', 'poucos dados');
  if (pen && Math.abs(u.preco / pen.preco - 1) > 0.25) return nao('integridade', 'salto anormal de preço');
  const r = m.radar;
  if (!r) return nao('projeto', 'fora do radar diário');
  if (m.devVendeu) return nao('projeto', 'criador vendeu');
  if (m.rug?.perigos.some((x) => /golpe|congelar|infinitas/i.test(x))) return nao('projeto', 'RugCheck: ' + m.rug.perigos[0]);
  if (m.liqUsd < 30000) return nao('regime', 'liquidez abaixo de US$ 30 mil');
  m.temp = r.temp;
  if (ORDEM_TEMP.indexOf(r.temp) < ORDEM_TEMP.indexOf(e.tempMin)) return nao('regime', `mercado ${r.temp}`);
  const janela = a.filter((x) => x.t >= agora - e.janelaS * 1000);
  if (janela.length < 6 || agora - janela[0].t < 300000) return nao('sinal', 'menos de 5 min de preço vigiado');
  const topo = Math.max(...janela.map((x) => x.preco));
  const caiu = 1 - u.preco / topo;
  if (caiu < e.queda! || caiu > e.queda! + 0.08) return nao('sinal', `recuo de ${(caiu * 100).toFixed(0)}% do topo de 15 min (quer ${(e.queda! * 100).toFixed(0)}-${((e.queda! + 0.08) * 100).toFixed(0)}%)`);
  if (r.var1h < -25) return nao('sinal', `caindo ${r.var1h.toFixed(0)}% na hora: tendência de queda`);
  if (r.compras5m <= r.vendas5m) return nao('sinal', `vendas vencendo nos últimos 5 min (${r.compras5m} x ${r.vendas5m})`);
  if (pen && u.preco < pen.preco) return nao('sinal', 'ainda caindo nesta leitura');
  const custo = custoIdaVolta(m, tamanhoSol, solUsd);
  if (custo > 0.03) return nao('custo', `ida e volta custa ${(custo * 100).toFixed(1)}%`);
  return { ok: true, etapa: 'ok', motivo: `radar ${r.temp}: recuou ${(caiu * 100).toFixed(0)}% do topo de 15 min, compras voltaram (${r.compras5m} x ${r.vendas5m} em 5 min), custo ${(custo * 100).toFixed(1)}%` };
}
export function deveEntrar(m: Moeda, e: Estilo, solUsd: number, agora = Date.now(), tamanhoSol = 0.1): string | null {
  const d = decidir(m, e, solUsd, agora, tamanhoSol);
  return d.ok ? d.motivo : null;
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
  if (e.parcial) { // vende metade no alvo; o resto corre com stop no zero e 3× o tempo
    const cheio = valorVenda(m, p.tokens0 || p.tokens, solUsd) / p.solIn - 1;
    p.picoRes = Math.max(p.picoRes, cheio);
    if (m.devVendeu && !e.ignoraDev) return 'criador vendeu';
    if (!p.metade) { if (cheio >= e.alvo) return 'parcial'; if (cheio <= -e.stop) return 'stop'; if ((agora - p.t0) / 1000 >= e.tempoS) return 'tempo'; return null; }
    if (cheio <= 0.005) return 'stop no zero';
    if (e.trail && p.picoRes >= (e.trailAtiva ?? 0) && cheio <= p.picoRes - e.trail) return 'stop móvel';
    if ((agora - p.t0) / 1000 >= e.tempoS * 3) return 'tempo';
    return null;
  }
  const res = valorVenda(m, p.tokens, solUsd) / p.solIn - 1;
  p.picoRes = Math.max(p.picoRes, res);
  if (m.devVendeu && !e.ignoraDev) return 'criador vendeu';
  if (res >= e.alvo) return 'alvo';
  if (res <= -e.stop) return 'stop';
  if (e.trail && p.picoRes >= (e.trailAtiva ?? 0) && res <= p.picoRes - e.trail) return 'stop móvel';
  if (e.protege && p.picoRes >= e.alvo * 0.6 && res <= p.picoRes - e.protege) return 'protegeu o lucro';
  if ((agora - p.t0) / 1000 >= e.tempoS) return 'tempo';
  if (e.tipo === 'momento') {
    const f = forca(m, 15, solUsd, agora);
    if (f.vendas >= 4 && f.vendas > f.compras * 2 && res > 0.01) return 'virou a pressão';
  }
  return null;
}
