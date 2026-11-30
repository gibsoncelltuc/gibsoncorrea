# Gera os 4 roteiros da serie WHAT IF (ingles, 65 s) -- 30/11, pedido do Gibson. Rodar UMA vez: python3 videos/_gerar_whatif.py
# Estrutura viral: gancho com pergunta + imagem no 1o segundo, promessa de recompensa ("stay to the end") antes dos 10 s,
# escalada de consequencias, VIRADA ("here's the twist") por volta dos 60%, 2 grandes momentos em plano aberto com placa,
# objeto-heroi em close no comeco/meio/fim, fecho com pergunta para comentarios.
# "lexico" = glosa em portugues com o MESMO numero de palavras (o motor de acoes le o portugues).
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = {'voice': 'en-US-AndrewNeural', 'rate': '+14%', 'idioma': 'en', 'serie': 'What If', 'mood': 'playful', 'light': 'day', 'grao': 0.05, 'exp': 1.0, 'farda_auto': False}
PRO = {'profissao': 'cientista', 'hair': '#5a3a22', 'glasses': True}   # apresentador fixo da serie (o cientista de jaleco)

def B(set_, shot, who, say, lexico, **kw):
    d = {'set': set_, 'shot': shot, 'who': who, 'say': say, 'lexico': lexico}; d.update(kw); return d

