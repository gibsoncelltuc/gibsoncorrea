// Assistente pessoal de investimento: responde por voz ou texto.
// Modo local (grátis, sem chave): base de conhecimento + dados ao vivo.
// Modo Claude (opcional): usa a chave da Anthropic do próprio usuário, guardada só neste aparelho.
import Anthropic from '@anthropic-ai/sdk';
import { buscarMoeda, precos } from './mercado';
import { cacar, buscar, analisarUm, usd, pct } from './cacador';
import { contas, resumo, PRESETS, MERCADOS } from './bot';
import { NOME_EST } from './estrategias';

export interface Msg { quem: 'eu' | 'ia'; texto: string; t: number; fonte?: 'local' | 'claude' }

const CH_CHAVE = 'assistente_chave';
const CH_HIST = 'assistente_hist';
export const chaveClaude = () => localStorage.getItem(CH_CHAVE) || '';
export const salvarChave = (k: string) => (k ? localStorage.setItem(CH_CHAVE, k.trim()) : localStorage.removeItem(CH_CHAVE));
export const historico = (): Msg[] => { try { return JSON.parse(localStorage.getItem(CH_HIST) || '[]'); } catch { return []; } };
export const salvarHistorico = (h: Msg[]) => localStorage.setItem(CH_HIST, JSON.stringify(h.slice(-60)));

const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const sem = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();

