// Motor do Vyx Scalp: liga os três braços (radar, analista, operador) e roda sem parar.
import {
  WS, RPC_WS, PROGRAMA_PUMP, lerEventoPump, ESTILOS, CONFIG_PADRAO, avaliar, aplicarNegocio, decidir, fluxo, deveSair, valorVenda, tokensCompra, lerProjeto, membrosTelegram, rugcheck,
  type Moeda, type Conta, type Config, type Posicao, type Fechada, type Estilo, type Radar,
} from './scalp';
import { levantarHype, paraRadar, type LeituraHype } from './diario';

export interface Executor {
  comprar(mint: string, sol: number): Promise<{ tokens: number; solGasto: number; assinatura: string }>;
  vender(mint: string, tokens: number): Promise<{ sol: number; assinatura: string }>;
}
export interface Evento { t: number; tipo: 'nova' | 'aprovada' | 'reprovada' | 'entrou' | 'saiu' | 'erro' | 'info'; txt: string; mint?: string }
export interface Opcoes { fetch?: typeof fetch; servidor?: boolean; config?: Partial<Config>; contas?: Conta[]; executor?: Executor; aoMudar?: () => void; aoNegocio?: (mint: string, carteira: string, compra: boolean, sol: number, tokens: number, vSol: number, vTok: number) => void; aoNotar?: (m: Moeda) => void; aoNascer?: (m: Moeda) => void; aoHype?: (l: LeituraHype) => void; ritmo?: Ritmo; log?: (s: string) => void }
// ritmo do robô (ms): padrão 4000 / 2000 / 1000, até 150 moedas vigiadas, 5 min sem voltar na mesma moeda
export interface Ritmo { vigiarMs: number; analisarMs: number; operarMs: number; vigiarMax: number; reentradaMs: number; semHype?: boolean }
export const RITMO_PADRAO: Ritmo = { vigiarMs: 4000, analisarMs: 2000, operarMs: 1000, vigiarMax: 150, reentradaMs: 300000 };
export interface Placar { estilo: string; nome: string; real: boolean; saldoSol: number; inicialSol: number; ops: number; ganhos: number; lucroSol: number; lucroUsd: number; abertas: number; melhor?: Fechada; pior?: Fechada }

const JANELA_VIGIA_MIN = 120;

export class Motor {
  moedas = new Map<string, Moeda>();
  contas: Conta[];
  eventos: Evento[] = [];
  solUsd = 150;
  cfg: Config;
  ligado = false;
  conectado = false;
  inicio = Date.now();
  cont = { novas: 0, analisadas: 0, aprovadas: 0, reprovadas: 0, mortas: 0 };
  private vistosX = new Map<string, number>();
  private pendentes: { mint: string; estilo: string; t: number; motivo: string; real: boolean }[] = [];
  private analisando = new Set<string>();
  private timers: ReturnType<typeof setInterval>[] = [];
  private semPreco = new Map<string, number>();
  private ws?: WebSocket;
  private wsLogs?: WebSocket;
  conectadoRede = false;
  private falhasRede = 0;
  negociosPorSeg = 0;
  private contNeg = 0;
  private atividade = new Map<string, number[]>();
  private f: typeof fetch;
  ritmo: Ritmo;
  private errosReais = 0;
  private operando = false;
  private realPausado = '';

  constructor(private o: Opcoes = {}) {
    this.f = o.fetch || fetch.bind(globalThis);
    this.ritmo = { ...RITMO_PADRAO, ...(o.ritmo || {}) };
    this.cfg = { ...CONFIG_PADRAO, ...(o.config || {}) };
    this.contas = (o.contas || []).filter((c) => c.estilo === 'real' || ESTILOS.some((e) => e.id === c.estilo)); // contas de estilos antigos saem
    if (!ESTILOS.some((e) => e.id === this.cfg.estiloReal)) this.cfg.estiloReal = ESTILOS[0].id;
    for (const e of ESTILOS) if (!this.contas.find((c) => c.estilo === e.id)) this.contas.push({ estilo: e.id, inicialSol: this.cfg.contaDemoSol, saldoSol: this.cfg.contaDemoSol, abertas: [], fechadas: [] });
    if (!this.contas.find((c) => c.estilo === 'real')) this.contas.push({ estilo: 'real', inicialSol: 0, saldoSol: 0, abertas: [], fechadas: [] });
  }

