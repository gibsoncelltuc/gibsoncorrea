// Robô a noite inteira em contas demo com dados AO VIVO (paper trading).
// Para cada mercado: a configuração campeã + as alternativas, cada uma com US$ 1 mil, 5 mil e 10 mil.
// Se uma conta cai 50% o próprio robô troca de configuração (reiniciarComOutra) e anota.
// Retoma do arquivo de estado se for reiniciado. Uso: HORAS=10 npx tsx testes/noite.mts
import { writeFileSync, readFileSync, existsSync, mkdirSync } from 'node:fs';
import { PRESETS, MERCADOS, ativosDe, novaConta, ciclo, resumo, valorConta, type Conta } from '../src/core/bot';
import { nomeParams } from '../src/core/estrategias';

const PASTA = process.env.PASTA || '/tmp/vortyx-noite';
const HORAS = +(process.env.HORAS || 10);
const RELATORIO = process.env.RELATORIO || 'RELATORIO_NOITE.md';
mkdirSync(PASTA, { recursive: true });
const ESTADO = PASTA + '/estado.json';

// fetch com memória (contas que olham o mesmo ativo dividem o download) e fila para o GeckoTerminal (limite ~30/min)
const fetchOrig = globalThis.fetch;
const memo = new Map<string, { t: number; corpo: string; ok: boolean; status: number }>();
let ultimoGecko = 0;
globalThis.fetch = (async (u: any, o?: any) => {
  const url = String(u);
  const m = memo.get(url);
  if (m && Date.now() - m.t < 55000) return new Response(m.corpo, { status: m.status });
  if (url.includes('geckoterminal')) {
    const espera = ultimoGecko + 2300 - Date.now();
    if (espera > 0) await new Promise((r) => setTimeout(r, espera));
    ultimoGecko = Date.now();
  }
  const r = await fetchOrig(u, o);
  const corpo = await r.text();
  memo.set(url, { t: Date.now(), corpo, ok: r.ok, status: r.status });
  if (memo.size > 500) memo.clear();
  return new Response(corpo, { status: r.status });
}) as typeof fetch;

interface Estado { inicio: number; contas: Conta[]; ciclos: number; erros: number }
let E: Estado;
if (existsSync(ESTADO)) {
  E = JSON.parse(readFileSync(ESTADO, 'utf8'));
  console.log('retomando', E.contas.length, 'contas, ciclo', E.ciclos);
} else {
  E = { inicio: Date.now(), contas: [], ciclos: 0, erros: 0 };
  for (const { m, nome } of MERCADOS) {
    const p = PRESETS[m];
    if (!p) { console.log('sem preset para', m); continue; }
    const ativos = await ativosDe(m);
    if (!ativos.length) { console.log('sem ativos para', m); continue; }
    const configs = [{ params: p.params, nome: 'campeã' }, ...(p.alternativas || []).map((a, i) => ({ params: a.params, nome: 'alternativa ' + (i + 1) }))];
    for (const cfg of configs) for (const cap of [1000, 5000, 10000]) {
      const c = novaConta(`${nome} · ${cfg.nome} · US$ ${cap / 1000} mil`, m, cap, ativos, cfg.params);
      E.contas.push(c);
    }
    console.log(m, ativos.map((a) => a.nome).join(','), configs.length, 'configs');
  }
}

const fim = E.inicio + HORAS * 3600000;
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const pc = (v: number) => (v >= 0 ? '+' : '') + br(v * 100) + '%';

function maxDD(c: Conta) { let pico = -Infinity, dd = 0; for (const [, v] of c.curva) { pico = Math.max(pico, v); dd = Math.max(dd, 1 - v / pico); } return dd; }

function relatorio() {
  const h = (Date.now() - E.inicio) / 3600000;
  const L: string[] = [`# Robô demo ao vivo: relatório da noite`, '', `Início ${new Date(E.inicio).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} (Brasília) · ${br(h, 1)} h rodando · ${E.ciclos} ciclos · dados reais (Binance e GeckoTerminal), dinheiro de mentira.`, ''];
  L.push('Cada conta usa uma configuração encontrada nos testes. Taxas e derrapagem descontadas. "Trocas" = quantas vezes a conta caiu 50% e o robô trocou sozinho de configuração.', '');
  for (const { m, nome } of MERCADOS) {
    const cs = E.contas.filter((c) => c.mercado === m);
    if (!cs.length) continue;
    L.push(`## ${nome}`, '', '| Conta | Configuração | Valor | Resultado | Queda máx. | Operações | Acerto | Trocas |', '|---|---|---|---|---|---|---|---|');
    for (const c of cs) {
      const r = resumo(c);
      L.push(`| ${c.nome.replace(nome + ' · ', '')} | ${nomeParams(c.params)} | US$ ${br(r.valor)} | ${pc(r.retorno)} | ${br(maxDD(c) * 100, 1)}% | ${r.ops} (${r.abertas} abertas) | ${r.ops ? br(r.acerto * 100, 0) + '%' : '-'} | ${c.quebras} |`);
    }
    const media = cs.reduce((s, c) => s + resumo(c).retorno, 0) / cs.length;
    L.push('', `Média do mercado: ${pc(media)}.`, '');
    const trocas = cs.flatMap((c) => c.trocas);
    if (trocas.length) L.push('Trocas automáticas:', ...trocas.map((t) => '- ' + t), '');
  }
  writeFileSync(RELATORIO, L.join('\n'));
}

while (Date.now() < fim) {
  const t0 = Date.now();
  for (const c of E.contas) {
    try { await ciclo(c); } catch (e) { E.erros++; console.log('erro', c.nome, (e as Error).message); }
  }
  E.ciclos++;
  writeFileSync(ESTADO, JSON.stringify(E));
  relatorio();
  const tot = E.contas.reduce((s, c) => s + valorConta(c) / c.inicial - 1, 0) / Math.max(1, E.contas.length);
  console.log(new Date().toISOString(), 'ciclo', E.ciclos, 'média', pc(tot), 'em', Math.round((Date.now() - t0) / 1000) + 's');
  const espera = 120000 - (Date.now() - t0);
  if (espera > 0) await new Promise((r) => setTimeout(r, espera));
}
relatorio();
console.log('fim');