// ---------- Base de conhecimento (offline) ----------
export const SABER: { chaves: string[]; titulo: string; texto: string }[] = [
  { chaves: ['taxa de operação', 'ganhar taxa', 'ganhar com taxa', 'robô do telegram', 'robo do telegram', 'bot do telegram'], titulo: 'Ganhar com taxas', texto: 'Dá para ganhar com taxa de operação: cada troca feita no app paga 0,5% para a carteira do dono, pelo modelo oficial de integrador da Jupiter. É o mesmo modelo dos robôs de Telegram, que cobram de 0,5% a 1% por operação. A renda depende só de gente usando: US$ 10 mil por dia de volume rendem uns US$ 50 por dia. O robô do Telegram do Vortyx analisa as moedas e manda comprar pelo app, sem guardar o dinheiro de ninguém. Veja em Mais, Ganhar com taxas.' },
  { chaves: ['divulgação', 'divulgar', 'campanha', 'redes sociais', 'marketing'], titulo: 'Divulgação', texto: 'Em Mais, Divulgação, tem uma campanha pronta com 17 posts, os perfis das redes já escritos e o piloto automático, que posta sozinho no canal do Telegram, no Discord e no Nostr. Instagram, TikTok e YouTube não deixam postar sozinho sem aprovação deles, então o app entrega o texto e o roteiro prontos.' },
  { chaves: ['scalp', 'scalping'], titulo: 'Scalp', texto: 'Scalp é fazer muitas operações curtas buscando ganhos pequenos. O problema é a taxa: em cripto cada ida e volta custa uns 0,25%, e em memecoin mais de 1,5%. Nos meus testes com 60 dias de dados, scalp de 5 minutos perdeu dinheiro em quase todas as configurações. Tempos maiores, de 15 minutos a 1 hora, foram bem melhores.' },
  { chaves: ['stop', 'stop loss', 'stoploss'], titulo: 'Stop loss', texto: 'Stop loss é o preço em que você aceita sair no prejuízo para não perder mais. Regra de ouro: arrisque no máximo 1 a 2% da conta por operação. O robô da Vortyx calcula o tamanho da posição a partir do stop.' },
  { chaves: ['alavancagem', 'alavancado', 'futuros'], titulo: 'Alavancagem', texto: 'Alavancagem multiplica o ganho e a perda. Com 10x, uma queda de 10% zera a posição. A maioria de quem opera alavancado perde. O robô da Vortyx não usa alavancagem.' },
  { chaves: ['memecoin', 'meme coin', 'pump.fun', 'pump fun'], titulo: 'Memecoins', texto: 'Memecoin é uma moeda sem utilidade, movida por comunidade e moda. No pump.fun só cerca de 1% das moedas chega a se formar, e muitas são golpes. Antes de comprar veja: liquidez travada, autoridade de criação renunciada, poucos donos concentrando e volume real. A tela IA Vyx faz essa checagem.' },
  { chaves: ['rug', 'rug pull', 'golpe'], titulo: 'Rug pull', texto: 'Rug pull é quando o criador tira a liquidez ou vende tudo de uma vez e a moeda vai a zero. Sinais: liquidez não travada, criador pode criar mais moedas ou congelar carteiras, 10 carteiras com mais de 30% do total.' },
  { chaves: ['defi', 'pool', 'liquidez', 'farm', 'yield'], titulo: 'DeFi', texto: 'DeFi são serviços financeiros em contratos inteligentes: trocar moedas, emprestar, dar liquidez. Dar liquidez rende taxas, mas tem a perda impermanente quando um dos lados sobe ou cai muito. Rendimentos acima de 100% ao ano quase sempre escondem risco alto.' },
  { chaves: ['arbitragem'], titulo: 'Arbitragem', texto: 'Arbitragem é comprar onde está barato e vender onde está caro ao mesmo tempo. Entre corretoras grandes a diferença costuma ser menor que as taxas. Na Solana a Vortyx tem um robô que só executa se a compra e a venda na mesma transação derem lucro mínimo garantido.' },
  { chaves: ['forex', 'cambio', 'dolar'], titulo: 'Forex', texto: 'Forex é o mercado de moedas, como dólar e euro. Os movimentos são pequenos, então corretoras oferecem alavancagem alta, o que aumenta muito o risco. No Brasil, corretoras de forex não são autorizadas pela CVM para pessoa física.' },
  { chaves: ['acao', 'acoes', 'bolsa', 'b3', 'xstock'], titulo: 'Ações', texto: 'Ação é um pedaço de uma empresa. Para longo prazo, comprar um fundo de índice e manter costuma vencer quem opera todo dia. Dentro do app dá para acompanhar ações tokenizadas (xStocks) na Solana; ações da B3 se compram por uma corretora brasileira.' },
  { chaves: ['imposto', 'ir', 'receita', 'declarar'], titulo: 'Imposto sobre cripto', texto: 'No Brasil, desde 2024, ganhos com cripto em corretoras do exterior e carteiras próprias pagam 15% de imposto, apurado uma vez por ano na declaração. Em corretora brasileira, vendas de até R$ 35 mil por mês são isentas. Guarde o histórico de compras e vendas.' },
  { chaves: ['cartao', 'cartão', 'visa', 'mastercard'], titulo: 'Cartão cripto', texto: 'Para o Brasil, os melhores cartões cripto virtuais hoje são o Bitget Wallet Card, que é grátis, e o RedotPay, Visa, com cartão virtual por 10 dólares. Ambos funcionam nas maquininhas brasileiras por aproximação via Google Pay ou Apple Pay. Como são emitidos fora do Brasil não há IOF na fatura, mas há taxa de conversão de 1 a 2%, e o lucro ao vender a cripto entra no imposto anual de 15%.' },
  { chaves: ['token', 'lancar', 'lançar', 'criar moeda'], titulo: 'Lançar token', texto: 'Na tela Lançar token você simula ou lança de verdade no pump.fun ou bonk.fun. Custa uns 0,03 SOL mais a compra inicial. O sucesso depende de comunidade, não da tecnologia. Para captar dinheiro para um jogo, o token precisa ter utilidade no jogo e nunca prometer lucro, senão a CVM pode considerar valor mobiliário.' },
  { chaves: ['investidor', 'captar', 'captacao', 'investimento anjo'], titulo: 'Captar investidores', texto: 'Investidores olham produto funcionando, usuários e números. Para um jogo: uma demo jogável, comunidade ativa e uma métrica de retenção. No Brasil existe o crowdfunding regulado pela CVM, até 15 milhões de reais por ano, por plataformas autorizadas.' },
  { chaves: ['drawdown', 'rebaixamento'], titulo: 'Drawdown', texto: 'Drawdown é a maior queda da conta do pico até o fundo. Uma estratégia que ganha 50% mas cai 60% no caminho é perigosa. O robô da Vortyx considera a conta quebrada se cair 50% e troca a configuração sozinho.' },
  { chaves: ['rsi', 'ifr'], titulo: 'RSI', texto: 'RSI mede de 0 a 100 se o preço subiu ou caiu demais recentemente. Abaixo de 30 costuma ser considerado sobrevendido, acima de 70 sobrecomprado. Sozinho ele erra muito em tendência forte.' },
  { chaves: ['seed', 'semente', 'frase', '12 palavras', 'recuperacao'], titulo: 'Frase de recuperação', texto: 'As 12 palavras são a sua carteira. Quem tem as palavras tem o dinheiro. Nunca digite em site, nunca mande para suporte, nunca tire foto. A Vortyx guarda criptografada só no seu aparelho.' },
  { chaves: ['grokbot', 'bot de trade', 'robo', 'robô', 'hft', 'milissegundo'], titulo: 'Robôs de trade', texto: 'Robôs de milissegundo exigem servidor ao lado da corretora; celular e navegador não chegam lá. Bots de memecoin como os de Telegram ganham dinheiro principalmente com a taxa que cobram de cada operação. O robô da Vortyx roda a cada 30 segundos em conta demonstrativa, com a melhor configuração encontrada nos testes de cada mercado.' },
];

