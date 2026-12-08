// Cinco memecoins originais prontas para lançar: nome, símbolo, logo, ficha da moeda, apresentação do projeto,
// perfis das redes e campanha de posts. Personagens do folclore e da fauna brasileira (nada de marca de terceiros).
// Regra de todas: moeda de comunidade e diversão, sem promessa de lucro (CVM, Parecer 40), compra inicial pequena e pública.
export interface Kit {
  id: string; nome: string; simbolo: string; usuario: string; emoji: string; cores: [string, string];
  lema: string; descricao: string; historia: string; objetivo: string; planos: string[]; devSol: number;
}
export const KITS: Kit[] = [
  { id: 'capiz', nome: 'Capi Zen', simbolo: 'CAPIZ', usuario: 'capizen_sol', emoji: '🦫', cores: ['#c98b4a', '#3b2a1a'],
    lema: 'A moeda mais calma da Solana.',
    descricao: 'Capi Zen ($CAPIZ): a capivara que não se estressa com o gráfico. Moeda de comunidade brasileira na Solana, feita para memes, figurinhas e boas vibrações. Sem promessa de lucro, só diversão.',
    historia: 'Enquanto o mercado grita, a capivara está na beira do rio, tranquila, com um passarinho na cabeça. A Capi Zen nasceu dessa ideia: no meio do caos das memecoins, uma moeda que ri do pânico e junta gente boa.',
    objetivo: 'Ser a maior comunidade brasileira de memes na Solana: concurso semanal de figurinhas, "minuto zen" no Telegram nos dias de queda e prêmios em $CAPIZ para quem cria conteúdo.',
    planos: ['Concurso semanal de memes com prêmio em $CAPIZ', 'Pacote de figurinhas para WhatsApp e Telegram', 'Carteira do criador pública desde o primeiro minuto', 'Taxa de criador usada em prêmios e recompra, com prestação de contas no canal'], devSol: 0.2 },
  { id: 'mico', nome: 'Mico Dourado', simbolo: 'MICO', usuario: 'micodourado_sol', emoji: '🐒', cores: ['#ffb02e', '#7a3200'],
    lema: 'Pagar mico? Só se for o dourado.',
    descricao: 'Mico Dourado ($MICO): o macaquinho dourado da Mata Atlântica virou meme na Solana. Moeda de comunidade para quem já pagou mico no mercado e aprendeu a rir disso. Sem promessa de lucro.',
    historia: 'Todo mundo que entrou em cripto já pagou mico: comprou no topo, vendeu no fundo, caiu em golpe. O Mico Dourado transforma essa vergonha em piada coletiva, com o bicho mais carismático do Brasil.',
    objetivo: 'Comunidade que ensina a não pagar mico: série "Mico da Semana" com golpes reais explicados, ranking de memes e apoio declarado à preservação do mico-leão-dourado (doação com comprovante público).',
    planos: ['Série "Mico da Semana": golpes reais explicados em 30 s', 'Doação de parte da taxa do criador à preservação, com comprovante', 'Ranking de memes com prêmio em $MICO', 'Carteira do criador e da tesouraria públicas'], devSol: 0.2 },
  { id: 'boto', nome: 'Boto Rosa', simbolo: 'BOTO', usuario: 'botorosa_sol', emoji: '🐬', cores: ['#ff7eb6', '#5a1240'],
    lema: 'A lenda que aparece nas festas da Solana.',
    descricao: 'Boto Rosa ($BOTO): a lenda amazônica que vira gente para dançar nas festas agora nada na Solana. Moeda de comunidade, festa e cultura do Norte. Sem promessa de lucro.',
    historia: 'Diz a lenda que o boto-cor-de-rosa sai do rio de chapéu branco para dançar nas festas juninas. O $BOTO leva essa história para a internet: uma moeda que é festa, música e orgulho da Amazônia.',
    objetivo: 'Comunidade de cultura do Norte: "Noite do Boto" ao vivo no X uma vez por mês, divulgação de artistas da região e prêmios em $BOTO para as melhores artes da lenda.',
    planos: ['"Noite do Boto": live mensal com artistas do Norte', 'Concurso de artes da lenda com prêmio em $BOTO', 'Carteira do criador pública desde o lançamento', 'Taxa de criador em prêmios, com prestação de contas'], devSol: 0.2 },
  { id: 'jabu', nome: 'Jabuti Hold', simbolo: 'JABU', usuario: 'jabutihold', emoji: '🐢', cores: ['#4cc3e6', '#0d2b4a'],
    lema: 'Devagar e sempre. O jabuti não vende no pânico.',
    descricao: 'Jabuti Hold ($JABU): o jabuti vive 80 anos e não tem pressa. Moeda de comunidade para quem prefere paciência a correria. Sem promessa de lucro, só a filosofia do casco.',
    historia: 'Na fábula, o jabuti vence a corrida porque não para. No mercado de memecoins, onde tudo dura minutos, o $JABU é a piada do contrário: a moeda que celebra quem fica e constrói devagar.',
    objetivo: 'Comunidade de paciência: "Clube do Casco" com conquistas por tempo de comunidade (não por valor), conteúdos sobre segurança de carteira e prêmios para quem ajuda novatos.',
    planos: ['"Clube do Casco": conquistas por tempo na comunidade', 'Guia de segurança de carteira para novatos', 'Prêmios em $JABU para quem ajuda no Telegram', 'Carteira do criador pública e compra inicial pequena'], devSol: 0.2 },
  { id: 'saci', nome: 'Saci Pump', simbolo: 'SACI', usuario: 'sacipump', emoji: '🌪️', cores: ['#ff4d3d', '#3a0a06'],
    lema: 'Uma perna só e muito redemoinho.',
    descricao: 'Saci Pump ($SACI): o moleque de uma perna só, gorro vermelho e cachimbo virou redemoinho na Solana. Moeda de comunidade e travessura do folclore brasileiro. Sem promessa de lucro.',
    historia: 'O Saci esconde objetos, faz nó na crina dos cavalos e some num redemoinho. O $SACI é a travessura em forma de moeda: caça ao tesouro com pistas escondidas nas redes e muito humor brasileiro.',
    objetivo: 'Comunidade de jogo: "Caça ao Saci" com pistas escondidas nos posts que levam a prêmios em $SACI, figurinhas do folclore e um mês do folclore (agosto) com eventos todo dia.',
    planos: ['"Caça ao Saci": pistas nas redes que valem prêmios', 'Mês do folclore com evento diário em agosto', 'Carteira do criador pública desde o primeiro minuto', 'Taxa de criador em prêmios, com prestação de contas'], devSol: 0.2 },
];

