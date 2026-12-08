// Melhora o formato antigo (Nascimento e Recuo) na gravação antiga, mirando 45–60% de acerto com lucro,
// e confere na gravação nova sem mexer em nada. Mesma simulação honesta do scalp-backtest:
// curva exata, todas as taxas, entrada e saída 1,5 s depois da decisão.
// Uso: ANTIGA=/tmp/gravacao NOVA=/tmp/gravacao2 npx tsx testes/melhorar.mts
import { readFileSync, writeFileSync } from 'node:fs';
import { simCompra, simVenda, CUSTO, type Curva } from '../src/core/scalp';

const ATRASO = 1500, TAM = 0.1;
type N = [number, string, string, number, number, number, number, number];
interface Gravacao { nome: string; porMint: Map<string, N[]>; nasc: Map<string, { t: number; criador?: string; devPct?: number }>; notas: Map<string, { t: number; nota: number; ok: boolean }[]>; corte: number; negocios: number; minutos: number }
function carregar(pasta: string, nome: string): Gravacao {
  const negs: N[] = [];
  for (const l of readFileSync(pasta + '/negocios.jsonl', 'utf8').split('\n')) { if (!l) continue; try { negs.push(JSON.parse(l)); } catch { /* linha cortada */ } }
  negs.sort((a, b) => a[0] - b[0]);
  const nasc = new Map(), notas = new Map<string, { t: number; nota: number; ok: boolean }[]>();
  for (const l of readFileSync(pasta + '/eventos.jsonl', 'utf8').split('\n')) {
    let e: any; try { e = JSON.parse(l); } catch { continue; }
    if (e.tipo === 'nasceu') nasc.set(e.mint, { t: e.t, criador: e.criador, devPct: e.devPct });
    if (e.tipo === 'nota') { const x = notas.get(e.mint) || []; x.push({ t: e.t, nota: e.nota, ok: e.estado === 'aprovada' && !e.devVendeu }); notas.set(e.mint, x); }
  }
  const porMint = new Map<string, N[]>();
  for (const n of negs) { let x = porMint.get(n[1]); if (!x) porMint.set(n[1], (x = [])); x.push(n); }
  const T0 = negs[0][0], T1 = negs[negs.length - 1][0];
  return { nome, porMint, nasc, notas, corte: T0 + (T1 - T0) * 0.6, negocios: negs.length, minutos: (T1 - T0) / 60000 };
}
const curva = (n: N): Curva => ({ vSol: n[6], vTok: n[7] });
const precoN = (n: N) => n[6] / n[7];
const depois = (l: N[], t: number, desde = 0) => { let i = desde; while (i < l.length && l[i][0] < t) i++; return i < l.length ? i : -1; };
const notaEm = (g: Gravacao, mint: string, t: number) => { const l = g.notas.get(mint); if (!l) return null; let r = null; for (const x of l) { if (x.t > t) break; r = x; } return r; };

