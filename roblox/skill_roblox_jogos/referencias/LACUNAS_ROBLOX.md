# Lacunas do Roblox: demanda, oferta, idade, dinheiro, volume e lucro no bolso

Versão 6, de 01/12/2026. Medição das 03h04 UTC (22h em Nova York, meia-noite em Brasília). Fonte: API pública do próprio Roblox. Dados brutos e programas em `roblox/radar/`.

**O que mudou na versão 6:** quadro de campeões de cada mercado (quem paga mais e onde está a lacuna), na seção 10. O estudo de recebimento no Brasil (real, conta internacional, cripto, Roblox Wallet) está em `PAGAMENTOS_ROBLOX.md`.

**O que mudou na versão 5:** estudo de perto de três nichos (sobrevivência animal, defesa de torre, física com boneco de pano), na seção 9, com o que cada jogo vende, aparelho, país e idade indicada. Boneco de pano com luta entra na classe A; o tema animal entra no primeiro projeto.

**O que mudou na versão 4:** entrou a conta do bruto até o bolso do criador, em dólar e em real, na seção 8. Todos os valores em dólar das outras seções são brutos.

**O que mudou na versão 3:** entrou a conta de volume total (público × gasto), na seção 4. Ela confirma o primeiro projeto, troca o segundo e reclassifica três nichos.

---

## 1. Como medi

- **Demanda e oferta:** rankings oficiais e 613 buscas. Resultado: 18.476 jogos, somando 9,2 milhões de jogadores simultâneos. Para cada nicho: quantos jogos têm 50+ jogadores (oferta), quantos jogadores há (demanda) e quantos jogos criados nos últimos 120 dias passaram de 500 jogadores (porta aberta).
- **Dinheiro:** o Roblox publica o ranking dos jogos que mais faturam, com 478 posições, separado por país e por aparelho. Peguei o do mundo, o dos EUA, o do Brasil e os de celular, computador e console.
- **Dólar por posição:** estimativa minha. Pagamento mensal ≈ US$ 14 milhões ÷ posição no ranking. Calibrei nos números oficiais: os 10 maiores criadores receberam em média US$ 65,7 milhões no ano, e os 1.000 maiores ficam com cerca de 85% de US$ 1,7 bilhão. É ordem de grandeza, não extrato. A 478ª posição dá uns US$ 29 mil por mês.
- **Volume:** para cada gênero, somei o dinheiro estimado de todos os jogos (volume total), dividi pelos jogadores (quanto vale cada 1.000 simultâneos) e separei o que os jogos criados nos últimos 120 dias estão pegando.
- **Idade:** o Roblox não publica idade por jogo. Uso os dados oficiais de idade da plataforma e, por nicho, o aparelho em que o jogo fatura (computador e console puxam para mais velhos; celular, para mais novos).

---

## 2. Quem gasta: idade

### O que é oficial

| Dado | Valor | Fonte |
|---|---|---|
| Idade dos usuários com idade verificada | 35% têm menos de 13; 38% têm de 13 a 17; 27% têm 18 ou mais | Roblox, fevereiro e junho de 2026 |
| Maiores de 18 no 3º trimestre | 29% no mundo, 37% nos EUA; é o grupo que mais cresce | carta do 3º trimestre, via imprensa |
| Gasto por pessoa | Maiores de 18 gastam 50% ou mais acima dos menores | Roblox |
| Pagantes | 30,3 milhões por mês, gastando em média US$ 18,69 cada | Roblox, 3º trimestre |
| Limite dos pais | Só vale até os 12 anos. A partir dos 13 não há limite, só aviso | Central de ajuda do Roblox |
| Taxa de saque | 42% maior para o gasto de maiores de 18 dos EUA | Roblox |

### O que dá para concluir

- **Maiores de 18 respondem por cerca de 38% do gasto no mundo e 47% nos EUA.** Conta minha com os dois números oficiais (29% dos usuários gastando 1,5 vez).
- **Menores de 18 ainda são a maior parte do dinheiro, perto de 62%.** O Roblox não divulga quanto disso é de menores de 13 e quanto é de 13 a 17.
- Quem tem menos de 13 gasta com o dinheiro dos pais e pode ter limite. De 13 em diante o gasto é livre.
- Os usuários sem idade verificada (36%) tendem a ser os mais novos, então a fatia real de menores de 13 é maior que 35%.

### Onde cada idade gasta: dinheiro contra jogadores, por gênero

Comparei a fatia do dinheiro de cada subgênero com a fatia dos jogadores. Índice acima de 1 quer dizer que o público daquele gênero gasta mais que a média.

| Subgênero | Fatia do dinheiro | Fatia dos jogadores | Índice | Público típico |
|---|---|---|---|---|
| Tiro | 18,2% | 3,3% | **5,4** | 15 a 24+, computador e console |
| Sobrevivência animal | 2,4% | 0,9% | **2,7** | 9 a 16, fãs fiéis |
| Defesa de torre | 7,6% | 3,6% | **2,1** | 12 a 20 |
| RPG de ação (anime) | 10,5% | 6,3% | **1,7** | 13 a 20, computador |
| Terror de fuga | 5,4% | 3,5% | 1,5 | 10 a 17 |
| Moda | 1,8% | 1,2% | 1,5 | meninas de 9 a 17 |
| Luta | 8,0% | 8,4% | 1,0 | 12 a 18 |
| Esportes | 4,3% | 4,2% | 1,0 | 12 a 20, console |
| Magnata (inclui "roube um…") | 15,8% | 17,2% | 0,9 | 7 a 13, celular |
| Incremental | 7,6% | 11,4% | 0,7 | 7 a 14 |
| Roleplay de vida | 3,7% | 6,4% | 0,6 | 7 a 13 |
| Cuidar de pets | 3,4% | 7,6% | 0,4 | 6 a 12 |
| Física e boneco de pano | 0,7% | 3,5% | **0,2** | 8 a 14 |
| Obby, minijogos, história | menos de 0,3% cada | 1 a 2% cada | **0,1 a 0,2** | 6 a 12 |

A coluna de público é leitura minha (aparelho em que o jogo fatura mais o tipo de jogo). O resto é medido.

**Leitura:** criança joga muito e gasta pouco por pessoa, mas é tanta gente que os jogos de magnata faturam alto. Adolescente e adulto são menos gente e gastam bem mais por pessoa. Física, obby e minijogos juntam multidão e quase não faturam.

### Negociação entre jogadores

Troca de itens dentro dos jogos (pets, facas, frutas) é forte entre 9 e 15 anos e é o que segura o público em Adopt Me, Murder Mystery 2 e Blox Fruits. Não gera receita direta, mas puxa a compra. A troca de itens limitados da plataforma exige assinatura.

---

## 3. Onde está o dinheiro: mundo, EUA e Brasil

| Subgênero | Mundo | EUA | Brasil |
|---|---|---|---|
| Tiro | 18,2% | 17,9% | **2,7%** |
| Magnata (inclui "roube um…") | 15,8% | 9,0% | **24,3%** |
| RPG de ação (anime) | 10,5% | 13,5% | **17,9%** |
| Luta | 8,0% | 8,7% | 7,8% |
| Incremental | 7,6% | 6,3% | 10,4% |
| Defesa de torre | 7,6% | 7,2% | 4,2% |
| Terror de fuga | 5,4% | 6,7% | 6,9% |
| Esportes | 4,3% | 6,7% | 3,3% |
| Roleplay de vida | 3,7% | 4,1% | 6,0% |
| 1 contra todos | 2,9% | 2,7% | 5,5% |

