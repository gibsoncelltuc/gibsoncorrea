# Lacunas do Roblox: muita demanda, pouca oferta

Medição de 01/12/2026, 03h04 UTC (22h em Nova York, meia-noite em Brasília). Fonte: API pública do próprio Roblox. Os dados brutos e o programa estão em `roblox/radar/`; a tabela completa está em `roblox/radar/RELATORIO_RADAR.md`.

---

## 1. Como medi

- Varri os rankings oficiais e 613 buscas (134 temas em inglês, 49 em português). Resultado: **18.476 jogos**, que somavam **9,2 milhões de jogadores simultâneos** naquele instante.
- Para cada jogo puxei o subgênero oficial do Roblox, a data de criação, as visitas e os jogadores online.
- Para cada nicho calculei:
  - **Oferta**: quantos jogos têm 50 ou mais jogadores agora.
  - **Demanda atendida**: soma dos jogadores online no nicho.
  - **Por concorrente**: quantos jogadores, em média, cada jogo tem quando se tira o líder. É o que um jogo novo pode esperar.
  - **Porta aberta**: quantos jogos criados nos últimos 120 dias já passaram de 500 jogadores.
- Uma lacuna boa tem poucos jogos, muitos jogadores por concorrente e jogos novos pegando.

---

## 2. Três achados gerais

1. **Os gêneros que todo iniciante faz são os mais lotados.** Obby clássico tem 261 jogos ativos e 394 jogadores por concorrente. Quiz em inglês tem 128 e 359. Magnata (tycoon) tem 810 jogos ativos; simulador incremental, 757, dos quais 454 criados nos últimos 4 meses.
2. **Os nichos com mais gente por concorrente são os difíceis de fazer.** Defesa de torre (2.565 por concorrente), RPG de ação (1.836), "1 contra todos" (1.829). São também os que dominam o ranking dos mais lucrativos.
3. **O Brasil quase não tem jogo próprio.** Achei 134 jogos de origem brasileira com jogadores, somando uns 22 mil online à meia-noite. O maior tinha 3,4 mil. O brasileiro joga sobretudo os jogos globais traduzidos. A lacuna brasileira é de **cultura**, não de idioma.

---

## 3. Mercado internacional: classificação

### Classe A: pouca oferta, demanda alta, porta aberta e dá para fazer com IA

| # | Nicho | Jogos ativos | Online no nicho | Por concorrente | Novos que pegaram | Prova |
|---|---|---|---|---|---|---|
| 1 | **Jogo em que a IA é a mecânica** (jurado, personagem que responde) | 14 | 30,7 mil | cerca de 1.300 | quase todos são novos | Raise a Baby "talks back": 13,7 mil online, criado em 01/11 por um criador solo. Slay or Nay "AI Fashion Judges": 9,4 mil, criado em 22/10 |
| 2 | **Moda com julgamento** (subgênero oficial Dress Up) | 49 | 93,5 mil | 1.087 | 8 | Dress To Impress está entre os mais lucrativos; o novo Slay or Nay entrou com jurados de IA |
| 3 | **Provador e compras de avatar** | 37 | 94,4 mil | 915 | 1 | Catalog Avatar Creator: 61 mil online desde 2021. O dono do jogo recebe 40% de cada item vendido dentro dele |
| 4 | **"Crie um…"** (criar um bebê, um bicho, um personagem) | 18 | 35,2 mil | 1.262 | 7 | 93% do público está em jogos novos. Raise A Catboy é o 56º mais lucrativo dos EUA |
| 5 | **Tabuleiro e cartas clássicos com poderes** | 40 | 28,0 mil | 557 | 8 | 64% do público em jogos novos: RoChess (6,2 mil, criado em 31/10), CRAZY 8 Ball (6,4 mil) |
| 6 | **RPG por turnos e cartas de estratégia** | 17 | 19,2 mil | 955 | 6 | Maior mediana entre os 43 subgêneros (742 por jogo). O Roblox anunciou suporte a 2D e turnos |
| 7 | **Palavras em idiomas locais** | 26 em inglês; 1 em português; 1 em espanhol; 7 em tailandês | 14,8 mil em inglês | 424 | 3 | BASTA/STOP em espanhol: 4,2 mil online. Thai Quiz Duels: 14,2 milhões de visitas em 6 semanas |

### Classe B: a melhor relação de todas, mas difícil de construir

