// Campanha de divulgação e lançamento pronta: perfis das redes, calendário de posts e conexões que postam sozinhas.
// Posta sozinho de verdade: canal do Telegram (robô), Discord (webhook), Nostr e X (pelo servidor, com as chaves da sua conta de desenvolvedor).
// Instagram, TikTok, YouTube e Facebook só liberam postagem automática para apps aprovados por eles: nesses o app entrega o texto pronto e abre a rede.
export interface Marca { nome: string; usuario: string; site: string; robo: string; canal: string }
export const MARCA_PADRAO: Marca = { nome: 'Vortyx', usuario: 'vortyxapp', site: 'https://gibsoncelltuc.github.io/gibsoncorrea/', robo: '', canal: '' };

export interface Perfil { rede: string; id: string; nome: string; usuario: string; bio: string; limite: number; criar: string; dica: string }
export function perfis(m: Marca): Perfil[] {
  const robo = m.robo ? ` Robô: t.me/${m.robo.replace('@', '')}` : '';
  return [
    { rede: 'X (Twitter)', id: 'x', nome: `${m.nome} | radar de memecoins`, usuario: m.usuario, limite: 160, criar: 'https://x.com/i/flow/signup',
      bio: `Radar ao vivo de memecoins da Solana com análise anti-golpe. Carteira na sua mão, sem cadastro. Não é recomendação de investimento.`, dica: 'Fixe o post do dia do lançamento. Link do perfil: o site do app.' },
    { rede: 'Telegram (canal)', id: 'telegram', nome: `${m.nome} Alertas`, usuario: m.usuario, limite: 255, criar: 'https://t.me/',
      bio: `Lançamentos da pump.fun aprovados pelo analista do ${m.nome}, em tempo real. Cada alerta mostra por que passou.${robo} App: ${m.site} Nada aqui é recomendação de investimento.`, dica: 'Crie um canal público, coloque o robô como administrador e o app preenche nome e descrição sozinho.' },
    { rede: 'Instagram', id: 'instagram', nome: `${m.nome} App`, usuario: m.usuario, limite: 150, criar: 'https://www.instagram.com/accounts/emailsignup/',
      bio: `Banco + cripto num app só 🇧🇷\nRadar de memecoins com análise anti-golpe\nCarteira na sua mão\n👇 Abra o app`, dica: 'Conta do tipo Criador. Link da bio: o site do app. Poste os roteiros como Reels.' },
    { rede: 'TikTok', id: 'tiktok', nome: m.nome, usuario: m.usuario, limite: 80, criar: 'https://www.tiktok.com/signup',
      bio: `Radar de memecoins com análise anti-golpe. Link do app 👇`, dica: 'Vídeos de 20 a 40 s gravando a tela do radar. Os roteiros estão na campanha.' },
    { rede: 'YouTube', id: 'youtube', nome: `${m.nome} App`, usuario: m.usuario, limite: 1000, criar: 'https://www.youtube.com/create_channel',
      bio: `Canal oficial do ${m.nome}: app brasileiro de banco e cripto com radar ao vivo de memecoins da Solana e análise anti-golpe de cada lançamento. Aqui você vê o radar funcionando, como ler a análise de um projeto e os resultados (bons e ruins) do robô em conta demo. App: ${m.site}\n\nNada neste canal é recomendação de investimento. Memecoins são de altíssimo risco.`, dica: 'Use os mesmos roteiros como Shorts.' },
    { rede: 'Discord', id: 'discord', nome: `${m.nome} Comunidade`, usuario: m.usuario, limite: 120, criar: 'https://discord.com/channels/@me',
      bio: `Comunidade do ${m.nome}: alertas de lançamentos, dúvidas e sugestões.`, dica: 'Crie o canal #alertas e um webhook nele (Editar canal → Integrações → Webhooks) para o app postar sozinho.' },
  ];
}

