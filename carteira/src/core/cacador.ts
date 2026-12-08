// Vyx — IA caçadora de memecoins (roda no aparelho).
// 1) junta candidatas de 5 fontes ao vivo; 2) puxa os números de cada par; 3) dá nota em 6 critérios;
// 4) checa segurança do contrato; 5) devolve sinal (ENTRAR / OBSERVAR / EVITAR) com plano de entrada e motivos.
// Cada sinal fica gravado com o preço do momento, para medir depois se a IA acertou.

export interface Par {
  mint: string; simbolo: string; nome: string; icone?: string; url: string; dex: string;
  preco: number; liquidez: number; mcap: number; idadeH: number;
  vol: { m5: number; h1: number; h6: number; h24: number };
  muda: { m5: number; h1: number; h6: number; h24: number };
  tx: { m5: [number, number]; h1: [number, number]; h6: [number, number]; h24: [number, number] }; // [compras, vendas]
  fontes: string[];
}
export interface Seguranca { nota: number; perigos: string[]; avisos: string[]; lpTravada: number; ok: boolean }
export type Sinal = 'ENTRAR' | 'OBSERVAR' | 'EVITAR';
export interface Analise {
  par: Par; seg?: Seguranca; nota: number; sinal: Sinal;
  criterios: { nome: string; pontos: number; max: number; txt: string }[];
  motivos: string[]; riscos: string[];
  plano?: { entrada: number; tipo: 'agora' | 'recuo'; stop: number; alvo1: number; alvo2: number; risco: string };
}

const ESTAVEIS = new Set([
  'So11111111111111111111111111111111111111112', 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB',
  'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', 'J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn', 'mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So',
  'jupSoLaHXQiZZTSfEWMTRRgpnyFm8f6sZdosWBjx93v', 'bSo13r4TkiE4KumL71LsHTPpL2euBYLFx6h9HP3piy1', '2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo',
]);

async function json(url: string, ms = 10000) {
  const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), ms);
  try { const r = await fetch(url, { signal: ctl.signal }); if (!r.ok) throw new Error(String(r.status)); return await r.json(); } finally { clearTimeout(t); }
}

// ---------- 1) Candidatas ----------
export async function candidatas(): Promise<Map<string, string[]>> {
  const m = new Map<string, string[]>();
  const add = (mint: string, fonte: string) => { if (!mint || ESTAVEIS.has(mint)) return; const f = m.get(mint) || []; if (!f.includes(fonte)) f.push(fonte); m.set(mint, f); };
  const tarefas: [string, () => Promise<void>][] = [
    ['Impulsionadas', async () => { for (const x of await json('https://api.dexscreener.com/token-boosts/top/v1')) if (x.chainId === 'solana') add(x.tokenAddress, 'Impulsionadas'); }],
    ['Novos perfis', async () => { for (const x of await json('https://api.dexscreener.com/token-profiles/latest/v1')) if (x.chainId === 'solana') add(x.tokenAddress, 'Novos perfis'); }],
    ['Em alta (GeckoTerminal)', async () => { for (const x of (await json('https://api.geckoterminal.com/api/v2/networks/solana/trending_pools?page=1')).data) add(String(x.relationships.base_token.data.id).replace('solana_', ''), 'Em alta (GeckoTerminal)'); }],
    ['Pools novos', async () => { for (const x of (await json('https://api.geckoterminal.com/api/v2/networks/solana/new_pools?page=1')).data) add(String(x.relationships.base_token.data.id).replace('solana_', ''), 'Pools novos'); }],
    ['Em alta (Jupiter)', async () => { for (const x of await json('https://lite-api.jup.ag/tokens/v2/toptrending/1h?limit=40')) add(x.id, 'Em alta (Jupiter)'); }],
  ];
  await Promise.allSettled(tarefas.map(([, f]) => f()));
  return m;
}

