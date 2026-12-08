// Bot de negociação com contas demo (dinheiro de mentira, preços de verdade).
// Usa as configurações campeãs do otimizador (presets.json) e roda em vários ativos ao mesmo tempo.
import { sinais, atr, CUSTOS, nomeParams, type Vela, type Mercado, type Params } from './estrategias';
import presetsJson from './presets.json';

export interface Preset { params: Params; nome: string; treino: number; fora: number; maxDD: number; acerto: number; ops: number; ativos: string[]; dias: number; testadas: number; quebraram: number; data: number; alternativas?: { params: Params; nome: string; fora: number }[] }
export const PRESETS = presetsJson as unknown as Partial<Record<Mercado, Preset | null>>;

export interface Ativo { nome: string; fonte: 'binance' | 'gecko'; id: string }
export interface Pos { lado: 1 | -1; preco: number; qtd: number; stop: number; alvo: number; ext: number; t0: number; velas: number; atr: number; ultimaVela: number }
export interface OpDemo { ativo: string; lado: 1 | -1; entrada: number; saida: number; qtd: number; resultado: number; motivo: string; tIn: number; tOut: number }
export interface Conta {
  id: string; nome: string; mercado: Mercado; inicial: number; saldo: number; params: Params; ativos: Ativo[];
  pos: Record<string, Pos>; ops: OpDemo[]; visto: Record<string, number>; curva: [number, number][]; ligado: boolean;
  criada: number; quebras: number; versao: number; precos: Record<string, number>; erro?: string; trocas: string[];
}

export const MERCADOS: { m: Mercado; nome: string; desc: string }[] = [
  { m: 'memecoin', nome: 'Memecoins', desc: 'pools da Solana (WIF, BONK, POPCAT…)' },
  { m: 'cripto', nome: 'Criptomoedas', desc: 'BTC, ETH, SOL, BNB, XRP, DOGE' },
  { m: 'forex', nome: 'Forex', desc: 'EUR, GBP, AUD e real contra o dólar' },
  { m: 'acoes', nome: 'Ações', desc: 'ações tokenizadas 24h (NVDA, AAPL, TSLA…)' },
];
const ATIVOS_FIXOS: Partial<Record<Mercado, Ativo[]>> = {
  cripto: ['BTC', 'ETH', 'SOL', 'BNB', 'XRP', 'DOGE'].map((s) => ({ nome: s, fonte: 'binance', id: s + 'USDT' })),
  forex: [{ nome: 'EUR/USD', fonte: 'binance', id: 'EURUSDT' }, { nome: 'GBP/USD', fonte: 'binance', id: 'GBPUSDT' }, { nome: 'AUD/USD', fonte: 'binance', id: 'AUDUSDT' }, { nome: 'USD/BRL', fonte: 'binance', id: 'USDTBRL' }],
};
const BUSCA: Partial<Record<Mercado, string[]>> = {
  memecoin: ['WIF', 'BONK', 'POPCAT', 'FARTCOIN', 'TRUMP', 'PENGU', 'MEW', 'USELESS'],
  acoes: ['NVDAx', 'AAPLx', 'TSLAx', 'SPYx', 'MSTRx', 'GOOGLx'],
};

const pegar = async (u: string) => { const r = await fetch(u); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); };
// GeckoTerminal aceita ~30 pedidos por minuto: fila única (um pedido a cada 2,2 s), memória de 50 s e nova tentativa após 429
const memoGecko = new Map<string, { t: number; d: unknown }>();
let filaGecko: Promise<unknown> = Promise.resolve();
function pegarGecko(u: string): Promise<any> {
  const m = memoGecko.get(u);
  if (m && Date.now() - m.t < 50000) return Promise.resolve(m.d);
  const tarefa = filaGecko.then(async () => {
    const m2 = memoGecko.get(u);
    if (m2 && Date.now() - m2.t < 50000) return m2.d;
    for (let tent = 0; ; tent++) {
      await new Promise((r) => setTimeout(r, 2200));
      const r = await fetch(u).catch(() => null);
      if (r && r.ok) { const d = await r.json(); memoGecko.set(u, { t: Date.now(), d }); if (memoGecko.size > 200) memoGecko.clear(); return d; }
      if (tent >= 1) throw new Error(r ? `HTTP ${r.status}` : 'sem conexão');
      await new Promise((res) => setTimeout(res, 15000)); // limite atingido: espera e tenta de novo
    }
  });
  filaGecko = tarefa.catch(() => undefined);
  return tarefa;
}
export async function ativosDe(m: Mercado): Promise<Ativo[]> {
  if (ATIVOS_FIXOS[m]) return ATIVOS_FIXOS[m]!;
  const r: Ativo[] = [];
  for (const s of BUSCA[m] || []) {
    try {
      const d = await pegar(`https://api.dexscreener.com/latest/dex/search?q=${encodeURIComponent(s)}`);
      const p = (d.pairs || []).filter((x: any) => x.chainId === 'solana' && x.baseToken.symbol.toUpperCase() === s.toUpperCase() && ['SOL', 'USDC', 'USDT'].includes(x.quoteToken.symbol))
        .sort((a: any, b: any) => (b.liquidity?.usd || 0) - (a.liquidity?.usd || 0))[0];
      if (p && (p.liquidity?.usd || 0) > 20000) r.push({ nome: s, fonte: 'gecko', id: p.pairAddress });
    } catch { /* pula */ }
  }
  return r;
}

