// Monitor diário de memecoins em alta na Solana: junta as listas de hype (GeckoTerminal em alta,
// DexScreener impulsionadas), lê os números de cada uma, classifica em quente / morno / frio
// e escolhe as que entram no radar do scalp (estilo Hype).
import type { Radar, Temperatura } from './scalp';

export interface Hype {
  mint: string; simbolo: string; nome: string; temp: Temperatura;
  vol1h: number; vol24h: number; txns1h: number; compras1h: number; vendas1h: number;
  var1h: number; var24h: number; liqUsd: number; mcapUsd: number; idadeH: number;
  dex: string; url: string; fontes: string[];
  compradores?: number; vendedores?: number; // carteiras diferentes (GeckoTerminal, 1 h)
  imitacao?: boolean;
  radar: boolean; motivo: string;             // por que entrou ou ficou de fora do radar
}
export interface LeituraHype { t: number; moedas: Hype[]; falhas: string[] }

// moedas que não são memecoin (estáveis, SOL embrulhado, grandes) ficam fora
const FORA = new Set([
  'So11111111111111111111111111111111111111112', 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB',
  'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', 'mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So', 'J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn',
  '7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs', '3NZ9JMVBmGAqocybic2c7LQCJScmgsAZ6vQqTDzcqmJh', 'cbbtcf3aa214zXHbiAZQwf4122FBYbraNdFqgw4iMij',
]);
const ESTAVEL = /usd|^(w?sol|eurc|jitosol|msol|bsol|jupsol|wbtc|cbbtc|weth|eth|btc|zec)$|x$/i; // estáveis, embrulhadas e ações tokenizadas (…x)
// memecoin = nasceu numa plataforma de lançamento de memecoin (endereço termina em pump/bonk/…) ou é meme clássico da Solana
const LANCADORA = /(pump|bonk|moon|bags|BAGS|daos)$/;
const CLASSICAS = new Set(['BONK', 'WIF', 'BOME', 'POPCAT', 'MEW', 'TRUMP', 'MELANIA', 'FARTCOIN', 'PNUT', 'GOAT', 'MOODENG', 'PENGU', 'CHILLGUY', 'MICHI', 'SLERF', 'MYRO', 'WEN', 'GIGA', 'SPX', 'RETARDIO', 'USELESS', 'PIPPIN', 'ANSEM', 'BUTTCOIN', 'ZEREBRO', 'AI16Z', 'GRIFFAIN', 'LOCKIN', 'NEIRO', 'SC', 'MOG', 'BILLY', 'MUMU', 'PONKE']);
export const ehMeme = (mint: string, simbolo: string) => LANCADORA.test(mint) || CLASSICAS.has(simbolo.toUpperCase());

// limites (por hora): quente = muita gente negociando agora; morno = ativo; frio = parado
export const LIMITES = { quente: { vol1h: 250_000, txns1h: 1500 }, morno: { vol1h: 25_000, txns1h: 200 }, radar: { liqUsd: 40_000, mcapUsd: 100_000, max: 12 } };
export function temperatura(vol1h: number, txns1h: number): Temperatura {
  if (vol1h >= LIMITES.quente.vol1h && txns1h >= LIMITES.quente.txns1h) return 'quente';
  if (vol1h >= LIMITES.morno.vol1h && txns1h >= LIMITES.morno.txns1h) return 'morno';
  return 'frio';
}

async function json(f: typeof fetch, u: string) {
  let r = await f(u, { signal: AbortSignal.timeout(12000), headers: { accept: 'application/json' } });
  if (r.status === 429) { await new Promise((ok) => setTimeout(ok, 3000)); r = await f(u, { signal: AbortSignal.timeout(12000), headers: { accept: 'application/json' } }); } // limite por minuto: tenta de novo uma vez
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json();
}

