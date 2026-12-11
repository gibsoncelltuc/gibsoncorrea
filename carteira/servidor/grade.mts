// Grid (grade) e rebalanceamento em conta demo, com preço real a cada 5 s (DexScreener) e taxa real de corretora (DEX).
// Uso: NODE_USE_ENV_PROXY=1 ATE=2026-12-10T12:00:00Z PASTA=./dados-grade SAIDA=RELATORIO_GRADE.md npx tsx servidor/grade.mts
// CONTINUAR=1 retoma do estado salvo (a máquina pode reiniciar).
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';

const PASTA = process.env.PASTA || './dados-grade', SAIDA = process.env.SAIDA || 'RELATORIO_GRADE.md';
mkdirSync(PASTA, { recursive: true });
writeFileSync(PASTA + '/pid', String(process.pid));

// pares mais líquidos (DexScreener) — moedas grandes, onde o robô de grade costuma ser usado
const ATIVOS: Record<string, string> = {
  SOL: 'Czfq3xZZDmsdGdUyrNLtRhGc47cXcZtLG4crryfu44zE', // SOL/USDC Orca, ~US$ 14 mi de liquidez
  POPCAT: 'FRhB8L7Y9Qq41qZXYLtC2nw8An1RJfLLxRF2x9RwLLMo', // POPCAT/SOL Raydium, ~US$ 2 mi
  BONK: '5zpyutJu9ee6jFymDGoK7F6S5Kczqtc9FomP3ueKuyA9', // BONK/SOL Orca, ~US$ 185 mil
};
// segundo par de cada moeda: o preço do par principal só vale se o segundo concordar (até 2%)
// (10/12: o par POPCAT/SOL deu picos falsos de até +11% que o par POPCAT/USDC não teve)
const CONFERE: Record<string, string> = {
  SOL: '3ucNos4NbumPLZNWztqGHNFFgkHeRMBQAVemeeomsUxv', // SOL/USDC Raydium
  POPCAT: 'HBS7a3br8GMMWuqVa7VB3SMFa7xVi1tSFdoF5w4ZZ3kS', // POPCAT/USDC Raydium
  BONK: '31p1hptjhFo6ZD8oBqkfutNXQKGGPyi7YcEAfsyKW777', // BONK/USDC Meteora
};
let discordou = 0;
const TAXA = 0.003; // 0,25% da corretora (pool) + ~0,05% de deslizamento em ordens pequenas
const TX = 0.002;
const TAXA_PERP = 0.0005; // taxa de mercado num perpétuo (Drift/Binance ~0,05%); o juro de financiamento (funding) não entra // custo da transação na rede Solana, em US$
const CAPITAL = 120; // US$ por robô (≈ 2 SOL)

type Faixa = { compra: number; venda: number; estado: 'dinheiro' | 'moeda'; usd: number; moedas: number };
type Robo = {
  id: string; ativo: string; tipo: 'grade' | 'rebal'; nome: string; desc: string;
  p0: number; usd: number; moedas: number; negocios: number; ciclos: number; taxas: number; lucroCiclos: number;
  faixas?: Faixa[]; limite?: number; minP: number; maxP: number; fora: number; amostras: number;
  taxa?: number; taxaPerp?: number; // robôs "taxa baixa": pool concentrado de 0,05% (Orca/Raydium) e hedge na Hyperliquid (0,015% com ordem limitada)
  hodlUsd: number; hodlMoedas: number; // comparação: 50/50 parado, sem negociar
  hedge?: boolean; vendido?: number; pnlHedge?: number; pAnt?: number; // grid com hedge: venda a descoberto (futuro perpétuo) do tamanho da moeda em carteira
};

const ant = process.env.CONTINUAR && existsSync(PASTA + '/estado.json') ? JSON.parse(readFileSync(PASTA + '/estado.json', 'utf8')) : null;
let robos: Robo[] = ant?.robos || [];
const inicio: number = ant?.inicio || Date.now();

async function precos(): Promise<Record<string, number>> {
  const r = await fetch('https://api.dexscreener.com/latest/dex/pairs/solana/' + [...Object.values(ATIVOS), ...Object.values(CONFERE)].join(','), { signal: AbortSignal.timeout(8000) });
  const d = await r.json();
  const out: Record<string, number> = {};
  const de = (end: string) => { const p = (d.pairs || []).find((x: any) => x.pairAddress === end); return p && +p.priceUsd > 0 ? +p.priceUsd : 0; };
  for (const [k, end] of Object.entries(ATIVOS)) {
    const a = de(end), b = de(CONFERE[k]);
    if (!a || !b) continue; // sem os dois preços, pula esta leitura
    if (Math.abs(a / b - 1) > 0.02) { discordou++; continue; } // os dois pares discordam: preço suspeito, não negocia
    out[k] = a;
  }
  return out;
}