export interface Post { id: string; dia: number; hora: number; fase: 'aquecimento' | 'lançamento' | 'depois'; titulo: string; curto: string; longo: string; video?: string }
// dia 0 = dia do lançamento. `curto` cabe no X (até 280 com o link). `video` = roteiro para Reels/TikTok/Shorts.
export function campanha(m: Marca): Post[] {
  const s = m.site, r = m.robo ? `t.me/${m.robo.replace('@', '')}` : s;
  const p = (id: string, dia: number, hora: number, fase: Post['fase'], titulo: string, curto: string, longo: string, video?: string): Post => ({ id, dia, hora, fase, titulo, curto, longo, video });
  return [
    p('a1', -7, 12, 'aquecimento', 'O problema', `Nasce uma memecoin nova na Solana a cada poucos segundos. A maioria é golpe ou morre em minutos. Estamos construindo um radar que analisa cada uma antes de você. Em 7 dias. ${s}`,
      `Nasce uma memecoin nova na Solana a cada poucos segundos.\n\nA maioria morre em minutos. Muitas são golpe: criador que lança 20 por dia, carteiras concentradas, rede social falsa.\n\nO ${m.nome} lê tudo isso na hora do nascimento e mostra o motivo de aprovar ou reprovar cada uma.\n\nLançamento em 7 dias.\n${s}`,
      'Tela: lista de lançamentos passando rápido. Fala: "Olha quantas moedas nasceram enquanto eu gravo isso. Quantas são golpe? Em 7 dias eu te mostro um jeito de saber em segundos."'),
    p('a2', -6, 18, 'aquecimento', 'Como o analista decide', `O analista do ${m.nome} confere em cada lançamento: redes sociais, histórico do criador, contrato, concentração de carteiras e robôs no nascimento. Reprova a maioria. E mostra por quê. ${s}`,
      `O que o analista confere em cada moeda que nasce:\n\n✅ X, Telegram e site de verdade (e se o mesmo perfil já foi usado em outras moedas)\n✅ Histórico do criador: quantas lançou, quantas morreram\n✅ Contrato (RugCheck)\n✅ Quanto as 10 maiores carteiras seguram\n✅ Robôs comprando no primeiro segundo\n✅ Se o criador já vendeu\n\nA maioria é reprovada. O app mostra o motivo de cada uma.\n${s}`),
    p('a3', -5, 12, 'aquecimento', 'Carteira na sua mão', `No ${m.nome} a chave é sua. Sem cadastro, sem e-mail, sem ninguém guardando seu dinheiro. Você assina cada operação no seu celular. ${s}`,
      `Sem cadastro. Sem e-mail. Sem custódia.\n\nNo ${m.nome} a carteira é criada no seu celular e a chave nunca sai dele. Nem a gente consegue mexer no seu dinheiro.\n\nAnote as 12 palavras num papel: é o único jeito de recuperar.\n${s}`,
      'Tela: criar carteira em 10 segundos. Fala: "Sem cadastro, sem e-mail. A chave fica no meu celular e só eu assino."'),
    p('a4', -4, 18, 'aquecimento', 'Quente, morno ou frio', `Volume importa. O radar classifica cada moeda como 🔥 quente, 🌤 morno ou 🧊 frio pelo que foi negociado no último minuto. Volume alto não quer dizer projeto bom: por isso vem junto com a nota do analista. ${s}`,
      `🔥 quente · 🌤 morno · 🧊 frio\n\nO radar mede o que cada moeda negociou no último minuto e classifica a temperatura.\n\nAtenção: volume alto não quer dizer projeto bom. Por isso a temperatura sempre vem junto com a nota do analista.\n${s}`),
    p('a5', -3, 12, 'aquecimento', 'Transparência', `Deixamos um robô operando 24 h em conta demo, com preços e taxas reais. Publicamos o resultado, bom ou ruim. A maioria das estratégias que testamos PERDE: mostramos isso também. ${s}`,
      `Testamos milhares de regras de scalp em mais de 500 mil negócios reais da pump.fun.\n\nResultado honesto: comprar "o que está subindo" perdeu em quase 9 de cada 10 regras. Poucas regras passaram, e por margem pequena.\n\nPor isso o robô roda em conta demo e o placar fica aberto no app. Quem promete lucro certo com memecoin está mentindo.\n${s}`,
      'Tela: placar do robô demo. Fala: "Esse é o resultado do nosso robô em conta demo. Tem dia que perde. Eu mostro mesmo assim."'),
    p('a6', -2, 18, 'aquecimento', 'Robô do Telegram', `Em 2 dias: robô do ${m.nome} no Telegram. Mande o endereço de qualquer moeda e receba a análise anti-golpe na hora. Grátis. ${r}`,
      `Em 2 dias abrimos o robô do ${m.nome} no Telegram.\n\n/quentes: o que tem mais volume agora\n/novas: lançamentos aprovados\n/analisar: análise anti-golpe de qualquer moeda\n\nGrátis. Ele nunca pede sua chave nem guarda seu dinheiro.\n${r}`),
    p('a7', -1, 20, 'aquecimento', 'É amanhã', `Amanhã o ${m.nome} abre para todo mundo: radar ao vivo, analista anti-golpe e robô do Telegram. Ative o sino. ${s}`,
      `É amanhã.\n\nRadar ao vivo de memecoins, analista anti-golpe, robô do Telegram e carteira completa (Pix, Bitcoin, Solana) num app só.\n\nAtive as notificações para não perder.\n${s}`),
    p('l1', 0, 9, 'lançamento', 'Estamos no ar', `O ${m.nome} está no ar. Radar ao vivo de memecoins da Solana com análise anti-golpe, direto do navegador, sem cadastro. Abra e instale em 10 segundos: ${s}`,
      `🚀 O ${m.nome} está no ar.\n\n• Radar ao vivo de cada moeda que nasce na pump.fun\n• Analista que aprova ou reprova e mostra o motivo\n• Temperatura do mercado: quente, morno, frio\n• Carteira na sua mão: Pix, Bitcoin, Solana\n• Sem cadastro\n\nAbra no navegador e toque em "Instalar":\n${s}\n\nMemecoins são de altíssimo risco. Nada aqui é recomendação de investimento.`,
      'Tela: abrir o site, instalar, radar funcionando. Fala: "Tá no ar. Abre o link, instala em 10 segundos e olha o radar rodando ao vivo."'),
    p('l2', 0, 13, 'lançamento', 'Robô do Telegram no ar', `O robô do Telegram também está no ar. Cole o endereço de qualquer memecoin e veja a análise na hora: ${r}`,
      `O robô do Telegram está no ar: ${r}\n\nCole o endereço de qualquer moeda da Solana e ele responde com a nota do analista e cada item conferido.\n\nGrátis, sem pedir chave.`),
    p('l3', 0, 19, 'lançamento', 'Primeiras horas', `Primeiras horas de ${m.nome} no ar. Obrigado a quem já instalou. Achou um erro ou tem uma ideia? Responda aqui: lemos tudo. ${s}`,
      `Primeiras horas no ar. Obrigado a todo mundo que instalou.\n\nAchou um erro? Tem uma ideia? Responda aqui. Lemos tudo e corrigimos rápido.\n${s}`),
    p('d1', 1, 12, 'depois', 'Golpe do dia', `Golpe do dia: o analista reprovou uma moeda cujo criador lançou dezenas em 24 h. Todas morreram. O radar mostra isso antes de você comprar. ${s}`,
      `Golpe do dia 🚨\n\nO analista reprova na hora moedas de criador em série: gente que lança dezenas por dia e despeja em cima de quem compra.\n\nNo app você vê o histórico do criador de cada moeda.\n${s}`,
      'Tela: uma moeda reprovada com o motivo. Fala: "Esse criador lançou 27 moedas hoje. As 27 morreram. Olha como o app avisa."'),
    p('d2', 2, 18, 'depois', 'Como ler a ficha', `Como ler a ficha de uma moeda no ${m.nome}: nota de 0 a 100, cada item com ✓ ou ✗ e o motivo. Dois minutos que evitam prejuízo. ${s}`,
      `Como ler a ficha de uma moeda:\n\n1. Nota de 0 a 100\n2. Cada item conferido, com ✅ ou ❌\n3. O motivo escrito em português\n4. Links para conferir você mesmo (X, Telegram, RugCheck)\n\nNunca compre só pela nota. Leia os itens.\n${s}`),
    p('d3', 3, 12, 'depois', 'Placar da semana', `Placar do robô em conta demo, sem maquiagem: operações, acerto e resultado de cada estilo estão abertos no app. ${s}`,
      `Placar do robô de scalp em conta demo, sem maquiagem.\n\nOperações, taxa de acerto e resultado de cada estilo ficam abertos no app, atualizados ao vivo.\n\nDemo não garante resultado real. Mostramos para você ver como ele pensa.\n${s}`),
    p('d4', 5, 18, 'depois', 'Convide', `Gostou do ${m.nome}? No robô do Telegram, mande /convidar e pegue seu link. ${r}`,
      `Quer ajudar o ${m.nome} a crescer?\n\nNo robô do Telegram mande /convidar e compartilhe seu link.\n${r}`),
    p('d5', 7, 12, 'depois', 'Uma semana', `Uma semana de ${m.nome}. O que melhorou com as sugestões de vocês e o que vem agora. ${s}`,
      `Uma semana no ar.\n\nO que melhorou com as sugestões de vocês, e o que vem agora. Conta pra gente o que falta.\n${s}`),
    p('d6', 10, 18, 'depois', 'Segurança', `Lembrete: ninguém do ${m.nome} pede suas 12 palavras. Nunca. Quem pedir é golpista. ${s}`,
      `Lembrete de segurança 🔐\n\nNinguém do ${m.nome} vai pedir suas 12 palavras, sua senha ou mandar você "validar a carteira". Nunca.\n\nQuem pedir é golpista. Denuncie e bloqueie.`),
    p('d7', 14, 12, 'depois', 'Duas semanas', `Duas semanas de ${m.nome}. Números reais de uso e do robô demo, do jeito que são. ${s}`,
      `Duas semanas no ar. Números reais de uso e do robô em conta demo, do jeito que são.\n\nObrigado por construir junto.\n${s}`),
  ];
}