// ---------- entradas: formato antigo + filtros de agressão (fluxo e proporção de compras nos últimos 20 s) ----------
interface Entrada { id: string; tipo: 'cedo' | 'recuo'; nota: number; idade?: number; comp: number; queda?: number; alta?: number; fluxo: number; prop: number; dev: number }
const ENTRADAS: Entrada[] = [];
for (const nota of [55, 70]) for (const fluxo of [-99, 0, 2]) for (const prop of [0, 0.6]) for (const dev of [1, 0.1]) {
  const f = `${fluxo > -99 ? ` fluxo 20s≥${fluxo} SOL` : ''}${prop ? ` compras≥${prop * 100}%` : ''}${dev < 1 ? ' criador≤10%' : ''} nota≥${nota}`;
  for (const idade of [30, 60, 90]) for (const comp of [5, 8, 12, 20]) ENTRADAS.push({ id: `Nascimento ≤${idade}s ≥${comp} compradores${f}`, tipo: 'cedo', nota, idade, comp, fluxo, prop, dev });
  for (const queda of [0.1, 0.15, 0.2]) for (const alta of [0.3, 0.5]) for (const comp of [10, 20]) ENTRADAS.push({ id: `Recuo −${queda * 100}% após +${alta * 100}% ≥${comp} compradores${f}`, tipo: 'recuo', nota, queda, alta, comp, fluxo, prop, dev });
}
function sinais(g: Gravacao, e: Entrada): { t: number; mint: string }[] {
  const out: { t: number; mint: string }[] = [];
  for (const [mint, l] of g.porMint) {
    if (l.length < 15) continue;
    const ns = g.nasc.get(mint);
    if (e.tipo === 'cedo' && !ns) continue;
    if (e.dev < 1 && (ns?.devPct == null || ns.devPct > e.dev)) continue;
    let ult = -Infinity, alto = 0, altoT = 0, ini = 0, fl = 0, cs = 0, vs = 0, entrou = false;
    const comp = new Set<string>();
    for (let i = 0; i < l.length; i++) {
      const n = l[i], t = n[0], pr = precoN(n), mcap = pr * 1e9;
      if (n[3]) comp.add(n[2]);
      fl += n[3] ? n[4] : -n[4]; if (n[3]) cs++; else vs++;
      while (l[ini][0] < t - 20000) { const o = l[ini]; fl -= o[3] ? o[4] : -o[4]; if (o[3]) cs--; else vs--; ini++; }
      if (e.tipo === 'recuo' && (pr > alto || t - altoT > 120000)) { alto = pr; altoT = t; }
      if (t - ult < 300000 || (entrou && e.tipo === 'cedo')) continue;
      if (mcap < 25 || mcap > 400) continue;
      const x = notaEm(g, mint, t); if (!x || !x.ok || x.nota < e.nota) continue;
      if (fl < e.fluxo || (e.prop && cs / Math.max(1, cs + vs) < e.prop)) continue;
      let ok: boolean;
      if (e.tipo === 'cedo') ok = t - ns!.t <= e.idade! * 1000 && comp.size >= e.comp;
      else { const base = precoN(l[0]); ok = alto / base - 1 >= e.alta! && alto / base - 1 <= 1 && pr <= alto * (1 - e.queda!) && pr >= alto * (1 - e.queda! - 0.1) && comp.size >= e.comp; }
      if (ok) { out.push({ t, mint }); ult = t; entrou = true; }
    }
  }
  return out;
}
// ---------- saídas: alvos menores e stops mais largos sobem o acerto; vale só se o lucro continuar ----------
interface Saida { id: string; alvo: number; stop: number; tempo: number }
const SAIDAS: Saida[] = [];
for (const alvo of [0.03, 0.05, 0.08, 0.1, 0.15]) for (const stop of [0.1, 0.15, 0.2, 0.3]) for (const tempo of [20, 60, 180]) SAIDAS.push({ id: `alvo +${alvo * 100}% stop −${stop * 100}% até ${tempo}s`, alvo, stop, tempo });
function simular(g: Gravacao, s: { t: number; mint: string }, sd: Saida): number | null {
  const l = g.porMint.get(s.mint)!, ns = g.nasc.get(s.mint);
  const ie = depois(l, s.t + ATRASO); if (ie < 0) return null;
  const { tokens } = simCompra(curva(l[ie]), TAM - CUSTO.prioridadeSol);
  let dec = -1;
  for (let i = ie + 1; i < l.length; i++) {
    const n = l[i], r = (simVenda(curva(n), tokens).sol - CUSTO.prioridadeSol) / TAM - 1;
    const devVendeu = ns?.criador && !n[3] && ns.criador.startsWith(n[2]);
    if (r >= sd.alvo || r <= -sd.stop || n[0] - l[ie][0] >= sd.tempo * 1000 || devVendeu) { dec = i; break; }
  }
  const is = dec < 0 ? l.length - 1 : depois(l, l[dec][0] + ATRASO, dec);
  return (simVenda(curva(l[is < 0 ? l.length - 1 : is]), tokens).sol - CUSTO.prioridadeSol) / TAM - 1;
}
interface Med { ops: number; acerto: number; lucro: number; medio: number }
const medir = (rs: number[]): Med => ({ ops: rs.length, acerto: rs.length ? rs.filter((r) => r > 0).length / rs.length : 0, lucro: rs.reduce((a, r) => a + r * TAM, 0), medio: rs.length ? rs.reduce((a, r) => a + r, 0) / rs.length : 0 });
function rodar(g: Gravacao) {
  const res = new Map<string, { a: Med; b: Med; tudo: Med }>();
  for (const e of ENTRADAS) {
    const sg = sinais(g, e);
    for (const sd of SAIDAS) {
      const a: number[] = [], b: number[] = [];
      for (const s of sg) { const r = simular(g, s, sd); if (r != null) (s.t < g.corte ? a : b).push(r); }
      res.set(e.id + ' | ' + sd.id, { a: medir(a), b: medir(b), tudo: medir([...a, ...b]) });
    }
  }
  return res;
}

