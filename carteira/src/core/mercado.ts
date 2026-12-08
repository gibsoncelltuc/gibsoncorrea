// Preços, gráficos, memecoins e notícias
const CG = 'https://api.coingecko.com/api/v3';
const cache = new Map<string, { t: number; v: unknown }>();

async function pegar<T>(url: string, validade = 60_000): Promise<T> {
  const c = cache.get(url);
  if (c && Date.now() - c.t < validade) return c.v as T;
  try {
    const r = await fetch(url);
    if (!r.ok) throw new Error(String(r.status));
    const v = await r.json();
    cache.set(url, { t: Date.now(), v });
    try { localStorage.setItem('c:' + url, JSON.stringify(v)); } catch { /* cheio */ }
    return v;
  } catch (e) {
    if (c) return c.v as T;
    const salvo = localStorage.getItem('c:' + url);
    if (salvo) return JSON.parse(salvo);
    throw e;
  }
}

export interface Preco { brl: number; usd: number; brl_24h_change?: number }

export async function precos(ids: string[]): Promise<Record<string, Preco>> {
  const u = [...new Set(ids)].sort().join(',');
  return pegar(`${CG}/simple/price?ids=${u}&vs_currencies=brl,usd&include_24hr_change=true`, 30_000);
}

export interface MoedaMercado {
  id: string; symbol: string; name: string; image: string; current_price: number;
  price_change_percentage_24h: number; market_cap: number; market_cap_rank: number; total_volume: number;
  sparkline_in_7d?: { price: number[] }; high_24h: number; low_24h: number;
}

export async function topMoedas(categoria?: string): Promise<MoedaMercado[]> {
  const cat = categoria ? `&category=${categoria}` : '';
  return pegar(`${CG}/coins/markets?vs_currency=brl&order=market_cap_desc&per_page=60&page=1&sparkline=true${cat}`, 60_000);
}

export async function buscarMoeda(q: string): Promise<{ id: string; name: string; symbol: string; thumb: string; market_cap_rank: number }[]> {
  const d = await pegar<{ coins: { id: string; name: string; symbol: string; thumb: string; market_cap_rank: number }[] }>(`${CG}/search?query=${encodeURIComponent(q)}`, 300_000);
  return d.coins.slice(0, 20);
}

export async function detalheMoeda(id: string): Promise<MoedaMercado | undefined> {
  const d = await pegar<MoedaMercado[]>(`${CG}/coins/markets?vs_currency=brl&ids=${id}&sparkline=false`, 30_000);
  return d[0];
}

export type Vela = { time: number; open: number; high: number; low: number; close: number };

export async function velas(id: string, dias: number): Promise<Vela[]> {
  const d = await pegar<number[][]>(`${CG}/coins/${id}/ohlc?vs_currency=brl&days=${dias}`, 120_000);
  const vistos = new Set<number>();
  return d
    .map(([t, o, h, l, c]) => ({ time: Math.floor(t / 1000), open: o, high: h, low: l, close: c }))
    .filter((v) => (vistos.has(v.time) ? false : (vistos.add(v.time), true)));
}

// ---------- Termômetro (ajuda, não é garantia) ----------
export function rsi(fech: number[], n = 14): number | null {
  if (fech.length <= n) return null;
  let g = 0, p = 0;
  for (let i = 1; i <= n; i++) {
    const d = fech[i] - fech[i - 1];
    if (d >= 0) g += d; else p -= d;
  }
  g /= n; p /= n;
  for (let i = n + 1; i < fech.length; i++) {
    const d = fech[i] - fech[i - 1];
    g = (g * (n - 1) + Math.max(d, 0)) / n;
    p = (p * (n - 1) + Math.max(-d, 0)) / n;
  }
  if (p === 0) return 100;
  return 100 - 100 / (1 + g / p);
}

export function media(fech: number[], n: number): number | null {
  if (fech.length < n) return null;
  return fech.slice(-n).reduce((a, b) => a + b, 0) / n;
}

export interface Termometro { nota: string; cor: string; rsi: number | null; tendencia: string; explica: string }