V = {}
# ---------------------------------------------------------------- EP 01: TITANIC
T = 'v_wif_titanic_'
V['wif_titanic'] = dict(BASE, ep=1, title='What If the Titanic Never Sank?', titulo_base='What If the Titanic Never Sank?', set=T + 'mar', heroi='kit/iceberg',
  pesquisa={'wiki': ['Titanic', 'Sinking of the Titanic', 'Lifeboats of the Titanic', 'International Convention for the Safety of Life at Sea', 'International Ice Patrol', 'RMS Carpathia'],
            'imagens': ['RMS Titanic 1912', 'Titanic lifeboat', 'Titanic boat deck', 'Chelsea Piers New York 1912', 'International Ice Patrol cutter'], 'chaves': ['titanic', '1912', 'iceberg', 'lifeboat']},
  cenarios_com_agua=[T + 'mar', T + 'ny', T + 'patrulha'],
  outfits={'PRO': PRO, 'OFC': {'jacket': '#1d2436', 'pants': '#1d2436', 'boots': '#1b1b1f', 'hat': 'cap', 'cap': '#f4f1e8', 'buttons': '#e8c45a', 'beard': '#e8e8e8'},
           'VIG': {'profissao': 'marinheiro', 'jacket': '#26303f', 'hat': 'cap', 'cap': '#26303f'},
           'PAS': {'jacket': '#3a3a40', 'pants': '#2a2a30', 'boots': '#1b1b1f', 'hats': ['tophat', 'bowler', 'bonnet', 'hair']},
           'TER': {'jacket': '#6a5a48', 'pants': '#4a3a2a', 'boots': '#2a2218', 'hats': ['cap', 'hair', 'bonnet']},
           'DEL': {'profissao': 'politico', 'hat': 'tophat', 'moustache': '#3a2a1e'}},
  campo={T + 'mar': [3, -3.5], T + 'deck': [3, -2.6], T + 'ny': [3, -6], T + 'londres': [3, -2.4], T + 'patrulha': [3, -3.5]},
  beats=[
    B(T + 'mar', 'two', ['OFC:0:shock', 'VIG:0:scared'], 'The ship they called unsinkable sank in less than three hours. But what if Titanic had missed that iceberg?',
      'O navio que chamavam inafundável afundou em menos de três horas. Mas e se Titanic tivesse desviado daquele iceberg?',
      hora='noite', props=[['kit/iceberg', 1.6, -1.8, 0.9]], text='WHAT IF...?', fx=['stars@30'], sfx=['ding@30']),
    B(T + 'deck', 'two', ['PRO:0:grin', 'PAS:0:surprised'], 'Stay to the end, because the real answer is stranger than the sinking.',
      'Fica até o fim: a resposta real é mais estranha que o naufrágio.', hora='noite'),
    B(T + 'mar', 'reveal', ['PAS:0:smile', 'TER:1:grin'], 'April nineteen twelve. Titanic was crossing the Atlantic with more than two thousand people on board.',
      'Abril de 1912. O Titanic atravessava o Atlântico com mais de duas mil pessoas a bordo.', mapa='NORTH ATLANTIC', mapa_at=3, text='1912', light='pordosol'),
    B(T + 'deck', 'two', ['VIG:0:shout', 'OFC:0:shock'], 'Near midnight, the lookout rang the bell: iceberg, right ahead! Too late to turn.',
      'Perto da meia-noite, o vigia tocou o sino: iceberg bem à frente! Tarde demais.', hora='noite', props=[['kit/iceberg', 3.0, -9.0, 1.6]], fx=['ring@20'], sfx=['sting@20']),
    B(T + 'mar', 'wide', ['OFC:0:shock'], 'The ice ripped open the hull below the waterline, and the sea poured in.',
      'O gelo rasgou o casco abaixo da linha d\'água, e o mar entrou rápido.', hora='noite', fx=['burst@24', 'puff@40'], sfx=['cannon@24', 'thump@40'], particulas={'smoke': 0.3}),
    B(T + 'deck', 'crowd', ['TER:0:scared', 'PAS:0:shout', 'OFC:0:stern'], 'There were lifeboats for only half of them. About fifteen hundred people never came home.',
      'Havia botes salva-vidas para só metade deles. Cerca de mil e quinhentas pessoas nunca voltaram.', hora='noite', batalha=False, impact=True,
      crowd={'n': 24, 'outfits': ['PAS', 'TER'], 'march': False, 'expr': 'scared'}, text='1,500', fx=['ring@30'], sfx=['sting@30']),
    B(T + 'deck', 'two', ['PRO:0:stern', 'OFC:0:determined'], 'Now rewind. The officer turns one second earlier, and Titanic slips past the ice.',
      'Agora volta. O oficial vira um segundo antes, e Titanic passa raspando pelo gelo.', props=[['kit/iceberg', 3.0, -9.0, 1.4]], fx=['stars@40'], sfx=['ding@40']),
    B(T + 'ny', 'crowd', ['PAS:0:smile', 'TER:0:grin', 'OFC:0:smile'], 'Two days later, she docks in New York. Crowds cheer, and the world moves on.',
      'Dois dias depois, ela atraca em Nova York. Multidões aplaudem, e o mundo segue adiante.', mapa='NEW YORK', mapa_at=2, batalha=False,
      crowd={'n': 26, 'outfits': ['PAS', 'TER'], 'march': False, 'expr': 'smile'}, fx=['stars@20'], sfx=['ding@20']),
    B(T + 'londres', 'two', ['PRO:0:suspicious:paper', 'DEL:0:surprised'], 'And here\'s the twist: that might have been worse. Because the sinking changed the rules of the sea.',
      'E aqui está a virada: isso poderia ter sido pior. Porque o naufrágio mudou as regras do mar.', fx=['ring@20'], sfx=['sting@20']),
    B(T + 'londres', 'crowd', ['DEL:0:determined', 'DEL:1:smile'], 'In nineteen fourteen, nations signed the first great safety treaty: a lifeboat seat for every person.',
      'Em 1914, nações assinaram o primeiro grande tratado de segurança: lugar no bote para cada pessoa.', text='1914', batalha=False, impact=True,
      crowd={'n': 14, 'outfits': ['DEL'], 'march': False, 'expr': 'smile'}, props=[['kit/scroll', 1.6, -0.9, 1.0]], fx=['stars@40'], sfx=['ding@40']),
    B(T + 'patrulha', 'wide', ['VIG:0:determined', 'OFC:0:stern'], 'Radios had to stay on all night, and an ice patrol started watching the North Atlantic. It still does.',
      'Rádios ligados a noite toda, e uma patrulha do gelo começou a vigiar o Atlântico Norte. Vigia até hoje.', text='ICE PATROL'),
    B(T + 'ny', 'crowd', ['PRO:0:smile', 'PAS:0:grin', 'TER:0:smile'], 'So the ship that didn\'t make it may have saved more lives than any ship that did.',
      'Então o navio que não chegou pode ter salvado mais vidas do que qualquer navio que chegou.', batalha=False, acao='comemorar',
      crowd={'n': 22, 'outfits': ['PAS', 'TER'], 'march': False, 'expr': 'smile'}, text='LIVES SAVED', light='pordosol', fx=['stars@20', 'stars@60'], sfx=['ding@20', 'ding@60']),
    B(T + 'mar', 'close', ['PRO:0:smile'], 'What would you change if you could go back one second? Tell me below.',
      'O que você mudaria se pudesse voltar um segundo? Me conta nos comentários embaixo.', light='pordosol', props=[['kit/iceberg', -1.6, -1.8, 0.9]]),
  ])
