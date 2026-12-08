// Passa a gravação real da pump.fun pelo MESMO código que decide ao vivo (decidir / deveSair / aplicarNegocio):
// paridade entre teste e produção. Entrada e saída executam no primeiro negócio 1,5 s depois da decisão.
// Uso: PASTA=/tmp/gravacao npx tsx testes/scalp-replay.mts
import { readFileSync, writeFileSync } from 'node:fs';
import { ESTILOS, aplicarNegocio, decidir, deveSair, tokensCompra, valorVenda, fluxo, type Moeda, type Posicao, type Estilo } from '../src/core/scalp';

const PASTA = process.env.PASTA || '/tmp/gravacao', ATRASO = 1500, TAM = +(process.env.TAMANHO || 0.1), SOL = 60;
type N = [number, string, string, number, number, number, number, number];
const negs: N[] = []; for (const l of readFileSync(PASTA + '/negocios.jsonl', 'utf8').split('\n')) { if (!l) continue; try { negs.push(JSON.parse(l)); } catch { /* cortada */ } }
const evs: any[] = []; for (const l of readFileSync(PASTA + '/eventos.jsonl', 'utf8').split('\n')) { if (!l) continue; try { evs.push(JSON.parse(l)); } catch { /* cortada */ } }
negs.sort((a, b) => a[0] - b[0]); evs.sort((a, b) => a.t - b.t);
const T0 = negs[0][0], T1 = negs[negs.length - 1][0], CORTE = T0 + (T1 - T0) * 0.6;

const moedas = new Map<string, Moeda>();
const nova = (mint: string): Moeda => { const m: Moeda = { mint, nome: '', simbolo: mint.slice(0, 4), nasceu: 0, dex: '', liqUsd: 0, preco: 0, mcapSol: 0, picoMcapSol: 0, amostras: [], negocios: [], carteiras: {}, devPct: null, devVendeu: false, blocoInicial: null, topo10: null, checagens: [], nota: 0, estado: 'nova', fonte: '', analisada: 0, rugEm: 0, vistaDex: false }; moedas.set(mint, m); return m; };
interface Op { estilo: string; mint: string; r: number; t: number; dur: number; motivo: string; temp: string; x?: Record<string, number | string> }
const ops: Op[] = [];
interface Pend { e: Estilo; mint: string; t: number; x?: Record<string, number | string> }
const EXPLORAR = !!process.env.EXPLORAR; // ignora o veto do analista e guarda as medidas de cada entrada, para estudar filtros
interface Ab { e: Estilo; p: Posicao; sairEm: number; motivo: string; temp: string; x?: Record<string, number | string> }
let pend: Pend[] = []; let abertas: Ab[] = [];
const ultima = new Map<string, number>(); // estilo|mint -> último fechamento
const vetos: Record<string, number> = {};
let ie = 0;
for (const n of negs) {
  const [t, mint, carteira, compra, sol, tokens, vSol, vTok] = n;
  while (ie < evs.length && evs[ie].t <= t) {
    const e = evs[ie++]; const m = moedas.get(e.mint) || nova(e.mint);
    if (e.tipo === 'nasceu') { m.nasceu = e.t; m.criador = (e.criador || '').slice(0, 8) || undefined; m.fonte = 'pump.fun ao vivo'; }
    if (e.tipo === 'nota') { m.nota = e.nota; m.estado = e.estado; if (e.devVendeu) m.devVendeu = true;
      // variação: exigir pelo menos uma rede social (X, Telegram ou site) para aprovar
      if (process.env.EXIGE_REDE && ['X / Twitter', 'Telegram', 'Site'].every((x) => (e.falhas || []).includes(x))) m.estado = 'reprovada'; }
  }
  const m = moedas.get(mint) || nova(mint);
  aplicarNegocio(m, t, carteira, !!compra, sol, tokens, vSol, vTok, SOL);
  // entradas pendentes: executa no primeiro negócio depois do atraso
  for (const pd of pend.filter((x) => x.mint === mint && t >= x.t + ATRASO)) {
    pend.splice(pend.indexOf(pd), 1);
    const tk = tokensCompra(m, TAM, SOL);
    abertas.push({ e: pd.e, p: { mint, simbolo: '', estilo: pd.e.id, t0: t, solIn: TAM, tokens: tk, precoIn: m.preco, picoRes: 0, motivoIn: '' }, sairEm: 0, motivo: '', temp: fluxo(m, t).temp, x: pd.x });
  }
  for (const a of abertas.filter((x) => x.p.mint === mint)) {
    if (a.sairEm) {
      if (t >= a.sairEm) { const r = valorVenda(m, a.p.tokens, SOL) / TAM - 1; ops.push({ estilo: a.e.id, mint, r, t: a.p.t0, dur: (t - a.p.t0) / 1000, motivo: a.motivo, temp: a.temp, x: a.x }); abertas.splice(abertas.indexOf(a), 1); ultima.set(a.e.id + mint, t); }
    } else { const mot = deveSair(a.p, m, a.e, SOL, t); if (mot) { a.sairEm = t + ATRASO; a.motivo = mot; } }
  }
  for (const e of ESTILOS) {
    if (abertas.some((a) => a.e === e && a.p.mint === mint) || pend.some((x) => x.e === e && x.mint === mint)) continue;
    if (t - (ultima.get(e.id + mint) || 0) < 300000) continue;
    const est = m.estado, nt = m.nota;
    if (EXPLORAR && !m.devVendeu) { m.estado = 'aprovada'; m.nota = 100; }
    const d = decidir(m, e, SOL, t, TAM);
    m.estado = est; m.nota = nt;
    let x: Pend['x'];
    if (d.ok && EXPLORAR) { const fx = fluxo(m, t); x = { nota: nt, estado: est, temp: fx.temp, vol: fx.volSol, neg: fx.negocios, comp: fx.compradores, ofi: fx.ofi, acel: fx.aceleracao, vlt: fx.volatilidade, mcap: m.mcapSol, idade: m.nasceu ? (t - m.nasceu) / 1000 : -1, gente: Object.keys(m.carteiras).length, subiu: m.alto! / m.precoBase! - 1, caiu: 1 - m.preco / m.alto!, treino: t < CORTE ? 1 : 0 }; }
    if (d.ok) pend.push({ e, mint, t, x }); else if (e === ESTILOS[0]) vetos[d.etapa] = (vetos[d.etapa] || 0) + 1;
  }
}
// posições que ficaram abertas: fecha no último estado conhecido
for (const a of abertas) { const m = moedas.get(a.p.mint)!; ops.push({ estilo: a.e.id, mint: a.p.mint, r: valorVenda(m, a.p.tokens, SOL) / TAM - 1, t: a.p.t0, dur: 0, motivo: 'fim da gravação', temp: a.temp }); }

