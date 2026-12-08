// Robô do Telegram do Vortyx (sem custódia): mostra lançamentos, temperatura do mercado e a análise anti-golpe,
// e manda a pessoa comprar pelo app, na carteira DELA. A renda vem da taxa de operação do app (taxas.ts) em cada troca.
// O robô nunca guarda chave nem dinheiro de ninguém: por isso não é corretora nem custodiante.
import type { Motor } from './motorScalp';
import { fluxo, type Moeda, type Temperatura } from './scalp';

export interface Botao { texto: string; url: string }
export interface Saida { chat: number | string; texto: string; botoes?: Botao[] }
export interface Atualizacao { message?: { chat: { id: number }; from?: { id: number; first_name?: string }; text?: string } }
export interface EstadoTg { usuarios: Record<string, { desde: number; ref?: string; nome?: string }>; convites: Record<string, number>; anunciadas: string[] }
export const estadoInicial = (): EstadoTg => ({ usuarios: {}, convites: {}, anunciadas: [] });

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const ICONE: Record<Temperatura, string> = { quente: '🔥', morno: '🌤', frio: '🧊' };
const min = (m: Moeda, agora: number) => m.nasceu ? `${Math.max(1, Math.round((agora - m.nasceu) / 60000))} min` : 'idade ?';
const MINT = /^[1-9A-HJ-NP-Za-km-z]{32,44}$/;

export class RoboTg {
  constructor(private motor: Motor, private o: { site: string; bps: number; usuario: string; canal?: string; estado?: EstadoTg; agora?: () => number }) { this.estado = o.estado || estadoInicial(); }
  estado: EstadoTg;
  private agora() { return this.o.agora ? this.o.agora() : Date.now(); }
  linkCompra(mint: string, ref?: string | number) { return `${this.o.site}?t=${mint}${ref ? `&ref=${ref}` : ''}`; }
  private nome(m: Moeda) { return esc(m.simbolo && m.simbolo !== '?' ? `$${m.simbolo}` : m.mint.slice(0, 6) + '…'); }
  private usd(m: Moeda) { return 'US$ ' + Math.round(m.mcapSol * this.motor.solUsd).toLocaleString('pt-BR'); }

  ficha(m: Moeda): string {
    const fx = fluxo(m, this.agora());
    const L = [`<b>${this.nome(m)}</b> ${esc(m.nome || '')}`, `Nota do analista: <b>${m.nota}/100</b> (${m.estado})`, `Mercado ${ICONE[fx.temp]} ${fx.temp} · ${fx.negocios} negócios e ${fx.volSol.toFixed(1)} SOL no último minuto · valor ${this.usd(m)} · ${min(m, this.agora())}`, ''];
    for (const c of m.checagens) L.push(`${c.ok === null ? '•' : c.ok ? '✅' : '❌'} ${esc(c.nome)}: ${esc(c.txt)}`);
    if (!m.checagens.length) L.push('Análise ainda em andamento. Tente de novo em alguns segundos.');
    L.push('', `<code>${m.mint}</code>`, 'Isto é análise, não recomendação. Memecoin pode ir a zero.');
    return L.join('\n');
  }

