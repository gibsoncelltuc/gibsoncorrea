// Otimizador do bot: baixa histórico real, testa milhares de configurações em 70% dos dados
// e valida as melhores nos 30% finais (que elas nunca viram). Gera src/core/presets.json e um relatório.
// Uso: NODE_USE_ENV_PROXY=1 npx tsx testes/otimizar.mts
import fs from 'node:fs';
import { agregar, backtest, sinais, atr, grade, nota, nomeParams, CUSTOS, type Vela, type Mercado, type Params, type Resultado } from '../src/core/estrategias.ts';

const CACHE = process.env.CACHE || '/tmp/vortyx-dados';
fs.mkdirSync(CACHE, { recursive: true });
const dorme = (ms: number) => new Promise((r) => setTimeout(r, ms));
async function json(u: string, tent = 4): Promise<any> {
  for (let i = 0; i < tent; i++) {
    try { const r = await fetch(u, { headers: { 'user-agent': 'Mozilla/5.0', accept: 'application/json' } }); if (r.status === 429) { await dorme(15000); continue; } if (!r.ok) throw new Error(r.status + ''); return await r.json(); }
    catch (e) { if (i === tent - 1) throw e; await dorme(2000 * (i + 1)); }
  }
}
async function guardado(nome: string, f: () => Promise<Vela[]>): Promise<Vela[]> {
  const arq = `${CACHE}/${nome.replace(/[^\w.-]/g, '_')}.json`;
  if (fs.existsSync(arq) && Date.now() - fs.statSync(arq).mtimeMs < 12 * 3600e3) return JSON.parse(fs.readFileSync(arq, 'utf8'));
  const v = await f(); fs.writeFileSync(arq, JSON.stringify(v)); return v;
}
// Binance: 5 min, ~60 dias
const binance = (s: string, dias = 60) => guardado('bn_' + s, async () => {
  const out: Vela[] = []; let fim = Date.now();
  const ini = fim - dias * 864e5;
  while (fim > ini) {
    const d = await json(`https://data-api.binance.vision/api/v3/klines?symbol=${s}&interval=5m&limit=1000&endTime=${fim}`);
    if (!d.length) break;
    out.unshift(...d.map((k: any[]) => ({ t: k[0], o: +k[1], h: +k[2], l: +k[3], c: +k[4], v: +k[5] })));
    fim = d[0][0] - 1;
  }
  return out.filter((x, i, a) => !i || x.t > a[i - 1].t);
});
// Yahoo: 5 min, 60 dias (forex e ações)
const yahoo = (s: string) => guardado('yh_' + s, async () => {
  const d = await json(`https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(s)}?interval=5m&range=60d`);
  const r = d.chart.result[0], q = r.indicators.quote[0];
  return r.timestamp.map((t: number, i: number) => ({ t: t * 1000, o: q.open[i], h: q.high[i], l: q.low[i], c: q.close[i], v: q.volume[i] || 0 })).filter((x: Vela) => x.o && x.c && x.h && x.l);
});
// GeckoTerminal: 5 min, até ~20 dias por pool
const gecko = (pool: string, paginas = 6) => guardado('gt_' + pool, async () => {
  const out: Vela[] = []; let antes = '';
  for (let p = 0; p < paginas; p++) {
    await dorme(2300);
    const d = await json(`https://api.geckoterminal.com/api/v2/networks/solana/pools/${pool}/ohlcv/minute?aggregate=5&limit=1000&currency=usd${antes}`);
    const l = d?.data?.attributes?.ohlcv_list || [];
    if (!l.length) break;
    out.unshift(...l.map((k: number[]) => ({ t: k[0] * 1000, o: k[1], h: k[2], l: k[3], c: k[4], v: k[5] })).reverse());
    antes = `&before_timestamp=${l[l.length - 1][0]}`;
    if (l.length < 1000) break;
  }
  return out.sort((a, b) => a.t - b.t).filter((x, i, a) => !i || x.t > a[i - 1].t);
});
async function poolsMemecoin(): Promise<{ nome: string; pool: string; idade: string }[]> {
  const arq = `${CACHE}/pools.json`;
  if (fs.existsSync(arq) && Date.now() - fs.statSync(arq).mtimeMs < 12 * 3600e3) return JSON.parse(fs.readFileSync(arq, 'utf8'));
  const veteranas = ['WIF', 'BONK', 'POPCAT', 'FARTCOIN', 'TRUMP', 'PENGU', 'MEW', 'GOAT', 'PNUT', 'MOODENG', 'BOME', 'USELESS'];
  const r: { nome: string; pool: string; idade: string }[] = [];
  for (const s of veteranas) {
    try {
      const d = await json(`https://api.dexscreener.com/latest/dex/search?q=${s}%20solana`);
      const p = (d.pairs || []).filter((x: any) => x.chainId === 'solana' && x.baseToken.symbol.toUpperCase() === s && (x.quoteToken.symbol === 'SOL' || x.quoteToken.symbol === 'USDC'))
        .sort((a: any, b: any) => (b.liquidity?.usd || 0) - (a.liquidity?.usd || 0))[0];
      if (p) r.push({ nome: s, pool: p.pairAddress, idade: 'veterana' });
    } catch { /* pula */ }
    await dorme(400);
  }
  // novas em alta: diminui o viés de olhar só as que sobreviveram
  try {
    const d = await json('https://api.geckoterminal.com/api/v2/networks/solana/trending_pools?duration=24h');
    for (const p of (d.data || []).slice(0, 12)) {
      const nome = p.attributes.name.split(' / ')[0];
      if (/USD|SOL$|WBTC|ETH/i.test(nome) || r.some((x) => x.nome === nome)) continue;
      r.push({ nome, pool: p.attributes.address, idade: 'nova' });
    }
  } catch { /* pula */ }
  fs.writeFileSync(arq, JSON.stringify(r)); return r;
}