- **No Brasil o dinheiro vai para magnata, anime e terror. Tiro quase não fatura.**
- Os 25 jogos que mais faturam no Brasil são todos globais: Steal An Egg, Blox Fruits, Dandy's World, Brookhaven, Anime Brawlers, Vox Seas, Murder Mystery 2, King Legacy.
- O jogo de origem brasileira que mais fatura no Brasil está na 55ª posição (GRAU SP), seguido de ARRANCADA (60ª). **Nenhum jogo brasileiro aparece entre os 478 do mundo.**

---

## 4. Volume total: público × gasto

O que paga a conta é o volume (jogadores × gasto de cada um), não o gasto por pessoa. Refiz a conta por volume. Tabelas completas em `radar/RELATORIO_VOLUME.md`.

### Mundo: preço por jogador contra volume

| Subgênero | Volume por mês | Jogadores simultâneos | US$ por 1.000 simultâneos | Jogos ativos | US$ por jogo, sem o líder | Dinheiro em jogos com 2+ anos |
|---|---|---|---|---|---|---|
| Tiro | US$ 15,8 mi | 259 mil | US$ 61 mil | 138 | US$ 13 mil | 94% |
| **Magnata (inclui "roube um…")** | **US$ 13,8 mi** | **1,32 mi** | US$ 10 mil | 810 | US$ 8 mil | 2% |
| RPG de ação (anime) | US$ 9,2 mi | 489 mil | US$ 19 mil | 115 | US$ 39 mil | 81% |
| Luta | US$ 7,0 mi | 650 mil | US$ 11 mil | 361 | US$ 15 mil | 62% |
| **Incremental** | **US$ 6,6 mi** | **875 mil** | US$ 8 mil | 757 | US$ 7 mil | 41% |
| Defesa de torre | US$ 6,6 mi | 283 mil | US$ 23 mil | 69 | US$ 62 mil | 71% |
| Terror de fuga | US$ 4,7 mi | 269 mil | US$ 17 mil | 178 | US$ 7 mil | 87% |
| Veículos | US$ 3,7 mi | 290 mil | US$ 13 mil | 307 | US$ 10 mil | 27% |
| Roleplay de vida | US$ 3,2 mi | 493 mil | US$ 7 mil | 172 | US$ 13 mil | 76% |
| Cuidar de pets | US$ 2,9 mi | 588 mil | US$ 5 mil | 16 | US$ 8 mil | 100% |
| Física e boneco de pano | US$ 620 mil | 267 mil | US$ 2 mil | 183 | US$ 2 mil | 7% |
| Obby de torre | US$ 141 mil | 141 mil | US$ 1 mil | 233 | US$ 1 mil | 54% |

- **Volume compensa preço.** Um jogador de magnata vale 6 vezes menos que um de tiro (US$ 10 mil contra 61 mil por 1.000 simultâneos), mas há 5 vezes mais gente. Magnata é o 2º maior volume do mundo e o 1º do Brasil.
- **Tirando o líder, o gênero caro paga igual ao barato.** No tiro sobram US$ 13 mil por jogo; no magnata, 8 mil; no incremental, 7 mil. O preço alto do tiro é quase todo do RIVALS (89%).
- **Tem piso.** Abaixo de uns US$ 5 mil por 1.000 simultâneos o volume não salva. Física, sandbox e obby de torre juntam 510 mil jogadores e ficam com 1,1% do dinheiro.

### Onde cai o dinheiro dos jogos novos

Os jogos criados nos últimos 120 dias faturam juntos cerca de US$ 15,7 milhões por mês.

| Subgênero | Novos ativos | Entraram no ranking | Taxa | Dinheiro dos novos | Fatia do dinheiro novo | Mediana de quem entrou |
|---|---|---|---|---|---|---|
| **Magnata** | 479 | 42 | 9% | US$ 4,59 mi | **29%** | US$ 55 mil |
| **Incremental** | 454 | 40 | 9% | US$ 3,07 mi | **20%** | US$ 55 mil |
| Luta | 127 | 16 | 13% | US$ 1,64 mi | 10% | US$ 48 mil |
| Veículos | 105 | 14 | 13% | US$ 1,60 mi | 10% | US$ 71 mil |
| Terror de fuga | 79 | 9 | 11% | US$ 603 mil | 4% | US$ 57 mil |
| Física e boneco de pano | 128 | 8 | 6% | US$ 575 mil | 4% | US$ 47 mil |
| Tiro | 50 | 4 | 8% | US$ 382 mil | 2% | US$ 136 mil |
| Defesa de torre | 20 | 2 | 10% | US$ 373 mil | 2% | US$ 311 mil |
| RPG de ação (anime) | 21 | 4 | 19% | US$ 269 mil | 2% | US$ 69 mil |
| Moda | 22 | 1 | 5% | US$ 86 mil | 1% | US$ 86 mil |
| RPG por turnos | 11 | 1 | 9% | US$ 80 mil | 1% | US$ 80 mil |

- **Metade do dinheiro novo (49%) cai em magnata e incremental**, os gêneros de público infantil e gasto baixo por pessoa. São 82 dos 167 jogos novos do ranking.
- A chance de entrar é parecida em quase todos (5% a 13%). A diferença é o custo: magnata e incremental se fazem em semanas; tiro, defesa de torre e RPG levam meses.
- A taxa é sobre jogos que já têm 50+ jogadores. A maioria dos lançamentos nem chega a 50, então a chance real é menor.

### Longo prazo: o volume fica no gênero, não no jogo

- No magnata, 2% do dinheiro está em jogos com mais de 2 anos e 33% em jogos com menos de 4 meses. No tiro, 94% está em jogo antigo.
- Jogos de 2026 no ranking, por mês de criação: outubro 97, novembro 49, setembro 36, agosto 21, e 10 ou menos em cada mês de janeiro a julho. A leitura provável é que a maioria sai do ranking em poucos meses. É uma foto; não acompanhei no tempo.
- **Volume a longo prazo existe, mas é de quem lança em série:** um motor, vários jogos, um atrás do outro. Não é de um jogo só que dura anos.
- Os gêneros infantis que duram estão fechados: em pets, 96% é do Adopt Me e nenhum jogo novo entrou; em roleplay de vida entraram 2 de 45.

### O que o ranking pode não contar, e que favorece volume

- **Creator Rewards:** 5 Robux por dia por jogador pagante que fica 10+ minutos, e 35% do que gastam os usuários novos que o jogo traz. Paga por público, não por venda.
- **Anúncio dentro do jogo:** o Roblox fala em 3% a 10% da receita.
- Não sei se o ranking de faturamento inclui essas duas fontes. Se não inclui, os jogos de massa ganham mais do que a tabela mostra.

### Formatos de massa: onde ainda cabe gente

Separei pelo nome do jogo. Ordem pela taxa de entrada dos jogos novos.

