// Evolui o padrão antigo (Nascimento e Recuo): mais filtros de agressão, saídas com ponto de equilíbrio,
// stop móvel e venda parcial, e gestão de banca (tamanho pela banca, pausa após perdas, limite de perda no dia).
// Honesto: escolhe usando 3 pedaços (gravação antiga inteira + 1ª metade da nova) e prova num 4º pedaço
// que a escolha nunca viu (2ª metade da nova). Curva exata, todas as taxas, execução 1,5 s depois.
// Uso: ANTIGA=/tmp/gravacao NOVA=/tmp/gravacao2 npx tsx testes/evoluir.mts
import { readFileSync, writeFileSync } from 'node:fs';
import { simCompra, simVenda, CUSTO, type Curva } from '../src/core/scalp';

const ATRASO = 1500, TAM = 0.1;
type N = [number, string, string, number, number, number, number, number];
interface G { porMint: Map<string, N[]>; nasc: Map<string, { t: number; criador?: string; devPct?: number }>; notas: Map<string, { t: number; nota: number; ok: boolean }[]>; t0: number; t1: number; negocios: number }
function carregar(pasta: string): G {
  const negs: N[] = [];
  for (const l of readFileSync(pasta + '/negocios.jsonl', 'utf8').split('\n')) { if (!l) continue; try { negs.push(JSON.parse(l)); } catch { /* */ } }
  negs.sort((a, b) => a[0] - b[0]);
  const nasc = new Map(), notas = new Map<string, { t: number; nota: number; ok: boolean }[]>();
  for (const l of readFileSync(pasta + '/eventos.jsonl', 'utf8').split('\n')) {
    let e: any; try { e = JSON.parse(l); } catch { continue; }
    if (e.tipo === 'nasceu') nasc.set(e.mint, { t: e.t, criador: e.criador, devPct: e.devPct });
    if (e.tipo === 'nota') { const x = notas.get(e.mint) || []; x.push({ t: e.t, nota: e.nota, ok: e.estado === 'aprovada' && !e.devVendeu }); notas.set(e.mint, x); }
  }
  const porMint = new Map<string, N[]>();
  for (const n of negs) { let x = porMint.get(n[1]); if (!x) porMint.set(n[1], (x = [])); x.push(n); }
  return { porMint, nasc, notas, t0: negs[0][0], t1: negs[negs.length - 1][0], negocios: negs.length };
}
const curva = (n: N): Curva => ({ vSol: n[6], vTok: n[7] });
const precoN = (n: N) => n[6] / n[7];
const depois = (l: N[], t: number, desde = 0) => { let i = desde; while (i < l.length && l[i][0] < t) i++; return i < l.length ? i : -1; };
const notaEm = (g: G, mint: string, t: number) => { const l = g.notas.get(mint); if (!l) return null; let r = null; for (const x of l) { if (x.t > t) break; r = x; } return r; };

// ---------- entradas ----------
interface E { id: string; tipo: 'cedo' | 'recuo'; nota: number; idade?: number; comp: number; queda?: number; alta?: number; fluxo: number; prop: number; dev: number; baleia: number }
const ENT: E[] = [];
for (const nota of [55, 70]) for (const prop of [0, 0.6, 0.7]) for (const dev of [1, 0.1]) for (const baleia of [1, 0.3]) {
  const f = `${prop ? `, compras≥${prop * 100}%` : ''}${dev < 1 ? ', criador≤10%' : ''}${baleia < 1 ? ', maior compra≤30% do volume' : ''}, nota≥${nota}`;
  for (const idade of [30, 60]) for (const comp of [5, 8, 12]) for (const fluxo of [-99, 2]) ENT.push({ id: `Nascimento ≤${idade}s, ≥${comp} compradores${fluxo > -99 ? `, fluxo 20s≥${fluxo} SOL` : ''}${f}`, tipo: 'cedo', nota, idade, comp, fluxo, prop, dev, baleia });
  for (const queda of [0.1, 0.15, 0.2]) for (const alta of [0.3, 0.5]) for (const comp of [10, 20]) ENT.push({ id: `Recuo −${queda * 100}% após +${alta * 100}%, ≥${comp} compradores${f}`, tipo: 'recuo', nota, queda, alta, comp, fluxo: -99, prop, dev, baleia });
}
function sinais(g: G, e: E): { t: number; mint: string }[] {
  const out: { t: number; mint: string }[] = [];
  for (const [mint, l] of g.porMint) {
    if (l.length < 15) continue;
    const ns = g.nasc.get(mint);
    if (e.tipo === 'cedo' && !ns) continue;
    if (e.dev < 1 && (ns?.devPct == null || ns.devPct > e.dev)) continue;
    let ult = -Infinity, alto = 0, altoT = 0, ini = 0, fl = 0, cs = 0, vs = 0, volC = 0, maior = 0, entrou = false;
    const comp = new Set<string>();
    for (let i = 0; i < l.length; i++) {
      const n = l[i], t = n[0], pr = precoN(n), mcap = pr * 1e9;
      if (n[3]) { comp.add(n[2]); volC += n[4]; maior = Math.max(maior, n[4]); }
      fl += n[3] ? n[4] : -n[4]; if (n[3]) cs++; else vs++;
      while (l[ini][0] < t - 20000) { const o = l[ini]; fl -= o[3] ? o[4] : -o[4]; if (o[3]) cs--; else vs--; ini++; }
      if (e.tipo === 'recuo' && (pr > alto || t - altoT > 120000)) { alto = pr; altoT = t; }
      if (t - ult < 300000 || (entrou && e.tipo === 'cedo')) continue;
      if (mcap < 25 || mcap > 400) continue;
      const x = notaEm(g, mint, t); if (!x || !x.ok || x.nota < e.nota) continue;
      if (fl < e.fluxo || (e.prop && cs / Math.max(1, cs + vs) < e.prop) || (e.baleia < 1 && maior > volC * e.baleia)) continue;
      let ok: boolean;
      if (e.tipo === 'cedo') ok = t - ns!.t <= e.idade! * 1000 && comp.size >= e.comp;
      else { const sub = alto / precoN(l[0]) - 1; ok = sub >= e.alta! && sub <= 1 && pr <= alto * (1 - e.queda!) && pr >= alto * (1 - e.queda! - 0.1) && comp.size >= e.comp; }
      if (ok) { out.push({ t, mint }); ult = t; entrou = true; }
    }
  }
  return out;
}