// ---------- agenda ----------
export interface EstadoDiv { marca: Marca; lancamento: string; tgToken: string; tgCanal: string; discord: string; nostr: boolean; auto: boolean; feitos: Record<string, Record<string, number>> }
export const ESTADO_DIV: EstadoDiv = { marca: MARCA_PADRAO, lancamento: '', tgToken: '', tgCanal: '', discord: '', nostr: true, auto: false, feitos: {} };
// horário de Brasília, igual no app e no servidor
export const quando = (p: Post, lancamento: string) => new Date(lancamento + 'T00:00:00-03:00').getTime() + p.dia * 86400000 + p.hora * 3600000;
// posts vencidos e ainda não publicados nessa rede (não solta atrasados de mais de 6 h de uma vez)
export function vencidos(posts: Post[], e: Pick<EstadoDiv, 'lancamento' | 'feitos'>, rede: string, agora = Date.now()): Post[] {
  if (!e.lancamento) return [];
  return posts.filter((p) => { const t = quando(p, e.lancamento); return t <= agora && agora - t < 6 * 3600000 && !e.feitos[p.id]?.[rede]; });
}

// ---------- conexões que postam de verdade ----------
const tg = async (token: string, metodo: string, corpo: Record<string, unknown>, f: typeof fetch) => {
  const r = await f(`https://api.telegram.org/bot${token}/${metodo}`, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(corpo) });
  const d = await r.json();
  if (!d.ok) throw new Error(d.description || 'Telegram recusou');
  return d.result;
};
export const canalTg = (c: string) => (/^-?\d+$/.test(c.trim()) ? c.trim() : '@' + c.trim().replace(/^@|^https?:\/\/t\.me\//, ''));
export const telegramTestar = (token: string, f: typeof fetch = fetch) => tg(token, 'getMe', {}, f) as Promise<{ username: string }>;
export const telegramPostar = (token: string, canal: string, texto: string, f: typeof fetch = fetch) => tg(token, 'sendMessage', { chat_id: canalTg(canal), text: texto }, f) as Promise<{ message_id: number }>;
// ajustes automáticos do canal: nome, descrição e post fixado
export async function telegramAjustar(token: string, canal: string, p: Perfil, f: typeof fetch = fetch) {
  const chat_id = canalTg(canal);
  await tg(token, 'setChatTitle', { chat_id, title: p.nome.slice(0, 128) }, f).catch((e) => { if (!/not modified/i.test(e.message)) throw e; });
  await tg(token, 'setChatDescription', { chat_id, description: p.bio.slice(0, 255) }, f).catch((e) => { if (!/not modified/i.test(e.message)) throw e; });
}
export const telegramFixar = (token: string, canal: string, message_id: number, f: typeof fetch = fetch) => tg(token, 'pinChatMessage', { chat_id: canalTg(canal), message_id, disable_notification: true }, f);
export async function discordPostar(webhook: string, texto: string, f: typeof fetch = fetch) {
  if (!/^https:\/\/(discord|discordapp)\.com\/api\/webhooks\//.test(webhook)) throw new Error('Link de webhook do Discord inválido');
  const r = await f(webhook, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ content: texto.slice(0, 2000) }) });
  if (!r.ok) throw new Error('Discord recusou (' + r.status + ')');
}
// redes sem postagem automática liberada: abre a rede com o texto pronto
export const abrirNaRede = (rede: string, texto: string) => ({
  x: `https://x.com/intent/tweet?text=${encodeURIComponent(texto)}`,
  whatsapp: `https://wa.me/?text=${encodeURIComponent(texto)}`,
  facebook: `https://www.facebook.com/sharer/sharer.php?quote=${encodeURIComponent(texto)}`,
  instagram: 'https://www.instagram.com/', tiktok: 'https://www.tiktok.com/upload', youtube: 'https://studio.youtube.com/',
} as Record<string, string>)[rede];