const br = (v: number, d = 1) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const res = (l: Op[]) => l.length ? `${l.length} ops · ${br(l.filter((x) => x.r > 0).length / l.length * 100, 0)}% acerto · média ${br(l.reduce((s, x) => s + x.r, 0) / l.length * 100)}% · total ${br(l.reduce((s, x) => s + x.r, 0) * TAM, 3)} SOL` : 'sem operações';
const L = ['# Scalp: a gravação real passada pelo código que decide ao vivo', '', `${negs.length.toLocaleString('pt-BR')} negócios em ${Math.round((T1 - T0) / 60000)} min · ${TAM} SOL por operação · execução ${ATRASO / 1000} s depois da decisão · todas as taxas.`, '', '| Estilo | Primeiros 60% | Últimos 40% | Tudo |', '|---|---|---|---|'];
for (const e of ESTILOS) { const l = ops.filter((o) => o.estilo === e.id); L.push(`| ${e.nome} | ${res(l.filter((o) => o.t < CORTE))} | ${res(l.filter((o) => o.t >= CORTE))} | ${res(l)} |`); }
L.push('', 'Por temperatura do mercado na entrada (todos os estilos menos a comparação):');
for (const tp of ['frio', 'morno', 'quente']) L.push(`- ${tp}: ${res(ops.filter((o) => o.temp === tp && o.estilo !== 'momento'))}`);
L.push('', 'Por motivo de saída:');
for (const mo of [...new Set(ops.map((o) => o.motivo))]) L.push(`- ${mo}: ${res(ops.filter((o) => o.motivo === mo && o.estilo !== 'momento'))}`);
L.push('', `Onde o funil barrou (estilo ${ESTILOS[0].nome}, por negócio avaliado): ` + Object.entries(vetos).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k} ${v.toLocaleString('pt-BR')}`).join(' · '));
if (EXPLORAR) writeFileSync(PASTA + '/explorar.json', JSON.stringify(ops.filter((o) => o.x).map((o) => ({ estilo: o.estilo, r: o.r, motivo: o.motivo, ...o.x }))));
writeFileSync(process.env.SAIDA || (EXPLORAR ? PASTA + '/explorar.md' : 'RELATORIO_SCALP_REPLAY.md'), L.join('\n'));
console.log(L.join('\n'));
