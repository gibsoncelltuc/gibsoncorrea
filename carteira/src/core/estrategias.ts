// Motor de estratégias do bot: indicadores, backtest honesto e escolha de parâmetros.
// Regras para não se enganar: o sinal usa só candles fechados; a entrada é no candle seguinte;
// taxa e derrapagem nos dois lados; se stop e alvo caem no mesmo candle, conta o stop.

export interface Vela { t: number; o: number; h: number; l: number; c: number; v: number }
export type Mercado = 'cripto' | 'memecoin' | 'forex' | 'acoes';
export type Estrategia = 'scalp_rsi' | 'rompimento' | 'tendencia' | 'explosao';
export interface Params {
  est: Estrategia;
  a: number; b: number;        // parâmetros de entrada (significado depende da estratégia)
  sl: number; tp: number;      // stop e alvo em múltiplos de ATR (tp 0 = sem alvo fixo)
  trail: number;               // stop móvel em ATR (0 = desligado)
  hold: number;                // máximo de candles na operação
  lado: 'compra' | 'ambos';
  risco: number;               // fração do saldo arriscada por operação (ex.: 0.01 = 1%)
  tf?: number;                 // tempo gráfico em minutos (5, 15, 60)
}
export interface Custos { taxa: number; derrapagem: number } // por lado, em fração (0.001 = 0,1%)
export const CUSTOS: Record<Mercado, Custos> = {
  cripto: { taxa: 0.001, derrapagem: 0.0002 },     // corretora 0,1%
  memecoin: { taxa: 0.0035, derrapagem: 0.004 },   // pool 0,25% + prioridade; derrapagem em pool rasa
  forex: { taxa: 0.00004, derrapagem: 0.00003 },   // spread de corretora ECN
  acoes: { taxa: 0.0003, derrapagem: 0.0002 },
};
export interface Operacao { entrada: number; saida: number; tIn: number; tOut: number; lado: 1 | -1; qtd: number; resultado: number; motivo: string }
export interface Resultado { inicial: number; final: number; retorno: number; maxDD: number; ops: number; acerto: number; fatorLucro: number; quebrou: boolean; operacoes: Operacao[]; curva: number[] }

// junta velas de 5 min em velas maiores (k = quantas velas viram uma)
export function agregar(v: Vela[], k: number): Vela[] {
  if (k <= 1) return v;
  const r: Vela[] = [];
  for (let i = 0; i + k <= v.length; i += k) {
    const g = v.slice(i, i + k);
    r.push({ t: g[0].t, o: g[0].o, h: Math.max(...g.map((x) => x.h)), l: Math.min(...g.map((x) => x.l)), c: g[k - 1].c, v: g.reduce((s, x) => s + x.v, 0) });
  }
  return r;
}

// ---------- indicadores ----------
export function ema(x: number[], n: number) { const k = 2 / (n + 1); const r: number[] = []; let e = x[0]; for (let i = 0; i < x.length; i++) { e = i ? x[i] * k + e * (1 - k) : x[0]; r.push(e); } return r; }
export function rsi(x: number[], n: number) {
  const r = new Array(x.length).fill(50); let g = 0, p = 0;
  for (let i = 1; i < x.length; i++) {
    const d = x[i] - x[i - 1], up = Math.max(d, 0), dn = Math.max(-d, 0);
    if (i <= n) { g += up / n; p += dn / n; } else { g = (g * (n - 1) + up) / n; p = (p * (n - 1) + dn) / n; }
    if (i >= n) r[i] = p === 0 ? 100 : 100 - 100 / (1 + g / p);
  }
  return r;
}
export function atr(v: Vela[], n = 14) {
  const r: number[] = []; let a = 0;
  for (let i = 0; i < v.length; i++) {
    const tr = i ? Math.max(v[i].h - v[i].l, Math.abs(v[i].h - v[i - 1].c), Math.abs(v[i].l - v[i - 1].c)) : v[i].h - v[i].l;
    a = i < n ? (a * i + tr) / (i + 1) : (a * (n - 1) + tr) / n; r.push(a);
  }
  return r;
}
const maxJ = (x: number[], i: number, n: number) => { let m = -Infinity; for (let j = Math.max(0, i - n); j < i; j++) m = Math.max(m, x[j]); return m; };
const minJ = (x: number[], i: number, n: number) => { let m = Infinity; for (let j = Math.max(0, i - n); j < i; j++) m = Math.min(m, x[j]); return m; };