export function procurarSaber(q: string) {
  const s = sem(q);
  let melhor: (typeof SABER)[number] | undefined; let pontos = 0;
  for (const it of SABER) {
    const p = it.chaves.reduce((a, k) => a + (s.includes(sem(k)) ? k.length : 0), 0);
    if (p > pontos) { pontos = p; melhor = it; }
  }
  return melhor;
}

// ---------- Ferramentas de dados ao vivo (usadas no modo local e pelo Claude) ----------
const APELIDOS: Record<string, string> = { bitcoin: 'BTC', btc: 'BTC', ethereum: 'ETH', eth: 'ETH', ether: 'ETH', solana: 'SOL', sol: 'SOL', bnb: 'BNB', xrp: 'XRP', ripple: 'XRP', dogecoin: 'DOGE', doge: 'DOGE', cardano: 'ADA', ada: 'ADA', tron: 'TRX', avalanche: 'AVAX', chainlink: 'LINK', polygon: 'POL', litecoin: 'LTC', pepe: 'PEPE', shiba: 'SHIB', sui: 'SUI', toncoin: 'TON', ton: 'TON' };
async function binance(sim: string): Promise<{ usd: number; var24: number } | null> {
  try {
    const [a, b] = await Promise.all([fetch(`https://data-api.binance.vision/api/v3/ticker/24hr?symbol=${sim}USDT`), fetch('https://data-api.binance.vision/api/v3/ticker/price?symbol=USDTBRL')]);
    if (!a.ok) return null;
    const d = await a.json(); const brl = b.ok ? +(await b.json()).price : 0;
    return { usd: +d.lastPrice, var24: +d.priceChangePercent, ...(brl ? { brl: +d.lastPrice * brl } : {}) } as { usd: number; var24: number; brl?: number };
  } catch { return null; }
}
async function preco(q: string): Promise<string> {
  const chave = sem(q).replace(/[^a-z0-9]/g, '');
  const sim = APELIDOS[chave] || (chave.length <= 6 ? chave.toUpperCase() : '');
  if (sim) {
    const b = await binance(sim) as { usd: number; var24: number; brl?: number } | null;
    if (b) return `${sim} está em ${b.brl ? 'R$ ' + br(b.brl, b.brl < 1 ? 6 : 2) + ', ou ' : ''}${usd(b.usd)}. Em 24 horas: ${pct(b.var24)}.`;
  }
  try {
    const m = (await buscarMoeda(q))[0];
    if (m) {
      const p = (await precos([m.id]))[m.id];
      if (p) return `${m.name} (${m.symbol.toUpperCase()}) está em R$ ${br(p.brl, p.brl < 1 ? 6 : 2)}, ou ${usd(p.usd)}.${p.brl_24h_change != null ? ' Em 24 horas: ' + pct(p.brl_24h_change) + '.' : ''}`;
    }
  } catch { /* CoinGecko com limite: tenta a DEX */ }
  const d = (await buscar(q))[0];
  if (d) return `${d.nome} (${d.simbolo}) está em ${usd(d.preco)}, liquidez ${usd(d.liquidez)}, 24h ${pct(d.muda.h24)}.`;
  return `Não achei a moeda "${q}".`;
}