  private ev(tipo: Evento['tipo'], txt: string, mint?: string) {
    this.eventos.unshift({ t: Date.now(), tipo, txt, mint });
    this.eventos = this.eventos.slice(0, 300);
    this.o.log?.(`[${tipo}] ${txt}`);
  }
  private mudou() { this.o.aoMudar?.(); }
  private async json(u: string, ms = 9000) { const r = await this.f(u, { signal: AbortSignal.timeout(ms) }); if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); }

  iniciar() {
    if (this.ligado) return;
    this.ligado = true;
    this.conectar();
    this.conectarRede();
    this.preçoSol();
    this.timers.push(setInterval(() => { this.negociosPorSeg = this.contNeg / 10; this.contNeg = 0; }, 10000));
    this.descobrir();
    this.timers.push(setInterval(() => this.vigiar().catch(() => {}), this.ritmo.vigiarMs));
    this.timers.push(setInterval(() => this.analisar(), this.ritmo.analisarMs));
    this.timers.push(setInterval(() => { if (!this.operando) { this.operando = true; this.operar().catch((e) => this.ev('erro', 'operador: ' + (e as Error).message)).finally(() => { this.operando = false; }); } }, this.ritmo.operarMs));
    this.timers.push(setInterval(() => this.descobrir(), 60000));
    this.timers.push(setInterval(() => this.preçoSol(), 60000));
    this.timers.push(setInterval(() => this.limpar(), 30000));
    if (!this.ritmo.semHype) this.atualizarRadar(); if (!this.ritmo.semHype) this.timers.push(setInterval(() => this.atualizarRadar(), 30 * 60000));
    this.ev('info', 'Vyx Scalp ligado: radar, analista e operador trabalhando.');
  }
  parar() {
    this.ligado = false;
    this.timers.forEach(clearInterval); this.timers = [];
    try { this.ws?.close(); } catch { /* */ }
    try { this.wsLogs?.close(); } catch { /* */ }
    this.ev('info', 'Vyx Scalp desligado.');
    this.mudou();
  }

  // ---------- braço 1: radar ----------
  private conectar() {
    if (!this.ligado) return;
    const ws = new WebSocket(WS);
    this.ws = ws;
    // vigia: a conexão de lançamentos pode ficar muda sem fechar (aconteceu na peneira de 09/12); sem nenhum lançamento em 2 min, reconecta
    // se travar, close() pode nunca terminar (aconteceu na noite de 09/12): abandona o socket e abre outro por conta própria
    let ultimo = Date.now(), acabou = false;
    const recomecar = () => { if (acabou) return; acabou = true; clearInterval(vigia); ws.onopen = ws.onclose = ws.onerror = ws.onmessage = null; try { ws.close(); } catch { /* */ } this.conectado = false; if (this.ligado && this.ws === ws) setTimeout(() => this.conectar(), 3000); };
    const vigia = setInterval(() => { if (Date.now() - ultimo > 120000) { this.ev('info', 'lançamentos da pump.fun parados há 2 min; reconectando'); recomecar(); } }, 15000);
    ws.onopen = () => { this.conectado = true; ultimo = Date.now(); ws.send(JSON.stringify({ method: 'subscribeNewToken' })); ws.send(JSON.stringify({ method: 'subscribeMigration' })); this.mudou(); };
    ws.onclose = recomecar;
    ws.onerror = recomecar;
    ws.onmessage = (e) => { try { const d = JSON.parse(String(e.data)); if (d.txType === 'create') ultimo = Date.now(); this.mensagem(d); } catch { /* */ } };
  }
  private mensagem(d: any) {
    if (d.txType === 'create' && d.mint) {
      if (this.moedas.has(d.mint)) return;
      this.cont.novas++;
      const m = this.nova(d.mint, d.symbol || '?', d.name || '', 'pump.fun ao vivo', Date.now());
      this.contarNome(m.simbolo);
      queueMicrotask(() => this.o.aoNascer?.(m));
      m.criador = d.traderPublicKey; m.uri = d.uri; m.devPct = (+d.initialBuy || 0) / 1e9;
      m.preco = (+d.vSolInBondingCurve || 30) / (+d.vTokensInBondingCurve || 1.073e9); m.mcapSol = +d.marketCapSol || 28; m.dex = d.pool === 'pump' ? 'pumpfun' : String(d.pool || '');
      return;
    }
    if ((d.txType === 'migrate' || d.txType === 'migration') && d.mint) {
      const m = this.moedas.get(d.mint);
      if (m) { m.dex = 'pumpswap'; this.ev('info', `${m.simbolo} completou a curva e foi para a corretora (PumpSwap)`, m.mint); }
      return;
    }
    if ((d.txType === 'buy' || d.txType === 'sell') && d.mint) this.negocio(d.mint, d.traderPublicKey, d.txType === 'buy', +d.solAmount || 0, +d.tokenAmount || 0, +d.vSolInBondingCurve || 0, +d.vTokensInBondingCurve || 0);
  }
  // todos os negócios da pump.fun, de graça, pelos logs da rede Solana
  private conectarRede() {
    if (!this.ligado) return;
    const rpcs = typeof window !== 'undefined' ? RPC_WS.slice(1) : RPC_WS;
    const rpc = rpcs[this.falhasRede % rpcs.length];
    const ws = new WebSocket(rpc.url);
    this.wsLogs = ws;
    let ultimo = Date.now(), acabou = false;
    // travou (30 s sem nada) ou caiu: abandona o socket (close() pode nunca terminar) e reconecta, trocando de servidor se este falhou
    const recomecar = (travou: boolean) => { if (acabou) return; acabou = true; clearInterval(vigia); ws.onopen = ws.onclose = ws.onerror = ws.onmessage = null; try { ws.close(); } catch { /* */ } if (travou) this.ev('info', `negócios da rede parados há 30 s (${rpc.url}); reconectando`); if (!this.conectadoRede || travou) this.falhasRede++; this.conectadoRede = false; if (this.ligado && this.wsLogs === ws) setTimeout(() => this.conectarRede(), 3000); };
    const vigia = setInterval(() => { if (Date.now() - ultimo > 30000) recomecar(true); }, 10000);
    ws.onopen = () => { ws.send(JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'logsSubscribe', params: [{ mentions: [PROGRAMA_PUMP] }, { commitment: rpc.nivel }] })); };
    ws.onclose = () => recomecar(false);
    ws.onerror = () => recomecar(false);
    ws.onmessage = (e) => {
      ultimo = Date.now();
      let d: any; try { d = JSON.parse(String(e.data)); } catch { return; }
      if (d.id === 1 && d.result !== undefined) { this.conectadoRede = true; this.mudou(); return; }
      const v = d.params?.result?.value;
      if (!v || v.err) return;
      for (const l of v.logs as string[]) {
        const x = lerEventoPump(l);
        if (!x) continue;
        if (x.tipo === 'completo') { const m = this.moedas.get(x.mint); if (m && m.dex !== 'pumpswap') { m.dex = 'pumpswap'; m.curva = undefined; this.ev('info', `${m.simbolo} completou a curva e foi para a corretora`, m.mint); } continue; }
        this.contNeg++;
        this.o.aoNegocio?.(x.mint, x.carteira, x.compra, x.sol, x.tokens, x.vSol, x.vTok);
        this.negocio(x.mint, x.carteira, x.compra, x.sol, x.tokens, x.vSol, x.vTok);
      }
    };
  }
  private negocio(mint: string, carteira: string, compra: boolean, sol: number, tokens: number, vSol: number, vTok: number) {
    let m = this.moedas.get(mint);
    const agora = Date.now();
    if (!m) {
      // moeda que não vimos nascer: entra no radar se ganhar movimento (10 negócios em 30 s)
      const l = (this.atividade.get(mint) || []).filter((t) => agora - t < 30000); l.push(agora); this.atividade.set(mint, l);
      if (l.length < 10 || this.moedas.size >= 400) return;
      this.atividade.delete(mint);
      m = this.nova(mint, '?', '', 'pump.fun (ganhou movimento)', 0);
      m.blocoInicial = null;
    }
    if (m.estado === 'morta' && !compra) return;
    const vendeuAntes = m.devVendeu;
    if (compra && m.blocoInicial != null && m.fonte === 'pump.fun ao vivo' && agora - m.nasceu < 2000) m.blocoInicial++;
    aplicarNegocio(m, agora, carteira, compra, sol, tokens, vSol, vTok, this.solUsd);
    if (m.devVendeu && !vendeuAntes) this.ev('reprovada', `${m.simbolo}: CRIADOR VENDEU`, m.mint);
  }
  private contarNome(s: string) { const k = 'nome:' + s.toUpperCase().replace(/[^A-Z0-9]/g, ''); this.vistosX.set(k, (this.vistosX.get(k) || 0) + 1); }
  private nova(mint: string, simbolo: string, nome: string, fonte: string, nasceu: number): Moeda {
    const m: Moeda = { mint, nome, simbolo, nasceu, dex: '', liqUsd: 0, preco: 0, mcapSol: 0, picoMcapSol: 0, amostras: [], negocios: [], carteiras: {}, devPct: null, devVendeu: false, blocoInicial: fonte === 'pump.fun ao vivo' ? 0 : null, topo10: null, checagens: [], nota: 0, estado: 'nova', fonte, analisada: 0, rugEm: 0, vistaDex: false };
    this.moedas.set(mint, m);
    return m;
  }
  // outras fontes: perfis novos e impulsionadas da DexScreener, pools novos do GeckoTerminal
  private async descobrir() {
    const add = (mint: string, fonte: string) => { if (mint && !this.moedas.has(mint) && this.moedas.size < 400) { this.nova(mint, '?', '', fonte, 0); } };
    await Promise.allSettled([
      this.json('https://api.dexscreener.com/token-profiles/latest/v1').then((l: any[]) => l.filter((x) => x.chainId === 'solana').forEach((x) => add(x.tokenAddress, 'DexScreener perfis novos'))),
      this.json('https://api.dexscreener.com/token-boosts/latest/v1').then((l: any[]) => l.filter((x) => x.chainId === 'solana').forEach((x) => add(x.tokenAddress, 'DexScreener impulsionadas'))),
      this.json('https://api.geckoterminal.com/api/v2/networks/solana/new_pools?page=1').then((d: any) => d.data.forEach((x: any) => add(String(x.relationships.base_token.data.id).replace('solana_', ''), 'GeckoTerminal pools novos'))),
    ]);
  }
  private async preçoSol() {
    try { const d = await this.json('https://data-api.binance.vision/api/v3/ticker/price?symbol=SOLUSDT'); this.solUsd = +d.price || this.solUsd; } catch { /* mantém */ }
  }
  // preço/negócios de todas as vigiadas (lotes de 30 na DexScreener)
  private async vigiar() {
    const l = [...this.moedas.values()].filter((m) => m.estado !== 'morta')
      .sort((a, b) => +!!b.radar - +!!a.radar || b.nota - a.nota || b.mcapSol - a.mcapSol).slice(0, this.ritmo.vigiarMax);
    const lotes: Moeda[][] = [];
    for (let i = 0; i < l.length; i += 30) lotes.push(l.slice(i, i + 30));
    await Promise.allSettled(lotes.map(async (lote) => {
      const pares: any[] = await this.json('https://api.dexscreener.com/tokens/v1/solana/' + lote.map((m) => m.mint).join(','));
      const melhor = new Map<string, any>();
      for (const p of pares) { const k = p.baseToken?.address; if (k && (!melhor.has(k) || (p.liquidity?.usd || 0) > (melhor.get(k).liquidity?.usd || 0))) melhor.set(k, p); }
      const agora = Date.now();
      for (const m of lote) {
        const p = melhor.get(m.mint);
        if (!p) continue;
        if (!m.vistaDex) {
          m.vistaDex = true; m.urlDex = p.url;
          if (m.simbolo === '?') { m.simbolo = p.baseToken.symbol; m.nome = p.baseToken.name; this.contarNome(m.simbolo); }
          if (!m.nasceu) m.nasceu = p.pairCreatedAt || agora;
          if (!m.projeto && p.info) { const s = (p.info.socials || []) as { type: string; url: string }[]; m.projeto = { twitter: s.find((x) => x.type === 'twitter')?.url, telegram: s.find((x) => x.type === 'telegram')?.url, site: p.info.websites?.[0]?.url }; }
          if (!m.radar && (!m.nasceu || agora - m.nasceu > JANELA_VIGIA_MIN * 60000)) { m.estado = 'morta'; m.motivo = 'antiga demais para scalp de lançamento'; continue; }
        }
        m.dex = p.dexId; m.liqUsd = p.liquidity?.usd || 0;
        if (m.radar) { const r = m.radar; r.compras5m = +p.txns?.m5?.buys || 0; r.vendas5m = +p.txns?.m5?.sells || 0; r.var5m = +p.priceChange?.m5 || 0; r.var1h = +p.priceChange?.h1 || 0; r.vol1h = +p.volume?.h1 || r.vol1h; r.txns1h = (+p.txns?.h1?.buys || 0) + (+p.txns?.h1?.sells || 0) || r.txns1h; }
        const preco = +p.priceNative || 0;
        if (!preco || (m.curvaEm && agora - m.curvaEm < 120000)) continue; // preço ao vivo da rede é melhor que o da DexScreener
        m.preco = preco; m.mcapSol = (+p.marketCap || +p.fdv || 0) / this.solUsd; m.picoMcapSol = Math.max(m.picoMcapSol, m.mcapSol);
        const u = m.amostras[m.amostras.length - 1];
        const a = { t: agora, preco, mcapSol: m.mcapSol, compras: +p.txns?.h24?.buys || 0, vendas: +p.txns?.h24?.sells || 0, volUsd: +p.volume?.h24 || 0 };
        if (!u || u.preco !== a.preco || u.compras !== a.compras || agora - u.t > 20000) { m.amostras.push(a); if (m.amostras.length > 400) m.amostras.splice(0, 100); }
      }
    }));
    this.mudou();
  }

  // ---------- braço 2: analista ----------
  private analisar() {
    const agora = Date.now();
    for (const m of this.moedas.values()) {
      if (m.estado === 'morta') continue;
      const u = m.amostras[m.amostras.length - 1];
      const tracao = m.negocios.length >= 8 || (u && (u.compras >= 8 || m.mcapSol >= 33));
      if (!tracao) continue;
      const rugVelho = agora - m.rugEm > (m.estado === 'aprovada' ? 90000 : 240000);
      if ((!m.analisada || rugVelho) && !this.analisando.has(m.mint) && this.analisando.size < 3) this.analisarUma(m);
      else if (m.analisada) this.notar(m);
    }
  }
  private async analisarUma(m: Moeda) {
    this.analisando.add(m.mint);
    try {
      if (!m.analisada) {
        if (m.uri) { try { const p = await lerProjeto(m.uri, this.f); m.projeto = { ...m.projeto, ...Object.fromEntries(Object.entries(p).filter(([, v]) => v)) }; } catch { /* metadados fora do ar */ } }
        const x = m.projeto?.twitter?.match(/(?:x|twitter)\.com\/([^/?#]+(?:\/status\/\d+|\/i\/communities\/\d+)?)/i)?.[1]?.toLowerCase();
        if (x) this.vistosX.set(x, (this.vistosX.get(x) || 0) + 1);
        if (this.o.servidor && m.projeto?.telegram) { try { m.projeto.membrosTelegram = await membrosTelegram(m.projeto.telegram, this.f); } catch { /* */ } }
      }
      const r = await rugcheck(m.mint, this.f).catch(() => null);
      m.rugEm = Date.now();
      if (r) {
        m.criadorInfo = r.criador; m.rug = { nota: r.nota, perigos: r.perigos }; m.criador = m.criador || r.criadorEnd;
        if (r.topo10 != null && m.fonte !== 'pump.fun ao vivo') m.topo10 = r.topo10;
        if (r.devSaldoPct != null) {
          if (m.devPct == null) m.devPct = r.devSaldoPct;
          else if (m.devPct > 0.005 && r.devSaldoPct < m.devPct * 0.5 && !m.devVendeu) { m.devVendeu = true; this.ev('reprovada', `${m.simbolo}: criador vendeu (RugCheck)`, m.mint); }
        }
      }
      if (!m.analisada) this.cont.analisadas++;
      m.analisada = Date.now();
      this.notar(m, true);
    } finally { this.analisando.delete(m.mint); }
  }
  private notar(m: Moeda, anunciar = false) {
    const ant = m.estado;
    if (m.fonte === 'pump.fun ao vivo') { const h = Object.values(m.carteiras).filter((v) => v > 0).sort((a, b) => b - a); if (h.length) m.topo10 = h.slice(0, 10).reduce((a, b) => a + b, 0) / 1e9; }
    const { nota, checagens } = avaliar(m, this.vistosX, this.solUsd);
    m.nota = nota; m.checagens = checagens;
    const ok = nota >= 55 && !m.devVendeu;
    m.estado = ok ? 'aprovada' : 'reprovada';
    m.motivo = ok ? undefined : checagens.filter((c) => c.ok === false).sort((a, b) => b.peso - a.peso).slice(0, 2).map((c) => c.txt).join('; ');
    if (m.estado !== ant || anunciar) {
      this.o.aoNotar?.(m);
      if (m.estado === 'aprovada' && ant !== 'aprovada') { this.cont.aprovadas++; this.ev('aprovada', `${m.simbolo} aprovada · nota ${nota}`, m.mint); }
      if (m.estado === 'reprovada' && ant !== 'reprovada') { this.cont.reprovadas++; this.ev('reprovada', `${m.simbolo} reprovada · nota ${nota} · ${m.motivo}`, m.mint); }
    }
  }

  // ---------- braço 3: operador ----------
  private estilo(id: string): Estilo { return ESTILOS.find((e) => e.id === id) || ESTILOS[0]; }
  private hojePerdaReal() { const dia = Date.now() - 86400000; return -this.conta('real').fechadas.filter((f) => f.t1 > dia).reduce((s, f) => s + f.lucroSol, 0); }
  conta(id: string) { return this.contas.find((c) => c.estilo === id)!; }

  private async operar() {
    const agora = Date.now();
    // 1) saídas
    for (const c of this.contas) {
      for (const p of [...c.abertas]) {
        const m = this.moedas.get(p.mint);
        if (!m) { if (agora - p.t0 > 300000) await this.fecharOrfa(c, p); continue; }
        // moeda ainda sem preço (ex.: depois de reiniciar): não calcula saída com preço zero (dava −100% falso);
        // espera 90 s pelos dados e, se não vierem, fecha pelo preço da DexScreener como órfã
        const k = c.estilo + ':' + p.mint;
        if (!(m.preco > 0) || !m.amostras.length) { const d0 = this.semPreco.get(k) ?? agora; this.semPreco.set(k, d0); if (agora - d0 > 90000) { this.semPreco.delete(k); await this.fecharOrfa(c, p); } continue; }
        this.semPreco.delete(k);
        const motivo = deveSair(p, m, this.estilo(p.estilo), this.solUsd, agora) || (agora - (m.amostras[m.amostras.length - 1]?.t || agora) > 90000 ? 'sem dados há 90 s' : null);
        if (motivo === 'parcial') await this.venderMetade(c, p, m);
        else if (motivo) await this.fechar(c, p, m, motivo);
      }
    }
    // 2) entradas pendentes (preço da amostra SEGUINTE à decisão: sem olhar o futuro e com o atraso real)
    for (const pd of [...this.pendentes]) {
      const m = this.moedas.get(pd.mint);
      this.pendentes.splice(this.pendentes.indexOf(pd), 1);
      if (!m) continue;
      const u = m.amostras[m.amostras.length - 1];
      if (!u || u.t <= pd.t) { if (agora - pd.t < 15000) this.pendentes.push(pd); continue; }
      await this.abrir(this.conta(pd.real ? 'real' : pd.estilo), m, pd.estilo, pd.motivo, pd.real);
    }
    // 3) novas oportunidades
    const todas = [...this.moedas.values()];
    const aprovadas = todas.filter((m) => m.estado === 'aprovada').sort((a, b) => b.nota - a.nota);
    const doRadar = todas.filter((m) => m.radar && m.estado !== 'morta').sort((a, b) => b.radar!.vol1h - a.radar!.vol1h);
    for (const e of ESTILOS) {
      const cands = e.tipo === 'hype' ? doRadar : aprovadas;
      const contasAlvo: [Conta, boolean][] = [[this.conta(e.id), false]];
      if (this.cfg.real && this.o.executor && e.id === this.cfg.estiloReal && !this.realPausado) contasAlvo.push([this.conta('real'), true]);
      for (const [c, real] of contasAlvo) {
        for (const m of cands) {
          if (c.abertas.length + this.pendentes.filter((x) => x.real === real && (real || x.estilo === e.id)).length >= this.cfg.maxAbertas) break;
          if (c.abertas.some((p) => p.mint === m.mint) || this.pendentes.some((x) => x.mint === m.mint && x.estilo === e.id && x.real === real)) continue;
          if (!real && c.saldoSol < (e.fracBanca ? 0.02 : this.cfg.tamanhoSol)) break;
          if (c.fechadas.some((f) => f.mint === m.mint && agora - f.t1 < this.ritmo.reentradaMs)) continue; // não volta na mesma moeda por um tempo (padrão 5 min)
          // auditoria de risco (poder de veto): 3 perdas seguidas nesta conta = 10 min parada
          const ult = c.fechadas.slice(0, 3);
          if (ult.length === 3 && ult.every((f) => f.lucroSol < 0) && agora - ult[0].t1 < 600000) break;
          if (!real && e.perdaDiaFrac && -c.fechadas.filter((f) => agora - f.t1 < 86400000).reduce((s, f) => s + f.lucroSol, 0) >= c.inicialSol * e.perdaDiaFrac) break; // limite de perda do dia
          const d = decidir(m, e, this.solUsd, agora, this.cfg.tamanhoSol);
          if (e.id === ESTILOS[0].id || (e.tipo === 'hype' && m.radar)) m.veto = d.ok ? '' : `${d.etapa}: ${d.motivo}`;
          if (d.ok) this.pendentes.push({ mint: m.mint, estilo: e.id, t: agora, motivo: d.motivo, real });
        }
      }
    }
  }

  private async abrir(c: Conta, m: Moeda, estilo: string, motivo: string, real: boolean) {
    const fr = this.estilo(estilo).fracBanca;
    const sol = !real && fr ? Math.max(0.02, +(c.saldoSol * fr).toFixed(4)) : this.cfg.tamanhoSol; // demo: fração da banca
    let tokens = tokensCompra(m, sol, this.solUsd), assinaturas: string[] | undefined, solIn = sol;
    if (real) {
      const hora = Date.now() - 3600000;
      if (c.fechadas.filter((f) => f.t0 > hora).length + c.abertas.length >= this.cfg.maxOpsHora) return;
      if (this.hojePerdaReal() >= this.cfg.perdaMaxDiaSol) { this.realPausado = 'perda máxima do dia atingida'; this.ev('info', 'Modo real pausado: perda máxima do dia atingida.'); return; }
      try {
        const r = await this.o.executor!.comprar(m.mint, sol);
        tokens = r.tokens; solIn = r.solGasto; assinaturas = [r.assinatura]; this.errosReais = 0;
      } catch (e) {
        this.ev('erro', `compra real de ${m.simbolo} falhou: ${(e as Error).message}`, m.mint);
        if (++this.errosReais >= 3) { this.realPausado = '3 falhas seguidas na execução'; this.ev('info', 'Modo real pausado após 3 falhas seguidas.'); }
        return;
      }
    } else c.saldoSol -= sol;
    const p: Posicao = { mint: m.mint, simbolo: m.simbolo, estilo, t0: Date.now(), solIn, tokens, tokens0: tokens, precoIn: m.preco, picoRes: 0, motivoIn: motivo, real, assinaturas };
    c.abertas.push(p);
    this.ev('entrou', `${real ? 'REAL ' : ''}${this.estilo(estilo).nome}: comprou ${m.simbolo} com ${sol} SOL · ${motivo}`, m.mint);
    this.mudou();
  }

  private async venderMetade(c: Conta, p: Posicao, m: Moeda) {
    const metade = p.tokens / 2;
    let sol = Math.max(0, valorVenda(m, metade, this.solUsd));
    if (p.real) {
      try { const r = await this.o.executor!.vender(m.mint, metade); sol = r.sol; p.assinaturas = [...(p.assinaturas || []), r.assinatura]; }
      catch (e) { this.ev('erro', `venda parcial de ${m.simbolo} falhou (${(e as Error).message})`, m.mint); return; }
    } else c.saldoSol += sol;
    p.tokens -= metade; p.recebido = (p.recebido || 0) + sol; p.metade = true;
    this.ev('saiu', `${this.estilo(p.estilo).nome}: vendeu metade de ${p.simbolo} no alvo (+${((sol * 2 / p.solIn - 1) * 100).toFixed(1)}%); o resto corre com stop no zero`, m.mint);
    this.mudou();
  }
  private async fechar(c: Conta, p: Posicao, m: Moeda, motivo: string) {
    let solOut = Math.max(0, valorVenda(m, p.tokens, this.solUsd)) + (p.recebido || 0);
    if (p.real) {
      try { const r = await this.o.executor!.vender(m.mint, p.tokens); solOut = r.sol + (p.recebido || 0); p.assinaturas = [...(p.assinaturas || []), r.assinatura]; }
      catch (e) { this.ev('erro', `venda real de ${m.simbolo} falhou (${(e as Error).message}); tento de novo no próximo ciclo`, m.mint); return; }
    } else c.saldoSol += solOut - (p.recebido || 0);
    c.abertas.splice(c.abertas.indexOf(p), 1);
    const lucroSol = solOut - p.solIn;
    const f: Fechada = { ...p, t1: Date.now(), solOut, lucroSol, lucroUsd: lucroSol * this.solUsd, motivo };
    c.fechadas.unshift(f); c.fechadas = c.fechadas.slice(0, 500);
    this.ev('saiu', `${p.real ? 'REAL ' : ''}${this.estilo(p.estilo).nome}: vendeu ${p.simbolo} (${motivo}) ${lucroSol >= 0 ? '+' : ''}${(lucroSol / p.solIn * 100).toFixed(1)}% = ${lucroSol >= 0 ? '+' : '−'}US$ ${Math.abs(f.lucroUsd).toFixed(2)}`, m.mint);
    this.mudou();
  }

  // posição cuja moeda saiu do radar (o robô ficou desligado): fecha pelo preço de agora na DexScreener; sem preço = moeda morta, vale zero
  private async fecharOrfa(c: Conta, p: Posicao) {
    let solOut = 0;
    if (p.real) {
      try { const r = await this.o.executor!.vender(p.mint, p.tokens); solOut = r.sol; p.assinaturas = [...(p.assinaturas || []), r.assinatura]; }
      catch (e) { this.ev('erro', `venda real de ${p.simbolo} falhou (${(e as Error).message}); tento de novo no próximo ciclo`, p.mint); return; }
    } else {
      try {
        const d = await (await this.f('https://api.dexscreener.com/tokens/v1/solana/' + p.mint, { signal: AbortSignal.timeout(8000) })).json();
        const preco = +(d?.[0]?.priceNative || 0);
        solOut = Math.max(0, p.tokens * preco * (1 - 0.0175) - 0.0003);
      } catch { return; } // sem resposta: tenta de novo no próximo ciclo
      c.saldoSol += solOut;
    }
    c.abertas.splice(c.abertas.indexOf(p), 1);
    solOut += p.recebido || 0;
    const lucroSol = solOut - p.solIn;
    c.fechadas.unshift({ ...p, t1: Date.now(), solOut, lucroSol, lucroUsd: lucroSol * this.solUsd, motivo: 'robô ficou desligado' }); c.fechadas = c.fechadas.slice(0, 500);
    this.ev('saiu', `${this.estilo(p.estilo).nome}: fechou ${p.simbolo} (robô ficou desligado) ${lucroSol >= 0 ? '+' : ''}${(lucroSol / p.solIn * 100).toFixed(1)}%`, p.mint);
    this.mudou();
  }

  private limpar() {
    const agora = Date.now();
    for (const m of this.moedas.values()) {
      const aberta = this.contas.some((c) => c.abertas.some((p) => p.mint === m.mint));
      if (aberta || m.radar) continue;
      const idade = m.nasceu ? (agora - m.nasceu) / 60000 : 0;
      const u = m.amostras[m.amostras.length - 1];
      let ultMud = m.amostras[0]?.t || agora;
      if (u) for (let i = m.amostras.length - 1; i > 0; i--) if (m.amostras[i - 1].compras !== u.compras) { ultMud = m.amostras[i].t; break; }
      const parada = !!u && m.amostras.length > 3 && agora - ultMud > 240000;
      if (m.estado !== 'morta' && ((idade > 6 && m.mcapSol < 32) || idade > JANELA_VIGIA_MIN || (idade > 3 && !m.vistaDex && !m.negocios.length && m.fonte !== 'pump.fun ao vivo') || parada || (idade > 15 && !m.amostras.length))) {
        m.estado = 'morta'; m.motivo = m.motivo || 'parou de negociar'; this.cont.mortas++;
      }
      if (m.estado === 'morta' && idade > JANELA_VIGIA_MIN + 10) this.moedas.delete(m.mint);
    }
    // moedas que nunca apareceram na DexScreener em 10 min somem
    for (const m of this.moedas.values()) if (!m.nasceu && !m.vistaDex) { (m as any).criadaEm ||= agora; if (agora - (m as any).criadaEm > 600000) this.moedas.delete(m.mint); }
  }

  // ---------- para a tela e relatórios ----------
  placar(): Placar[] {
    return this.contas.map((c) => {
      const ganhos = c.fechadas.filter((f) => f.lucroSol > 0).length;
      const lucroSol = c.fechadas.reduce((s, f) => s + f.lucroSol, 0);
      const ord = [...c.fechadas].sort((a, b) => b.lucroSol - a.lucroSol);
      const e = ESTILOS.find((x) => x.id === c.estilo);
      return { estilo: c.estilo, nome: e?.nome || 'Real', real: c.estilo === 'real', saldoSol: c.saldoSol, inicialSol: c.inicialSol, ops: c.fechadas.length, ganhos, lucroSol, lucroUsd: lucroSol * this.solUsd, abertas: c.abertas.length, melhor: ord[0], pior: ord[ord.length - 1] };
    });
  }
  // monitor de hype a cada 30 min: classifica quente / morno / frio e põe as melhores no radar
  hype?: LeituraHype;
  private desdeRadar = new Map<string, number>();
  async atualizarRadar() {
    try {
      const l = await levantarHype(this.f);
      if (!l.moedas.length) return;
      this.hype = l;
      const sel = l.moedas.filter((h) => h.radar);
      for (const h of sel) if (!this.desdeRadar.has(h.mint)) this.desdeRadar.set(h.mint, l.t);
      this.definirRadar(sel.map((h) => ({ mint: h.mint, simbolo: h.simbolo, nome: h.nome, nasceu: l.t - h.idadeH * 3600000, radar: paraRadar(h, this.desdeRadar.get(h.mint)!) })));
      this.o.aoHype?.(l);
      this.ev('info', `Hype: ${l.moedas.filter((h) => h.temp === 'quente').length} quentes, ${l.moedas.filter((h) => h.temp === 'morno').length} mornas; no radar: ${sel.map((h) => h.simbolo).join(', ') || 'nenhuma'}`);
    } catch (e) { this.ev('erro', 'monitor de hype: ' + (e as Error).message); }
  }
  // radar diário de moedas em alta: entram (mesmo antigas), ficam vigiadas e só o estilo Hype opera nelas
  definirRadar(lista: { mint: string; simbolo: string; nome: string; nasceu: number; radar: Radar }[]) {
    const novos = new Set(lista.map((x) => x.mint));
    for (const m of this.moedas.values()) if (m.radar && !novos.has(m.mint)) { delete m.radar; if (m.nasceu && Date.now() - m.nasceu > JANELA_VIGIA_MIN * 60000) { m.estado = 'morta'; m.motivo = 'saiu do radar diário'; } }
    for (const x of lista) {
      let m = this.moedas.get(x.mint);
      if (!m) { m = this.nova(x.mint, x.simbolo, x.nome, 'radar diário', x.nasceu); this.ev('info', `${x.simbolo} entrou no radar (${x.radar.temp})`, x.mint); }
      if (m.estado === 'morta') { m.estado = 'nova'; m.motivo = undefined; }
      m.radar = { ...x.radar, desde: m.radar?.desde || x.radar.desde };
    }
    this.mudou();
  }
  vigiadas() { return [...this.moedas.values()].filter((m) => m.estado !== 'morta' && m.amostras.length); }
  pausaReal() { return this.realPausado; }
  retomarReal() { this.realPausado = ''; this.errosReais = 0; }
  definir(c: Partial<Config>) { this.cfg = { ...this.cfg, ...c }; }
}