| Formato | Jogos ativos | Volume por mês | Novos ativos | Entraram no ranking | Taxa | Mediana de quem entrou |
|---|---|---|---|---|---|---|
| **"Crie um…"** | 18 | US$ 505 mil | 11 | 4 | **36%** | US$ 177 mil |
| **Pescar** | 60 | US$ 730 mil | 33 | 6 | **18%** | US$ 62 mil |
| **"Jogue X para…"** | 57 | US$ 2,51 mi | 52 | 8 | **15%** | US$ 76 mil |
| Carros (batida, arrancada, tuning) | 172 | US$ 2,41 mi | 72 | 9 | 12% | US$ 44 mil |
| Forja e fabricar | 25 | US$ 492 mil | 17 | 2 | 12% | US$ 110 mil |
| Anime (qualquer formato) | 148 | US$ 6,45 mi | 72 | 7 | 10% | US$ 80 mil |
| Luta com física | 185 | US$ 1,52 mi | 153 | 14 | 9% | US$ 54 mil |
| "+1 …" e incremental | 283 | US$ 1,29 mi | 203 | 13 | 6% | US$ 67 mil |
| "Roube um…" | 141 | US$ 8,17 mi | 111 | 6 | 5% | US$ 75 mil |
| Limpar, satisfatório, ASMR | 140 | US$ 1,05 mi | 74 | 3 | 4% | US$ 88 mil |
| Loja e negócio | 139 | US$ 823 mil | 79 | 3 | 4% | US$ 42 mil |
| Sorte e RNG | 99 | US$ 1,34 mi | 33 | 1 | 3% | US$ 82 mil |

- "Roube um…" tem o maior volume, mas US$ 7 milhões são do líder e 111 cópias novas disputam o resto. Só 6 entraram.
- Os formatos com melhor taxa são os menos lotados: "crie um…", pescar e "jogue X para…".
- Amostra pequena: 4 de 11 e 6 de 33 não são estatística firme.

### Brasil pelo volume

| Subgênero | Volume por mês no Brasil | Fatia | Dinheiro dos jogos novos | Jogos brasileiros ativos | Dinheiro dos brasileiros |
|---|---|---|---|---|---|
| **Magnata** | US$ 1,20 mi | 24,3% | US$ 259 mil (48 jogos) | 4 | US$ 4 mil |
| RPG de ação (anime) | US$ 884 mil | 17,9% | US$ 29 mil | 1 | US$ 10 mil |
| **Incremental** | US$ 514 mil | 10,4% | US$ 420 mil (46 jogos) | 0 | zero |
| Luta | US$ 386 mil | 7,8% | US$ 78 mil | 0 | zero |
| Terror de fuga | US$ 340 mil | 6,9% | US$ 40 mil | 2 | zero |
| Roleplay de vida | US$ 296 mil | 6,0% | US$ 7 mil | 6 | US$ 12 mil |
| Veículos | US$ 106 mil | 2,2% | US$ 45 mil | 21 | US$ 36 mil |

- **Magnata e incremental são 35% do gasto do Brasil (US$ 1,7 milhão por mês).** Jogos novos pegam US$ 680 mil disso. Jogos brasileiros pegam US$ 4 mil.
- **Os brasileiros disputam o gênero errado:** 21 jogos em veículos, que é 2,2% do dinheiro do país.
- Todos os jogos brasileiros somados: 18 no ranking do Brasil, cerca de US$ 81 mil por mês, 1,5% do gasto estimado do país.

---

## 5. Mercado internacional: classificação com dinheiro, idade e volume

A coluna de dinheiro é a estimativa pela posição no ranking oficial.

### Classe A: gênero de volume, pouca oferta, jogo novo entrando

| # | Nicho | Jogos ativos | Idade | Prova de dinheiro |
|---|---|---|---|---|
| 1 | **"Crie um…" com personagem que responde** (bebê, bicho, colônia) | 18 | 7 a 14, celular | 4 dos 11 jogos novos já estão entre os 478 (36%, a melhor taxa): Raise a Baby (74º, cerca de US$ 190 mil/mês, criador solo), Raise A Catboy (79º, US$ 180 mil), Raise an Ant Colony (128º, US$ 110 mil) |
| 2 | **Pescar e capturar bichos raros** | 60 | 7 a 14, celular | 6 dos 33 novos entraram (18%): Fish for Secret Animals (82º com 29 dias, US$ 170 mil), Net a Fish (122º com 47 dias, US$ 115 mil) |
| 3 | **"Jogue X para…"** (comida para animais, semente, flecha) | 57 | 7 a 13, celular | 8 dos 52 novos entraram (15%), mediana de US$ 76 mil. Throw Food em 7º (US$ 2 milhões). Está enchendo: 52 jogos novos em 120 dias |
| 4 | **Boneco de pano com luta, poderes ou progressão** | 24 | 8 a 15, celular e console | 4 dos 21 novos entraram (19%), entre US$ 53 mil e 286 mil brutos. Onda de poucas semanas; detalhes na seção 9 |

### Classe B: dinheiro alto por jogo, porta estreita e obra pesada

| # | Nicho | Jogos ativos | Idade | Prova de dinheiro |
|---|---|---|---|---|
| 5 | Sobrevivência animal | 69 com o subgênero inteiro | 9 a 16, console | O jogador que mais paga dos três estudados (US$ 28 mil por 1.000). FERAL, criado em 19/10, já é o 22º (US$ 640 mil/mês). 3 dos 13 novos entraram. Servidor de 55 jogadores e bichos animados: obra pesada |
| 6 | Defesa de torre | 70 | 12 a 20, computador | US$ 61 mil por jogo sem contar o líder, o melhor de todos. Só 2 dos 21 novos entraram (Cameraman TD em 45º, US$ 310 mil). Vive de sorteio; fraco no Brasil |
| 7 | Tiro | 138 | 15 a 24+ | Maior gasto por pessoa, mas 89% é do RIVALS. Exige rede e antitrapaça |
| 8 | Esporte de simulação | 15 no vôlei | 12 a 20 | Volleyball Legends em 26º (US$ 540 mil). A versão "com truque" rende pouco: Volley Bomb tem 12 mil jogadores e está em 450º. Em esportes, 5 de 98 novos entraram |
| 9 | RPG por turnos | 17 | 13 a 24, computador | Gasta bem por pessoa, mas o gênero inteiro fatura US$ 232 mil/mês. 1 novo entrou (Fallen Lineage, 176º, US$ 80 mil) |
| 10 | Moda com julgamento | 49 | meninas de 9 a 17 | 82% é do Dress To Impress. 1 de 22 novos entrou (Evermore High, 162º, US$ 86 mil) |

### Classe B de volume: muito dinheiro, cópias demais

| Formato | Situação |
|---|---|
| "Roube um…" | US$ 8,2 milhões/mês, mas US$ 7 milhões do líder. 111 cópias novas, 6 entraram (5%) |
| "+1 …" e incremental | 203 jogos novos em 120 dias, 13 entraram (6%) |
| Limpar, ASMR, loja, sorte | 3% a 4% de entrada |

### Classe C: tem público, quase não tem dinheiro

| Nicho | O que o ranking mostra |
|---|---|
| Provador e compras de avatar | Nenhum jogo entre os 478, nem o de 61 mil jogadores. O ranking pode não contar a comissão de itens, então fica em dúvida |
| Tabuleiro e cartas clássicos | Nenhum jogo entre os 478 |
| Palavras e quiz | Nenhum jogo entre os 478 |
| Boneco de pano livre (playground) e outros de física | O jogador mais barato: US$ 1 mil a 3 mil por 1.000 simultâneos. 8 de 158 novos entraram; Hyper Realistic Ragdoll, com 72 mil jogadores, está em 64º (US$ 220 mil) |
| Anomalia e turno da noite | Find The Anomaly tem 13 mil jogadores e está em 366º (US$ 38 mil) |
| Obby, minijogos | Nenhum obby clássico entre os 478 |