async function oportunidades(): Promise<string> {
  const v = await cacar({ checarTop: 10 });
  const top = v.analises.filter((a) => a.sinal !== 'EVITAR').slice(0, 3);
  if (!top.length) return `Olhei ${v.candidatas} memecoins agora e nenhuma passou na checagem de segurança. Às vezes a melhor operação é não operar.`;
  return `Olhei ${v.candidatas} memecoins. As melhores agora: ` + top.map((a) => `${a.par.simbolo}, nota ${a.nota} de 100, ${a.sinal === 'ENTRAR' ? 'sinal de entrada' : 'para observar'}, 24h ${pct(a.par.muda.h24)}`).join('; ') + '. Lembre: memecoin pode ir a zero, use só dinheiro que aceita perder.';
}

async function analisarMoeda(q: string): Promise<string> {
  const d = (await buscar(q))[0];
  if (!d) return `Não achei "${q}" na Solana.`;
  const a = await analisarUm(d.mint);
  if (!a) return `Não consegui analisar ${d.simbolo}.`;
  return `${d.simbolo}: nota ${a.nota} de 100, sinal ${a.sinal}. ${a.motivos.slice(0, 2).map((x) => x[0].toUpperCase() + x.slice(1)).join('. ')}${a.riscos.length ? '. Riscos: ' + a.riscos.slice(0, 2).join(', ') : ''}.`;
}

function robo(): string {
  const l = contas();
  if (!l.length) return 'Você ainda não criou contas demo no robô. Abra a tela Robô e toque em "Pacote com 4" para começar com mil, 5 mil e 10 mil dólares.';
  return l.map((c) => { const r = resumo(c); return `${c.nome}: ${usd(r.valor)}, ${pct(r.retorno * 100)}, ${r.ops} operações${c.ligado ? '' : ' (desligada)'}`; }).join('. ') + '.';
}

function testes(): string {
  const p = Object.entries(PRESETS).filter(([, v]) => v);
  if (!p.length) return 'Os testes noturnos ainda não terminaram.';
  return p.map(([m, v]) => `${MERCADOS.find((x) => x.m === m)?.nome || m}: ${NOME_EST[v!.params.est]}, fora da amostra ${pct(v!.fora * 100)}, queda máxima ${br(v!.maxDD * 100, 0)}%`).join('. ') + '.';
}

const FERRAMENTAS: Record<string, { desc: string; arg?: string; f: (a: string) => Promise<string> | string }> = {
  preco: { desc: 'Preço atual de uma criptomoeda ou memecoin em reais e dólares.', arg: 'nome ou símbolo da moeda', f: preco },
  oportunidades: { desc: 'Varre as memecoins da Solana agora e devolve as 3 melhores pela nota de segurança e momento.', f: oportunidades },
  analisar_moeda: { desc: 'Análise de segurança e sinal de uma memecoin da Solana.', arg: 'nome ou símbolo', f: analisarMoeda },
  robo_demo: { desc: 'Situação das contas demonstrativas do robô do usuário.', f: robo },
  resultado_testes: { desc: 'Melhor configuração encontrada nos testes de cada mercado (cripto, memecoin, forex, ações).', f: testes },
};

