# Lacunas do Roblox: demanda, oferta, idade e dinheiro

Versão 2, de 01/12/2026. Medição das 03h04 UTC (22h em Nova York, meia-noite em Brasília). Fonte: API pública do próprio Roblox. Dados brutos e programas em `roblox/radar/`.

---

## 1. Como medi

- **Demanda e oferta:** rankings oficiais e 613 buscas. Resultado: 18.476 jogos, somando 9,2 milhões de jogadores simultâneos. Para cada nicho: quantos jogos têm 50+ jogadores (oferta), quantos jogadores há (demanda) e quantos jogos criados nos últimos 120 dias passaram de 500 jogadores (porta aberta).
- **Dinheiro:** o Roblox publica o ranking dos jogos que mais faturam, com 478 posições, separado por país e por aparelho. Peguei o do mundo, o dos EUA, o do Brasil e os de celular, computador e console.
- **Dólar por posição:** estimativa minha. Pagamento mensal ≈ US$ 14 milhões ÷ posição no ranking. Calibrei nos números oficiais: os 10 maiores criadores receberam em média US$ 65,7 milhões no ano, e os 1.000 maiores ficam com cerca de 85% de US$ 1,7 bilhão. É ordem de grandeza, não extrato. A 478ª posição dá uns US$ 29 mil por mês.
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

## 4. Mercado internacional: classificação com dinheiro e idade

A coluna de dinheiro é a estimativa pela posição no ranking oficial.

### Classe A: pouca oferta, jogo novo já faturando, dá para fazer com IA

| # | Nicho | Jogos ativos | Idade | Prova de dinheiro |
|---|---|---|---|---|
| 1 | **"Crie um…" com personagem que responde** (bebê, bicho, colônia) | 18 | 7 a 14, celular | 4 jogos criados em outubro e novembro já estão entre os 478: Raise a Baby (74º, cerca de US$ 190 mil/mês, criador solo), Raise A Catboy (79º, US$ 180 mil), Raise an Ant Colony (128º, US$ 110 mil) |
| 2 | **RPG por turnos e cartas de estratégia** | 17 | 13 a 24, computador | Fallen Lineage, com 6 semanas e só 1,6 mil jogadores, está em 176º (US$ 80 mil/mês). Loomian Legacy em 116º |
| 3 | **Moda com julgamento** | 49 | meninas de 9 a 17 | Dress To Impress em 11º (US$ 1,3 milhão/mês). Evermore High, criado em setembro, em 162º (US$ 86 mil) |

### Classe B: o melhor dinheiro por jogador, mas difícil de construir

| # | Nicho | Jogos ativos | Idade | Prova de dinheiro |
|---|---|---|---|---|
| 4 | Sobrevivência animal | 17 | 9 a 16 | FERAL, criado em 19/10, já é o 22º (US$ 640 mil/mês). Prior Extinction fatura US$ 330 mil com 2 mil jogadores |
| 5 | Defesa de torre | 69 | 12 a 20 | 15 jogos no ranking, somando US$ 6,6 milhões/mês. Cameraman TD, com 3 meses, em 45º (US$ 310 mil) |
| 6 | Tiro | 138 | 15 a 24+ | O público que mais gasta. RIVALS é o 1º do mundo. Não é pouca oferta e exige rede e antitrapaça |
| 7 | Esporte de simulação | 15 no vôlei | 12 a 20 | Volleyball Legends em 26º (US$ 540 mil). A versão "com truque" rende pouco: Volley Bomb tem 12 mil jogadores e está em 450º |

### Classe C: tem público, quase não tem dinheiro

| Nicho | O que o ranking mostra |
|---|---|
| Provador e compras de avatar | Nenhum jogo entre os 478, nem o de 61 mil jogadores. O ranking pode não contar a comissão de itens, então fica em dúvida |
| Tabuleiro e cartas clássicos | Nenhum jogo entre os 478 |
| Palavras e quiz | Nenhum jogo entre os 478 |
| Física e boneco de pano | Hyper Realistic Ragdoll tem 68 mil jogadores e está em 64º (US$ 220 mil). Os outros, bem abaixo |
| Anomalia e turno da noite | Find The Anomaly tem 13 mil jogadores e está em 366º (US$ 38 mil) |
| "Jogue X para os animais" | Só o líder ganha: Throw Food em 7º (US$ 2 milhões); as cópias, entre US$ 40 mil e 170 mil |
| Obby, minijogos | Nenhum obby clássico entre os 478 |

**Correção em relação à versão anterior:** provador de avatar, tabuleiro e palavras estavam na classe A pela conta de jogadores. Com o dado de faturamento, caem para a classe C.

---

## 5. Mercado brasileiro: classificação com dinheiro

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
| 1 | **Magnata ou "crie um…" com tema brasileiro** (lanchonete, pastelaria, mercadinho, roça) | 0 a 1 | Magnata é 24% do dinheiro do Brasil. Roube um Brasil chegou à 101ª posição em 5 semanas. Referências: Warung Madura (Indonésia), Sari-Sari Store (Filipinas) |
| 2 | **Terror de fuga com lendas brasileiras** | 1 | Terror e sobrevivência somam 12% do dinheiro do Brasil. Dandy's World é o 3º que mais fatura no país; 99 Nights, o 14º; Forsaken, o 16º |
| 3 | Veículos (arrancada, grau) | ocupado | É onde os brasileiros já faturam; ARRANCADA mostra que jogo novo entra |