| # | Nicho | Jogos ativos | Online no nicho | Por concorrente | Novos que pegaram | Por que é difícil |
|---|---|---|---|---|---|---|
| 8 | Defesa de torre | 69 | 283 mil | 2.565 | 9 | Dezenas de unidades, mapas e balanceamento; os novos ficam com só 9% do público |
| 9 | Vôlei e esporte de arcade com truque | 15 | 72 mil | 2.364 | 3 | Física e rede em tempo real. Volley Bomb (criado em 01/11) já tem 13,4 mil |
| 10 | Sobrevivência animal | 17 | 42 mil | 1.489 | 3 | Muitos modelos e animações. FERAL (criado em 19/10) já é o 23º mais lucrativo |
| 11 | Câmera e observação | 10 | 25,8 mil | 1.547 | 4 | Nicho recente; RO-CAM é de criador solo |
| 12 | Futebol americano | 4 | 25,4 mil | 3.065 | 0 | Só 4 jogos, mas nenhum novo conseguiu entrar |

### Classe C: moda do momento (entra rápido ou não entra)

| Nicho | Jogos ativos | Online | Observação |
|---|---|---|---|
| "Jogue X para os animais" | 26 | 178 mil | 100% do público em jogos novos; 13 novos pegaram em semanas |
| Física, boneco de pano, batida | 211 | 316 mil | 160 jogos novos em 4 meses; já lotou |
| Anomalia e turno da noite | 62 | 67 mil | 877 por concorrente; 43 jogos novos. **O radar rebaixou a minha proposta anterior**: o formato é bom, mas já tem 62 concorrentes |

### Lotados: evitar

Obby clássico (261 jogos, 394 por concorrente), quiz em inglês (128, 359), fuga (244, 481), incremental (310 jogos, 216 criados em 4 meses), magnata genérico (810 jogos).

---

## 4. Mercado brasileiro: classificação

Referência de escala: a Indonésia tem 53 jogos de cultura local com jogadores, 6 deles acima de mil online às 10h da manhã de lá. O Brasil, que é o 2º maior mercado do Roblox, tem um cenário parecido em tamanho e muito mais estreito em variedade.

### O que já existe (e está ocupado)

| Nicho | Jogos | Situação |
|---|---|---|
| Motos e grau | 11 | Nenhum jogo novo pegou em 4 meses. Ocupado |
| Exército e escola (roleplay) | 8 | Líderes de 2024 e 2025; nenhum novo |
| Tiro em favela | 8 | Todos pequenos (menos de 320 online) |
| Carros rebaixados | 4 | Um jogo de 2019 fica com 91% |

### Classe A: lacunas com prova de demanda

| # | Lacuna | Oferta brasileira hoje | Prova de que há demanda |
|---|---|---|---|
| 1 | **Duelos de palavras e quiz em português** | 1 jogo (Adedonha Duels: 1,4 milhão de visitas em um mês) | Tailândia tem 7 jogos assim; Thai Letters Battle fez 6,7 milhões de visitas em 5 semanas. Em espanhol, BASTA/STOP tem 4,2 mil online |
| 2 | **Combate de pipas** | 0 | Kite Combat, feito para a Índia, tem **125,8 milhões de visitas**. No Brasil pipa é cultura de rua e já foi sucesso em jogo de celular |
| 3 | **Reality de confinamento** (provas, líder, votação) | 1 jogo com 45 online | Pinoy Big Brother fez 1,1 milhão de visitas em 5 semanas nas Filipinas. Carrossel, de TV, é o 2º maior jogo brasileiro (137 milhões de visitas). A Globo lança o BBB oficial no Roblox em 2027, o que puxa a busca |
| 4 | **Terror com lendas brasileiras** | 1 jogo (cerca de 450 online) | Indonésia tem 4 ou mais; Malam Bersama Kaka fez 13,8 milhões de visitas |
| 5 | **Arrancada** (já ocupada por um) | ARRANCADA: 3,4 mil online, 10,1 milhões de visitas em 7 semanas, criador solo | É a prova de que a porta está aberta: um jogo novo virou o maior jogo brasileiro em menos de dois meses |

### Classe B: lacunas prováveis, com referência em outros países

| # | Lacuna | Oferta brasileira hoje | Referência |
|---|---|---|---|
| 6 | Comércio do dia a dia (lanchonete, mercadinho, pastelaria, barbearia) | 0 | Become a Shopkeeper (Indonésia): 6,1 milhões de visitas. My Sari-Sari Store (Filipinas): 3,9 milhões. Barber Empire: 15 mil online |
| 7 | Roça, fazenda e rodeio | 1 jogo (236 online) | Rancheria, Nuevo León (México): cerca de 5 mil online. El Jaripeo (rodeio mexicano): 844 |
| 8 | Jogos de mesa brasileiros (truco, dominó, sinuca) | Truco! With Friends: 574 online, criado em 23/10 | CRAZY 8 Ball: 6,4 mil online lá fora |
| 9 | Ônibus e caminhão de estrada | 3 jogos com menos de 100 online | Car Driving Indonesia: 560 milhões de visitas. Bus Driver Vietnam 2: 318 milhões. Difícil de fazer |
| 10 | Futebol de rua brasileiro | 0 jogos brasileiros | Lá fora são 69 jogos e 124 mil online; concorrência global forte |

