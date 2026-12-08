// Radar de arbitragem: compara o preço real (livro de ofertas) de várias corretoras
// e calcula o lucro DEPOIS de todas as taxas (compra, venda e transferência).
// Só usa dados públicos — nenhuma chave, nenhuma senha de corretora.

export type Fonte = 'binance' | 'foxbit' | 'mercadobitcoin' | 'okx' | 'jupiter';
export type Par = 'USDT/BRL' | 'USDC/BRL' | 'BTC/BRL' | 'ETH/BRL' | 'SOL/BRL' | 'BTC/USD' | 'ETH/USD' | 'SOL/USD';

export interface Oferta { fonte: Fonte; par: Par; compra: number; venda: number; qtdCompra?: number; qtdVenda?: number }
// compra = melhor preço para VOCÊ comprar (ask) ; venda = melhor preço para VOCÊ vender (bid)

export const NOMES: Record<Fonte, string> = { binance: 'Binance', foxbit: 'Foxbit', mercadobitcoin: 'Mercado Bitcoin', okx: 'OKX', jupiter: 'Jupiter (sua carteira)' };
export const LINKS: Record<Fonte, string> = {
  binance: 'https://www.binance.com/pt-BR/trade/',
  foxbit: 'https://app.foxbit.com.br/',
  mercadobitcoin: 'https://www.mercadobitcoin.com.br/',
  okx: 'https://www.okx.com/pt-br/trade-spot/',
  jupiter: 'https://jup.ag/',
};
export const PARES: Par[] = ['USDT/BRL', 'USDC/BRL', 'BTC/BRL', 'ETH/BRL', 'SOL/BRL', 'BTC/USD', 'ETH/USD', 'SOL/USD'];

// Taxa de quem executa na hora (taker), em %. Valores públicos da tabela padrão; dá para editar no app.
export const TAXAS_PADRAO: Record<Fonte, number> = { binance: 0.1, foxbit: 0.5, mercadobitcoin: 0.7, okx: 0.1, jupiter: 0 };
// Custo para mover a moeda comprada até a outra corretora (rede mais barata), na própria moeda.
export const SAQUE_PADRAO: Record<string, number> = { USDT: 1, USDC: 1, BTC: 0.0001, ETH: 0.0005, SOL: 0.01 };

export function taxas(): Record<Fonte, number> {
  try { return { ...TAXAS_PADRAO, ...JSON.parse(localStorage.getItem('arb_taxas') || '{}') }; } catch { return { ...TAXAS_PADRAO }; }
}
export function salvarTaxas(t: Record<Fonte, number>) { localStorage.setItem('arb_taxas', JSON.stringify(t)); }

const n = (x: unknown) => Number(x);
async function json(url: string, ms = 9000) {
  const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), ms);
  try { const r = await fetch(url, { signal: ctl.signal }); if (!r.ok) throw new Error(String(r.status)); return await r.json(); } finally { clearTimeout(tm); }
}
const ok = (o: Oferta) => o.compra > 0 && o.venda > 0 && Number.isFinite(o.compra) && Number.isFinite(o.venda);

async function binance(): Promise<Oferta[]> {
  const mapa: Record<string, Par> = { USDTBRL: 'USDT/BRL', BTCBRL: 'BTC/BRL', ETHBRL: 'ETH/BRL', SOLBRL: 'SOL/BRL', BTCUSDT: 'BTC/USD', ETHUSDT: 'ETH/USD', SOLUSDT: 'SOL/USD' };
  const d = await json(`https://data-api.binance.vision/api/v3/ticker/bookTicker?symbols=${encodeURIComponent(JSON.stringify(Object.keys(mapa)))}`);
  return (d as { symbol: string; bidPrice: string; askPrice: string; bidQty: string; askQty: string }[]).map((x) => ({
    fonte: 'binance' as Fonte, par: mapa[x.symbol], compra: n(x.askPrice), venda: n(x.bidPrice), qtdCompra: n(x.askQty), qtdVenda: n(x.bidQty),
  }));
}
async function foxbit(): Promise<Oferta[]> {
  const mapa: Record<string, Par> = { usdtbrl: 'USDT/BRL', usdcbrl: 'USDC/BRL', btcbrl: 'BTC/BRL', ethbrl: 'ETH/BRL', solbrl: 'SOL/BRL' };
  const r = await Promise.allSettled(Object.keys(mapa).map(async (m) => {
    const b = (await json(`https://api.foxbit.com.br/rest/v3/markets/${m}/ticker/24hr`)).data[0].best;
    return { fonte: 'foxbit' as Fonte, par: mapa[m], compra: n(b.ask.price), venda: n(b.bid.price), qtdCompra: n(b.ask.volume), qtdVenda: n(b.bid.volume) };
  }));
  return r.flatMap((x) => (x.status === 'fulfilled' ? [x.value] : []));
}
async function mercadobitcoin(): Promise<Oferta[]> {
  const mapa: Record<string, Par> = { 'USDT-BRL': 'USDT/BRL', 'USDC-BRL': 'USDC/BRL', 'BTC-BRL': 'BTC/BRL', 'ETH-BRL': 'ETH/BRL', 'SOL-BRL': 'SOL/BRL' };
  const d = await json(`https://api.mercadobitcoin.net/api/v4/tickers?symbols=${Object.keys(mapa).join(',')}`);
  return (d as { pair: string; buy: string; sell: string }[]).map((x) => ({ fonte: 'mercadobitcoin' as Fonte, par: mapa[x.pair], compra: n(x.sell), venda: n(x.buy) }));
}
async function okx(): Promise<Oferta[]> {
  const mapa: Record<string, Par> = { 'BTC-USDT': 'BTC/USD', 'ETH-USDT': 'ETH/USD', 'SOL-USDT': 'SOL/USD' };
  const r = await Promise.allSettled(Object.keys(mapa).map(async (id) => {
    const t = (await json(`https://www.okx.com/api/v5/market/ticker?instId=${id}`)).data[0];
    return { fonte: 'okx' as Fonte, par: mapa[id], compra: n(t.askPx), venda: n(t.bidPx), qtdCompra: n(t.askSz), qtdVenda: n(t.bidSz) };
  }));
  return r.flatMap((x) => (x.status === 'fulfilled' ? [x.value] : []));
}
// Jupiter: preço real executável na blockchain Solana (com o impacto do tamanho da ordem).
async function jupiter(usd = 100): Promise<Oferta[]> {
  const SOL = 'So11111111111111111111111111111111111111112', USDC = 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v';
  const q = (de: string, para: string, qtd: number) => json(`https://lite-api.jup.ag/swap/v1/quote?inputMint=${de}&outputMint=${para}&amount=${Math.round(qtd)}&slippageBps=50&restrictIntermediateTokens=true`);
  const compraQ = await q(USDC, SOL, usd * 1e6); // gasto USDC, recebo SOL
  const solRecebido = n(compraQ.outAmount) / 1e9;
  const vendaQ = await q(SOL, USDC, solRecebido * 1e9); // vendo o mesmo SOL
  return [{ fonte: 'jupiter', par: 'SOL/USD', compra: usd / solRecebido, venda: n(vendaQ.outAmount) / 1e6 / solRecebido }];
}