  responder(u: Atualizacao): Saida[] {
    const msg = u.message; if (!msg?.text) return [];
    const chat = msg.chat.id, id = String(msg.from?.id ?? chat);
    const [cmd0, ...resto] = msg.text.trim().split(/\s+/);
    const cmd = cmd0.replace(/@.*$/, '').toLowerCase(), arg = resto.join(' ');
    const e = this.estado;
    if (!e.usuarios[id]) {
      const ref = cmd === '/start' && /^ref_\d+$/.test(arg) ? arg.slice(4) : undefined;
      e.usuarios[id] = { desde: this.agora(), ref: ref && ref !== id ? ref : undefined, nome: msg.from?.first_name };
      if (ref && ref !== id) e.convites[ref] = (e.convites[ref] || 0) + 1;
    }
    const s = (texto: string, botoes?: Botao[]): Saida[] => [{ chat, texto, botoes }];
    const taxa = (this.o.bps / 100).toLocaleString('pt-BR');
    const vivas = this.motor.vigiadas();
    const agora = this.agora();
    switch (cmd) {
      case '/start': case '/ajuda': case '/help':
        return s(['<b>Vortyx: radar de memecoins da Solana</b>', '', 'Eu acompanho cada moeda que nasce na pump.fun, analiso o projeto (redes sociais, criador, contrato, carteiras) e digo o que está quente agora.', '',
          '/quentes — moedas com mais volume agora (🔥 quente, 🌤 morno, 🧊 frio)', '/novas — aprovadas pelo analista nos últimos minutos', '/analisar ENDEREÇO — análise anti-golpe de qualquer moeda', '/comprar ENDEREÇO — abre a compra no app, na sua carteira',
          '/placar — resultado do robô de scalp em conta demo', '/convidar — seu link de convite', '/taxas — quanto custa', '', 'Você compra e vende pelo app Vortyx, com a chave na sua mão. Eu nunca guardo seu dinheiro.', 'Nada aqui é recomendação de investimento.'].join('\n'), [{ texto: 'Abrir o app Vortyx', url: this.o.site }]);
      case '/quentes': {
        const l = vivas.map((m) => ({ m, fx: fluxo(m, agora) })).filter((x) => x.fx.temp !== 'frio').sort((a, b) => b.fx.volSol - a.fx.volSol).slice(0, 8);
        if (!l.length) return s('Mercado frio agora: nenhuma moeda vigiada com volume no último minuto.');
        return s(['<b>Mais quentes agora</b> (volume do último minuto)', '', ...l.map(({ m, fx }) => `${ICONE[fx.temp]} <b>${this.nome(m)}</b> · ${fx.volSol.toFixed(1)} SOL · ${fx.negocios} negócios · nota ${m.estado === 'nova' ? '…' : m.nota}${m.estado === 'reprovada' ? ' ❌' : ''}\n<code>${m.mint}</code>`), '', 'Use /analisar ENDEREÇO antes de qualquer coisa. Volume alto não quer dizer projeto bom.'].join('\n'));
      }
      case '/novas': {
        const l = vivas.filter((m) => m.estado === 'aprovada' && m.nasceu && agora - m.nasceu < 3600000).sort((a, b) => b.nasceu - a.nasceu).slice(0, 8);
        if (!l.length) return s('Nenhum lançamento aprovado pelo analista na última hora. A maioria é reprovada (criador em série, sem rede social, carteiras concentradas).');
        return s(['<b>Lançamentos aprovados na última hora</b>', '', ...l.map((m) => `<b>${this.nome(m)}</b> · há ${min(m, agora)} · nota ${m.nota} · ${this.usd(m)}\n<code>${m.mint}</code>`)].join('\n'));
      }
      case '/analisar': case '/comprar': {
        if (!MINT.test(arg)) return s(`Mande assim: ${cmd} ENDEREÇO_DA_MOEDA`);
        const m = this.motor.moedas.get(arg);
        const b = [{ texto: 'Comprar no Vortyx (na sua carteira)', url: this.linkCompra(arg, id) }, { texto: 'Ver gráfico', url: `https://dexscreener.com/solana/${arg}` }];
        if (cmd === '/comprar') return s(`${m ? this.ficha(m) + '\n\n' : ''}A compra abre no app Vortyx e você assina na sua carteira. Taxa do app: ${taxa}% por troca.`, b);
        return s(m ? this.ficha(m) : 'Essa moeda não está no meu radar agora (só acompanho lançamentos recentes e moedas com movimento). Confira no RugCheck antes de comprar.', m ? b : [{ texto: 'RugCheck', url: `https://rugcheck.xyz/tokens/${arg}` }, ...b]);
      }
      case '/placar': {
        const p = this.motor.placar().filter((x) => !x.real);
        return s(['<b>Robô de scalp em conta demo</b> (dinheiro de mentira, preços e taxas reais)', '', ...p.map((x) => `${esc(x.nome)}: ${x.ops} operações, ${x.ops ? Math.round(x.ganhos / x.ops * 100) + '% de acerto' : 'sem operações'}, ${x.lucroSol >= 0 ? '+' : ''}${x.lucroSol.toFixed(3)} SOL`), '', 'Resultado de demo não garante resultado real.'].join('\n'));
      }
      case '/convidar':
        return s(`Seu link de convite:\nhttps://t.me/${this.o.usuario}?start=ref_${id}\n\nPessoas que entraram pelo seu link: ${e.convites[id] || 0}`);
      case '/taxas':
        return s(`Usar o robô é grátis. No app Vortyx cada troca tem ${taxa}% de taxa do app, já mostrada antes de você confirmar, mais as taxas normais da rede Solana. Não existe mensalidade.`);
      default:
        if (MINT.test(cmd0)) return this.responder({ message: { ...msg, text: '/analisar ' + cmd0 } });
        return s('Não entendi. Mande /ajuda para ver os comandos.');
    }
  }

  // alerta automático no canal: só projeto aprovado com nota alta, uma vez por moeda
  anuncio(m: Moeda): Saida | null {
    if (!this.o.canal || m.estado !== 'aprovada' || m.nota < 70 || this.estado.anunciadas.includes(m.mint)) return null;
    this.estado.anunciadas.push(m.mint); if (this.estado.anunciadas.length > 500) this.estado.anunciadas.splice(0, 100);
    return { chat: this.o.canal, texto: '🆕 <b>Lançamento aprovado pelo analista</b>\n\n' + this.ficha(m), botoes: [{ texto: 'Comprar no Vortyx (na sua carteira)', url: this.linkCompra(m.mint, 'canal') }, { texto: 'Gráfico', url: `https://pump.fun/coin/${m.mint}` }] };
  }
}

// ---------- transporte (API de robôs do Telegram) ----------
export const apiTg = (token: string, f: typeof fetch = fetch) => async (metodo: string, corpo: Record<string, unknown> = {}) => {
  const r = await f(`https://api.telegram.org/bot${token}/${metodo}`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(corpo) });
  const d = await r.json();
  if (!d.ok) throw new Error(d.description || 'Telegram recusou');
  return d.result;
};
export const corpoMensagem = (s: Saida) => ({ chat_id: s.chat, text: s.texto, parse_mode: 'HTML', disable_web_page_preview: true, ...(s.botoes?.length ? { reply_markup: { inline_keyboard: s.botoes.map((b) => [{ text: b.texto, url: b.url }]) } } : {}) });