// ---------- 2) Números dos pares ----------
const n = (x: unknown) => Number(x) || 0;
export function lerPar(p: Record<string, any>, fontes: string[] = []): Par {
  const t = p.txns || {};
  const tx = (k: string): [number, number] => [n(t[k]?.buys), n(t[k]?.sells)];
  return {
    mint: p.baseToken.address, simbolo: p.baseToken.symbol, nome: p.baseToken.name, icone: p.info?.imageUrl, url: p.url, dex: p.dexId,
    preco: n(p.priceUsd), liquidez: n(p.liquidity?.usd), mcap: n(p.marketCap || p.fdv),
    idadeH: p.pairCreatedAt ? (Date.now() - p.pairCreatedAt) / 3_600_000 : 0,
    vol: { m5: n(p.volume?.m5), h1: n(p.volume?.h1), h6: n(p.volume?.h6), h24: n(p.volume?.h24) },
    muda: { m5: n(p.priceChange?.m5), h1: n(p.priceChange?.h1), h6: n(p.priceChange?.h6), h24: n(p.priceChange?.h24) },
    tx: { m5: tx('m5'), h1: tx('h1'), h6: tx('h6'), h24: tx('h24') }, fontes,
  };
}
export async function pares(mints: string[], fontes?: Map<string, string[]>): Promise<Par[]> {
  const lotes: string[][] = [];
  for (let i = 0; i < mints.length; i += 30) lotes.push(mints.slice(i, i + 30));
  const r = await Promise.allSettled(lotes.map((l) => json('https://api.dexscreener.com/tokens/v1/solana/' + l.join(','))));
  const melhor = new Map<string, Record<string, any>>();
  for (const x of r) if (x.status === 'fulfilled') for (const p of x.value as Record<string, any>[]) {
    const k = p.baseToken?.address; if (!k || !mints.includes(k)) continue;
    if (!melhor.has(k) || n(p.liquidity?.usd) > n(melhor.get(k)!.liquidity?.usd)) melhor.set(k, p);
  }
  return [...melhor.values()].map((p) => lerPar(p, fontes?.get(p.baseToken.address) || []));
}

// ---------- 3) Segurança do contrato (RugCheck) ----------
export async function seguranca(mint: string): Promise<Seguranca | undefined> {
  try {
    const d = await json(`https://api.rugcheck.xyz/v1/tokens/${mint}/report/summary`, 8000);
    const riscos = (d.risks || []) as { name: string; level: string }[];
    const traduz = (s: string) => ({
      'Mutable metadata': 'dono pode mudar nome/imagem', 'Freeze Authority still enabled': 'dono pode congelar sua moeda',
      'Mint Authority still enabled': 'dono pode criar moedas infinitas', 'Low Liquidity': 'pouca liquidez',
      'Large Amount of LP Unlocked': 'liquidez destravada (pode ser retirada)', 'Top 10 holders high ownership': '10 maiores carteiras têm muito',
      'Single holder ownership': 'uma carteira tem muito', 'High holder concentration': 'moeda concentrada em poucas carteiras',
      'Low amount of LP Providers': 'poucos provedores de liquidez', 'Copycat token': 'imitação de outra moeda', 'Rugged': 'JÁ DEU GOLPE',
    } as Record<string, string>)[s] || s;
    const perigos = riscos.filter((r) => r.level === 'danger').map((r) => traduz(r.name));
    const avisos = riscos.filter((r) => r.level !== 'danger').map((r) => traduz(r.name));
    const nota = n(d.score_normalised);
    return { nota, perigos, avisos, lpTravada: n(d.lpLockedPct), ok: perigos.length === 0 };
  } catch { return undefined; }
}

// ---------- 4) Nota e sinal ----------
const lim = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x));
const razao = ([c, v]: [number, number]) => (c + v ? c / (c + v) : 0.5);
export const usd = (v: number) => v >= 1 ? 'US$ ' + v.toLocaleString('pt-BR', { maximumFractionDigits: 2 }) : 'US$ ' + v.toPrecision(4).replace('.', ',');
const k = (v: number) => (v >= 1e6 ? (v / 1e6).toFixed(1).replace('.', ',') + ' mi' : v >= 1e3 ? (v / 1e3).toFixed(0) + ' mil' : v.toFixed(0));