// velas: devolve só as FECHADAS + o preço atual
export async function velas(a: Ativo, tf: number): Promise<{ v: Vela[]; preco: number }> {
  const agora = Date.now();
  if (a.fonte === 'binance') {
    const iv = tf >= 60 ? '1h' : tf + 'm';
    const d: any[][] = await pegar(`https://data-api.binance.vision/api/v3/klines?symbol=${a.id}&interval=${iv}&limit=400`);
    const todas = d.map((k) => ({ t: k[0], o: +k[1], h: +k[2], l: +k[3], c: +k[4], v: +k[5], fim: k[6] as number }));
    return { v: todas.filter((x) => x.fim < agora), preco: todas[todas.length - 1].c };
  }
  const caminho = tf >= 60 ? 'hour?aggregate=1' : `minute?aggregate=${tf}`;
  const d = await pegarGecko(`https://api.geckoterminal.com/api/v2/networks/solana/pools/${a.id}/ohlcv/${caminho}&limit=400&currency=usd`);
  const l: number[][] = d?.data?.attributes?.ohlcv_list || [];
  const todas = l.map((k) => ({ t: k[0] * 1000, o: k[1], h: k[2], l: k[3], c: k[4], v: k[5] })).sort((x, y) => x.t - y.t);
  if (!todas.length) throw new Error('sem velas');
  return { v: todas.filter((x) => x.t + tf * 60000 <= agora), preco: todas[todas.length - 1].c };
}

export function novaConta(nome: string, mercado: Mercado, inicial: number, ativos: Ativo[], params?: Params): Conta {
  const p = params || PRESETS[mercado]?.params || { est: 'tendencia', a: 9, b: 21, sl: 2, tp: 3, trail: 0, hold: 48, lado: 'compra', risco: 0.01, tf: 15 } as Params;
  return { id: Math.random().toString(36).slice(2, 10), nome, mercado, inicial, saldo: inicial, params: p, ativos, pos: {}, ops: [], visto: {}, curva: [[Date.now(), inicial]], ligado: true, criada: Date.now(), quebras: 0, versao: 1, precos: {}, trocas: [] };
}
export const valorConta = (c: Conta) => c.saldo + Object.entries(c.pos).reduce((s, [k, p]) => s + p.lado * ((c.precos[k] ?? p.preco) - p.preco) * p.qtd, 0);

// Um passo do robô para um ativo: confere saída e depois entrada.
export function passoAtivo(c: Conta, a: Ativo, v: Vela[], preco: number) {
  const P = c.params, custo = CUSTOS[c.mercado], ida = custo.taxa + custo.derrapagem;
  c.precos[a.nome] = preco;
  if (v.length < 60) return;
  const A = atr(v), ult = v[v.length - 1];
  const pos = c.pos[a.nome];
  const fechar = (px: number, motivo: string) => {
    const p = c.pos[a.nome]; const efetivo = px * (1 - p.lado * ida);
    const res = p.lado * (efetivo - p.preco) * p.qtd;
    c.saldo += res;
    c.ops.unshift({ ativo: a.nome, lado: p.lado, entrada: p.preco, saida: efetivo, qtd: p.qtd, resultado: res, motivo, tIn: p.t0, tOut: Date.now() });
    c.ops = c.ops.slice(0, 300);
    delete c.pos[a.nome];
  };
  if (pos) {
    const novas = v.filter((x) => x.t > pos.ultimaVela);
    for (const x of novas) {
      pos.velas++;
      if (P.trail > 0) { pos.ext = pos.lado === 1 ? Math.max(pos.ext, x.h) : Math.min(pos.ext, x.l); const n = pos.ext - pos.lado * P.trail * pos.atr; pos.stop = pos.lado === 1 ? Math.max(pos.stop, n) : Math.min(pos.stop, n); }
      if (pos.lado === 1 ? x.l <= pos.stop : x.h >= pos.stop) { fechar(pos.stop, 'stop'); break; }
      if (pos.alvo && (pos.lado === 1 ? x.h >= pos.alvo : x.l <= pos.alvo)) { fechar(pos.alvo, 'alvo'); break; }
      if (pos.velas >= P.hold) { fechar(x.c, 'tempo'); break; }
      pos.ultimaVela = x.t;
    }
    // preço atual também dispara stop/alvo sem esperar a vela fechar
    const p2 = c.pos[a.nome];
    if (p2) {
      if (p2.lado === 1 ? preco <= p2.stop : preco >= p2.stop) fechar(preco, 'stop');
      else if (p2.alvo && (p2.lado === 1 ? preco >= p2.alvo : preco <= p2.alvo)) fechar(preco, 'alvo');
    }
  }
  if (!c.pos[a.nome] && c.visto[a.nome] !== ult.t) {
    c.visto[a.nome] = ult.t;
    const s = sinais(v, P);
    const sinal = s[s.length - 1];
    if (sinal !== 0 && (sinal === 1 || P.lado === 'ambos')) {
      const L = sinal as 1 | -1, at = A[A.length - 1], dist = P.sl * at;
      const ef = preco * (1 + L * ida);
      const qtd = Math.min((c.saldo * P.risco) / dist, (c.saldo / Math.max(1, c.ativos.length)) / ef);
      if (qtd > 0 && isFinite(qtd)) c.pos[a.nome] = { lado: L, preco: ef, qtd, stop: preco - L * dist, alvo: P.tp ? preco + L * P.tp * at : 0, ext: preco, t0: Date.now(), velas: 0, atr: at, ultimaVela: ult.t };
    }
  }
}