// ---------- saídas: alvo, stop, tempo + ponto de equilíbrio, stop móvel e venda parcial ----------
interface S { id: string; alvo: number; stop: number; tempo: number; eq: number; movel: number; parcial: boolean }
const SAI: S[] = [];
for (const alvo of [0.05, 0.08, 0.12, 0.2]) for (const stop of [0.1, 0.2, 0.3]) for (const tempo of [20, 60]) for (const eq of [0, 0.04]) for (const movel of [0, 0.05]) for (const parcial of [false, true])
  SAI.push({ id: `alvo +${alvo * 100}%${parcial ? ' (vende metade, resto corre)' : ''}, stop −${stop * 100}%${eq ? ', stop no zero a +4%' : ''}${movel ? ', stop móvel 5%' : ''}, até ${tempo}s`, alvo, stop, tempo, eq, movel, parcial });
interface Op { r: number; t0: number; t1: number }
function simular(g: G, s: { t: number; mint: string }, sd: S): Op | null {
  const l = g.porMint.get(s.mint)!, ns = g.nasc.get(s.mint);
  const ie = depois(l, s.t + ATRASO); if (ie < 0) return null;
  const { tokens } = simCompra(curva(l[ie]), TAM - CUSTO.prioridadeSol);
  const vende = (i: number, tk: number) => simVenda(curva(l[i]), tk).sol - CUSTO.prioridadeSol;
  const exec = (i: number) => { const j = depois(l, l[i][0] + ATRASO, i); return j < 0 ? l.length - 1 : j; };
  let resto = tokens, recebido = 0, pico = 0, piso = -sd.stop, metade = false, fim = -1;
  for (let i = ie + 1; i < l.length; i++) {
    const n = l[i];
    const r = (vende(i, resto) + recebido) / TAM - 1 - (resto < tokens ? 0 : 0);
    const rCheio = vende(i, tokens) / TAM - 1; // resultado como se tivesse tudo ainda (para gatilhos)
    pico = Math.max(pico, rCheio);
    if (sd.eq && pico >= sd.eq) piso = Math.max(piso, 0.005);
    if (sd.movel && pico >= sd.alvo * 0.5) piso = Math.max(piso, pico - sd.movel);
    const devVendeu = ns?.criador && !n[3] && ns.criador.startsWith(n[2]);
    if (sd.parcial && !metade && rCheio >= sd.alvo) { const j = exec(i); recebido += vende(j, tokens / 2); resto = tokens / 2; metade = true; piso = Math.max(piso, 0.005); continue; }
    if ((!sd.parcial && rCheio >= sd.alvo) || rCheio <= piso || n[0] - l[ie][0] >= sd.tempo * 1000 * (metade ? 3 : 1) || devVendeu) { fim = i; break; }
    void r;
  }
  const j = fim < 0 ? l.length - 1 : exec(fim);
  return { r: (vende(j, resto) + recebido) / TAM - 1, t0: l[ie][0], t1: l[j][0] };
}
interface M { ops: number; acerto: number; lucro: number; esp: number; ganhoMedio: number; perdaMedia: number }
const medir = (rs: number[]): M => {
  const g = rs.filter((r) => r > 0), p = rs.filter((r) => r <= 0);
  return { ops: rs.length, acerto: rs.length ? g.length / rs.length : 0, lucro: rs.reduce((a, r) => a + r * TAM, 0), esp: rs.length ? rs.reduce((a, r) => a + r, 0) / rs.length : 0,
    ganhoMedio: g.length ? g.reduce((a, r) => a + r, 0) / g.length : 0, perdaMedia: p.length ? p.reduce((a, r) => a + r, 0) / p.length : 0 };
};