**Correção da versão 5:** eu tinha posto toda a física na classe C. Separando por tipo, o boneco de pano com luta ou poderes paga quase cinco vezes mais por jogador que o playground livre e tem 19% de entrada; sobe para a classe A.

**Correções da versão 3, pela conta de volume:**

- "Jogue X para…" sobe da classe C para a A. Eu tinha escrito que só o líder ganha, mas as cópias faturam de US$ 40 mil a 170 mil por mês, muito dinheiro para um jogo feito em semanas.
- Pescar entra na classe A.
- RPG por turnos e moda descem da A para a B: gasto alto por pessoa, volume pequeno.

**Correção da versão 2:** provador de avatar, tabuleiro e palavras estavam na classe A pela conta de jogadores. Com o dado de faturamento, caíram para a classe C.

---

## 6. Mercado brasileiro: classificação com dinheiro e volume

### Quanto fatura um jogo brasileiro hoje

Estimativa grosseira, supondo que o Brasil seja 4% do gasto mundial (o Roblox não divulga).

| Jogo brasileiro | Posição no ranking de faturamento do Brasil | Estimativa por mês |
|---|---|---|
| GRAU SP | 55ª | cerca de US$ 14 mil |
| ARRANCADA (7 semanas de vida) | 60ª | cerca de US$ 13 mil |
| Omini-X Definitivo | 82ª | cerca de US$ 10 mil |
| Roube um Brasil (5 semanas) | 101ª | cerca de US$ 8 mil |
| Exército Brasileiro RP | 148ª | cerca de US$ 5 mil |
| Brasil Adedonha Duels | 388ª | cerca de US$ 2 mil |

**O teto de um jogo só brasileiro hoje é da ordem de US$ 10 mil a 15 mil por mês.** O dinheiro grande do Brasil vai para jogos globais.

### Classe A no Brasil: pouca oferta, em gênero que fatura aqui

| # | Lacuna | Oferta brasileira | Por que fatura |
|---|---|---|---|
| 1 | **Magnata ou "crie um…" com tema brasileiro** (lanchonete, pastelaria, mercadinho, roça) | 0 a 1 de comércio; 4 magnatas ao todo, somando US$ 4 mil/mês | Magnata é 24% do dinheiro do Brasil (US$ 1,2 milhão/mês). 48 jogos novos pegam US$ 259 mil; só 2 são brasileiros. Roube um Brasil chegou à 101ª posição em 5 semanas. Referências: Warung Madura (Indonésia), Sari-Sari Store (Filipinas) |
| 2 | **Incremental em português** ("+1 …", simulador de anime) | zero | 10% do dinheiro do Brasil (US$ 514 mil/mês), 82% dele em jogos novos (46 jogos). Lá fora está lotado; aqui não há nenhum brasileiro. É o tipo de jogo mais rápido de fazer |
| 3 | **Terror de fuga com lendas brasileiras** | 1 com lendas; 2 de terror ao todo, fora do ranking | Terror de fuga e 1 contra todos somam 12% do dinheiro do Brasil. Dandy's World é o 3º que mais fatura no país; 99 Nights, o 14º; Forsaken, o 16º |
| 4 | Veículos (arrancada, grau) | ocupado: 21 jogos | É onde os brasileiros já faturam, mas o gênero é só 2,2% do dinheiro do país |

A concorrência nos itens 1 e 2 é o jogo estrangeiro, que em geral já chega com a tradução automática do Roblox. A vantagem brasileira é tema e divulgação locais, não o idioma.

### Classe C no Brasil: junta público, fatura pouco

| Lacuna | Situação |
|---|---|
| Duelos de palavras e quiz | Adedonha tem mil jogadores à meia-noite e está na 388ª posição de faturamento |
| Combate de pipas | Zero oferta e referência forte na Índia (126 milhões de visitas), mas é subgênero de festa, com índice de dinheiro 0,1 |
| Reality de confinamento | Idem: público provável em janeiro, dinheiro incerto |

**Correção da versão 2:** eu tinha posto palavras, pipa e reality no topo do Brasil. Eles servem para juntar público e divulgar, não para faturar.

---

## 7. Recomendação revisada

### Frente internacional (é onde está o dinheiro)

**Primeiro jogo: "Crie um…" com personagem que responde por IA, com tema de bicho selvagem.** Mantido; a conta de volume reforça e o estudo da seção 9 aponta o tema.

- É gênero de volume (magnata e roleplay de vida) e é o formato com a melhor taxa de entrada: 4 de 11 jogos novos já faturam entre US$ 30 mil e 190 mil por mês.
- Poucos concorrentes (18). Público de 7 a 14 anos no celular, a maior massa do Roblox.
- A IA é a nossa vantagem: o Roblox oferece geração de texto dentro do jogo, grátis na fase beta. Regra: resposta curta dentro da rodada; conversa livre com memória joga o jogo para 18+.
- Risco: é uma moda de outubro e novembro. Pode esfriar em meses.

**Segundo jogo: outro formato de massa no mesmo motor.** Mudou. Antes era RPG por turnos.

- Pescar e capturar bichos raros, "jogue X para…" ou boneco de pano com luta: o que estiver subindo no radar na semana do lançamento.
- Motivo: no gênero de volume o dinheiro troca de jogo a cada poucos meses. Ganha quem lança em série, com o mesmo motor (coletar, melhorar, renascer, trocar) e tema novo.
- RPG por turnos fica para depois, como aposta de nicho.

### Frente brasileira

- **O que mais fatura no Brasil é jogo global.** O jogo internacional sai em português, com conteúdo brasileiro dentro. Só a parte do Brasil já vale: a 100ª posição do ranking do país rende uns US$ 8 mil por mês; a 50ª, US$ 16 mil; a 11ª, US$ 72 mil.
- **Jogo só brasileiro:** magnata de comércio do dia a dia; depois incremental em português. São os dois gêneros que somam 35% do gasto do país e quase não têm jogo brasileiro. Lá fora o formato de loja está lotado (79 jogos novos, 3 entraram); aqui a aposta é o tema local. A meta realista continua sendo entrar entre os 100 do Brasil, uns US$ 8 mil por mês.
- Terror com lendas, palavras, pipa e reality ficam como opções seguintes.

### Ordem

1. Internacional: "Crie um…" com IA, em inglês e português, com conteúdo brasileiro (4 a 5 semanas).
2. Brasil: magnata de comércio brasileiro, reaproveitando o motor (2 a 3 semanas).
3. Internacional: segundo formato de massa no mesmo motor, escolhido pelo radar (2 a 3 semanas).
4. Brasil: incremental em português ou terror de fuga com lendas.
5. Mais tarde: RPG por turnos.

Rodar o radar toda semana (`radar.py` e `volume.py`) para ver qual formato está subindo antes de escolher o tema seguinte.

---

## 8. No bolso do criador: do dólar bruto ao real líquido