// ---------- Modo local ----------
export async function responderLocal(q: string): Promise<string> {
  const s = sem(q);
  try {
    if (/(oportunidade|o que comprar|qual comprar|melhor(es)? memecoin|cacar|caça|garimpar)/.test(s)) return await oportunidades();
    if (/(robo|robô|conta demo|demonstrativ|minhas contas)/.test(s) && !/o que e/.test(s)) return robo();
    if (/(teste|resultado|melhor configura|formula|fórmula|preset)/.test(s)) return testes();
    const mA = s.match(/analis[ae]r?\s+(?:a\s+|o\s+)?(?:moeda\s+)?([a-z0-9$]{2,20})/);
    if (mA) return await analisarMoeda(mA[1].replace('$', ''));
    const mP = s.match(/(?:preco|cotacao|quanto (?:esta|ta|custa|vale))\s+(?:do|da|de|o|a)?\s*([a-z0-9$ ]{2,25}?)(?:\s+hoje|\s+agora|\?|$)/);
    if (mP) return await preco(mP[1].trim().replace('$', ''));
  } catch {
    return 'Não consegui buscar os dados agora. Confira sua internet e tente de novo.';
  }
  const k = procurarSaber(q);
  if (k) return k.texto;
  if (/^(oi|ola|bom dia|boa tarde|boa noite|e ai)/.test(s)) return 'Oi! Pergunte o preço de uma moeda, peça as melhores memecoins agora, a situação do robô, ou dúvidas como "o que é stop loss".';
  return 'No modo local eu sei: preço de moedas ("preço do bitcoin"), oportunidades em memecoin, análise de uma moeda ("analisar BONK"), situação do robô, resultado dos testes, e explicar termos como scalp, DeFi, alavancagem, imposto e cartão. Para conversa livre sobre qualquer assunto, ative o modo Claude com sua chave.';
}

// ---------- Modo Claude ----------
const SISTEMA = `Você é a assistente de investimentos do app Vortyx, falando com um usuário brasileiro por voz.
Responda em português do Brasil, curto (até 4 frases), em linguagem falada simples, sem markdown, sem listas, sem emojis, números por extenso quando ajudar a leitura em voz alta.
Seja honesto: diga quando algo é arriscado, nunca prometa lucro, não incentive alavancagem. Memecoins podem ir a zero.
Use as ferramentas para dados ao vivo em vez de chutar preços. Conhecimento de apoio do app:
${SABER.map((s) => `- ${s.titulo}: ${s.texto}`).join('\n')}`;

const tools: Anthropic.Beta.BetaTool[] = Object.entries(FERRAMENTAS).map(([nome, f]) => ({
  name: nome,
  description: f.desc,
  input_schema: f.arg
    ? { type: 'object' as const, properties: { q: { type: 'string', description: f.arg } }, required: ['q'] }
    : { type: 'object' as const, properties: {} },
}));