export function termometro(fech: number[]): Termometro {
  const r = rsi(fech);
  const m9 = media(fech, 9), m21 = media(fech, 21);
  const tendencia = m9 && m21 ? (m9 > m21 * 1.002 ? 'subindo' : m9 < m21 * 0.998 ? 'caindo' : 'de lado') : 'sem dados';
  if (r === null) return { nota: 'Sem dados', cor: '#888', rsi: null, tendencia, explica: 'Poucos dados para analisar.' };
  if (r >= 70) return { nota: 'Esticado pra cima', cor: '#ff5d7a', rsi: r, tendencia, explica: 'Subiu muito rápido. Comprar agora tem mais risco de pegar o topo.' };
  if (r <= 30) return { nota: 'Esticado pra baixo', cor: '#3dd9eb', rsi: r, tendencia, explica: 'Caiu muito rápido. Pode repicar, mas pode seguir caindo.' };
  return { nota: 'Neutro', cor: '#ffc34d', rsi: r, tendencia, explica: 'Sem exagero de compra nem de venda.' };
}

// ---------- Notícias ----------
export interface Noticia { titulo: string; link: string; data: number; fonte: string; imagem?: string; resumo: string; tema: string }

const FEEDS = [
  { fonte: 'Livecoins', url: 'https://livecoins.com.br/feed/' },
  { fonte: 'Portal do Bitcoin', url: 'https://portaldobitcoin.uol.com.br/feed/' },
  { fonte: 'Cointelegraph', url: 'https://cointelegraph.com.br/rss' },
];

function tema(t: string): string {
  const s = t.toLowerCase();
  if (/meme|doge|shib|pepe|bonk|wif|pump\.fun|trump coin/.test(s)) return 'Memecoin';
  if (/defi|uniswap|aave|staking|liquidez|dex|jupiter|raydium|lido/.test(s)) return 'DeFi';
  if (/bitcoin|btc/.test(s)) return 'Bitcoin';
  if (/ethereum|eth\b|solana|sol\b|xrp|bnb/.test(s)) return 'Altcoins';
  if (/receita|imposto|banco central|cvm|regula|lei|stf|congresso/.test(s)) return 'Brasil e regras';
  return 'Mercado';
}

const limpar = (h: string) => {
  const d = new DOMParser().parseFromString(h || '', 'text/html');
  return (d.body.textContent || '').replace(/\s+/g, ' ').trim();
};

export async function noticias(): Promise<Noticia[]> {
  const res = await Promise.allSettled(
    FEEDS.map((f) =>
      pegar<{ status: string; items: { title: string; link: string; pubDate: string; thumbnail?: string; enclosure?: { link?: string }; description: string }[] }>(
        `https://api.rss2json.com/v1/api.json?rss_url=${encodeURIComponent(f.url)}`, 300_000,
      ).then((d) =>
        (d.items || []).map((i) => {
          const titulo = limpar(i.title);
          const resumo = limpar(i.description).slice(0, 220);
          const img = i.thumbnail || i.enclosure?.link || (i.description.match(/<img[^>]+src="([^"]+)"/) || [])[1];
          return { titulo, link: i.link, data: new Date(i.pubDate.replace(' ', 'T') + 'Z').getTime(), fonte: f.fonte, imagem: img, resumo, tema: tema(titulo + ' ' + resumo) };
        }),
      ),
    ),
  );
  return res.flatMap((r) => (r.status === 'fulfilled' ? r.value : [])).sort((a, b) => b.data - a.data);
}

// ---------- Formatação ----------
export const brl = (v: number) =>
  v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2, maximumFractionDigits: v !== 0 && Math.abs(v) < 1 ? 6 : 2 });
export const usd = (v: number) =>
  v.toLocaleString('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: v !== 0 && Math.abs(v) < 1 ? 8 : 2 });
export const num = (v: number, max = 6) => v.toLocaleString('pt-BR', { maximumFractionDigits: v !== 0 && Math.abs(v) < 0.0001 ? 10 : max });
export const pct = (v?: number) => (v == null ? '' : `${v >= 0 ? '+' : ''}${v.toFixed(2).replace('.', ',')}%`);
export const compacto = (v: number) => v.toLocaleString('pt-BR', { notation: 'compact', maximumFractionDigits: 1 });
