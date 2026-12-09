// Teste de ALTA FREQUÊNCIA do Vyx Scalp (demo), lado a lado com o robô normal, pelo mesmo período.
// Radar a cada 1 s, analista a cada 1 s, operador a cada 0,25 s, até 10 posições por estilo, volta na mesma moeda depois de 30 s.
// Uso: NODE_USE_ENV_PROXY=1 MINUTOS=60 npx tsx servidor/hft.mts   → RELATORIO_ALTA_FREQUENCIA.md
import { writeFileSync, readFileSync, existsSync, mkdirSync } from 'node:fs';
import { Motor } from '../src/core/motorScalp';
import { ESTILOS, type Conta, type Fechada } from '../src/core/scalp';

// SO_ESTILO=cedo2 → o robô opera só essa estratégia (as outras nem abrem conta)
if (process.env.SO_ESTILO) ESTILOS.splice(0, ESTILOS.length, ...ESTILOS.filter((e) => e.id === process.env.SO_ESTILO));
if (!ESTILOS.length) throw new Error('SO_ESTILO não existe');
// SEM_STOP_DIA=1 → variante de comparação sem o limite de perda do dia (para medir as entradas com mais amostra)
if (process.env.SEM_STOP_DIA) for (const e of ESTILOS) delete e.perdaDiaFrac;
const MIN = +(process.env.MINUTOS || 60), PASTA = process.env.PASTA || './dados-hft';
mkdirSync(PASTA, { recursive: true });
writeFileSync(PASTA + '/pid', String(process.pid)); // manter.sh usa para saber se este teste está vivo
// CONTINUAR=1 → retoma as contas e o início gravados (a máquina reiniciou no meio do teste); ATE=ISO → termina nessa hora
const ant = process.env.CONTINUAR && existsSync(PASTA + '/estado.json') ? JSON.parse(readFileSync(PASTA + '/estado.json', 'utf8')) : null;
const chamadas = ant?.chamadas || { total: 0, limite: 0, erro: 0 };
const f: typeof fetch = async (u, o) => { chamadas.total++; try { const r = await fetch(u, o); if (r.status === 429) chamadas.limite++; else if (!r.ok) chamadas.erro++; return r; } catch (e) { chamadas.erro++; throw e; } };
const motor = new Motor({
  servidor: true, fetch: f, contas: ant?.contas,
  config: { tamanhoSol: 0.1, maxAbertas: 10, real: false },
  ritmo: { vigiarMs: 1000, analisarMs: 1000, operarMs: 250, vigiarMax: 30, reentradaMs: 30000 },
  log: (s) => { if (/^\[(entrou|saiu|erro)\]/.test(s)) console.log(new Date().toISOString().slice(11, 19), s); },
});
const inicio: number = ant?.inicio || Date.now();
const duracaoMs = process.env.ATE ? Math.max(60000, Date.parse(process.env.ATE) - Date.now()) : MIN * 60000;
motor.iniciar();
const salvar = () => writeFileSync(PASTA + '/estado.json', JSON.stringify({ inicio, contas: motor.contas, chamadas }));
setInterval(salvar, 60000);

setTimeout(() => {
  salvar(); motor.parar();
  const fim = Date.now();
  const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
  const linha = (nome: string, fs: Fechada[], banca: number) => {
    const g = fs.filter((x) => x.lucroSol > 0), p = fs.filter((x) => x.lucroSol <= 0), l = fs.reduce((a, x) => a + x.lucroSol, 0);
    const med = (xs: Fechada[]) => xs.length ? xs.reduce((a, x) => a + x.lucroSol / x.solIn, 0) / xs.length * 100 : 0;
    const custo = fs.length * 0.1 * 0.04; // ~4% de ida e volta por operação de 0,1 SOL (taxas + impacto + prioridade)
    return `| ${nome} | ${fs.length} | ${fs.length ? br(g.length / fs.length * 100, 0) + '%' : '-'} | +${br(med(g), 1)}% / ${br(med(p), 1)}% | ${l >= 0 ? '+' : ''}${br(l, 4)} SOL (${l >= 0 ? '+' : ''}${br(l / banca * 100, 1)}%) | ~${br(custo, 3)} SOL |`;
  };
  const doPeriodo = (c: Conta) => c.fechadas.filter((x) => x.t0 >= inicio && x.t1 <= fim);
  const normal = existsSync('./dados-scalp/estado.json') ? JSON.parse(readFileSync('./dados-scalp/estado.json', 'utf8')) as { contas: Conta[] } : null;
  const L = [`# Teste de alta frequência — ${new Date(inicio).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} a ${new Date(fim).toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo' })}`, '',
    `Mesmo período, mesmas moedas, dois robôs demo (0,1 SOL por operação, todas as taxas):`,
    `- **Normal:** radar 4 s, analista 2 s, operador 1 s, até 3 posições por estilo, 5 min antes de voltar na mesma moeda.`,
    `- **Alta frequência:** radar 1 s, analista 1 s, operador 0,25 s, até 10 posições por estilo, 30 s antes de voltar na mesma moeda.`, '',
    `Chamadas às fontes de preço no teste rápido: ${chamadas.total} (${chamadas.limite} recusadas por excesso, ${chamadas.erro} com erro).`, '',
    '| Estilo | Operações | Acerto | Ganho médio / perda média | Resultado | Custo pago em taxas |', '|---|---|---|---|---|---|'];
  let totHft = 0, totNor = 0, opsHft = 0, opsNor = 0;
  for (const e of ESTILOS) {
    const h = motor.contas.find((c) => c.estilo === e.id); const n = normal?.contas.find((c) => c.estilo === e.id);
    if (h) { const fs = doPeriodo(h); L.push(linha(`${e.nome} — ALTA FREQ.`, fs, h.inicialSol)); totHft += fs.reduce((a, x) => a + x.lucroSol, 0); opsHft += fs.length; }
    if (n) { const fs = doPeriodo(n); L.push(linha(`${e.nome} — normal`, fs, n.inicialSol)); totNor += fs.reduce((a, x) => a + x.lucroSol, 0); opsNor += fs.length; }
  }
  L.push('', `**Total alta frequência:** ${opsHft} operações, ${totHft >= 0 ? '+' : ''}${br(totHft, 4)} SOL. **Total normal:** ${opsNor} operações, ${totNor >= 0 ? '+' : ''}${br(totNor, 4)} SOL.`, '');
  writeFileSync(process.env.SAIDA || 'RELATORIO_ALTA_FREQUENCIA.md', L.join('\n') + '\n');
  console.log(L.join('\n'));
  process.exit(0);
}, duracaoMs);