const inicio = Date.now();
const A = carregar(process.env.ANTIGA || '/tmp/gravacao'), Nv = carregar(process.env.NOVA || '/tmp/gravacao2');
const meioN = Nv.t0 + (Nv.t1 - Nv.t0) / 2, meioA = A.t0 + (A.t1 - A.t0) / 2;
const PED = ['antiga 1ª metade', 'antiga 2ª metade', 'nova 1ª metade', 'nova 2ª metade (prova cega)'];
const resultados: { k: string; peds: Op[][] }[] = [];
for (const e of ENT) {
  const sA = sinais(A, e), sN = sinais(Nv, e);
  for (const sd of SAI) {
    const peds: Op[][] = [[], [], [], []];
    for (const s of sA) { const o = simular(A, s, sd); if (o) peds[s.t < meioA ? 0 : 1].push(o); }
    for (const s of sN) { const o = simular(Nv, s, sd); if (o) peds[s.t < meioN ? 2 : 3].push(o); }
    resultados.push({ k: e.id + ' | ' + sd.id, peds });
  }
}
// escolha: só olhando os 3 primeiros pedaços — lucro em todos, acerto ≥ 45% somado, 6+ operações em cada
const escolhidas = resultados.map((x) => ({ ...x, m: x.peds.map((p) => medir(p.map((o) => o.r))), tr: medir(x.peds.slice(0, 3).flat().map((o) => o.r)) }))
  .filter((x) => x.m.slice(0, 3).every((m) => m.ops >= 6 && m.lucro > 0) && x.tr.acerto >= 0.45)
  .sort((a, b) => Math.min(...b.m.slice(0, 3).map((m) => m.esp)) - Math.min(...a.m.slice(0, 3).map((m) => m.esp)));
// referência quando nada passa: as mais constantes (pedaços com lucro, depois lucro total), 5+ operações por pedaço
const todas = resultados.map((x) => ({ ...x, m: x.peds.map((p) => medir(p.map((o) => o.r))), tr: medir(x.peds.slice(0, 3).flat().map((o) => o.r)) }));
const constantes = todas.filter((x) => x.m.every((m) => m.ops >= 5)).map((x) => ({ ...x, pos: x.m.filter((m) => m.lucro > 0).length, tot: medir(x.peds.flat().map((o) => o.r)) }))
  .sort((a, b) => b.pos - a.pos || b.tot.lucro - a.tot.lucro);
const porPos = [0, 1, 2, 3, 4].map((k) => constantes.filter((x) => x.pos === k).length);
const altoAcerto = constantes.filter((x) => x.tot.acerto >= 0.45).sort((a, b) => b.tot.lucro - a.tot.lucro);
const passaram = escolhidas.filter((x) => x.m[3].ops >= 5 && x.m[3].lucro > 0);

// ---------- gestão de banca: mesma regra, banca de 2 SOL, tamanho pela banca, pausa e limite de perda ----------
interface Banca { nome: string; final: number; maxQueda: number; ops: number; pulou: number }
function banca(ops: Op[], nome: string, frac: number, pausa: boolean, limiteDia: number): Banca {
  let b = 2, pico = 2, queda = 0, n = 0, pulou = 0, seguidas = 0, pausaAte = 0, perdaJanela = 0, janela = 0;
  const abertas: number[] = [];
  for (const o of [...ops].sort((x, y) => x.t0 - y.t0)) {
    while (abertas.length && abertas[0] <= o.t0) abertas.shift();
    if (o.t0 - janela > 86400000) { janela = o.t0; perdaJanela = 0; }
    if (abertas.length >= 3 || o.t0 < pausaAte || (limiteDia && perdaJanela >= b * limiteDia)) { pulou++; continue; }
    const tam = frac ? Math.max(0.02, b * frac) : TAM;
    const res = tam * o.r; b += res; n++; abertas.push(o.t1); abertas.sort((x, y) => x - y);
    if (res < 0) { perdaJanela -= res; seguidas++; if (pausa && seguidas >= 3) { pausaAte = o.t1 + 600000; seguidas = 0; } } else seguidas = 0;
    pico = Math.max(pico, b); queda = Math.max(queda, (pico - b) / pico);
  }
  return { nome, final: b, maxQueda: queda, ops: n, pulou };
}