function compra(r: Robo, usd: number, p: number) { const T = r.taxa ?? TAXA; const m = (usd * (1 - T) - TX) / p; r.taxas += usd * T + TX; r.negocios++; return m; }
function venda(r: Robo, moedas: number, p: number) { const T = r.taxa ?? TAXA; const bruto = moedas * p; r.taxas += bruto * T + TX; r.negocios++; return bruto * (1 - T) - TX; }

function criar(ativo: string, p: number, barato = false) {
  const TB = barato ? 0.0005 : TAXA, suf = barato ? ' — taxa baixa 0,05%' : '';
  const base = (id: string, tipo: Robo['tipo'], nome: string, desc: string): Robo => ({ id, ativo, tipo, nome, desc, p0: p, usd: 0, moedas: 0, negocios: 0, ciclos: 0, taxas: 0, lucroCiclos: 0, minP: p, maxP: p, fora: 0, amostras: 0, hodlUsd: CAPITAL / 2, hodlMoedas: (CAPITAL / 2 * (1 - TB) - TX) / p, ...(barato ? { taxa: 0.0005, taxaPerp: 0.00015 } : {}) }); // o parado também paga a compra
  const grade = (id: string, faixaPct: number, n: number, hedge = false) => {
    const r = base(id, 'grade', `Grid ±${faixaPct * 100}% em ${n} degraus${hedge ? ' com hedge' : ''}${suf}`, `${hedge ? 'grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; ' : ''}${n} degraus geométricos entre −${faixaPct * 100}% e +${faixaPct * 100}% do preço inicial (degrau de ~${((Math.pow((1 + faixaPct) / (1 - faixaPct), 1 / n) - 1) * 100).toFixed(2)}%); compra quando cai um degrau, vende quando sobe um`);
    const lo = p * (1 - faixaPct), hi = p * (1 + faixaPct), k = Math.pow(hi / lo, 1 / n), q = CAPITAL / n;
    r.faixas = [];
    for (let i = 0; i < n; i++) {
      const L = lo * Math.pow(k, i), H = L * k;
      // faixa acima do preço atual começa com moeda (comprada agora, à venda no topo da faixa); abaixo, com dinheiro esperando o fundo
      if (L >= p) { const m = compra(r, q, p); r.faixas.push({ compra: L, venda: H, estado: 'moeda', usd: 0, moedas: m }); }
      else r.faixas.push({ compra: L, venda: H, estado: 'dinheiro', usd: q, moedas: 0 });
    }
    r.negocios = 0; // a compra inicial não conta como operação da estratégia (a taxa dela conta)
    if (hedge) { r.hedge = true; r.vendido = 0; r.pnlHedge = 0; r.pAnt = p; ajustaHedge(r, p); }
    return r;
  };
  const rebal = (id: string, lim: number) => {
    const r = base(id, 'rebal', `Rebalanceamento a cada ${lim * 100}% de desvio`, `metade em ${ativo}, metade em dólar; quando a parte em ${ativo} passa de ${(50 + lim * 100).toFixed(0)}% ou cai abaixo de ${(50 - lim * 100).toFixed(0)}% do total, volta para 50/50 (vende na alta, compra na baixa)`);
    r.limite = lim; r.usd = CAPITAL / 2; r.moedas = compra(r, CAPITAL / 2, p); r.negocios = 0;
    return r;
  };
  if (barato) return [grade(`${ativo}-b02`, 0.01, 10), grade(`${ativo}-b05`, 0.03, 12), grade(`${ativo}-b1`, 0.05, 10), grade(`${ativo}-b02h`, 0.01, 10, true), grade(`${ativo}-b05h`, 0.03, 12, true)];
  return [grade(`${ativo}-g05`, 0.03, 12), grade(`${ativo}-g1`, 0.05, 10), grade(`${ativo}-g2`, 0.10, 10), grade(`${ativo}-g1h`, 0.05, 10, true), grade(`${ativo}-g2h`, 0.10, 10, true), rebal(`${ativo}-r1`, 0.01), rebal(`${ativo}-r3`, 0.03)];
}