export function analisar(p: Par, seg?: Seguranca): Analise {
  const cr: Analise['criterios'] = [];
  const motivos: string[] = [], riscos: string[] = [];

  // Tendência (25): alta em 6h e 1h, sem estar esticada nos últimos 5 min
  let tend = 0;
  if (p.muda.h6 > 0) tend += 8; if (p.muda.h1 > 0) tend += 8; if (p.muda.m5 > -3 && p.muda.m5 < 8) tend += 5;
  if (p.muda.h24 > 0) tend += 4;
  cr.push({ nome: 'Tendência', pontos: tend, max: 25, txt: `24h ${pct(p.muda.h24)} · 6h ${pct(p.muda.h6)} · 1h ${pct(p.muda.h1)} · 5min ${pct(p.muda.m5)}` });
  if (p.muda.h6 > 0 && p.muda.h1 > 0) motivos.push('subindo em 6h e em 1h (tendência alinhada)');

  // Fluxo de compra (20): mais compradores que vendedores, e acelerando
  const r1 = razao(p.tx.h1), r6 = razao(p.tx.h6);
  const fluxo = Math.round(lim((r1 - 0.45) / 0.2, 0, 1) * 12 + lim((r6 - 0.45) / 0.2, 0, 1) * 8);
  cr.push({ nome: 'Pressão de compra', pontos: fluxo, max: 20, txt: `${Math.round(r1 * 100)}% das ordens da última hora são compras (6h: ${Math.round(r6 * 100)}%)` });
  if (r1 > 0.55) motivos.push(`${Math.round(r1 * 100)}% das ordens da última hora são compras`);
  if (r1 < 0.42) riscos.push('mais gente vendendo do que comprando agora');

  // Atividade (15): volume da última hora comparado à média do dia
  const ritmo = p.vol.h24 ? p.vol.h1 / (p.vol.h24 / 24) : 0;
  const ativ = Math.round(lim(ritmo / 2, 0, 1) * 10 + lim((p.tx.h1[0] + p.tx.h1[1]) / 300, 0, 1) * 5);
  cr.push({ nome: 'Volume acelerando', pontos: ativ, max: 15, txt: `volume da última hora = ${ritmo.toFixed(1).replace('.', ',')}× a média do dia · ${p.tx.h1[0] + p.tx.h1[1]} negócios/h` });
  if (ritmo > 1.5) motivos.push(`volume ${ritmo.toFixed(1).replace('.', ',')}× acima da média (dinheiro entrando)`);

  // Liquidez (15): dá para entrar e sair sem derrubar o preço
  const liq = Math.round(lim(Math.log10(Math.max(p.liquidez, 1) / 10000) / 2, 0, 1) * 15);
  cr.push({ nome: 'Liquidez', pontos: liq, max: 15, txt: `US$ ${k(p.liquidez)} na pool · valor de mercado US$ ${k(p.mcap)}` });
  if (p.liquidez < 25000) riscos.push('liquidez baixa: sair pode custar caro');

  // Maturidade (10): nem recém-nascida (golpe comum), nem velha parada
  const idade = p.idadeH < 1 ? 0 : p.idadeH < 6 ? 3 : p.idadeH < 24 * 30 ? 10 : 6;
  cr.push({ nome: 'Idade', pontos: idade, max: 10, txt: p.idadeH < 48 ? `${p.idadeH.toFixed(0)} horas de vida` : `${(p.idadeH / 24).toFixed(0)} dias de vida` });
  if (p.idadeH < 6) riscos.push('moeda com menos de 6 horas (fase mais perigosa)');

  // Segurança (15)
  let segP = 7;
  if (seg) {
    segP = seg.perigos.length ? 0 : lim(15 - seg.nota / 4, 4, 15);
    if (seg.lpTravada >= 90) motivos.push('liquidez travada (não pode ser retirada)');
    riscos.push(...seg.perigos.map((x) => '⚠️ ' + x));
  }
  cr.push({ nome: 'Segurança do contrato', pontos: Math.round(segP), max: 15, txt: seg ? (seg.perigos.length ? 'perigos: ' + seg.perigos.join(', ') : `sem perigos graves · nota de risco ${seg.nota}/100 · liquidez travada ${seg.lpTravada.toFixed(0)}%`) : 'não verificado' });

  const nota = cr.reduce((s, c) => s + c.pontos, 0);
  const esticada = p.muda.h1 > 40 || p.muda.m5 > 12 || p.muda.h24 > 400;
  if (esticada) riscos.push('subiu rápido demais: alto risco de correção');

  let sinal: Sinal = nota >= 68 && (!seg || seg.ok) && p.liquidez >= 25000 && r1 >= 0.5 ? 'ENTRAR' : nota >= 50 && (!seg || seg.ok) ? 'OBSERVAR' : 'EVITAR';
  if (esticada && sinal === 'ENTRAR') sinal = 'OBSERVAR'; // já disparou: só entra no recuo
  if (seg && !seg.ok) sinal = 'EVITAR';

  // Plano: se esticada, esperar recuo; stop pela volatilidade de 6h
  const vola = lim(Math.abs(p.muda.h6) / 2 + Math.abs(p.muda.h1), 8, 30);
  const tipo: 'agora' | 'recuo' = esticada ? 'recuo' : 'agora';
  const entrada = tipo === 'recuo' ? p.preco * (1 - lim(p.muda.h1 / 3, 5, 20) / 100) : p.preco;
  const plano = sinal === 'EVITAR' ? undefined : {
    entrada, tipo, stop: entrada * (1 - vola / 100), alvo1: entrada * (1 + (vola * 1.5) / 100), alvo2: entrada * (1 + (vola * 3) / 100),
    risco: `Arrisque no máximo o que aceita perder: se cair ${vola.toFixed(0)}% até o stop, você perde ${vola.toFixed(0)}% do valor desta entrada.`,
  };
  return { par: p, seg, nota, sinal, criterios: cr, motivos, riscos, plano };
}
export const pct = (v: number) => `${v >= 0 ? '+' : ''}${v.toFixed(1).replace('.', ',')}%`;