const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const cel = (m: M) => m.ops ? `${m.ops} / ${br(m.acerto * 100, 0)}% / ${m.lucro >= 0 ? '+' : ''}${br(m.lucro, 3)}` : '—';
const L = ['# Padrão antigo evoluído: acerto, risco-retorno e gestão de banca', '',
  `${br(A.negocios + Nv.negocios, 0)} negócios reais da pump.fun (gravação antiga ${br((A.t1 - A.t0) / 60000, 0)} min + nova ${br((Nv.t1 - Nv.t0) / 60000, 0)} min), em 4 pedaços: ${PED.join(', ')}.`,
  `${br(ENT.length * SAI.length, 0)} variações testadas (${ENT.length} entradas × ${SAI.length} saídas). 0,1 SOL por operação, todas as taxas, execução 1,5 s depois da decisão.`,
  'A escolha olha só os 3 primeiros pedaços (lucro em cada um e acerto ≥ 45%). O 4º pedaço é a prova cega.', '',
  `Passaram na escolha: **${escolhidas.length}**. Também lucraram na prova cega: **${passaram.length}**.`, '',
  '| Regra | ' + PED.join(' | ') + ' | Ganho médio / perda média |', '|---|---|---|---|---|---|',
  ...escolhidas.slice(0, 20).map((x) => { const t = medir(x.peds.flat().map((o) => o.r)); return `| ${x.k} | ${x.m.map((m, i) => i === 3 ? `**${cel(m)}**` : cel(m)).join(' | ')} | +${br(t.ganhoMedio * 100, 1)}% / ${br(t.perdaMedia * 100, 1)}% |`; }), ''];
L.push(`Com 5+ operações em cada pedaço: ${constantes.length} variações. Quantas lucraram em 4, 3, 2, 1 e 0 pedaços: ${porPos.slice().reverse().join(', ')}.`, '',
  '### As mais constantes', '', '| Regra | ' + PED.join(' | ') + ' | Total: acerto / lucro / ganho médio / perda média |', '|---|---|---|---|---|---|',
  ...constantes.slice(0, 12).map((x) => `| ${x.k} | ${x.m.map(cel).join(' | ')} | ${br(x.tot.acerto * 100, 0)}% / ${x.tot.lucro >= 0 ? '+' : ''}${br(x.tot.lucro, 3)} SOL / +${br(x.tot.ganhoMedio * 100, 1)}% / ${br(x.tot.perdaMedia * 100, 1)}% |`), '',
  `### Acerto de 45% ou mais no total (${altoAcerto.length} variações): as de maior lucro`, '', '| Regra | ' + PED.join(' | ') + ' | Total: acerto / lucro |', '|---|---|---|---|---|---|',
  ...altoAcerto.slice(0, 8).map((x) => `| ${x.k} | ${x.m.map(cel).join(' | ')} | ${br(x.tot.acerto * 100, 0)}% / ${x.tot.lucro >= 0 ? '+' : ''}${br(x.tot.lucro, 3)} SOL |`), '');
const alvo = (passaram[0] || constantes[0]);
if (alvo) {
  const ops = alvo.peds.flat();
  const bs = [banca(ops, '0,1 SOL fixo, sem regras', 0, false, 0), banca(ops, '5% da banca', 0.05, false, 0), banca(ops, '5% da banca + pausa de 10 min após 3 perdas', 0.05, true, 0),
    banca(ops, '5% da banca + pausa + para no dia se perder 15%', 0.05, true, 0.15), banca(ops, '2% da banca + pausa + para no dia se perder 10%', 0.02, true, 0.1)];
  L.push(`## Gestão de banca na regra ${passaram[0] ? 'que passou na prova cega' : 'melhor na escolha'}`, '', `"${alvo.k}", todos os 4 pedaços em ordem, banca inicial 2 SOL, no máximo 3 operações abertas.`, '',
    '| Gestão | Operações | Banca final | Resultado | Maior queda |', '|---|---|---|---|---|',
    ...bs.map((b) => `| ${b.nome} | ${b.ops}${b.pulou ? ` (pulou ${b.pulou})` : ''} | ${br(b.final, 3)} SOL | ${b.final >= 2 ? '+' : ''}${br((b.final / 2 - 1) * 100, 1)}% | ${br(b.maxQueda * 100, 1)}% |`), '');
}
L.push(`Processamento: ${((Date.now() - inicio) / 1000).toFixed(0)} s.`);
writeFileSync(process.env.SAIDA || 'RELATORIO_SCALP_EVOLUIDO.md', L.join('\n') + '\n');
writeFileSync('/tmp/evoluir.json', JSON.stringify(escolhidas.slice(0, 50).map((x) => ({ k: x.k, m: x.m })), null, 1));
console.log(L.join('\n'));