### Classe C no Brasil: junta público, fatura pouco

| Lacuna | Situação |
|---|---|
| Duelos de palavras e quiz | Adedonha tem mil jogadores à meia-noite e está na 388ª posição de faturamento |
| Combate de pipas | Zero oferta e referência forte na Índia (126 milhões de visitas), mas é subgênero de festa, com índice de dinheiro 0,1 |
| Reality de confinamento | Idem: público provável em janeiro, dinheiro incerto |

**Correção em relação à versão anterior:** eu tinha posto palavras, pipa e reality no topo do Brasil. Eles servem para juntar público e divulgar, não para faturar.

---

## 6. Recomendação revisada

### Frente internacional (é onde está o dinheiro)

**Primeiro jogo: "Crie um…" com personagem que responde por IA.**

- Poucos concorrentes (18), sete jogos novos pegaram, quatro já faturam entre US$ 30 mil e 190 mil por mês com menos de dois meses de vida.
- Público de 7 a 14 anos no celular: é a maior massa do Roblox e o gênero (magnata) que mais fatura no Brasil também.
- A IA é a nossa vantagem: o Roblox oferece geração de texto dentro do jogo, grátis na fase beta. Regra: resposta curta dentro da rodada; conversa livre com memória joga o jogo para 18+.
- Risco: é uma moda de outubro e novembro. Pode esfriar em meses.

**Segundo jogo: RPG por turnos.** Público mais velho, que gasta mais por pessoa; pouco concorrente; sem cenário 3D pesado nem rede em tempo real.

### Frente brasileira

- **O que mais fatura no Brasil é jogo global.** Então o primeiro passo é o jogo internacional já sair em português, com conteúdo brasileiro dentro (personagens, comidas, lugares).
- **Jogo só brasileiro:** magnata de comércio do dia a dia ou terror de fuga com lendas. Meta realista: entrar entre os 100 que mais faturam no Brasil, o que hoje vale uns US$ 8 mil por mês.
- Palavras, pipa e reality ficam como opção para juntar público, se sobrar tempo.

### Ordem

1. Internacional: "Crie um…" com IA, em inglês e português, com conteúdo brasileiro (4 a 5 semanas).
2. Brasil: magnata de comércio brasileiro, reaproveitando o motor (2 a 3 semanas).
3. Internacional: RPG por turnos.
4. Brasil: terror de fuga com lendas.

---

## 7. Sobre a meta de top 20 do mundo

- Top 20 em jogadores hoje pede uns 45 mil simultâneos. Top 20 em faturamento pede a 20ª posição do ranking, algo como US$ 700 mil por mês.
- Jogos novos chegaram lá em 2026: FERAL entrou em 22º de faturamento em seis semanas; Throw Food For Animals, em 7º em dez semanas.
- São exceções. A maioria dos jogos novos nem entra nos 478.

---

## 8. Limites

- O dólar por posição é estimativa minha a partir de totais oficiais; pode errar para mais ou para menos em 50%. A ordem das posições é do Roblox.
- A calibração usa pagamento por criador, e um criador pode ter vários jogos. Por jogo, o valor tende a ser um pouco menor.
- A fatia do Brasil no gasto mundial (4%) é suposição.
- Idade por nicho é leitura minha; o Roblox só mostra a idade dos jogadores ao dono do jogo.
- O ranking de faturamento pode não contar comissão de itens de avatar nem anúncios.
- É uma foto de um horário só; os números brasileiros de jogadores estão abaixo do pico.

---

## 9. Como repetir

```
cd roblox/radar
python3 radar.py coletar     # uns 25 minutos
python3 radar.py analisar    # RELATORIO_RADAR.md
python3 dinheiro.py          # RELATORIO_DINHEIRO.md (ranking de faturamento)
python3 benchmark_local.py   # referência de outros países
```

---

## 10. Fontes

- Dados de jogos e rankings: APIs públicas do Roblox (apis.roblox.com/explore-api, apis.roblox.com/search-api, games.roblox.com), 01/12/2026.
- Idade dos usuários: https://about.roblox.com/newsroom/2026/02/moving-beyond-self-reported-age
- Maiores de 18 no 3º trimestre e gasto por pagante: https://www.ggrecon.com/articles/roblox-daily-players-fall-q3-2026/ e https://ts2.tech/en/roblox-nyserblx-shares-recover-while-6-bookings-decline-per-payer-challenges-strategy-shift/
- Limite de gasto dos pais: https://en.help.roblox.com/hc/en-us/articles/30428367965460-What-happens-as-my-child-or-teen-gets-older-on-Roblox
- Contas por idade: https://about.roblox.com/newsroom/2026/06/age-based-roblox-kids-and-select-accounts-now-globally-available
- Top 10 criadores e mediana: https://www.techspot.com/news/113855-roblox-top-creators-making-65-million-year-while.html
- Geração de texto por IA dentro do jogo: https://devforum.roblox.com/t/text-generation-api-beta-expanding-access/3952348
- Divisão de receita: https://create.roblox.com/docs/monetize
- Dados do Brasil: https://www.bloomberglinea.com.br/tech/por-que-o-brasil-se-tornou-a-prioridade-global-da-roblox-depois-dos-estados-unidos/