// Sinal no fechamento do candle i: 1 compra, -1 venda, 0 nada.
export type Sinais = Int8Array;
export function sinais(v: Vela[], p: Pick<Params, 'est' | 'a' | 'b' | 'lado'>): Sinais {
  const n = v.length, s = new Int8Array(n), c = v.map((x) => x.c);
  const vende = p.lado === 'ambos';
  if (p.est === 'scalp_rsi') {
    // volta à média: RSI curto esticado, a favor da tendência longa (EMA 200)
    const r = rsi(c, p.a), e = ema(c, 200);
    for (let i = 200; i < n; i++) {
      if (r[i] < p.b && c[i] > e[i]) s[i] = 1;
      else if (vende && r[i] > 100 - p.b && c[i] < e[i]) s[i] = -1;
    }
  } else if (p.est === 'rompimento') {
    // rompe a máxima/mínima dos últimos a candles com volume b vezes acima da média
    const h = v.map((x) => x.h), l = v.map((x) => x.l), vol = v.map((x) => x.v), mv = ema(vol, 30);
    for (let i = p.a + 1; i < n; i++) {
      const volOk = p.b <= 0 || vol[i] > mv[i - 1] * p.b;
      if (c[i] > maxJ(h, i, p.a) && volOk) s[i] = 1;
      else if (vende && c[i] < minJ(l, i, p.a) && volOk) s[i] = -1;
    }
  } else if (p.est === 'tendencia') {
    // cruzamento de médias rápidas/lentas
    const f = ema(c, p.a), sl = ema(c, p.b);
    for (let i = p.b + 1; i < n; i++) {
      if (f[i] > sl[i] && f[i - 1] <= sl[i - 1]) s[i] = 1;
      else if (vende && f[i] < sl[i] && f[i - 1] >= sl[i - 1]) s[i] = -1;
    }
  } else {
    // explosão (memecoin): candle de alta de a% com volume b vezes a média
    const vol = v.map((x) => x.v), mv = ema(vol, 30);
    for (let i = 31; i < n; i++) {
      const alta = (c[i] - v[i].o) / v[i].o * 100;
      if (alta > p.a && vol[i] > mv[i - 1] * p.b) s[i] = 1;
      else if (vende && alta < -p.a && vol[i] > mv[i - 1] * p.b) s[i] = -1;
    }
  }
  return s;
}

export function backtest(v: Vela[], p: Params, inicial: number, custo: Custos, s: Sinais = sinais(v, p), A: number[] = atr(v)): Resultado {
  let saldo = inicial, pico = inicial, maxDD = 0, ganho = 0, perda = 0, acertos = 0;
  const ops: Operacao[] = [], curva: number[] = [];
  let pos: null | { lado: 1 | -1; preco: number; qtd: number; stop: number; alvo: number; ext: number; i0: number; t0: number; atr: number } = null;
  const ida = custo.taxa + custo.derrapagem;
  const fechar = (preco: number, t: number, motivo: string) => {
    const p0 = pos!; const px = preco * (1 - p0.lado * ida);
    const res = p0.lado * (px - p0.preco) * p0.qtd; // taxa e derrapagem já embutidas nos preços efetivos
    saldo += res; if (res > 0) { ganho += res; acertos++; } else perda -= res;
    ops.push({ entrada: p0.preco, saida: px, tIn: p0.t0, tOut: t, lado: p0.lado, qtd: p0.qtd, resultado: res, motivo });
    pos = null;
  };
  for (let i = 1; i < v.length; i++) {
    const b = v[i];
    if (pos) {
      const L = pos.lado;
      // stop móvel acompanha o melhor preço já visto
      if (p.trail > 0) {
        pos.ext = L === 1 ? Math.max(pos.ext, b.h) : Math.min(pos.ext, b.l);
        const novo = pos.ext - L * p.trail * pos.atr;
        pos.stop = L === 1 ? Math.max(pos.stop, novo) : Math.min(pos.stop, novo);
      }
      const bateStop = L === 1 ? b.l <= pos.stop : b.h >= pos.stop;
      const bateAlvo = pos.alvo > 0 && (L === 1 ? b.h >= pos.alvo : b.l <= pos.alvo);
      if (bateStop) fechar(L === 1 ? Math.min(b.o, pos.stop) : Math.max(b.o, pos.stop), b.t, 'stop');
      else if (bateAlvo) fechar(L === 1 ? Math.max(b.o, pos.alvo) : Math.min(b.o, pos.alvo), b.t, 'alvo');
      else if (i - pos.i0 >= p.hold) fechar(b.c, b.t, 'tempo');
    }
    // entra no candle i usando o sinal do candle anterior
    if (!pos && s[i - 1] !== 0 && saldo > inicial * 0.05 && A[i - 1] > 0) {
      const L = s[i - 1] as 1 | -1, a = A[i - 1];
      const preco = b.o * (1 + L * ida);
      const dist = p.sl * a;
      let qtd = (saldo * p.risco) / dist;
      qtd = Math.min(qtd, saldo / preco); // sem alavancagem
      if (qtd > 0 && isFinite(qtd)) pos = { lado: L, preco, qtd, stop: b.o - L * dist, alvo: p.tp > 0 ? b.o + L * p.tp * a : 0, ext: b.o, i0: i, t0: b.t, atr: a };
      // pode bater o stop no próprio candle de entrada
      if (pos) {
        const bate = L === 1 ? b.l <= pos.stop : b.h >= pos.stop;
        if (bate) fechar(pos.stop, b.t, 'stop');
      }
    }
    const marcado = pos ? saldo + pos.lado * (b.c - pos.preco) * pos.qtd : saldo;
    pico = Math.max(pico, marcado); maxDD = Math.max(maxDD, (pico - marcado) / pico);
    if (i % 12 === 0) curva.push(marcado);
  }
  if (pos) fechar(v[v.length - 1].c, v[v.length - 1].t, 'fim');
  return {
    inicial, final: saldo, retorno: saldo / inicial - 1, maxDD, ops: ops.length, acerto: ops.length ? acertos / ops.length : 0,
    fatorLucro: perda ? ganho / perda : ganho > 0 ? 99 : 0, quebrou: maxDD >= 0.5 || saldo < inicial * 0.5, operacoes: ops, curva,
  };
}