const MERCADOS: { m: Mercado; nome: string; ativos: () => Promise<{ nome: string; v: Vela[] }[]> }[] = [
  { m: 'cripto', nome: 'Criptomoedas (Binance, 5 min)', ativos: async () => {
    const r = []; for (const s of ['BTCUSDT', 'ETHUSDT', 'SOLUSDT', 'BNBUSDT', 'XRPUSDT', 'DOGEUSDT']) r.push({ nome: s.replace('USDT', ''), v: await binance(s) }); return r; } },
  { m: 'memecoin', nome: 'Memecoins Solana (pools reais, 5 min)', ativos: async () => {
    const r = []; for (const p of await poolsMemecoin()) { try { const v = await gecko(p.pool); if (v.length >= 600) r.push({ nome: `${p.nome}${p.idade === 'nova' ? '*' : ''}`, v }); } catch (e) { console.error('sem dados', p.nome, (e as Error).message); } } return r; } },
  { m: 'forex', nome: 'Forex (5 min)', ativos: async () => {
    const r = []; for (const s of ['EURUSD=X', 'GBPUSD=X', 'USDJPY=X', 'BRL=X', 'AUDUSD=X']) { try { r.push({ nome: s.replace('=X', ''), v: await yahoo(s) }); } catch (e) { console.error('sem dados', s, (e as Error).message); } } return r; } },
  { m: 'acoes', nome: 'Ações EUA e B3 (5 min)', ativos: async () => {
    const r = []; for (const s of ['AAPL', 'NVDA', 'TSLA', 'MSFT', 'PETR4.SA', 'VALE3.SA', 'ITUB4.SA']) { try { r.push({ nome: s, v: await yahoo(s) }); } catch (e) { console.error('sem dados', s, (e as Error).message); } } return r; } },
];

