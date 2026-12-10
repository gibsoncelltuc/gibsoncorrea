// PENEIRA de estratégias (demo): várias estratégias de robôs de memecoin achadas na pesquisa, cada uma com a sua conta
// de 2 SOL, 0,1 SOL por operação, todas as taxas, operando AO MESMO TEMPO nas mesmas moedas, em alta frequência.
// Roda sozinho até ATE e escreve RELATORIO_PENEIRA.md a cada 10 min (e no fim). Retoma se a máquina reiniciar (CONTINUAR=1).
// Uso: NODE_USE_ENV_PROXY=1 ATE=2026-12-09T15:00:00Z PASTA=./dados-peneira npx tsx servidor/peneira.mts
import { writeFileSync, readFileSync, existsSync, mkdirSync } from 'node:fs';
import { Motor } from '../src/core/motorScalp';
import { ESTILOS, type Estilo, type Conta, type Fechada } from '../src/core/scalp';

const base = { janelaS: 30, minCompras: 0, minEntradaSol: 0, subidaMin: 0, subidaMax: 0, protege: 0, notaMin: 55, mcapMin: 25, mcapMax: 400, idadeMaxMin: 120, tempMin: 'frio' as const };
const PENEIRA: Estilo[] = [
  // 1) "sniper paciente" (bots de replay make.fun): compra perto do preço de criação nos 2 primeiros minutos, alvo +25%, stop −8%, stop móvel, 5 min
  { ...base, id: 'p01', nome: 'Sniper paciente', desc: 'até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu', tipo: 'cedo', compradores: 3, idadeMaxS: 120, mcapMax: 40, alvo: 0.25, stop: 0.08, tempoS: 300, trailAtiva: 0.10, trail: 0.10, ignoraDev: true },
  // 2) "completion rider" / graduação: moeda perto de se formar na curva com dinheiro entrando
  { ...base, id: 'p02', nome: 'Graduação', desc: 'moeda já com 250–385 SOL de valor na curva (70–95% do caminho para se formar), +1 SOL líquido em 30 s; alvo +25%, stop −10%, até 10 min', tipo: 'graduacao', compradores: 20, idadeMinS: 60, fluxoMin: 1, mcapMin: 250, mcapMax: 385, alvo: 0.25, stop: 0.10, tempoS: 600 },
  { ...base, id: 'p03', nome: 'Graduação com stop móvel', desc: 'curva com 180–385 SOL, +2 SOL líquido em 30 s; stop −12%, depois de +8% sai se devolver 8% do pico, até 15 min', tipo: 'graduacao', compradores: 15, idadeMinS: 60, fluxoMin: 2, mcapMin: 180, mcapMax: 385, alvo: 1, stop: 0.12, tempoS: 900, trailAtiva: 0.08, trail: 0.08 },
  // 3) a do teste de ontem, sem sair pelo criador (24 de 36 saídas da noite foram "criador vendeu")
  { ...base, id: 'p04', nome: 'Nascimento evoluído sem saída do criador', desc: 'mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo', tipo: 'cedo', compradores: 5, idadeMaxS: 30, janelaS: 20, idadeMaxMin: 2, fluxoMin: 2, baleiaMax: 0.3, alvo: 0.08, stop: 0.30, tempoS: 60, parcial: true, ignoraDev: true },
  // 4) filtro de criador (estudo de 693 mil lançamentos: histórico/participação do criador muda a chance de formar)
  { ...base, id: 'p05', nome: 'Nascimento com criador limpo', desc: 'mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero', tipo: 'cedo', compradores: 5, idadeMaxS: 30, janelaS: 20, idadeMaxMin: 2, fluxoMin: 2, baleiaMax: 0.3, devMax: 0.05, alvo: 0.08, stop: 0.30, tempoS: 60, parcial: true },
  // 5) momento com escada de saída (repositórios de bots de momento: metade no alvo, resto com stop móvel de 25%)
  { ...base, id: 'p06', nome: 'Momento com escada', desc: 'compra força (15+ compras e 4+ SOL em 40 s, preço +8% a +45%); metade a +30%, resto com stop móvel de 25%; stop −15%, até 10 min', tipo: 'momento', janelaS: 40, minCompras: 15, minEntradaSol: 4, subidaMin: 0.08, subidaMax: 0.45, mcapMin: 40, alvo: 0.30, stop: 0.15, tempoS: 200, parcial: true, trailAtiva: 0.3, trail: 0.25, ignoraDev: true },
  // 6) copy/momento com stop móvel largo (30%) — "stops apertados são acionados pelo ruído"
  { ...base, id: 'p07', nome: 'Momento com stop móvel largo', desc: 'mesma entrada de força; sem alvo fixo; stop −20%; depois de +15% sai se devolver 30% do pico; até 15 min', tipo: 'momento', janelaS: 40, minCompras: 15, minEntradaSol: 4, subidaMin: 0.08, subidaMax: 0.45, mcapMin: 40, alvo: 5, stop: 0.20, tempoS: 900, trailAtiva: 0.15, trail: 0.30, ignoraDev: true },
  // 7) desequilíbrio de fluxo (order-flow imbalance) curto
  { ...base, id: 'p08', nome: 'Fluxo forte curto', desc: '10+ compras e 3+ SOL em 20 s com preço só +3% a +20% (ainda não disparou); alvo +12%, stop −6%, até 2 min', tipo: 'momento', janelaS: 20, minCompras: 10, minEntradaSol: 3, subidaMin: 0.03, subidaMax: 0.2, mcapMin: 30, alvo: 0.12, stop: 0.06, tempoS: 120 },
  // 8) recuo com stop móvel (dip-recovery)
  { ...base, id: 'p09', nome: 'Recuo com stop móvel', desc: 'queda de 20–30% depois de alta de 30–100%; stop −15%; depois de +10% sai se devolver 8%; até 10 min', tipo: 'recuo', queda: 0.2, alta: 0.3, altaMax: 1, compradores: 10, alvo: 2, stop: 0.15, tempoS: 600, trailAtiva: 0.10, trail: 0.08, ignoraDev: true },
  // 9) moedas grandes do radar (já na DEX): recuo raso + stop móvel
  { ...base, id: 'p10', nome: 'Hype com stop móvel', desc: 'radar diário (morno/quente): recuo de 6–14% do topo de 15 min com compras voltando; stop −7%; depois de +4% sai se devolver 4%; até 1 h', tipo: 'hype', queda: 0.06, janelaS: 900, notaMin: 0, mcapMin: 0, mcapMax: Infinity, idadeMaxMin: Infinity, tempMin: 'morno', alvo: 1, stop: 0.07, tempoS: 3600, trailAtiva: 0.04, trail: 0.04, ignoraDev: true },
  { ...base, id: 'p11', nome: 'Hype recuo raso', desc: 'radar diário: recuo de 3–11% do topo de 15 min com compras voltando; alvo +5%, stop −5%, até 30 min', tipo: 'hype', queda: 0.03, janelaS: 900, notaMin: 0, mcapMin: 0, mcapMax: Infinity, idadeMaxMin: Infinity, tempMin: 'morno', alvo: 0.05, stop: 0.05, tempoS: 1800, ignoraDev: true },
  // 10) controle: comprar qualquer lançamento aprovado logo no começo (mede quanto as outras são melhores que o acaso)
  { ...base, id: 'p12', nome: 'Controle (compra qualquer lançamento)', desc: 'qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso', tipo: 'cedo', compradores: 1, idadeMaxS: 20, idadeMaxMin: 2, alvo: 0.20, stop: 0.20, tempoS: 120 },
  // --- as estratégias antigas do robô, com as variáveis ajustadas pelo que os testes mostraram (entraram às 08h30) ---
  { ...base, id: 'p13', nome: 'Recuo rápido ajustado', desc: 'mesma entrada do Recuo rápido; stop mais curto (−12% em vez de −20%, a perda média era −24%), alvo +15%, até 5 min; não sai só pelo criador', tipo: 'recuo', queda: 0.2, alta: 0.3, altaMax: 1, compradores: 10, alvo: 0.15, stop: 0.12, tempoS: 300, ignoraDev: true },
  { ...base, id: 'p14', nome: 'Recuo longo com stop móvel', desc: 'mesma entrada do Recuo longo; stop −15%; depois de +20% sai se devolver 12% do pico; até 15 min', tipo: 'recuo', queda: 0.2, alta: 0.3, altaMax: 1, compradores: 10, alvo: 3, stop: 0.15, tempoS: 900, trailAtiva: 0.2, trail: 0.12, ignoraDev: true },
  { ...base, id: 'p15', nome: 'Nascimento ajustado', desc: 'primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s', tipo: 'cedo', compradores: 10, idadeMaxS: 60, janelaS: 20, idadeMaxMin: 2, fluxoMin: 1, alvo: 0.10, stop: 0.10, tempoS: 45, ignoraDev: true },
  { ...base, id: 'p16', nome: 'Nascimento evoluído (original, referência)', desc: 'exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações', tipo: 'cedo', compradores: 5, idadeMaxS: 30, janelaS: 20, idadeMaxMin: 2, fluxoMin: 2, baleiaMax: 0.3, alvo: 0.08, stop: 0.30, tempoS: 60, parcial: true },
  { ...base, id: 'p17', nome: 'Hype original (referência)', desc: 'o Hype de ontem: recuo de 6–14% do topo de 15 min no radar diário; alvo +6%, stop −7%, até 15 min', tipo: 'hype', queda: 0.06, janelaS: 900, notaMin: 0, mcapMin: 0, mcapMax: Infinity, idadeMaxMin: Infinity, tempMin: 'morno', alvo: 0.06, stop: 0.07, tempoS: 900 },
  { ...base, id: 'p18', nome: 'Momento ajustado', desc: 'força de compra mais cedo (12+ compras e 3+ SOL em 30 s, preço só +5% a +25%); stop −10%; depois de +10% sai se devolver 8%; até 5 min', tipo: 'momento', janelaS: 30, minCompras: 12, minEntradaSol: 3, subidaMin: 0.05, subidaMax: 0.25, mcapMin: 35, alvo: 2, stop: 0.10, tempoS: 300, trailAtiva: 0.10, trail: 0.08, ignoraDev: true },
  // variações para acertar pouco e ganhar mais do que perde (noite de 09/12)
  { ...base, id: 'p19', nome: 'Sniper deixa correr', desc: 'entrada do Sniper paciente; stop −8%; sem alvo fixo: depois de +15% sai se devolver 12% do pico; até 15 min', tipo: 'cedo', compradores: 3, idadeMaxS: 120, mcapMax: 40, alvo: 5, stop: 0.08, tempoS: 900, trailAtiva: 0.15, trail: 0.12, ignoraDev: true },
  { ...base, id: 'p20', nome: 'Criador limpo com stop curto', desc: 'entrada do Nascimento com criador limpo; stop −12% (a perda média era −21%); depois de +15% sai se devolver 10%; até 3 min', tipo: 'cedo', compradores: 5, idadeMaxS: 30, janelaS: 20, idadeMaxMin: 2, fluxoMin: 2, baleiaMax: 0.3, devMax: 0.05, alvo: 5, stop: 0.12, tempoS: 180, trailAtiva: 0.15, trail: 0.10 },
];
// SO=p01,p04,... roda só essas (ex.: refazer as de lançamento)
if (process.env.SO) { const so = process.env.SO.split(','); PENEIRA.splice(0, PENEIRA.length, ...PENEIRA.filter((e) => so.includes(e.id))); }
ESTILOS.splice(0, ESTILOS.length, ...PENEIRA);