export const AVISO = 'Moeda de comunidade e entretenimento. Não é investimento, não tem dono garantindo preço e pode valer zero. Não prometemos lucro.';

export function apresentacao(k: Kit): string {
  return `${k.nome} ($${k.simbolo})\n${k.lema}\n\nA HISTÓRIA\n${k.historia}\n\nO OBJETIVO\n${k.objetivo}\n\nO QUE VAMOS FAZER\n${k.planos.map((p) => '• ' + p).join('\n')}\n\nCOMO A MOEDA FUNCIONA\n• 1 bilhão de unidades, criadas de uma vez na pump.fun (ninguém pode criar mais nem congelar carteiras)\n• Preço definido pela curva da pump.fun: quem compra sobe o preço, quem vende desce\n• Compra inicial do criador: ${String(k.devSol).replace('.', ',')} SOL, em carteira pública\n• Ao completar a curva, a liquidez vai para a corretora PumpSwap automaticamente\n\nAVISO\n${AVISO}`;
}

export interface PerfilKit { rede: string; nome: string; usuario: string; bio: string; criar: string }
export function perfisKit(k: Kit, site = ''): PerfilKit[] {
  const link = site ? ` ${site}` : '';
  return [
    { rede: 'X (Twitter)', nome: `${k.nome} $${k.simbolo}`, usuario: k.usuario, criar: 'https://x.com/i/flow/signup', bio: `${k.emoji} ${k.lema} Moeda de comunidade na Solana. Memes, prêmios e zero promessa de lucro.${link}`.slice(0, 160) },
    { rede: 'Telegram (grupo)', nome: `${k.nome} | $${k.simbolo}`, usuario: k.usuario, criar: 'https://t.me/', bio: `${k.emoji} Comunidade oficial de $${k.simbolo}. ${k.lema} Regras: sem spam, sem promessa de lucro, ninguém da equipe chama no privado.`.slice(0, 255) },
    { rede: 'Instagram', nome: `${k.nome} $${k.simbolo}`, usuario: k.usuario, criar: 'https://www.instagram.com/accounts/emailsignup/', bio: `${k.emoji} ${k.lema}\nMemecoin de comunidade 🇧🇷\nNão é investimento\n👇 Grupo oficial`.slice(0, 150) },
    { rede: 'TikTok', nome: k.nome, usuario: k.usuario, criar: 'https://www.tiktok.com/signup', bio: `${k.emoji} ${k.lema}`.slice(0, 80) },
    { rede: 'Discord', nome: `${k.nome} Comunidade`, usuario: k.usuario, criar: 'https://discord.com/channels/@me', bio: `Servidor oficial de $${k.simbolo}: memes, eventos e prêmios.`.slice(0, 120) },
  ];
}