// ---------- 5) Varredura completa ----------
export interface Varredura { analises: Analise[]; candidatas: number; t: number }
export async function cacar(opcoes: { liqMin?: number; volMin?: number; checarTop?: number } = {}): Promise<Varredura> {
  const { liqMin = 15000, volMin = 30000, checarTop = 15 } = opcoes;
  const c = await candidatas();
  const ps = (await pares([...c.keys()], c)).filter((p) => p.liquidez >= liqMin && p.vol.h24 >= volMin && p.preco > 0 && !naoEMeme(p));
  let as = ps.map((p) => analisar(p)).sort((a, b) => b.nota - a.nota);
  const top = as.slice(0, checarTop);
  const segs = await Promise.all(top.map((a) => seguranca(a.par.mint)));
  as = [...top.map((a, i) => analisar(a.par, segs[i])), ...as.slice(checarTop)].sort((a, b) => ordem(b) - ordem(a));
  registrarSinais(as.filter((a) => a.sinal === 'ENTRAR'));
  return { analises: as, candidatas: c.size, t: Date.now() };
}
// Ações tokenizadas, ouro, moedas embrulhadas e estáveis não são memecoins.
export const naoEMeme = (p: Par) => /xstock|tokenized|backed|wrapped|bridged|\bgold\b|usd|staked/i.test(p.nome) || /^(w?btc|w?eth|usd.?|pax.?|xau.?)$/i.test(p.simbolo);
const ordem = (a: Analise) => (a.sinal === 'ENTRAR' ? 1000 : a.sinal === 'OBSERVAR' ? 500 : 0) + a.nota;

export async function analisarUm(mint: string): Promise<Analise | null> {
  const [p] = await pares([mint]);
  if (!p) return null;
  return analisar(p, await seguranca(mint));
}
export async function buscar(q: string): Promise<Par[]> {
  const d = await json('https://api.dexscreener.com/latest/dex/search?q=' + encodeURIComponent(q));
  const vistos = new Set<string>();
  return ((d.pairs || []) as Record<string, any>[]).filter((p) => p.chainId === 'solana' && !vistos.has(p.baseToken.address) && vistos.add(p.baseToken.address)).slice(0, 8).map((p) => lerPar(p));
}

// ---------- 6) Placar: a IA está acertando? ----------
export interface SinalSalvo { mint: string; simbolo: string; preco: number; nota: number; t: number }
const CH = 'vyx_sinais';
export const sinaisSalvos = (): SinalSalvo[] => { try { return JSON.parse(localStorage.getItem(CH) || '[]'); } catch { return []; } };
function registrarSinais(as: Analise[]) {
  const atuais = sinaisSalvos();
  for (const a of as) {
    if (atuais.some((s) => s.mint === a.par.mint && Date.now() - s.t < 6 * 3_600_000)) continue; // um por moeda a cada 6h
    atuais.unshift({ mint: a.par.mint, simbolo: a.par.simbolo, preco: a.par.preco, nota: a.nota, t: Date.now() });
  }
  localStorage.setItem(CH, JSON.stringify(atuais.slice(0, 300)));
}
export interface Placar { total: number; positivos: number; mediaPct: number; itens: (SinalSalvo & { agora: number; resultado: number })[] }
export async function placar(): Promise<Placar> {
  const ss = sinaisSalvos().filter((s) => Date.now() - s.t > 3_600_000).slice(0, 60); // só sinais com 1h+
  if (!ss.length) return { total: 0, positivos: 0, mediaPct: 0, itens: [] };
  const ps = await pares([...new Set(ss.map((s) => s.mint))]);
  const preco = new Map(ps.map((p) => [p.mint, p.preco]));
  const itens = ss.filter((s) => preco.has(s.mint)).map((s) => ({ ...s, agora: preco.get(s.mint)!, resultado: (preco.get(s.mint)! / s.preco - 1) * 100 }));
  return { total: itens.length, positivos: itens.filter((i) => i.resultado > 0).length, mediaPct: itens.reduce((x, i) => x + i.resultado, 0) / (itens.length || 1), itens };
}