export async function responderClaude(hist: Msg[], chave: string): Promise<string> {
  const client = new Anthropic({ apiKey: chave, dangerouslyAllowBrowser: true });
  const mensagens: Anthropic.Beta.BetaMessageParam[] = [];
  for (const m of hist.slice(-12)) {
    const role = m.quem === 'eu' ? 'user' : 'assistant';
    const ult = mensagens[mensagens.length - 1];
    if (ult && ult.role === role) ult.content = `${ult.content as string}\n${m.texto}`;
    else mensagens.push({ role, content: m.texto });
  }
  while (mensagens.length && mensagens[0].role !== 'user') mensagens.shift();
  try {
    for (let volta = 0; volta < 5; volta++) {
      const r = await client.beta.messages.create({
        model: 'claude-opus-5-5',
        max_tokens: 1024,
        system: SISTEMA,
        tools,
        messages: mensagens,
        output_config: { effort: 'low' },
        betas: ['server-side-fallback-2026-07-01'],
        fallbacks: 'default',
      });
      if (r.stop_reason === 'refusal') return 'Prefiro não responder isso. Pode perguntar de outro jeito?';
      const usos = r.content.filter((b): b is Anthropic.Beta.BetaToolUseBlock => b.type === 'tool_use');
      if (r.stop_reason !== 'tool_use' || !usos.length) {
        const txt = r.content.filter((b): b is Anthropic.Beta.BetaTextBlock => b.type === 'text').map((b) => b.text).join(' ').trim();
        return txt || 'Não tenho uma resposta agora.';
      }
      mensagens.push({ role: 'assistant', content: r.content as Anthropic.Beta.BetaContentBlockParam[] });
      const resultados: Anthropic.Beta.BetaToolResultBlockParam[] = [];
      for (const u of usos) {
        const f = FERRAMENTAS[u.name];
        let saida: string; let erro = false;
        try { saida = f ? await f.f(String((u.input as { q?: string })?.q || '')) : 'Ferramenta desconhecida.'; } catch (e) { saida = 'Falhou: ' + (e as Error).message; erro = true; }
        resultados.push({ type: 'tool_result', tool_use_id: u.id, content: saida, is_error: erro });
      }
      mensagens.push({ role: 'user', content: resultados });
    }
    return 'Demorei demais buscando os dados. Pergunte de novo, por favor.';
  } catch (e) {
    if (e instanceof Anthropic.AuthenticationError) throw new Error('Chave da Anthropic inválida. Confira em Ajustes da assistente.');
    if (e instanceof Anthropic.PermissionDeniedError) throw new Error('Essa chave não tem permissão para esse modelo.');
    if (e instanceof Anthropic.RateLimitError) throw new Error('Limite de uso da sua chave atingido. Espere um pouco.');
    if (e instanceof Anthropic.APIConnectionError) throw new Error('Sem conexão com a Anthropic.');
    if (e instanceof Anthropic.APIError) throw new Error('A Anthropic recusou o pedido (' + e.status + ').');
    throw e;
  }
}

export async function responder(hist: Msg[]): Promise<Msg> {
  const ult = hist[hist.length - 1]?.texto || '';
  const chave = chaveClaude();
  if (chave) {
    try { return { quem: 'ia', texto: await responderClaude(hist, chave), t: Date.now(), fonte: 'claude' }; }
    catch (e) { return { quem: 'ia', texto: (e as Error).message + ' Respondendo no modo local: ' + (await responderLocal(ult)), t: Date.now(), fonte: 'local' }; }
  }
  return { quem: 'ia', texto: await responderLocal(ult), t: Date.now(), fonte: 'local' };
}

// ---------- Voz ----------
export function falar(texto: string, aoFim?: () => void) {
  const ss = window.speechSynthesis;
  if (!ss) { aoFim?.(); return; }
  ss.cancel();
  const u = new SpeechSynthesisUtterance(texto.replace(/US\$\s?([\d.,]+)/g, '$1 dólares').replace(/R\$\s?([\d.,]+)/g, '$1 reais'));
  u.lang = 'pt-BR';
  const v = ss.getVoices().find((x) => x.lang?.toLowerCase().startsWith('pt-br')) || ss.getVoices().find((x) => x.lang?.toLowerCase().startsWith('pt'));
  if (v) u.voice = v;
  u.rate = 1.05;
  u.onend = () => aoFim?.();
  u.onerror = () => aoFim?.();
  ss.speak(u);
}
export const calar = () => window.speechSynthesis?.cancel();