// Um ciclo completo da conta (todos os ativos). Se a conta quebrar (−50%), troca para a próxima configuração e recomeça.
export async function ciclo(c: Conta, pausa = 0) {
  let erros = 0;
  for (const a of c.ativos) {
    try { const { v, preco } = await velas(a, c.params.tf || 15); passoAtivo(c, a, v, preco); }
    catch { erros++; }
    if (pausa) await new Promise((r) => setTimeout(r, pausa));
  }
  c.erro = erros === c.ativos.length ? 'Sem dados agora (internet ou limite da fonte)' : undefined;
  const valor = valorConta(c);
  const ultimo = c.curva[c.curva.length - 1];
  if (!ultimo || Date.now() - ultimo[0] > 5 * 60000) { c.curva.push([Date.now(), valor]); c.curva = c.curva.slice(-2000); }
  else ultimo[1] = valor;
  if (valor < c.inicial * 0.5) reiniciarComOutra(c);
}
export function reiniciarComOutra(c: Conta) {
  const alt = PRESETS[c.mercado]?.alternativas || [];
  const prox = alt[c.quebras % Math.max(1, alt.length)];
  c.trocas.push(`${new Date().toLocaleString('pt-BR')}: quebrou com ${nomeParams(c.params)}${prox ? ` → trocou para ${prox.nome}` : ''}`);
  c.quebras++;
  if (prox) c.params = prox.params;
  c.saldo = c.inicial; c.pos = {}; c.visto = {}; c.curva.push([Date.now(), c.inicial]); c.versao++;
}

export interface Resumo { valor: number; retorno: number; ops: number; acerto: number; abertas: number; melhor?: OpDemo; pior?: OpDemo }
export function resumo(c: Conta): Resumo {
  const valor = valorConta(c), ops = c.ops.length, ganhos = c.ops.filter((o) => o.resultado > 0).length;
  const ord = [...c.ops].sort((a, b) => b.resultado - a.resultado);
  return { valor, retorno: valor / c.inicial - 1, ops, acerto: ops ? ganhos / ops : 0, abertas: Object.keys(c.pos).length, melhor: ord[0], pior: ord[ord.length - 1] };
}

// ---------- armazenamento e laço contínuo (no app) ----------
const CH = 'bot_contas';
export const contas = (): Conta[] => { try { return JSON.parse(localStorage.getItem(CH) || '[]'); } catch { return []; } };
export const salvarContas = (l: Conta[]) => localStorage.setItem(CH, JSON.stringify(l));
let timer: ReturnType<typeof setTimeout> | null = null;
let rodando = false;
const ouvintes = new Set<() => void>();
export const ouvir = (f: () => void) => { ouvintes.add(f); return () => { ouvintes.delete(f); }; };
export function roboLigado() { return !!timer; }
export function iniciarRobo() {
  if (timer) return;
  const volta = async () => {
    if (!rodando) {
      rodando = true;
      try {
        const l = contas();
        for (const c of l.filter((x) => x.ligado)) await ciclo(c, c.ativos[0]?.fonte === 'gecko' ? 0 : 150);
        // grava sem perder contas criadas/apagadas durante o ciclo
        const atual = contas();
        salvarContas(atual.map((x) => { const n = l.find((y) => y.id === x.id); return n && n.ligado === x.ligado && n.versao >= x.versao ? n : x; }));
        ouvintes.forEach((f) => f());
      } finally { rodando = false; }
    }
    timer = setTimeout(volta, 30000);
  };
  timer = setTimeout(volta, 100);
}
export function pararRobo() { if (timer) clearTimeout(timer); timer = null; }