Todos os valores em dólar deste estudo são **brutos**: o que o Roblox paga ao criador no saque. Esta seção leva do bruto ao bolso. Dólar a R$ 5,57 (fechamento de 30/11/2026). Tabelas completas em `radar/RELATORIO_BOLSO.md`.

### O caminho do dinheiro

| Passo | Regra | Quanto pesa |
|---|---|---|
| Jogador gasta US$ 1 | Vira 80 Robux no celular ou 100 no site | |
| Parte do criador | 70% dos Robux gastos no jogo | |
| Saque | US$ 0,0038 por Robux, mínimo de 30.000 Robux (US$ 114) | Bruto de US$ 0,21 a 0,27 por dólar gasto |
| Retenção nos EUA | 30%, só sobre a parte vendida a jogadores dos EUA | 16,5% do bruto num jogo mundial; 1,5% num jogo de público brasileiro |
| Tipalti e câmbio | Taxa fixa por saque, mais 1,9% a 3% para converter em real | 2% a 3% do bruto |
| Imposto no Brasil, pessoa física | Carnê-leão mensal, tabela até 27,5%. O imposto pago nos EUA abate o daqui | EUA + Brasil somam 27% do bruto |
| Imposto no Brasil, empresa no Simples | 3% a 16% da receita. A retenção dos EUA não abate nada | Soma com os 16,5% dos EUA |

**De cada dólar que o jogador gasta, de 15 a 19 centavos chegam ao bolso do criador.**

### Quanto sobra por mês: jogo mundial

Supondo 55% das vendas a jogadores dos EUA (EUA e Canadá são 57% da receita do Roblox em 2026).

| Caso | Bruto | No bolso, pessoa física | No bolso, empresa no Simples |
|---|---|---|---|
| Jogo pequeno | US$ 1.000 | **US$ 806 = R$ 4.490** (81%) | US$ 666 = R$ 3.709 (67%) |
| Jogo médio | US$ 5.000 | **US$ 3.693 = R$ 20.570** (74%) | US$ 3.438 = R$ 19.148 (69%) |
| 478ª posição mundial | US$ 29 mil | **US$ 20.718 = R$ 115 mil** (71%) | US$ 18.249 = R$ 102 mil (62%) |
| Mediana do jogo novo de magnata ou incremental | US$ 55 mil | **US$ 38.741 = R$ 216 mil** (70%) | US$ 33.929 = R$ 189 mil (62%) |
| Mediana de pescar | US$ 62 mil | **US$ 43.647 = R$ 243 mil** (70%) | US$ 37.521 = R$ 209 mil (61%) |
| Mediana de "jogue X para…" | US$ 76 mil | **US$ 53.461 = R$ 298 mil** (70%) | fora do Simples |
| 100ª posição mundial | US$ 140 mil | **US$ 98.322 = R$ 548 mil** (70%) | fora do Simples |
| Mediana de "crie um…" | US$ 177 mil | **US$ 124.257 = R$ 692 mil** (70%) | fora do Simples |
| 20ª posição mundial (meta de top 20) | US$ 700 mil | **US$ 490.855 = R$ 2,73 milhões** (70%) | fora do Simples |

### Quanto sobra por mês: jogo de público brasileiro

Supondo 5% das vendas a jogadores dos EUA.

| Caso | Bruto | No bolso, pessoa física | No bolso, empresa no Simples |
|---|---|---|---|
| 388ª do Brasil (Adedonha) | US$ 2.000 | US$ 1.582 = R$ 8.809 (79%) | **US$ 1.712 = R$ 9.538** (86%) |
| 100ª do Brasil (Roube um Brasil) | US$ 8.000 | US$ 5.761 = R$ 32.091 (72%) | **US$ 6.678 = R$ 37.196** (83%) |
| 60ª do Brasil (ARRANCADA) | US$ 13 mil | US$ 9.244 = R$ 51.492 (71%) | **US$ 10.653 = R$ 59.335** (82%) |
| 55ª do Brasil (GRAU SP) | US$ 14 mil | US$ 9.941 = R$ 55.372 (71%) | **US$ 11.455 = R$ 63.802** (82%) |
| 50ª do Brasil | US$ 16 mil | US$ 11.334 = R$ 63.133 (71%) | **US$ 12.120 = R$ 67.511** (76%) |
| 11ª do Brasil | US$ 72 mil | **US$ 50.346 = R$ 280 mil** (70%) | fora do Simples |

### A conta aberta de um caso

Jogo mundial, US$ 55 mil brutos no mês, pessoa física.

| Passo | Valor |
|---|---|
| Bruto pago pelo Roblox | US$ 55.000 = R$ 306.350 |
| Retenção nos EUA (30% sobre 55%) | − US$ 9.075 = − R$ 50.548 |
| Taxa da Tipalti, câmbio e IOF | − R$ 7.394 |
| Imposto de renda no Brasil pela tabela | R$ 83.171 |
| Abatimento do imposto pago nos EUA | − R$ 50.548 |
| Carnê-leão a pagar | − R$ 32.623 |
| **No bolso** | **US$ 38.741 = R$ 215.785 (70%)** |

### Leitura

- **Regra de bolso: a pessoa física fica com 70% do bruto.** Abaixo de US$ 1.000 por mês fica com 80%, porque até R$ 5.000 por mês o imposto de renda é zero em 2026.
- **Jogo mundial: receber no CPF rende mais que na empresa.** Só a pessoa física abate do imposto brasileiro o que foi retido nos EUA.
- **Jogo de público brasileiro: empresa no Simples rende mais** a partir de uns US$ 1.500 por mês (82% a 86% contra 71% a 79%).
- Empresa no Simples vale até R$ 4,8 milhões por ano de exportação, uns US$ 72 mil por mês. Acima de R$ 50 mil de lucro distribuído por mês, a Receita cobra 10% sobre o total; a regra está em disputa na Justiça para o Simples.
- **O jogo novo dura pouco.** Um jogo na mediana (US$ 55 mil por mês) que fique 3 meses no ranking dá US$ 165 mil brutos, cerca de US$ 116 mil = R$ 647 mil no bolso. É ilustração, não previsão.

### O que a conta não tira

- Custos do criador: Roblox Plus (US$ 4,99 por mês) ou a taxa de 1.000 Robux por jogo, assinatura de IA, anúncio se fizer, contador da pessoa física.
- Divisão com sócio ou equipe.
- INSS de autônomo, se o contador entender que é devido.

### Limites desta conta

- O bruto é a minha estimativa pela posição no ranking e pode errar em 50% para mais ou para menos. O erro passa inteiro para o bolso.
- A parte dos EUA é calculada pelo Roblox jogo a jogo; usei 55% e 5%.
- A taxa fixa da Tipalti (usei US$ 5 por saque) aparece no portal na hora de escolher a forma de pagamento.
- O dólar muda todo dia; o carnê-leão usa a cotação de compra do Banco Central da primeira quinzena do mês anterior.
- É conta feita com as regras publicadas, não parecer contábil. Antes do primeiro saque grande, confirmar com contador o enquadramento (CPF ou empresa) e o abatimento do imposto dos EUA.

---

## 9. Três nichos de perto: sobrevivência animal, defesa de torre e física com boneco de pano

Pergunta: esses três são os que mais pagam? **Dois sim, um não.** Sobrevivência animal e defesa de torre são os que mais pagam por jogador. Física com boneco de pano é o que menos paga por jogador, mas é onde mais jogo novo está entrando agora. Tabelas completas, com todos os jogos, em `radar/RELATORIO_3_NICHOS.md`.

