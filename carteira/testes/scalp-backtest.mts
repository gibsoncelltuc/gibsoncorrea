// Testa centenas de regras de scalp nos negócios REAIS gravados da pump.fun (servidor/gravar.mts).
// Honesto: entrada e saída executam no estado da curva do primeiro negócio 1,5 s DEPOIS da decisão (tempo de assinar e
// a transação entrar), com a matemática exata da curva e todas as taxas. Treina nos primeiros 60% do tempo e
// valida nos 40% finais. Uso: PASTA=/tmp/gravacao npx tsx testes/scalp-backtest.mts
import { readFileSync, writeFileSync } from 'node:fs';
import { simCompra, simVenda, CUSTO, type Curva } from '../src/core/scalp';

const PASTA = process.env.PASTA || '/tmp/gravacao';
const ATRASO = +(process.env.ATRASO || 1500);
const TAM = 0.1;
type N = [number, string, string, number, number, number, number, number];
const linhas = readFileSync(PASTA + '/negocios.jsonl', 'utf8').split('\n').filter(Boolean);
const negs: N[] = []; for (const l of linhas) { try { negs.push(JSON.parse(l)); } catch { /* linha cortada */ } }
negs.sort((a, b) => a[0] - b[0]);
const eventos = readFileSync(PASTA + '/eventos.jsonl', 'utf8').split('\n').filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
const nasc = new Map<string, { t: number; criador?: string; devPct?: number }>();
const notas = new Map<string, { t: number; nota: number; ok: boolean }[]>();
for (const e of eventos) {
  if (e.tipo === 'nasceu') nasc.set(e.mint, { t: e.t, criador: e.criador, devPct: e.devPct });
  if (e.tipo === 'nota') { const l = notas.get(e.mint) || []; l.push({ t: e.t, nota: e.nota, ok: e.estado === 'aprovada' && !e.devVendeu }); notas.set(e.mint, l); }
}
const notaEm = (mint: string, t: number) => { const l = notas.get(mint); if (!l) return null; let r = null; for (const x of l) { if (x.t > t) break; r = x; } return r; };
const T0 = negs[0][0], T1 = negs[negs.length - 1][0], CORTE = T0 + (T1 - T0) * 0.6;
console.log(`${negs.length} negócios de ${new Set(negs.map((n) => n[1])).size} moedas em ${((T1 - T0) / 60000).toFixed(0)} min; ${nasc.size} nascimentos; ${notas.size} moedas analisadas`);

// negócios por moeda (índices) para simular saídas rápido
const porMint = new Map<string, N[]>();
for (const n of negs) { let l = porMint.get(n[1]); if (!l) { l = []; porMint.set(n[1], l); } l.push(n); }
const curva = (n: N): Curva => ({ vSol: n[6], vTok: n[7] });
const precoN = (n: N) => n[6] / n[7];
function depois(l: N[], t: number, desde = 0) { let i = desde; while (i < l.length && l[i][0] < t) i++; return i < l.length ? i : -1; }

// ---------- sinais de entrada ----------
interface Entrada { id: string; tipo: string; p: Record<string, number> }
const ENTRADAS: Entrada[] = [];
for (const nota of [0, 55, 70]) {
  for (const jan of [20, 40]) for (const sub of [[0.03, 0.15], [0.08, 0.3], [0.2, 0.6]]) for (const fluxo of [1, 4])
    ENTRADAS.push({ id: `momento j${jan}s sobe ${sub[0] * 100}-${sub[1] * 100}% fluxo≥${fluxo} nota≥${nota}`, tipo: 'momento', p: { nota, jan, a: sub[0], b: sub[1], fluxo } });
  for (const queda of [0.1, 0.2, 0.3]) for (const alta of [0.3, 0.8]) for (const comp of [10, 30])
    ENTRADAS.push({ id: `recuo −${queda * 100}% depois de +${alta * 100}% (≥${comp} compradores) nota≥${nota}`, tipo: 'recuo', p: { nota, queda, alta, comp } });
  for (const faixa of [[150, 250], [250, 380]]) for (const fluxo of [3, 8])
    ENTRADAS.push({ id: `reta final valor ${faixa[0]}-${faixa[1]} SOL fluxo≥${fluxo} em 30s nota≥${nota}`, tipo: 'final', p: { nota, a: faixa[0], b: faixa[1], fluxo } });
  for (const idade of [30, 90, 240]) for (const comp of [8, 20, 40])
    ENTRADAS.push({ id: `cedo ≤${idade}s com ≥${comp} compradores nota≥${nota}`, tipo: 'cedo', p: { nota, idade, comp } });
}