# ---------------------------------------------------------------- EP 02: MOON
M = 'v_wif_moon_'
V['wif_moon'] = dict(BASE, ep=2, title='What If the Moon Disappeared?', titulo_base='What If the Moon Disappeared?', set=M + 'praia', heroi='kit/moon',
  pesquisa={'wiki': ['Moon', 'Tide', 'Axial tilt', 'Tidal acceleration', 'Coral reef', 'Lunar effect'],
            'imagens': ['Full moon over sea', 'Spring tide coast', 'Coral spawning', 'Observatory dome telescope', 'Fishing harbor low tide'], 'chaves': ['moon', 'tide', 'tilt']},
  cenarios_com_agua=[M + 'praia', M + 'vila'],
  outfits={'PRO': PRO, 'POV': {'jacket': '#3f6fb5', 'pants': '#4a3a2a', 'boots': '#1b1b1f', 'hats': ['cap', 'hair', 'beret', 'straw']}, 'PES': {'profissao': 'pescador'}},
  campo={M + 'praia': [3, -3.0], M + 'vila': [3, -4.0], M + 'observatorio': [3, -2.6], M + 'campo': [3, -6]},
  beats=[
    B(M + 'praia', 'two', ['PRO:0:grin', 'POV:0:surprised'], 'Look up tonight. Now imagine the Moon is simply gone. What would happen to Earth?',
      'Olhe para cima hoje. Agora imagine a Lua simplesmente sumindo. O que aconteceria à Terra?', hora='noite', props=[['kit/moon', 0, -1.4, 1.1]], text='WHAT IF...?', fx=['stars@30'], sfx=['ding@30']),
    B(M + 'praia', 'two', ['POV:0:shock', 'POV:1:worried'], 'The first change is instant. The last one could wipe out the seasons. Stay to the end.',
      'A primeira mudança é instantânea. A última delas poderia acabar com as estações. Fica até o fim.', hora='noite', fx=['ring@40'], sfx=['sting@40']),
    B(M + 'vila', 'wide', ['POV:0:scared', 'PES:0:shock'], 'Night one: darkness. A full moon lights up the night. Without it, nights turn black as a cave.',
      'Primeira noite: escuridão. A lua cheia ilumina a noite. Sem ela, as noites ficam pretas como uma caverna.', hora='noite', fx=['puff@50'], sfx=['thump@50']),
    B(M + 'vila', 'reveal', ['PES:0:surprised', 'POV:0:worried'], 'Then the oceans. The Moon drives most of the tides. Without it, tides would shrink to about a third.',
      'Depois os oceanos. A Lua move a maior parte das marés. Sem ela, as marés encolheriam para um terço.', mapa='OCEANS', mapa_at=3),
    B(M + 'praia', 'two', ['PES:0:sad', 'POV:0:sad'], 'Corals spawn by moonlight. Birds and fish that follow the tides would be thrown into chaos.',
      'Corais desovam pelo luar. Aves e peixes que seguem as marés seriam jogados num caos total.', animals=[['gull', 1.8, 0.8]], fx=['ring@30'], sfx=['sting@30']),
    B(M + 'vila', 'crowd', ['POV:0:shock', 'POV:1:surprised', 'PES:0:scared'], 'Eight billion people would look up at an empty sky, and the night would never be the same.',
      'Oito bilhões de pessoas olhariam para cima, para um céu vazio, e a noite nunca mais seria igual.', hora='noite', batalha=False, impact=True,
      crowd={'n': 26, 'outfits': ['POV'], 'march': False, 'expr': 'shock'}, text='NO MOON', fx=['ring@20'], sfx=['sting@20']),
    B(M + 'observatorio', 'close', ['PRO:0:shock'], 'But here\'s the twist: the scariest part is slow. The Moon keeps Earth\'s tilt steady, like a hand on a spinning top.',
      'Mas aqui está a virada: a pior parte é lenta. A Lua mantém firme a inclinação da Terra, como mão num pião.', props=[['kit/globe', 1.6, -0.9, 1.0]], fx=['ring@20', 'stars@60'], sfx=['sting@20', 'ding@60']),
    B(M + 'observatorio', 'two', ['PRO:0:stern:paper', 'POV:0:worried'], 'Without it, over millions of years, Earth could wobble, and seasons could swing from scorching to frozen.',
      'Sem ela, em milhões de anos, a Terra poderia balançar, e estações iriam de escaldantes a congeladas.', props=[['kit/globe', 1.6, -0.9, 1.0]]),
    B(M + 'campo', 'wide', ['POV:0:shock', 'POV:1:scared'], 'Mars has no big moon, and its tilt has swung wildly over millions of years.',
      'Marte não tem lua grande, e sua inclinação já balançou demais durante milhões de anos.', clima='neve', light='arctic'),
    B(M + 'observatorio', 'two', ['POV:0:surprised', 'PRO:0:grin'], 'And our days would stop getting longer, because the Moon is slowly braking Earth\'s spin.',
      'E nossos dias parariam de ficar mais longos, porque a Lua freia devagar a Terra.', fx=['stars@40'], sfx=['ding@40']),
    B(M + 'praia', 'crowd', ['POV:0:smile', 'PES:0:grin', 'PRO:0:smile'], 'Good news: the Moon isn\'t leaving. It drifts away just under four centimeters a year.',
      'Boa notícia: a Lua não vai embora. Se afasta menos de quatro centímetros por ano.', hora='noite', batalha=False, acao='comemorar',
      crowd={'n': 22, 'outfits': ['POV'], 'march': False, 'expr': 'smile'}, props=[['kit/moon', 0, -5.0, 1.6]], text='3.8 CM A YEAR', fx=['stars@20', 'stars@60'], sfx=['ding@20', 'ding@60']),
    B(M + 'praia', 'close', ['PRO:0:smile'], 'So tonight, look up and say thanks. That rock is holding our whole world steady. Follow for more.',
      'Então hoje, olhe para cima e agradeça. Aquela pedra está segurando nosso mundo inteiro firme. Segue para mais.', hora='noite', props=[['kit/moon', -1.5, -1.6, 1.0]]),
  ])