export interface PostKit { dia: number; titulo: string; texto: string; video?: string }
// dia 0 = dia do lançamento; o endereço da moeda entra no lugar de {CA} depois de lançar.
export function postsKit(k: Kit): PostKit[] {
  const t = `$${k.simbolo}`;
  return [
    { dia: -3, titulo: 'Teaser', texto: `${k.emoji} Algo está chegando na Solana.\n\n${k.lema}\n\nEm 3 dias. Entre no grupo para ver primeiro.`, video: `Tela preta, só o ${k.emoji} aparecendo devagar. Texto: "${k.lema}". Fim: "em 3 dias".` },
    { dia: -2, titulo: 'A história', texto: `${k.historia}\n\n${t} chega em 2 dias. ${k.emoji}` },
    { dia: -1, titulo: 'Regras claras', texto: `Antes de lançar ${t}, as regras:\n\n• Compra inicial do criador pequena (${String(k.devSol).replace('.', ',')} SOL) e carteira pública\n• Ninguém pode criar mais moedas nem congelar carteiras\n• Ninguém da equipe chama no privado\n• Não é investimento: é comunidade e meme\n\nAmanhã. ${k.emoji}` },
    { dia: 0, titulo: 'Lançou', texto: `${k.emoji} ${t} está no ar na pump.fun!\n\n${k.lema}\n\nEndereço oficial (confira sempre): {CA}\n\n${AVISO}` , video: `Gravação da tela da pump.fun com a moeda nascendo. Fala: "${k.nome} nasceu agora. Endereço só no grupo oficial, cuidado com cópia."` },
    { dia: 0, titulo: 'Cuidado com cópias', texto: `⚠️ Já apareceram cópias de ${t}. O único endereço oficial é {CA}. Desconfie de qualquer outro, e de quem chamar no privado.` },
    { dia: 1, titulo: 'Primeiro evento', texto: `Primeiro evento da comunidade ${t}: ${k.planos[0]}. Regras no grupo. ${k.emoji}` },
    { dia: 3, titulo: 'Prestação de contas', texto: `Prestação de contas de ${t}: carteira do criador {CA_DEV}, quanto entrou de taxa de criador e para onde foi. Tudo verificável no Solscan.` },
    { dia: 7, titulo: 'Uma semana', texto: `Uma semana de ${t} ${k.emoji}\n\nObrigado a quem chegou. Próximos passos:\n${k.planos.slice(1, 3).map((p) => '• ' + p).join('\n')}` },
  ];
}

// ficha (metadados) no formato que a pump.fun lê
export const fichaKit = (k: Kit, imagem: string, redes: { site?: string; x?: string; telegram?: string } = {}) =>
  ({ name: k.nome, symbol: k.simbolo, description: k.descricao, image: imagem, showName: true, createdOn: 'https://pump.fun', ...(redes.site ? { website: redes.site } : {}), ...(redes.x ? { twitter: redes.x } : {}), ...(redes.telegram ? { telegram: redes.telegram } : {}) });