function ajustaHedge(r: Robo, p: number) {
  const alvo = r.faixas!.reduce((a, x) => a + x.moedas, 0);
  const d = Math.abs(alvo - r.vendido!) * p;
  if (d > 0.01) { const TP = r.taxaPerp ?? TAXA_PERP; r.taxas += d * TP; r.pnlHedge! -= d * TP; r.vendido = alvo; }
}
function passo(r: Robo, p: number) {
  if (r.hedge) { r.pnlHedge! += r.vendido! * (r.pAnt! - p); r.pAnt = p; }
  r.amostras++; r.minP = Math.min(r.minP, p); r.maxP = Math.max(r.maxP, p);
  if (r.tipo === 'grade') {
    const f = r.faixas!;
    if (p < f[0].compra || p > f[f.length - 1].venda) r.fora++;
    for (const x of f) {
      // ordem limitada: compra exatamente no degrau e vende exatamente no degrau de cima (11/12: preencher no preço do
      // momento, que às vezes já tinha passado do degrau, inflava o lucro em ~3x — um robô de verdade não ganha esse pulo)
      if (x.estado === 'dinheiro' && p <= x.compra) { x.moedas = compra(r, x.usd, x.compra); x.usd = 0; x.estado = 'moeda'; }
      else if (x.estado === 'moeda' && p >= x.venda) {
        const usd = venda(r, x.moedas, x.venda);
        const custo = CAPITAL / f.length; r.lucroCiclos += usd - custo; r.ciclos++;
        x.usd = usd; x.moedas = 0; x.estado = 'dinheiro';
      }
    }
    if (r.hedge) ajustaHedge(r, p);
  } else {
    const vm = r.moedas * p, tot = vm + r.usd, w = vm / tot;
    if (Math.abs(w - 0.5) > r.limite!) {
      const alvo = tot / 2;
      if (vm > alvo) { const m = (vm - alvo) / p; r.moedas -= m; r.usd += venda(r, m, p); }
      else { const u = alvo - vm; r.usd -= u; r.moedas += compra(r, u, p); }
      r.ciclos++;
    }
  }
}
function valor(r: Robo, p: number) {
  if (r.tipo === 'grade') return r.faixas!.reduce((a, x) => a + x.usd + x.moedas * p, 0) + (r.pnlHedge || 0);
  return r.usd + r.moedas * p;
}

const ult: Record<string, number> = ant?.ult || {};
let erros = 0, buracos = 0, ultimoOk = Date.now(), ignorados = 0;
const suspeito: Record<string, number> = {};
async function tique() {
  let pr: Record<string, number>;
  try { pr = await precos(); } catch { erros++; return; }
  if (Date.now() - ultimoOk > 60000) buracos++;
  ultimoOk = Date.now();
  // preço maluco (na noite de 09/12 a DexScreener mandou SOL a +107% por um instante e a grade "vendeu" nele):
  // salto de mais de 15% só vale se a leitura seguinte confirmar (diferença de até 3%)
  for (const [a, p] of Object.entries(pr)) {
    if (ult[a] && Math.abs(p / ult[a] - 1) > 0.15 && !(suspeito[a] && Math.abs(p / suspeito[a] - 1) < 0.03)) { suspeito[a] = p; ignorados++; delete pr[a]; }
    else delete suspeito[a];
  }
  for (const [a, p] of Object.entries(pr)) {
    ult[a] = p;
    if (!robos.some((r) => r.ativo === a)) robos.push(...criar(a, p));
    if (!robos.some((r) => r.ativo === a && r.taxa)) robos.push(...criar(a, p, true)); // entram no meio do teste: começam do preço de agora
  }
  for (const r of robos) if (pr[r.ativo]) passo(r, pr[r.ativo]);
}