# ---------------------------------------------------------------- EP 03: HOLE THROUGH THE EARTH
H = 'v_wif_hole_'
V['wif_hole'] = dict(BASE, ep=3, title='What If You Dug Through the Earth?', titulo_base='What If You Dug Through the Earth?', set=H + 'quintal', heroi='kit/v_wif_hole_pa',
  pesquisa={'wiki': ['Kola Superdeep Borehole', 'Gravity train', "Earth's inner core", 'Antipodes', 'Mponeng Gold Mine', 'Structure of Earth'],
            'imagens': ['Kola Superdeep Borehole', 'Mponeng gold mine', 'Earth cross section', 'Backyard shovel hole', 'Indian Ocean'], 'chaves': ['hole', 'core', 'antipode', 'kola']},
  cenarios_com_agua=[H + 'oceano'],
  outfits={'PRO': PRO, 'KID': {'jacket': '#e05a3a', 'pants': '#3a5a8a', 'boots': '#2a2a2a', 'hat': 'cap', 'cap': '#2f6fd0', 'build': 'kid'},
           'MIN': {'profissao': 'mineiro'}, 'ENG': {'profissao': 'engenheiro', 'jacket': '#c8502a', 'hat': 'helmet', 'cap': '#f2c919'},
           'POV': {'jacket': '#3f6fb5', 'pants': '#4a3a2a', 'boots': '#1b1b1f', 'hats': ['cap', 'hair', 'beret', 'straw']}},
  campo={H + 'quintal': [3, -3.0], H + 'kola': [3, -4.0], H + 'mina': [3, -2.4], H + 'nucleo': [3, -2.6], H + 'oceano': [3, -3.5]},
  beats=[
    B(H + 'quintal', 'two', ['KID:0:grin', 'PRO:0:surprised'], 'Grab a shovel. What if you dug straight down, all the way through the Earth, and jumped in?',
      'Pegue uma pá. E se você cavasse reto para baixo, atravessando toda a Terra, e pulasse lá dentro?', props=[['kit/v_wif_hole_pa', 1.5, -0.9, 1.0]], text='WHAT IF...?', fx=['stars@30'], sfx=['ding@30']),
    B(H + 'quintal', 'two', ['PRO:0:grin', 'KID:0:surprised'], 'Most people think you\'d pop out in China. Stay to the end, because you probably wouldn\'t.',
      'Quase todo mundo acha que você sairia na China. Fica até o fim, porque provavelmente não.', fx=['ring@40'], sfx=['sting@40']),
    B(H + 'kola', 'wide', ['ENG:0:determined', 'ENG:1:stern'], 'The deepest hole humans ever dug is in Russia: twelve kilometers. That\'s not even one percent of the way.',
      'O buraco mais fundo que humanos já cavaram fica na Rússia: doze quilômetros. Nem um por cento do caminho.', mapa='KOLA, RUSSIA', mapa_at=3, text='12 KM', clima='neve'),
    B(H + 'mina', 'two', ['MIN:0:worried', 'MIN:1:stern'], 'Even the deepest mines, four kilometers down, need giant cooling machines to keep miners alive.',
      'Até minas mais fundas, a quatro quilômetros, precisam de máquinas gigantes para manter mineiros vivos.', particulas={'dust': 0.4}),
    B(H + 'nucleo', 'two', ['PRO:0:shock', 'KID:0:scared'], 'Keep going, and the rock gets hotter and hotter. Down at the core, it\'s about as hot as the surface of the Sun.',
      'Continue cavando, e a rocha fica cada vez mais quente. Lá embaixo no núcleo, é quase tão quente quanto a superfície do Sol.', particulas={'embers': 0.8, 'ash': 0.3}),
    B(H + 'nucleo', 'crowd', ['KID:0:shock', 'PRO:0:scared', 'POV:0:shock'], 'Over five thousand degrees. Your shovel would melt long before you got there.',
      'Uns cinco mil graus. Sua pá derreteria muito antes de você chegar lá.', batalha=False, impact=True, crowd={'n': 18, 'outfits': ['POV'], 'march': False, 'expr': 'shock'},
      text='5,000°C', particulas={'embers': 1.0, 'ash': 0.4}, fx=['burst@20'], sfx=['cannon@20']),
    B(H + 'quintal', 'two', ['PRO:0:grin', 'KID:0:surprised'], 'But imagine a magic tube that never melts. You jump in. You fall faster and faster, right through the center.',
      'Mas imagine um tubo mágico que nunca derrete. Você pula dentro. Você cai cada vez mais rápido, direto pelo centro.', props=[['kit/v_wif_hole_buraco', 1.6, -1.2, 1.0]], fx=['stars@20'], sfx=['ding@20']),
    B(H + 'quintal', 'two', ['KID:0:grin', 'PRO:0:smile:paper'], 'Then you slow down on the way up, and pop out on the other side. The trip takes about thirty-eight minutes.',
      'Depois você vai freando no caminho da subida, e sai do outro lado. A viagem leva uns trinta e oito minutos.', text='38 MIN'),
    B(H + 'oceano', 'two', ['PRO:0:suspicious', 'KID:0:shock'], 'And here\'s the twist: dig from the United States, and you don\'t reach China. You splash into the Indian Ocean.',
      'E aqui está a virada: cave dos Estados Unidos, e você não chega na China. Você cai no Oceano Índico.', mapa='INDIAN OCEAN', mapa_at=12, fx=['ring@20'], sfx=['sting@20']),
    B(H + 'oceano', 'wide', ['KID:0:surprised', 'PRO:0:stern'], 'In fact, almost everywhere on land, the other side of the planet is open ocean.',
      'Na verdade, em quase toda terra firme, o outro lado do planeta é mar aberto.', props=[['kit/globe', 1.6, -0.9, 1.0]]),
    B(H + 'oceano', 'crowd', ['KID:0:grin', 'POV:0:smile', 'PRO:0:grin'], 'So if you ever try it, skip the shovel. Bring a boat.',
      'Então se um dia tentar, esqueça a pá. Leve um barco junto.', batalha=False, acao='comemorar', crowd={'n': 20, 'outfits': ['POV'], 'march': False, 'expr': 'laugh'},
      text='BRING A BOAT', fx=['stars@20', 'stars@50'], sfx=['ding@20', 'ding@50']),
    B(H + 'quintal', 'close', ['KID:0:smile'], 'Where would you come out? Find your spot and tell me in the comments.',
      'Onde é que você sairia? Ache seu ponto e me conta nos comentários embaixo.', light='pordosol', props=[['kit/v_wif_hole_pa', -1.5, -0.9, 1.0]]),
  ])