export async function levantarHype(f: typeof fetch = fetch): Promise<LeituraHype> {
  const fontes = new Map<string, Set<string>>(), gente = new Map<string, { c: number; v: number }>(), falhas: string[] = [];
  const add = (mint: string, fonte: string) => { if (!mint || FORA.has(mint)) return; (fontes.get(mint) || fontes.set(mint, new Set()).get(mint)!).add(fonte); };
  const gecko = async (dur: string, pag: number) => {
    const d = await json(f, `https://api.geckoterminal.com/api/v2/networks/solana/trending_pools?page=${pag}&duration=${dur}`);
    for (const x of d.data || []) {
      const mint = String(x.relationships?.base_token?.data?.id || '').replace('solana_', '');
      add(mint, `GeckoTerminal em alta (${dur})`);
      const t = x.attributes?.transactions?.h1;
      if (t && !gente.has(mint)) gente.set(mint, { c: +t.buyers || 0, v: +t.sellers || 0 });
    }
  };
  const tarefas: [string, () => Promise<void>][] = [
    ['GeckoTerminal 1h', () => gecko('1h', 1)], ['GeckoTerminal 1h p2', () => gecko('1h', 2)], ['GeckoTerminal 24h', () => gecko('24h', 1)],
    ['DexScreener impulsionadas (topo)', async () => { for (const x of await json(f, 'https://api.dexscreener.com/token-boosts/top/v1')) if (x.chainId === 'solana') add(x.tokenAddress, 'DexScreener impulsionadas'); }],
    ['DexScreener impulsionadas (novas)', async () => { for (const x of await json(f, 'https://api.dexscreener.com/token-boosts/latest/v1')) if (x.chainId === 'solana') add(x.tokenAddress, 'DexScreener impulsionadas'); }],
  ];
  const r = await Promise.allSettled(tarefas.map(([, fn]) => fn()));
  r.forEach((x, i) => { if (x.status === 'rejected') falhas.push(tarefas[i][0]); });

  // números de cada uma (DexScreener, lotes de 30; fica o par de maior liquidez)
  const mints = [...fontes.keys()], pares = new Map<string, any>();
  const lotes: string[][] = [];
  for (let i = 0; i < mints.length; i += 30) lotes.push(mints.slice(i, i + 30));
  const rl = await Promise.allSettled(lotes.map(async (l) => {
    for (const p of await json(f, 'https://api.dexscreener.com/tokens/v1/solana/' + l.join(','))) {
      const k = p.baseToken?.address;
      if (k && fontes.has(k) && (!pares.has(k) || (p.liquidity?.usd || 0) > (pares.get(k).liquidity?.usd || 0))) pares.set(k, p);
    }
  }));
  if (rl.some((x) => x.status === 'rejected')) falhas.push('DexScreener números');

  const agora = Date.now();
  const moedas: Hype[] = [];
  for (const [mint, fs] of fontes) {
    const p = pares.get(mint);
    if (!p || ESTAVEL.test(p.baseToken?.symbol || '') || !ehMeme(mint, p.baseToken?.symbol || '')) continue;
    const compras1h = +p.txns?.h1?.buys || 0, vendas1h = +p.txns?.h1?.sells || 0;
    const h: Hype = {
      mint, simbolo: p.baseToken.symbol, nome: p.baseToken.name, temp: 'frio',
      vol1h: +p.volume?.h1 || 0, vol24h: +p.volume?.h24 || 0, txns1h: compras1h + vendas1h, compras1h, vendas1h,
      var1h: +p.priceChange?.h1 || 0, var24h: +p.priceChange?.h24 || 0, liqUsd: +p.liquidity?.usd || 0, mcapUsd: +p.marketCap || +p.fdv || 0,
      idadeH: p.pairCreatedAt ? (agora - p.pairCreatedAt) / 3600000 : 0, dex: p.dexId, url: p.url, fontes: [...fs],
      compradores: gente.get(mint)?.c, vendedores: gente.get(mint)?.v, radar: false, motivo: '',
    };
    h.temp = temperatura(h.vol1h, h.txns1h);
    moedas.push(h);
  }
  const maiorLiq = new Map<string, number>();
  for (const h of moedas) { const k = h.simbolo.toUpperCase(); maiorLiq.set(k, Math.max(maiorLiq.get(k) || 0, h.liqUsd)); }
  for (const h of moedas) { h.imitacao = h.liqUsd < (maiorLiq.get(h.simbolo.toUpperCase()) || 0); h.motivo = vetoRadar(h); }
  const ordem: Record<Temperatura, number> = { quente: 2, morno: 1, frio: 0 };
  moedas.sort((a, b) => ordem[b.temp] - ordem[a.temp] || b.vol1h - a.vol1h);
  let n = 0;
  for (const h of moedas) if (!h.motivo) { if (n < LIMITES.radar.max) { h.radar = true; h.motivo = 'no radar'; n++; } else h.motivo = 'radar cheio'; }
  return { t: agora, moedas, falhas };
}

// por que uma moeda em alta NÃO entra no radar ('' = pode entrar)
export function vetoRadar(h: Hype): string {
  if (h.temp === 'frio') return 'fria: pouco negócio na última hora';
  if (h.liqUsd < LIMITES.radar.liqUsd) return `liquidez de só US$ ${Math.round(h.liqUsd / 1000)} mil`;
  if (h.mcapUsd < LIMITES.radar.mcapUsd) return 'valor de mercado pequeno demais';
  if (h.imitacao) return 'imitação: outra moeda com o mesmo símbolo tem mais liquidez';
  if (h.idadeH < 168 && h.mcapUsd > 5e8) return 'valor de mercado irreal para uma moeda de menos de 7 dias';
  if (h.mcapUsd > 5e9 || (h.mcapUsd && h.liqUsd > h.mcapUsd)) return 'números inconsistentes (valor de mercado irreal)';
  if (h.mcapUsd && h.vol1h > h.mcapUsd * 15) return `volume de 1 h ${Math.round(h.vol1h / h.mcapUsd)}× o valor da moeda: negociação artificial`;
  if (h.var1h <= -40) return `despencando (${h.var1h.toFixed(0)}% na hora)`;
  if (h.compradores != null && h.vendedores != null && h.compradores >= 200 && h.vendedores < h.compradores * 0.05) return `só ${h.vendedores} carteiras vendendo para ${h.compradores} comprando: venda pode estar travada`;
  if (h.compras1h > 0 && h.vendas1h === 0) return 'ninguém conseguiu vender na última hora';
  return '';
}

export const paraRadar = (h: Hype, desde: number): Radar => ({ temp: h.temp, desde, vol1h: h.vol1h, txns1h: h.txns1h, var1h: h.var1h, var5m: 0, compras5m: 0, vendas5m: 0 });