---

## 5. O que eu recomendo para as duas frentes

### Frente internacional

**Primeiro jogo: um jogo em que a IA é a mecânica.** É o nicho com menos concorrentes (14), todos recentes, com dois deles perto de 10 mil jogadores. É onde a nossa vantagem conta: o Roblox oferece geração de texto por IA dentro do jogo, grátis na fase beta, e pouca gente sabe usar bem.

- Regra a respeitar: a IA pode julgar e responder dentro de uma rodada. Conversa livre e com memória entre sessões joga o jogo para a classificação 18+.
- Formato candidato: rodadas curtas em que o jogador cria ou argumenta algo e um jurado de IA decide. Moda já tem (Slay or Nay). Estão livres: tribunal, interrogatório de detetive, show de talentos, "convença o porteiro".
- Monetização natural se for de moda: 40% de cada item de avatar vendido dentro do jogo, além dos passes.

**Segundo jogo: tabuleiro ou cartas clássicas com poderes.** Poucos concorrentes, 64% do público em jogos novos, sem cenário 3D para construir e sem depender de rede em tempo real. É o tipo de jogo que a IA programa melhor.

### Frente brasileira

**Primeiro jogo: duelos de palavras e quiz em português.** É o mais rápido e barato de fazer, tem um único concorrente e prova de demanda em três idiomas. O mesmo motor vira edição em espanhol e em outros idiomas, o que liga as duas frentes.

**Segundo: combate de pipas.** Zero oferta brasileira, 126 milhões de visitas no equivalente indiano.

**Terceiro, com data marcada: reality de confinamento, para janeiro**, quando o BBB entra no ar e a Globo lança a versão oficial. Nome e visual próprios, sem usar a marca.

### Ordem que eu seguiria

1. Brasil, duelos de palavras (2 a 3 semanas). Serve para montar a linha de produção com risco baixo.
2. Internacional, jogo com IA como mecânica (3 a 4 semanas).
3. Brasil, reality em janeiro; depois pipas.
4. Internacional, tabuleiro com poderes.

---

## 6. Sobre a meta de top 20 do mundo

- Hoje entra no top 20 quem tem por volta de **45 mil jogadores simultâneos**.
- Dá para um jogo novo chegar lá: cinco dos dez maiores foram lançados em 2025 ou 2026, e nesta medição havia jogos com 5 semanas de vida acima de 50 mil.
- Quem chegou rápido fez jogo de massa: física, moda do momento ou terror. Os nichos de pouca oferta dão lucro e aprendizado, mas sozinhos não levam ao top 20.
- Caminho realista: ganhar nos nichos de pouca oferta, montar a linha de produção e o público, e usar isso para acertar um jogo de massa. A maioria das tentativas não chega; por isso a ordem acima começa pelo que é barato.

---

## 7. Limites desta medição

- É uma foto de um horário só: noite nos EUA e meia-noite no Brasil. Os números brasileiros estão abaixo do pico. Vale repetir em outros horários.
- Mede a demanda **atendida**. Onde não existe jogo nenhum (pipa, reality), a demanda vem de referência em outros países, não de medida direta.
- A detecção de jogo brasileiro é por palavras no endereço e na descrição. Jogo de brasileiro com nome todo em inglês não entra na conta.
- Os temas são definidos por palavras no nome; há ruído (por exemplo, "Legends" em nome de jogo de vôlei).
- A amostra cobre os jogos que aparecem em ranking e busca. Jogos sem jogador nenhum ficam de fora, o que não muda a análise.
- Não mede dinheiro. Para isso uso o ranking oficial dos mais lucrativos e os relatos do catálogo.

---

## 8. Como repetir

```
cd roblox/radar
python3 radar.py coletar     # uns 25 minutos
python3 radar.py analisar    # escreve RELATORIO_RADAR.md
python3 benchmark_local.py   # referência de outros países
```

---

## 9. Fontes

- Dados: APIs públicas do Roblox (apis.roblox.com/explore-api, apis.roblox.com/search-api, games.roblox.com), 01/12/2026.
- Geração de texto por IA dentro do jogo: https://devforum.roblox.com/t/text-generation-api-beta-expanding-access/3952348
- Divisão de receita de itens de avatar: https://create.roblox.com/docs/monetize
- BBB oficial no Roblox e dados do Brasil: https://www.bloomberglinea.com.br/tech/por-que-o-brasil-se-tornou-a-prioridade-global-da-roblox-depois-dos-estados-unidos/
- Publicar sem o Studio só depois do primeiro jogo criado: https://github.com/ch3pasov/racer
- Instalação do Studio: https://create.roblox.com/docs/studio/setup