# ---------------------------------------------------------------- EP 04: HUMANS DISAPPEARED
U = 'v_wif_humans_'
V['wif_humans'] = dict(BASE, ep=4, title='What If Humans Disappeared?', titulo_base='What If Humans Disappeared?', set=U + 'cidade', heroi='kit/v_wif_humans_garrafa',
  pesquisa={'wiki': ['The World Without Us', 'Life After People', 'Chernobyl Exclusion Zone', 'Wildlife of the Chernobyl Exclusion Zone', 'Great Pyramid of Giza', 'Plastic pollution', 'New York City Subway'],
            'imagens': ['Pripyat abandoned city', 'Chernobyl Przewalski horses', 'Flooded subway tunnel', 'Great Pyramid of Giza', 'Abandoned overgrown city'], 'chaves': ['humans', 'chernobyl', 'pyramid', 'plastic']},
  cenarios_com_agua=[U + 'metro'],
  outfits={'PRO': PRO, 'POV': {'jacket': '#3f6fb5', 'pants': '#4a3a2a', 'boots': '#1b1b1f', 'hats': ['cap', 'hair', 'beret', 'straw']}},
  campo={U + 'cidade': [3, -3.0], U + 'metro': [3, -2.4], U + 'chernobyl': [3, -5.0], U + 'ruinas': [3, -4.0], U + 'giza': [3, -6.0]},
  beats=[
    B(U + 'cidade', 'crowd', ['POV:0:surprised', 'PRO:0:grin'], 'Right now, eight billion people. Snap your fingers, and every single human is gone. What happens next?',
      'Agora mesmo, oito bilhões de pessoas. Estale os dedos, e todo ser humano some. O que acontece?', batalha=False, crowd={'n': 26, 'outfits': ['POV'], 'march': True, 'expr': 'neutral'},
      text='WHAT IF...?', fx=['puff@40'], sfx=['thump@40']),
    B(U + 'cidade', 'close', ['PRO:0:stern'], 'Within hours, the world starts falling apart. Stay to the end to see what outlives us all.',
      'Em poucas horas, o mundo começa a desabar. Fica até o fim para ver o que sobrevive.', props=[['kit/v_wif_humans_garrafa', 1.5, -0.9, 1.0]]),
    B(U + 'cidade', 'wide', ['PRO:0:worried'], 'No one runs the power plants, so within days the lights go out, city by city.',
      'Ninguém opera as usinas, então em poucos dias as luzes se apagam, de cidade em cidade.', hora='noite', text='48 HOURS'),
    B(U + 'metro', 'two', ['PRO:0:shock'], 'In New York, the pumps stop. In about two days, the subway tunnels fill with water.',
      'Em Nova York, as máquinas param. Em uns dois dias, túneis do metrô enchem de água.', mapa='NEW YORK', mapa_at=2, clima='inundacao'),
    B(U + 'cidade', 'wide', ['PRO:0:surprised'], 'Pets break free. Dogs and cats roam the empty streets, looking for food.',
      'Os bichos escapam. Cachorros e gatos andam pelas ruas vazias, procurando por comida.', light='overcast'),
    B(U + 'chernobyl', 'wide', ['PRO:0:surprised'], 'We\'ve seen a preview. Near Chernobyl, where people left in nineteen eighty-six, wolves, deer and horses now rule the forest.',
      'Já vimos uma prévia. Perto de Chernobyl, onde as pessoas saíram em 1986, lobos, veados e cavalos dominam a floresta.', mapa='CHERNOBYL', mapa_at=4, text='1986'),
    B(U + 'ruinas', 'two', ['PRO:0:stern:paper'], 'After twenty years, roots crack the roads, and cities start turning into forests.',
      'Depois de vinte anos, raízes racham as ruas, e as cidades viram florestas.', text='20 YEARS', clima='vento'),
    B(U + 'ruinas', 'wide', ['PRO:0:shock'], 'Within a few centuries, with no one to paint them, most steel bridges rust and fall.',
      'Em poucos séculos, sem ninguém para pintar, a maioria das pontes de aço enferruja e desaba.', impact=True, text='300 YEARS', fx=['burst@50'], sfx=['cannon@50'], particulas={'dust': 0.6}),
    B(U + 'giza', 'two', ['PRO:0:suspicious'], 'But here\'s the twist: some of what we made would outlive us by millions of years.',
      'Mas aqui está a virada: parte do que fizemos sobreviveria a nós por milhões de anos.', fx=['ring@20'], sfx=['sting@20']),
    B(U + 'giza', 'wide', ['PRO:0:smile'], 'The Pyramids, already standing for four thousand five hundred years, would barely notice we\'re gone.',
      'As Pirâmides, de pé há quatro mil e quinhentos anos, quase nem notariam nossa ausência.', mapa='GIZA, EGYPT', mapa_at=2, text='4,500 YEARS', light='pordosol'),
    B(U + 'ruinas', 'close', ['PRO:0:shock'], 'And the plastic bottle you threw away today? It could still be here in five hundred years.',
      'E a garrafa plástica que você jogou fora hoje? Ela pode continuar aqui daqui a quinhentos anos.', props=[['kit/v_wif_humans_garrafa', 1.5, -0.9, 1.0]], text='500 YEARS', fx=['ring@40'], sfx=['sting@40']),
    B(U + 'ruinas', 'close', ['PRO:0:smile'], 'So the Earth would be fine without us. The question is: would it miss us? Tell me below.',
      'Então a Terra ficaria bem sem nós. A pergunta é: ela sentiria nossa falta? Me conta aqui embaixo.', light='pordosol'),
  ])

for id_, d in V.items():
    n = 0
    for b in d['beats']:
        a, p = len(b['say'].split()), len(b['lexico'].split())
        if a != p: sys.exit(f'{id_}: {a} != {p}: {b["say"]}')
        n += a
    os.makedirs(id_, exist_ok=True)
    if os.path.exists(f'{id_}/beats.json') and '--forca' not in sys.argv: print(id_, 'ja existe (use --forca)'); continue
    json.dump(d, open(f'{id_}/beats.json', 'w'), ensure_ascii=False, indent=1); print(id_, len(d['beats']), 'cenas', n, 'palavras')