// ---------- grade de configurações ----------
export function grade(m: Mercado): Params[] {
  const entradas: Pick<Params, 'est' | 'a' | 'b'>[] = [];
  for (const a of [3, 7, 14]) for (const b of [15, 25, 35]) entradas.push({ est: 'scalp_rsi', a, b });
  for (const a of [12, 24, 48]) for (const b of [0, 1.5, 2.5]) entradas.push({ est: 'rompimento', a, b });
  for (const [a, b] of [[5, 20], [9, 21], [12, 50], [20, 100]]) entradas.push({ est: 'tendencia', a, b });
  if (m === 'memecoin' || m === 'cripto') for (const a of [1, 2, 4]) for (const b of [2, 3, 5]) entradas.push({ est: 'explosao', a, b });
  const r: Params[] = [];
  const lados: Params['lado'][] = m === 'memecoin' ? ['compra'] : ['compra', 'ambos'];
  for (const e of entradas) for (const lado of lados) for (const sl of [1, 2, 3]) for (const tp of [0, 1.5, 3, 6]) for (const trail of [0, 2]) for (const hold of [12, 48, 144])
    r.push({ ...e, lado, sl, tp, trail, hold, risco: 0.01 });
  return r;
}
export const nomeParams = (p: Params) => {
  const e = { scalp_rsi: `RSI${p.a}<${p.b}`, rompimento: `Rompe${p.a}${p.b ? ` vol×${p.b}` : ''}`, tendencia: `EMA${p.a}/${p.b}`, explosao: `Explosão ${p.a}% vol×${p.b}` }[p.est];
  return `${p.tf ? (p.tf >= 60 ? p.tf / 60 + 'h' : p.tf + 'min') + ' · ' : ''}${e} · stop ${p.sl}ATR · alvo ${p.tp ? p.tp + 'ATR' : 'livre'}${p.trail ? ` · móvel ${p.trail}ATR` : ''} · máx ${p.hold} velas · ${p.lado === 'ambos' ? 'compra e venda' : 'só compra'}`;
};
export const NOME_EST: Record<Estrategia, string> = { scalp_rsi: 'Scalp de volta à média (RSI)', rompimento: 'Rompimento com volume', tendencia: 'Seguir tendência (médias)', explosao: 'Explosão de volume (memecoin)' };
export const nota = (r: Resultado) => (r.ops < 5 ? -1 : r.retorno - 0.5 * r.maxDD - (r.quebrou ? 1 : 0));