interface Sinal { t: number; mint: string }
function sinais(e: Entrada): Sinal[] {
  const out: Sinal[] = [];
  for (const [mint, l] of porMint) {
    if (l.length < 15) continue;
    const ns = nasc.get(mint);
    const t0 = ns?.t ?? l[0][0];
    let ult = -Infinity, ini = 0, alto = 0, altoT = 0, entrou = false;
    const comp = new Set<string>();
    for (let i = 0; i < l.length; i++) {
      const n = l[i], t = n[0], pr = precoN(n), mcap = pr * 1e9;
      if (n[3]) comp.add(n[2]);
      if (t - ult < 300000 || entrou && e.tipo === 'cedo') continue;
      if (mcap < 25 || mcap > 400) continue;
      if (e.p.nota) { const x = notaEm(mint, t); if (!x || !x.ok || x.nota < e.p.nota) continue; }
      let ok = false;
      if (e.tipo === 'momento') {
        while (l[ini][0] < t - e.p.jan * 1000) ini++;
        if (i - ini < 5) continue;
        const sub = pr / precoN(l[ini]) - 1;
        let fl = 0, cs = 0, vs = 0; for (let j = ini; j <= i; j++) { fl += l[j][3] ? l[j][4] : -l[j][4]; if (l[j][3]) cs++; else vs++; }
        ok = sub >= e.p.a && sub <= e.p.b && fl >= e.p.fluxo && vs <= cs * 0.6;
      } else if (e.tipo === 'recuo') {
        if (pr > alto || t - altoT > 120000) { alto = pr; altoT = t; }
        const base = precoN(l[0]);
        ok = alto / base - 1 >= e.p.alta && pr <= alto * (1 - e.p.queda) && pr >= alto * (1 - e.p.queda - 0.1) && comp.size >= e.p.comp;
      } else if (e.tipo === 'final') {
        while (l[ini][0] < t - 30000) ini++;
        let fl = 0; for (let j = ini; j <= i; j++) fl += l[j][3] ? l[j][4] : -l[j][4];
        ok = mcap >= e.p.a && mcap <= e.p.b && fl >= e.p.fluxo;
      } else {
        ok = !!ns && t - t0 <= e.p.idade * 1000 && comp.size >= e.p.comp;
      }
      if (ok) { out.push({ t, mint }); ult = t; entrou = true; }
    }
  }
  return out;
}

// ---------- saídas ----------
interface Saida { id: string; alvo: number; stop: number; tempo: number }
const SAIDAS: Saida[] = [];
for (const alvo of [0.05, 0.1, 0.2, 0.4]) for (const stop of [0.05, 0.1, 0.2]) for (const tempo of [20, 60, 180])
  SAIDAS.push({ id: `alvo +${alvo * 100}% stop −${stop * 100}% até ${tempo}s`, alvo, stop, tempo });

function simular(s: Sinal, sd: Saida): { r: number; t: number } | null {
  const l = porMint.get(s.mint)!;
  const ns = nasc.get(s.mint);
  const ie = depois(l, s.t + ATRASO);
  if (ie < 0) return null;
  const { tokens } = simCompra(curva(l[ie]), TAM - CUSTO.prioridadeSol);
  const gasto = TAM;
  let decisao = -1;
  for (let i = ie + 1; i < l.length; i++) {
    const n = l[i];
    const v = simVenda(curva(n), tokens).sol - CUSTO.prioridadeSol;
    const r = v / gasto - 1;
    const devVendeu = ns?.criador && !n[3] && n[2] === ns.criador;
    if (r >= sd.alvo || r <= -sd.stop || n[0] - l[ie][0] >= sd.tempo * 1000 || devVendeu) { decisao = i; break; }
  }
  const is = decisao < 0 ? l.length - 1 : depois(l, l[decisao][0] + ATRASO, decisao);
  const nf = l[is < 0 ? l.length - 1 : is];
  const v = simVenda(curva(nf), tokens).sol - CUSTO.prioridadeSol;
  return { r: v / gasto - 1, t: s.t };
}

interface Res { ent: string; sai: string; ops: number; acerto: number; lucroSol: number; medio: number; dd: number }
function medir(rs: { r: number; t: number }[], ent: string, sai: string): Res {
  let soma = 0, pico = 0, dd = 0;
  for (const x of rs.sort((a, b) => a.t - b.t)) { soma += x.r * TAM; pico = Math.max(pico, soma); dd = Math.max(dd, pico - soma); }
  return { ent, sai, ops: rs.length, acerto: rs.length ? rs.filter((x) => x.r > 0).length / rs.length : 0, lucroSol: soma, medio: rs.length ? rs.reduce((a, x) => a + x.r, 0) / rs.length : 0, dd };
}