const PASTA = process.env.PASTA || './dados-peneira', SAIDA = process.env.SAIDA || 'RELATORIO_PENEIRA.md';
mkdirSync(PASTA, { recursive: true });
// RELATORIO_ATE=ISO: só refaz o relatório final a partir do estado salvo, sem operar
const SO_REL = process.env.RELATORIO_ATE ? Date.parse(process.env.RELATORIO_ATE) : 0;
if (!SO_REL) writeFileSync(PASTA + '/pid', String(process.pid));
const ant = process.env.CONTINUAR && existsSync(PASTA + '/estado.json') ? JSON.parse(readFileSync(PASTA + '/estado.json', 'utf8')) : null;
const motor = new Motor({
  servidor: true, contas: ant?.contas,
  config: { tamanhoSol: 0.1, maxAbertas: 10, real: false },
  ritmo: { vigiarMs: 1000, analisarMs: 1000, operarMs: 250, vigiarMax: 40, reentradaMs: 60000 },
  log: (s) => { if (/^\[(entrou|saiu|erro)\]|reconectando/.test(s)) console.log(new Date().toISOString().slice(11, 19), s); },
});
const inicio: number = ant?.inicio || Date.now();
if (!SO_REL) motor.iniciar();

const taxa = (x: Fechada) => { const p = PENEIRA.find((e) => e.id === x.estilo)?.tipo === 'hype' ? 0.008 : 0.0175; return x.solIn * p + x.solOut * p + 0.0006; };
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const s = (v: number, d = 4) => `${v >= 0 ? '+' : ''}${br(v, d)}`;
function relatorio(fim = false) {
  const agora = SO_REL || Date.now();
  const linhas = PENEIRA.map((e) => {
    const c = motor.contas.find((x) => x.estilo === e.id) as Conta | undefined;
    const fs = (c?.fechadas || []).filter((x) => x.t0 >= inicio);
    const g = fs.filter((x) => x.lucroSol > 0), p = fs.filter((x) => x.lucroSol <= 0);
    const gm = g.length ? g.reduce((a, x) => a + x.lucroSol / x.solIn, 0) / g.length : 0, pm = p.length ? p.reduce((a, x) => a + x.lucroSol / x.solIn, 0) / p.length : 0;
    const liq = fs.reduce((a, x) => a + x.lucroSol, 0), tx = fs.reduce((a, x) => a + taxa(x), 0);
    // metade 1 x metade 2 do período: a estratégia precisa ganhar nas duas para ser "promissora"
    const meio = inicio + (agora - inicio) / 2;
    const l1 = fs.filter((x) => x.t1 < meio).reduce((a, x) => a + x.lucroSol, 0), l2 = fs.filter((x) => x.t1 >= meio).reduce((a, x) => a + x.lucroSol, 0);
    let saldo = 0, pico = 0, dd = 0; for (const x of [...fs].sort((a, b) => a.t1 - b.t1)) { saldo += x.lucroSol; pico = Math.max(pico, saldo); dd = Math.max(dd, pico - saldo); }
    const emp = gm - pm ? -pm / (gm - pm) : 1;
    return { e, n: fs.length, g: g.length, p: p.length, ac: fs.length ? g.length / fs.length : 0, gm, pm, emp, bruto: liq + tx, tx, liq, l1, l2, dd, abertas: c?.abertas.length || 0 };
  }).sort((a, b) => b.liq - a.liq);
  const L = [`# Peneira de estratégias — ${new Date(inicio).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} até ${new Date(agora).toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo' })}${fim ? ' (fim)' : ' (parcial)'}`, '',
    `${PENEIRA.length} estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.`, '',
    '| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|'];
  linhas.forEach((r, i) => {
    const prom = r.n >= 15 && r.liq > 0 && r.l1 > 0 && r.l2 > 0 && r.ac > r.emp;
    const ver = !r.n ? 'não operou' : prom ? '**PROMISSORA**' : r.liq > 0 ? 'positiva, mas instável/pouca amostra' : 'reprovada';
    L.push(`| ${i + 1} | ${r.e.nome} | ${r.n}${r.abertas ? ` (+${r.abertas} abertas)` : ''} | ${r.g} / ${r.p} | ${br(r.ac * 100, 0)}% | ${r.n ? br(r.emp * 100, 0) + '%' : '-'} | +${br(r.gm * 100, 1)}% / ${br(r.pm * 100, 1)}% | ${s(r.bruto)} | ${br(r.tx, 4)} | **${s(r.liq)}** | ${s(r.l1, 3)} / ${s(r.l2, 3)} | ${br(r.dd, 3)} | ${ver} |`);
  });
  L.push('', '## O que cada estratégia faz', '', ...PENEIRA.map((e) => `- **${e.nome}** — ${e.desc}`), '');
  writeFileSync(SAIDA, L.join('\n') + '\n');
  writeFileSync(PASTA + '/estado.json', JSON.stringify({ inicio, contas: motor.contas }));
}
setInterval(() => writeFileSync(PASTA + '/estado.json', JSON.stringify({ inicio, contas: motor.contas })), 60000);
if (SO_REL) { relatorio(true); process.exit(0); }
setInterval(() => relatorio(), 600000);
const dur = process.env.ATE ? Math.max(60000, Date.parse(process.env.ATE) - Date.now()) : 4 * 3600000;
setTimeout(() => { motor.parar(); relatorio(true); process.exit(0); }, dur);
// desligado por fora (reinício do script): grava tudo antes de sair
for (const sinal of ['SIGTERM', 'SIGINT'] as const) process.on(sinal, () => { relatorio(); process.exit(0); });