Aqui o nicho é o subgênero oficial mais os jogos cujo nome bate com o tema. Para cada jogo do ranking li, pela API pública, os passes e produtos à venda com preço e a idade indicada.

### Comparação

| | Sobrevivência animal | Defesa de torre | Física e boneco de pano | Magnata (referência) |
|---|---|---|---|---|
| Jogos ativos | 69 | 70 | 279 | 810 |
| Jogos no ranking de faturamento | 12 | 15 | 17 | 62 |
| Volume bruto por mês | US$ 2,1 mi | US$ 6,6 mi | US$ 1,8 mi | US$ 13,8 mi |
| **Cada 1.000 jogadores valem** | **US$ 28 mil** | **US$ 23 mil** | **US$ 5 mil** | US$ 10 mil |
| Por jogo ativo, sem o líder | US$ 22 mil | US$ 61 mil | US$ 5 mil | US$ 8 mil |
| Jogos novos ativos (até 120 dias) | 13 | 21 | 197 | 479 |
| **Novos que entraram no ranking** | **3 (23%)** | 2 (10%) | 15 (8%) | 42 (9%) |
| Mediana bruta de quem entrou | US$ 109 mil | US$ 311 mil | US$ 54 mil | US$ 55 mil |
| Mediana no bolso de quem entrou | US$ 77 mil = R$ 428 mil | US$ 218 mil = R$ 1,22 mi | US$ 38 mil = R$ 211 mil | US$ 39 mil = R$ 215 mil |
| Dinheiro do nicho em jogo novo | 38% | 6% | 96% | 33% |
| Dinheiro em jogos com 2+ anos | 61% | 71% | 4% | 2% |
| Jogos do ranking com mais de 5 anos | 6 | 2 | 1 | 3 |
| Aparelho em que fatura acima da média | console (2,0) | computador (1,8) | console (1,3) e celular (1,1) | celular (1,2) |
| Brasil (1 = média do mundo) | 1,0 | 0,6 | 0,7 | 1,5 |
| Jogadores por servidor | 55 | 30 | 6 | 6 |
| Produtos à venda por jogo | 40 | 138 | 32 | 132 |
| Preço mediano do produto | 197 Robux | 500 Robux | 99 Robux | 212 Robux |
| Jogos com item de 5.000+ Robux | 33% | 87% | 29% | 59% |
| Aprovação do público | 87% | 94% | 89% (81% no nicho todo) | 95% |
| Idade indicada | leve 8, mínima 4 | mínima 14, leve 1 | leve 11, moderada 4, mínima 2 | mínima 17, leve 5 |

As medianas de quem entrou saem de 3, 2 e 15 jogos. As duas primeiras são amostra pequena.

### Sobrevivência animal

| Posição | Jogo | Jogadores | Idade | Bruto por mês | No bolso | US$ por 1.000 jogadores |
|---|---|---|---|---|---|---|
| 22ª | FERAL | 11.897 | 43 dias | US$ 636 mil | US$ 446 mil = R$ 2,49 mi | US$ 53 mil |
| 28ª | Creatures of Sonaria | 18.419 | 6 anos | US$ 500 mil | US$ 351 mil = R$ 1,95 mi | US$ 27 mil |
| 42ª | Prior Extinction | 2.108 | 5 anos | US$ 333 mil | US$ 234 mil = R$ 1,30 mi | US$ 158 mil |
| 124ª | Dinosaur Simulator | 774 | 11 anos | US$ 113 mil | US$ 79 mil = R$ 442 mil | US$ 146 mil |
| 128ª | Raise an Ant Colony | 4.073 | 43 dias | US$ 109 mil | US$ 77 mil = R$ 428 mil | US$ 27 mil |
| 250ª | Cambria - Creature Survival | 2.511 | 31 dias | US$ 56 mil | US$ 39 mil = R$ 220 mil | US$ 22 mil |

- **Público pequeno e fiel, que paga muito.** Prior Extinction fatura com 2 mil jogadores o que um magnata precisa de 30 mil para faturar. Metade dos jogos do ranking tem mais de 5 anos.
- **Console pesa:** FERAL é o 10º do ranking de console e Prior Extinction, o 8º.
- **O que vendem:** espécies e peles de bicho (FERAL: nada acima de 799 Robux) e moeda do jogo. Os antigos têm pacotes de até 99.999 Robux para colecionador.
- **Porta:** 3 dos 13 jogos novos entraram, a melhor taxa dos três nichos.
- **Dificuldade alta:** servidor com 55 jogadores, mapa grande, bichos de quatro patas com animação. É o mais pesado dos três para um criador solo.

### Defesa de torre

| Posição | Jogo | Jogadores | Idade | Bruto por mês | No bolso |
|---|---|---|---|---|---|
| 6ª | Anime Adventures | 60.391 | 5 anos | US$ 2,33 mi | US$ 1,64 mi = R$ 9,11 mi |
| 10ª | Anime Crusaders X | 108.917 | 1,5 ano | US$ 1,40 mi | US$ 982 mil = R$ 5,47 mi |
| 15ª | Toilet Tower Defense | 38.915 | 3,5 anos | US$ 933 mil | US$ 654 mil = R$ 3,65 mi |
| 17ª | Tower Defense Simulator | 13.918 | 7,5 anos | US$ 824 mil | US$ 577 mil = R$ 3,22 mi |
| 45ª | Cameraman Tower Defense | 11.846 | 97 dias | US$ 311 mil | US$ 218 mil = R$ 1,22 mi |
| 227ª | Dragon Tower Defense | 1.350 | 43 dias | US$ 62 mil | US$ 43 mil = R$ 242 mil |

- **É o que mais sobra por jogo (US$ 61 mil sem o líder), e o mais fechado:** 71% do dinheiro está em jogos com mais de 2 anos e só 2 dos 21 novos entraram.
- **Quem fatura são os de anime, de meme e os clássicos.** Os outros 46 jogos de defesa de torre juntos fazem US$ 129 mil por mês.
- **Vive de sorteio e de baleia:** mediana de 138 produtos à venda por jogo, 87% têm item de 5.000 Robux ou mais (uns US$ 50), e o mais vendido é "reroll" de atributo e invocação de unidade. Todos os 15 vendem sorte.
- **Fraco no Brasil (0,6) e forte no computador (1,8).** Duas explicações possíveis: o Brasil joga mais no celular, e a lei brasileira proíbe sorteio pago para menores.
- **Dificuldade alta:** dezenas de unidades com modelo e animação, balanceamento e atualização toda semana.

### Física e boneco de pano

| Tipo | Jogos ativos | Jogadores | No ranking | Volume por mês | US$ por 1.000 jogadores | Novos ativos | Novos que entraram |
|---|---|---|---|---|---|---|---|
| **Boneco de pano com luta, poderes ou progressão** | 24 | 45 mil | 5 | US$ 615 mil | **US$ 14 mil** | 21 | **4 (19%)** |
| Batida de carro e avião | 34 | 60 mil | 3 | US$ 585 mil | US$ 10 mil | 18 | 3 (17%) |
| Boneco de pano livre (playground, experimento) | 136 | 205 mil | 8 | US$ 536 mil | US$ 3 mil | 114 | 8 (7%) |
| Outros de física | 85 | 81 mil | 1 | US$ 46 mil | US$ 1 mil | 44 | 0 |