const inicio = Date.now();
const antiga = carregar(process.env.ANTIGA || '/tmp/gravacao', 'antiga');
const rA = rodar(antiga);
const nova = carregar(process.env.NOVA || '/tmp/gravacao2', 'nova');
const rN = rodar(nova);
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const cel = (m: Med) => m.ops ? `${m.ops} / ${br(m.acerto * 100, 0)}% / ${m.lucro >= 0 ? '+' : ''}${br(m.lucro, 3)} SOL` : '0 ops';
// critério escolhido SÓ na gravação antiga (como pedido): acerto ≥ 45% e lucro nos dois pedaços dela
const aprov = [...rA].filter(([, r]) => r.a.ops >= 8 && r.b.ops >= 5 && r.a.acerto >= 0.45 && r.b.acerto >= 0.45 && r.a.lucro > 0 && r.b.lucro > 0)
  .sort((x, y) => y[1].tudo.lucro - x[1].tudo.lucro);
const passouNova = aprov.filter(([k]) => { const n = rN.get(k)!; return n.tudo.ops >= 5 && n.tudo.lucro > 0 && n.tudo.acerto >= 0.45; });
const L = [
  '# Formato antigo melhorado (Nascimento e Recuo) — 45%+ de acerto com lucro', '',
  `Gravação antiga: ${br(antiga.negocios, 0)} negócios em ${br(antiga.minutos, 0)} min. Gravação nova (conferência, regras não mexidas): ${br(nova.negocios, 0)} negócios em ${br(nova.minutos, 0)} min.`,
  `${br(ENTRADAS.length * SAIDAS.length, 0)} regras testadas. 0,1 SOL por operação, todas as taxas, entrada e saída 1,5 s depois da decisão.`, '',
  `Escolhidas só na gravação antiga (acerto ≥ 45% e lucro no começo E no fim dela): **${aprov.length}**.`,
  `Dessas, também com acerto ≥ 45% e lucro na gravação nova: **${passouNova.length}**.`, '',
  '| Regra | Antiga, começo (ops / acerto / lucro) | Antiga, fim | Nova (conferência) |', '|---|---|---|---|',
  ...(passouNova.length ? passouNova : aprov).slice(0, 25).map(([k, r]) => `| ${k} | ${cel(r.a)} | ${cel(r.b)} | **${cel(rN.get(k)!.tudo)}** |`), '',
  `Processamento: ${((Date.now() - inicio) / 1000).toFixed(0)} s.`];
writeFileSync(process.env.SAIDA || 'RELATORIO_SCALP_MELHORADO.md', L.join('\n') + '\n');
writeFileSync('/tmp/melhorar.json', JSON.stringify({ aprov: aprov.map(([k, r]) => ({ k, ...r, nova: rN.get(k) })) }, null, 1));
console.log(L.join('\n'));