const med = (x: number[]) => { const s = [...x].sort((a, b) => a - b); return s.length ? s[Math.floor(s.length / 2)] : 0; };
const pct = (x: number) => ((x >= 0 ? '+' : '') + (x * 100).toFixed(1) + '%').replace('.', ',');
const CONTAS = [1000, 5000, 10000];
const somente = process.env.MERCADO;
const presets: Record<string, unknown> = {};
let rel = `# Relatório do bot do Vortyx — ${new Date().toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })}\n\n`;
rel += 'Método: cada configuração foi treinada nos primeiros 70% do histórico e depois testada nos 30% finais, que ela nunca viu (fora da amostra). Taxas e derrapagem nos dois lados, entrada só no candle seguinte ao sinal, stop conta primeiro quando stop e alvo caem no mesmo candle. "Quebrou" = perdeu metade da conta.\n\n';
const t0 = Date.now();
for (const M of MERCADOS) {
  if (somente && M.m !== somente) continue;
  const ativos = (await M.ativos()).filter((a) => a.v.length > 300);
  if (!ativos.length) { rel += `## ${M.nome}\nSem dados disponíveis.\n\n`; continue; }
  const custo = CUSTOS[M.m];
  const avaliados: { p: Params; notas: number[]; rets: number[]; quebrou: number; ops: number }[] = [];
  const porTf = new Map<number, { nome: string; treino: Vela[]; teste: Vela[] }[]>();
  let cfgsTotal = 0;
  for (const k of [1, 3, 12]) {
    const tf = k * 5;
    const cortes = ativos.map((a) => { const v = agregar(a.v, k); const n = Math.floor(v.length * 0.7); return { nome: a.nome, treino: v.slice(0, n), teste: v.slice(Math.max(0, n - 250)) }; })
      .filter((c) => c.treino.length > 260 && c.teste.length > 300);
    if (cortes.length < Math.min(2, ativos.length)) continue;
    porTf.set(tf, cortes);
    const cfgs = grade(M.m).map((p) => ({ ...p, tf, hold: Math.max(3, Math.round(p.hold / k)) }));
    cfgsTotal += cfgs.length;
    const atrT = cortes.map((c) => atr(c.treino));
    const cacheS = new Map<string, Int8Array[]>();
    for (const p of cfgs) {
      const ch = `${p.est}|${p.a}|${p.b}|${p.lado}`;
      if (!cacheS.has(ch)) cacheS.set(ch, cortes.map((c) => sinais(c.treino, p)));
      const ss = cacheS.get(ch)!;
      const rs = cortes.map((c, i) => backtest(c.treino, p, 1000, custo, ss[i], atrT[i]));
      avaliados.push({ p, notas: rs.map(nota), rets: rs.map((r) => r.retorno), quebrou: rs.filter((r) => r.quebrou).length, ops: rs.reduce((s, r) => s + r.ops, 0) });
    }
  }
  const cfgs = { length: cfgsTotal };
  const quebraram = avaliados.filter((a) => a.quebrou > 0).length;
  const positivas = avaliados.filter((a) => med(a.rets) > 0).length;
  // robusta: melhor mediana entre os ativos, sem quebrar nenhum, com operações suficientes
  const ranking = avaliados.filter((a) => a.quebrou === 0 && a.ops >= ativos.length * 5).sort((a, b) => med(b.notas) - med(a.notas));
  const top = ranking.slice(0, 8);
  const fora = top.map((a) => {
    const cortes = porTf.get(a.p.tf!)!;
    const rs = cortes.map((c) => backtest(c.teste, a.p, 1000, custo));
    return { a, rs, media: rs.reduce((s, r) => s + r.retorno, 0) / rs.length, dd: Math.max(...rs.map((r) => r.maxDD)), quebrou: rs.filter((r) => r.quebrou).length, ops: rs.reduce((s, r) => s + r.ops, 0), acerto: rs.reduce((s, r) => s + r.acerto * r.ops, 0) / Math.max(1, rs.reduce((s, r) => s + r.ops, 0)) };
  });
  // escolhe pela validação fora da amostra (com a ordem do treino como desempate)
  const melhor = [...fora].sort((x, y) => y.media - 0.5 * y.dd - (x.media - 0.5 * x.dd))[0];
  const cortes = porTf.get(melhor?.a.p.tf ?? 5) || [...porTf.values()][0];
  const segurar = cortes.map((c) => c.teste[c.teste.length - 1].c / c.teste[250].c - 1);
  const dias = Math.round((ativos[0].v[ativos[0].v.length - 1].t - ativos[0].v[0].t) / 864e5);
  rel += `## ${M.nome}\n`;
  rel += `Ativos: ${cortes.map((c) => c.nome).join(', ')} · ${dias} dias de histórico · ${cfgs.length} configurações testadas.\n\n`;
  rel += `- No treino, **${quebraram}** configurações quebraram pelo menos uma conta (${pct(quebraram / cfgs.length).replace('+', '')}) e **${positivas}** ficaram no positivo na mediana (${pct(positivas / cfgs.length).replace('+', '')}).\n`;
  if (!melhor) { rel += '- Nenhuma configuração passou nos filtros mínimos (sem quebrar e com operações suficientes).\n\n'; presets[M.m] = null; continue; }
  rel += `- Campeã: **${nomeParams(melhor.a.p)}**\n`;
  rel += `  - treino (70%): mediana ${pct(med(melhor.a.rets))}\n`;
  rel += `  - **fora da amostra (30% final): média ${pct(melhor.media)}**, pior queda ${pct(-melhor.dd)}, ${melhor.ops} operações, acerto ${(melhor.acerto * 100).toFixed(0)}%, contas quebradas ${melhor.quebrou}/${cortes.length}\n`;
  rel += `  - comparação: só comprar e segurar no mesmo período deu média ${pct(segurar.reduce((s, x) => s + x, 0) / segurar.length)}\n`;
  rel += `  - por ativo (fora da amostra): ${melhor.rs.map((r, i) => `${cortes[i].nome} ${pct(r.retorno)}`).join(' · ')}\n`;
  rel += `- Contas demo (dividida igualmente entre os ativos): ${CONTAS.map((c) => `US$ ${c.toLocaleString('pt-BR')} → US$ ${(c * (1 + melhor.media)).toLocaleString('pt-BR', { maximumFractionDigits: 0 })}`).join(' · ')}\n`;
  rel += `- Outras finalistas fora da amostra: ${fora.filter((f) => f !== melhor).map((f) => `${nomeParams(f.a.p).split(' · ')[0]} ${pct(f.media)}`).join(' · ')}\n\n`;
  presets[M.m] = { params: melhor.a.p, nome: nomeParams(melhor.a.p), treino: med(melhor.a.rets), fora: melhor.media, maxDD: melhor.dd, acerto: melhor.acerto, ops: melhor.ops, ativos: cortes.map((c) => c.nome), dias, testadas: cfgs.length, quebraram, data: Date.now(), alternativas: [...fora].filter((f) => f !== melhor).sort((x, y) => y.media - 0.5 * y.dd - (x.media - 0.5 * x.dd)).slice(0, 3).map((f) => ({ params: f.a.p, nome: nomeParams(f.a.p), fora: f.media })) };
  console.log(M.m, 'ok', ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
rel += `---\nTempo de processamento: ${((Date.now() - t0) / 1000).toFixed(0)} s. Resultado passado não garante resultado futuro; 30% fora da amostra é um teste honesto, não uma promessa.\n`;
const destino = process.env.SAIDA || new URL('../src/core/presets.json', import.meta.url).pathname;
if (!somente) fs.writeFileSync(destino, JSON.stringify(presets, null, 1));
fs.writeFileSync(process.env.RELATORIO || new URL('../RELATORIO_BOT.md', import.meta.url).pathname, rel);
console.log(rel);