const FONTES: Record<Fonte, () => Promise<Oferta[]>> = { binance, foxbit, mercadobitcoin, okx, jupiter: () => jupiter() };

export interface Leitura { ofertas: Oferta[]; falhas: Fonte[]; t: number }
export async function lerTudo(): Promise<Leitura> {
  const fs = Object.keys(FONTES) as Fonte[];
  const r = await Promise.allSettled(fs.map((f) => FONTES[f]()));
  const ofertas: Oferta[] = [], falhas: Fonte[] = [];
  r.forEach((x, i) => (x.status === 'fulfilled' && x.value.length ? ofertas.push(...x.value.filter(ok)) : falhas.push(fs[i])));
  return { ofertas, falhas, t: Date.now() };
}

export interface Oportunidade {
  par: Par; compraEm: Fonte; vendeEm: Fonte; precoCompra: number; precoVenda: number;
  brutoPct: number; // diferença de preço antes das taxas
  investido: number; // na moeda de cotação (BRL ou USD)
  custos: number; // taxas + transferência, na moeda de cotação
  lucro: number; lucroPct: number;
  limitado?: number; // quantidade máxima disponível no melhor preço, se menor que a ordem
  dolar: number; // reais por dólar digital usado na conta
}

// Calcula, para cada par, a melhor combinação "compra numa, vende na outra" para o valor informado.
export function calcular(ofertas: Oferta[], valorBRL: number, tx = taxas(), saque = SAQUE_PADRAO): Oportunidade[] {
  const dolar = mediana(ofertas.filter((o) => o.par === 'USDT/BRL').map((o) => (o.compra + o.venda) / 2)) || 5.5;
  const res: Oportunidade[] = [];
  for (const par of PARES) {
    const os = ofertas.filter((o) => o.par === par);
    if (os.length < 2) continue;
    const moeda = par.split('/')[0];
    const investido = par.endsWith('/USD') ? valorBRL / dolar : valorBRL;
    let melhor: Oportunidade | null = null;
    for (const a of os) for (const b of os) {
      if (a.fonte === b.fonte) continue;
      const qtd = (investido * (1 - tx[a.fonte] / 100)) / a.compra;
      const disp = Math.min(a.qtdCompra ?? Infinity, b.qtdVenda ?? Infinity);
      const transf = a.fonte === 'jupiter' && b.fonte !== 'jupiter' ? saque[moeda] * 0.1 : saque[moeda] ?? 0;
      const qtdChega = Math.max(0, qtd - transf);
      const receita = qtdChega * b.venda * (1 - tx[b.fonte] / 100);
      const lucro = receita - investido;
      const o: Oportunidade = {
        par, compraEm: a.fonte, vendeEm: b.fonte, precoCompra: a.compra, precoVenda: b.venda,
        brutoPct: ((b.venda - a.compra) / a.compra) * 100, investido, custos: 0,
        lucro, lucroPct: (lucro / investido) * 100, limitado: disp < qtd ? disp : undefined, dolar,
      };
      o.custos = investido * (tx[a.fonte] / 100) + transf * b.venda + qtdChega * b.venda * (tx[b.fonte] / 100);
      if (!melhor || o.lucro > melhor.lucro) melhor = o;
    }
    if (melhor) res.push(melhor);
  }
  return res.sort((x, y) => y.lucroPct - x.lucroPct);
}

export function mediana(v: number[]): number {
  if (!v.length) return 0;
  const s = [...v].sort((a, b) => a - b), m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

// Diferença máxima vista hoje (para o "diário do robô").
export function registrarMaximo(o: Oportunidade) {
  const k = 'arb_max_' + new Date().toISOString().slice(0, 10);
  const atual = JSON.parse(localStorage.getItem(k) || 'null');
  if (!atual || o.lucroPct > atual.lucroPct) localStorage.setItem(k, JSON.stringify({ par: o.par, lucroPct: o.lucroPct, brutoPct: o.brutoPct, compraEm: o.compraEm, vendeEm: o.vendeEm, t: Date.now() }));
}
export function maximoHoje(): { par: Par; lucroPct: number; brutoPct: number; compraEm: Fonte; vendeEm: Fonte; t: number } | null {
  return JSON.parse(localStorage.getItem('arb_max_' + new Date().toISOString().slice(0, 10)) || 'null');
}