const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const sg = (v: number, d = 2) => `${v >= 0 ? '+' : ''}${br(v, d)}`;
function relatorio(fim = false) {
  const agora = Date.now();
  const linhas = robos.map((r) => {
    const p = ult[r.ativo]; const v = valor(r, p); const hodl = r.hodlUsd + r.hodlMoedas * p;
    return { r, v, hodl, luc: v - CAPITAL, vsHodl: v - hodl, mov: p / r.p0 - 1 };
  }).sort((a, b) => b.luc - a.luc);
  const L = [
    `# Grid, grid com hedge e rebalanceamento — ${new Date(inicio).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} até ${new Date(agora).toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo' })}${fim ? ' (fim)' : ' (parcial)'}`, '',
    `Conta demo de US$ ${CAPITAL} por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de ${br(TAXA * 100)}% por negócio + US$ ${br(TX, 3)} de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).`, '',
    'Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%). Grid negocia com ordem limitada: compra e vende exatamente no preço do degrau (sem ganhar o pulo do preço).', '',
    '| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |',
    '|---|---|---|---|---|---|---|---|---|---|---|---|---|',
    ...linhas.map((x, i) => `| ${i + 1} | ${x.r.ativo} | ${x.r.nome} | ${x.r.negocios} | ${x.r.ciclos} | ${br(x.r.taxas)} | ${br(x.v)} | **${sg(x.luc)}** | ${sg((x.luc / CAPITAL) * 100)}% | ${sg(x.hodl - CAPITAL)} | ${sg(x.vsHodl)} | ${sg(x.mov * 100, 1)}% (mín ${sg((x.r.minP / x.r.p0 - 1) * 100, 1)}%, máx ${sg((x.r.maxP / x.r.p0 - 1) * 100, 1)}%) | ${x.r.tipo === 'grade' ? Math.round((x.r.fora / Math.max(1, x.r.amostras)) * 100) + '%' : '-'} |`),
    '', `Falhas de leitura de preço: ${erros}; pausas de mais de 1 min: ${buracos}; preços malucos ignorados: ${ignorados}; leituras em que os dois pares discordaram (ignoradas): ${discordou}.`, '',
    '## O que cada robô faz', '',
    ...[...new Map(robos.map((r) => [r.nome, r.desc.replace(new RegExp(r.ativo, 'g'), 'o ativo')])).entries()].map(([n, d]) => `- **${n}** — ${d}`),
    '',
    '## As contas (por que dá ou não dá lucro)', '',
    '**Grid:** cada ciclo completo (comprar num degrau e vender um degrau acima) rende `degrau − 2 × taxa`. Com taxa de 0,3%: degrau de 0,5% → +0,1% por ciclo; degrau de 1% → +0,4%; degrau de 2% → +1,4%. Na pump.fun a taxa é ~1,75% por lado (3,5% ida e volta), então lá o grid só empataria com degraus acima de 3,5% — por isso aqui ele roda em moedas grandes de corretora (SOL, POPCAT, BONK).',
    '',
    '**Lucro do grid = (nº de ciclos × lucro por ciclo) + o que o preço fez com a parte em moeda.** Se o preço só cai, o grid vai comprando até ficar 100% em moeda e perde junto com o preço (perde menos que comprar tudo no início). Se só sobe e sai da faixa, ele vende tudo cedo e deixa de ganhar a alta. Ele ganha em mercado que sobe e desce dentro da faixa.',
    '',
    '**Grid com hedge:** o mesmo grid, mas com uma venda a descoberto (contrato perpétuo) do tamanho exato da moeda que o grid tem. Se o preço cai, o grid perde e o hedge ganha o mesmo; se sobe, o contrário. Sobra o lucro dos degraus menos as taxas (0,05% a cada ajuste do hedge). O "parado 50/50" não serve de comparação para ele: o certo é comparar com zero (não fazer nada). Custo que a simulação não inclui: o juro do perpétuo (funding), que pode ser a favor ou contra (em geral ±0,01% a cada 8 h).',
    '',
    '**Rebalanceamento:** mantém 50/50; vende quando a moeda sobe, compra quando cai. Ganha do "parado 50/50" quando o preço vai e volta (o famoso "bônus de rebalanceamento" ≈ ¼ × variância); perde quando o preço vai numa direção só, e cada ajuste paga 0,3%.',
    '',
    '**Para ser lucrativo de verdade o robô precisa:** lucro > 0 E lucro maior que "parado 50/50". Uma noite é pouca amostra.',
  ];
  writeFileSync(SAIDA, L.join('\n') + '\n');
}
const salvar = () => writeFileSync(PASTA + '/estado.json', JSON.stringify({ inicio, robos, ult }));

if (ant) console.log(new Date().toISOString().slice(11, 19), '[retomou] grade/rebalanceamento depois de reinício');
await tique();
setInterval(tique, 5000);
setInterval(salvar, 60000);
setInterval(() => relatorio(), 600000);
setTimeout(() => relatorio(), 15000);
const dur = process.env.ATE ? Math.max(60000, Date.parse(process.env.ATE) - Date.now()) : 12 * 3600000;
setTimeout(() => { salvar(); relatorio(true); process.exit(0); }, dur);
for (const s of ['SIGTERM', 'SIGINT'] as const) process.on(s, () => { salvar(); relatorio(); process.exit(0); });