| Posição | Jogo | Jogadores | Idade | Bruto por mês | No bolso | US$ por 1.000 jogadores |
|---|---|---|---|---|---|---|
| 29ª | BloxNG (batida de carro) | 24.605 | 49 dias | US$ 483 mil | US$ 339 mil = R$ 1,89 mi | US$ 20 mil |
| 49ª | Mechs vs Kaiju's Ragdoll | 6.943 | 25 dias | US$ 286 mil | US$ 200 mil = R$ 1,12 mi | US$ 41 mil |
| 64ª | Hyper Realistic Ragdoll | 71.823 | 33 dias | US$ 219 mil | US$ 154 mil = R$ 855 mil | US$ 3 mil |
| 93ª | Realistic Ragdoll MMA | 7.680 | 26 dias | US$ 151 mil | US$ 106 mil = R$ 589 mil | US$ 20 mil |
| 150ª | Defeat Ragdolls for Powers | 5.012 | 22 dias | US$ 93 mil | US$ 66 mil = R$ 365 mil | US$ 19 mil |
| 346ª | Crash Engine | 19.349 | 14 dias | US$ 40 mil | US$ 29 mil = R$ 159 mil | US$ 2 mil |

- **O jogador mais barato dos três:** US$ 5 mil por 1.000, metade do magnata. Os US$ 220 mil da tabela anterior são de um jogo só, com 72 mil jogadores.
- **É uma onda de outubro e novembro.** Dos 17 jogos do ranking, 15 têm menos de 65 dias. 96% do dinheiro do nicho está em jogo novo.
- **O tipo de jogo muda tudo.** Boneco de pano com luta ou poderes rende US$ 14 mil por 1.000 jogadores; o playground livre, US$ 3 mil. Mesmo boneco, quase cinco vezes mais dinheiro por jogador.
- **Já está lotando:** 197 jogos novos em 120 dias, 114 deles playground livre. Há jogos com 6 mil a 11 mil jogadores fora do ranking.
- **Sangue corta público.** 4 dos 17 têm idade indicada "moderada". Conta infantil (5 a 8 anos) e quem não fez a checagem de idade só abrem jogos "mínima" e "leve".
- **É o mais fácil de fazer dos três:** servidor de 6 jogadores, 32 produtos, itens baratos.

### Cruzamento com o primeiro projeto

- Procurei jogos do formato "crie um…" com tema dos três nichos. **Só um está no ranking: Raise an Ant Colony**, com 43 dias, na 128ª posição (US$ 109 mil brutos, US$ 77 mil no bolso), com só 5 passes e 22 produtos.
- Não achei "crie um…" de lobo, dinossauro, dragão ou felino com 300+ jogadores.
- **Leitura:** o formato com a melhor taxa de entrada ("crie um…") e o público que mais paga por jogador (bicho selvagem, forte no console) quase não foram combinados. É um caso só; indica direção, não prova.

### O que muda

- **Primeiro projeto:** continua "crie um…" com personagem que responde por IA. O tema passa a ser bicho selvagem (matilha, dinossauro ou colônia). Fica com a facilidade do magnata e mira o público de sobrevivência animal.
- **Candidato a segundo projeto:** boneco de pano com luta ou poderes, sem sangue (idade "leve"). É rápido de fazer e está com a porta aberta, mas a onda tem poucas semanas e pode fechar antes do lançamento.
- **Defesa de torre e sobrevivência animal completa** ficam para quando houver equipe ou um motor pronto. Pagam bem porque são difíceis.

---

## 10. Campeões de cada mundo

Dois mercados, duas perguntas: quem paga mais e onde está a lacuna. Bruto por mês pela posição no ranking oficial; no bolso é pessoa física com dólar a R$ 5,57 (no Brasil, empresa no Simples quando rende mais). Tabelas completas em `radar/RELATORIO_CAMPEOES.md`.

### Mundo: quem paga mais

| # | Por jogador (cada 1.000 valem) | Por jogo, sem o líder |
|---|---|---|
| 1 | Tiro: US$ 61 mil, mas 89% é de um jogo só | **Defesa de torre: US$ 61 mil** (no bolso US$ 43 mil = R$ 240 mil) |
| 2 | **Sobrevivência animal: US$ 28 mil** | RPG de ação (anime): US$ 39 mil (no bolso US$ 28 mil = R$ 155 mil) |
| 3 | Defesa de torre: US$ 23 mil | **Sobrevivência animal: US$ 22 mil** (no bolso US$ 16 mil = R$ 87 mil) |
| 4 | RPG de ação (anime): US$ 19 mil | Luta: US$ 15 mil |
| 5 | Terror de fuga e moda: US$ 17 mil, quase tudo do líder | Boneco de pano com luta: US$ 14 mil |

### Mundo: onde está a lacuna

De cada nicho, quantos jogos novos já entraram no ranking de faturamento e quanto leva quem entrou.

| # | Nicho ou formato | Jogos ativos | Novos que entraram | Mediana bruta | No bolso |
|---|---|---|---|---|---|
| 1 | **"Crie um…"** | 18 | 4 de 11 (36%) | US$ 177 mil | US$ 124 mil = R$ 693 mil |
| 2 | **Sobrevivência animal** | 69 | 3 de 13 (23%) | US$ 109 mil | US$ 77 mil = R$ 428 mil |
| 3 | Boneco de pano com luta ou poderes | 24 | 4 de 21 (19%) | US$ 151 mil | US$ 106 mil = R$ 589 mil |
| 4 | RPG de ação (anime) | 115 | 4 de 21 (19%) | US$ 69 mil | US$ 49 mil = R$ 272 mil |
| 5 | Pescar | 60 | 6 de 33 (18%) | US$ 62 mil | US$ 44 mil = R$ 245 mil |
| 6 | Batida de carro e avião | 34 | 3 de 18 (17%) | US$ 62 mil | US$ 44 mil = R$ 243 mil |
| 7 | "Jogue X para…" | 57 | 8 de 52 (15%) | US$ 76 mil | US$ 53 mil = R$ 297 mil |

"Sobreviver X noites" aparece com 2 de 10, amostra pequena demais para entrar no pódio. Referência dos gêneros de massa: magnata e incremental têm 9%.

**Campeão do mundo: sobrevivência animal.** É o único nicho no pódio das três listas. O mais fácil de construir entre os de porta aberta é o "crie um…". Por isso o primeiro projeto junta os dois.

### Brasil: onde está o dinheiro

| # | Subgênero | Volume por mês no Brasil | Fatia do gasto do país | Por jogo do ranking, sem o líder |
|---|---|---|---|---|
| 1 | **Magnata** | US$ 1,20 mi | 24% | US$ 6 mil (no bolso R$ 27 mil) |
| 2 | RPG de ação (anime) | US$ 884 mil | 18% | US$ 17 mil (no bolso R$ 71 mil) |
| 3 | Incremental | US$ 514 mil | 10% | US$ 6 mil (no bolso R$ 26 mil) |
| 4 | Luta | US$ 386 mil | 8% | US$ 6 mil |
| 5 | Terror de fuga | US$ 340 mil | 7% | US$ 8 mil |

### Brasil: onde está a lacuna