const inicio = Date.now();
const treino: Res[] = [], teste = new Map<string, Res>();
for (const e of ENTRADAS) {
  const sg = sinais(e);
  for (const sd of SAIDAS) {
    const rs = sg.map((s) => simular(s, sd)).filter((x): x is { r: number; t: number } => !!x);
    treino.push(medir(rs.filter((x) => x.t < CORTE), e.id, sd.id));
    teste.set(e.id + '|' + sd.id, medir(rs.filter((x) => x.t >= CORTE), e.id, sd.id));
  }
}
const pos = treino.filter((r) => r.ops >= 8 && r.lucroSol > 0);
const fin = pos.sort((a, b) => b.lucroSol - 0.5 * b.dd - (a.lucroSol - 0.5 * a.dd)).slice(0, 15).map((r) => ({ tr: r, te: teste.get(r.ent + '|' + r.sai)! }));
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const L = [`# Teste das regras de scalp em negócios reais da pump.fun`, '',
  `${br(negs.length, 0)} negócios reais de ${br(porMint.size, 0)} moedas em ${br((T1 - T0) / 60000, 0)} minutos. ${ENTRADAS.length * SAIDAS.length} regras testadas (${ENTRADAS.length} entradas × ${SAIDAS.length} saídas).`,
  `Cada operação: ${TAM} SOL, taxas da pump.fun ${br(CUSTO.curva * 100)}% + PumpPortal ${br(CUSTO.portal * 100, 1)}% por lado + ${CUSTO.prioridadeSol} SOL de prioridade, entrada e saída executadas ${ATRASO / 1000} s depois da decisão.`, '',
  `No treino (60% iniciais): **${pos.length}** regras com lucro e pelo menos 8 operações, de ${treino.length}. Das melhores, como foram nos 40% finais que não viram:`, '',
  '| Entrada | Saída | Treino: ops / acerto / lucro | Validação: ops / acerto / lucro |', '|---|---|---|---|',
  ...fin.map(({ tr, te }) => `| ${tr.ent} | ${tr.sai} | ${tr.ops} / ${br(tr.acerto * 100, 0)}% / ${br(tr.lucroSol, 3)} SOL | ${te.ops} / ${br(te.acerto * 100, 0)}% / **${br(te.lucroSol, 3)} SOL** |`), ''];
// as que lucraram nos dois pedaços (treino e validação), com operações suficientes nos dois
const ambas = treino.map((tr) => ({ tr, te: teste.get(tr.ent + '|' + tr.sai)! }))
  .filter(({ tr, te }) => tr.ops >= 8 && te.ops >= 5 && tr.lucroSol > 0 && te.lucroSol > 0)
  .sort((a, b) => Math.min(b.tr.medio, b.te.medio) - Math.min(a.tr.medio, a.te.medio));
L.push(`Regras que lucraram **nos dois pedaços** (treino e validação): **${ambas.length}** de ${treino.length}.`, '');
if (ambas.length) {
  L.push('| Entrada | Saída | Treino: ops / acerto / lucro médio | Validação: ops / acerto / lucro médio |', '|---|---|---|---|',
    ...ambas.slice(0, 20).map(({ tr, te }) => `| ${tr.ent} | ${tr.sai} | ${tr.ops} / ${br(tr.acerto * 100, 0)}% / ${br(tr.medio * 100, 1)}% | ${te.ops} / ${br(te.acerto * 100, 0)}% / **${br(te.medio * 100, 1)}%** |`), '');
}
writeFileSync(PASTA + '/ambas.json', JSON.stringify(ambas, null, 1));
// referência: perseguir alta sem análise
const ref = (re: RegExp) => { const l = [...teste.values()].filter((r) => re.test(r.ent) && r.ops >= 5); return l.length ? `${br(l.filter((r) => r.lucroSol > 0).length / l.length * 100, 0)}% das regras deste tipo lucraram na validação (média ${br(l.reduce((a, r) => a + r.lucroSol, 0) / l.length, 3)} SOL)` : 'sem operações'; };
L.push('Por tipo de entrada (validação):', `- Momento (comprar depois que sobe): ${ref(/^momento/)}`, `- Recuo (comprar a queda depois de alta forte): ${ref(/^recuo/)}`, `- Cedo (entrar logo depois do nascimento): ${ref(/^cedo/)}`, `- Reta final (perto de ir para a corretora): ${ref(/^reta/)}`,
  `- Com a nota do analista ≥ 55: ${ref(/nota≥55/)}`, `- Sem usar o analista: ${ref(/nota≥0/)}`, '', `Processamento: ${((Date.now() - inicio) / 1000).toFixed(0)} s.`);
writeFileSync(process.env.SAIDA || 'RELATORIO_SCALP_TESTE.md', L.join('\n'));
writeFileSync(PASTA + '/melhores.json', JSON.stringify(fin, null, 1));
console.log(L.join('\n'));