Dinheiro que os jogos novos pegam no Brasil e quanto dele fica com jogo brasileiro.

| # | Nicho ou formato | Jogos novos pegam por mês | Novos no ranking do Brasil | Jogos brasileiros ativos | Dinheiro dos brasileiros |
|---|---|---|---|---|---|
| 1 | **Incremental** | US$ 420 mil | 46 | 0 | zero |
| 2 | Anime (qualquer formato) | US$ 296 mil | 15 | 0 | zero |
| 3 | **Magnata** | US$ 259 mil | 48 | 4 | US$ 4 mil |
| 4 | "Jogue X para…" | US$ 100 mil | 8 | 0 | zero |
| 5 | "Roube um…" | US$ 98 mil | 17 | 5 | US$ 12 mil |
| 6 | Luta | US$ 78 mil | 16 | 0 | zero |
| 7 | Veículos | US$ 45 mil | 11 | 21 | US$ 36 mil |

**Campeão do Brasil: incremental de anime em português.** É onde mais dinheiro novo entra e não há um jogo brasileiro. Magnata vem logo atrás.

**Tamanho real da frente brasileira:** a mediana de um jogo novo no ranking do Brasil leva de US$ 3 mil a 5 mil brutos por mês só do Brasil, de R$ 13 mil a 23 mil no bolso. O dinheiro grande continua sendo o jogo mundial.

---

## 11. Sobre a meta de top 20 do mundo

- Top 20 em jogadores hoje pede uns 45 mil simultâneos. Top 20 em faturamento pede a 20ª posição do ranking, algo como US$ 700 mil por mês.
- Jogos novos chegaram lá em 2026: FERAL entrou em 22º de faturamento em seis semanas; Throw Food For Animals, em 7º em dez semanas.
- Os dois jogos de 2026 que estão no top 10 de faturamento são de massa: Steal An Egg (2º, criado em julho) e Throw Food For Animals (7º, criado em setembro).
- São exceções. A maioria dos jogos novos nem entra nos 478.

---

## 12. Limites

- O dólar por posição é estimativa minha a partir de totais oficiais; pode errar para mais ou para menos em 50%. A ordem das posições é do Roblox.
- A calibração usa pagamento por criador, e um criador pode ter vários jogos. Por jogo, o valor tende a ser um pouco menor.
- A fatia do Brasil no gasto mundial (4%) é suposição.
- Idade por nicho é leitura minha; o Roblox só mostra a idade dos jogadores ao dono do jogo.
- O ranking de faturamento pode não contar comissão de itens de avatar nem anúncios.
- É uma foto de um horário só; os números brasileiros de jogadores estão abaixo do pico.
- A taxa de entrada conta só jogos com 50+ jogadores que o radar encontrou. Os que morreram no lançamento não aparecem.
- Abaixo da 478ª posição (US$ 29 mil por mês) não enxergo faturamento.
- Os formatos são separados pelo nome do jogo; há mistura entre eles.
- Quanto tempo um jogo fica no ranking é inferido de uma foto só.

---

## 13. Como repetir

```
cd roblox/radar
python3 radar.py coletar     # uns 25 minutos
python3 radar.py analisar    # RELATORIO_RADAR.md
python3 dinheiro.py          # RELATORIO_DINHEIRO.md (ranking de faturamento)
python3 volume.py            # RELATORIO_VOLUME.md (volume total, jogos novos, formatos de massa)
python3 bolso.py             # RELATORIO_BOLSO.md (do bruto ao bolso, em dólar e em real)
python3 bolso.py 5000        # a conta de um valor bruto qualquer, em dólar por mês
python3 nichos.py coletar    # RELATORIO_3_NICHOS.md (lê passes, produtos e idade indicada; uns 5 minutos)
python3 campeoes.py          # RELATORIO_CAMPEOES.md (quem paga mais e onde está a lacuna, mundo e Brasil)
python3 pagamentos.py        # RELATORIO_PAGAMENTOS.md (rotas de recebimento, Robux até o bolso, metas de jogadores)
python3 benchmark_local.py   # referência de outros países
```

---

## 14. Fontes

- Dados de jogos e rankings: APIs públicas do Roblox (apis.roblox.com/explore-api, apis.roblox.com/search-api, games.roblox.com), 01/12/2026.
- Idade dos usuários: https://about.roblox.com/newsroom/2026/02/moving-beyond-self-reported-age
- Maiores de 18 no 3º trimestre e gasto por pagante: https://www.ggrecon.com/articles/roblox-daily-players-fall-q3-2026/ e https://ts2.tech/en/roblox-nyserblx-shares-recover-while-6-bookings-decline-per-payer-challenges-strategy-shift/
- Limite de gasto dos pais: https://en.help.roblox.com/hc/en-us/articles/30428367965460-What-happens-as-my-child-or-teen-gets-older-on-Roblox
- Contas por idade: https://about.roblox.com/newsroom/2026/06/age-based-roblox-kids-and-select-accounts-now-globally-available
- Top 10 criadores e mediana: https://www.techspot.com/news/113855-roblox-top-creators-making-65-million-year-while.html
- Geração de texto por IA dentro do jogo: https://devforum.roblox.com/t/text-generation-api-beta-expanding-access/3952348
- Divisão de receita: https://create.roblox.com/docs/monetize
- Creator Rewards: https://create.roblox.com/docs/creator-rewards
- Imposto no saque (royalty, retenção só sobre vendas a jogadores dos EUA): https://create.roblox.com/docs/production/monetization/tax-information
- Taxas da Tipalti: https://create.roblox.com/docs/production/monetization/devex-portal
- Receita do Roblox por região (EUA e Canadá 57% em 2026): https://www.sec.gov/Archives/edgar/data/1315098/000162828026051082/rblx-20260630.htm
- Carnê-leão de royalty do exterior e abatimento do imposto dos EUA: https://mistrelloassessoria.com.br/insights/royalties-do-exterior-no-cpf-1042-s-e-carne-leao/ (Ato Declaratório SRF 28/2000)
- Redutor do imposto mensal em 2026 (Lei 15.270/2025): https://rjcassessoria.com.br/imposto-de-renda/ir-zerado-ate-r-5-mil-como-a-reducao-e-calculada-no-salario-no-13o-e-no-carne-leao/
- Simples Nacional, fator R e tabelas: https://www.barbieriadvogados.com/fator-r-no-simples-nacional-como-reduzir-a-tributacao-de-15-5-para-6/
- Lucros acima de R$ 50 mil por mês no Simples: https://www.barbieriadvogados.com/simples-nacional-tributacao-dividendos/
- IOF no câmbio em 2026: https://www.barbieriadvogados.com/iof/
- Passes, produtos e idade indicada de cada jogo: apis.roblox.com (game-passes, developer-products, experience-guidelines-api), 01/12/2026.
- Idade indicada e contas infantis: https://en.help.roblox.com/hc/en-us/articles/8862768451604-Content-Maturity-Ratings e https://about.roblox.com/newsroom/2026/04/introducing-roblox-kids-and-select-accounts
- Dólar de 30/11/2026: https://www.infomoney.com.br/mercados/dolar-hoje-abertura-fechamento-comercial-turismo-30112026/
- Dados do Brasil: https://www.bloomberglinea.com.br/tech/por-que-o-brasil-se-tornou-a-prioridade-global-da-roblox-depois-dos-estados-unidos/
