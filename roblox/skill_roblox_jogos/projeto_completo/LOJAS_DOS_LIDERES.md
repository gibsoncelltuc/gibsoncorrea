# O que os 30 jogos que mais faturam vendem nas lojas

De 03/12/2026. Li pela API pública do Roblox os **3.861 itens à venda** (passes e produtos) dos 30 primeiros do ranking de faturamento e separei por tipo pelo nome do item. Dados em `radar/dados/lojas_top30.json`.

**Limite:** o Roblox não publica quanto cada item vende. A tabela mostra o que os líderes **oferecem**, não o que mais vende. Se quase todos oferecem o mesmo tipo de item, é sinal de que ele funciona. A separação por nome erra em alguns itens (um "Lucky Bundle" conta como combo e como sorte).

| Tipo de item | Quantos dos 30 vendem | Itens | Preço mediano (Robux) | Exemplos reais | Nos nossos jogos |
|---|---|---|---|---|---|
| **Pacote ou combo** (bundle, oferta, desconto) | **29** | 655 | 777 | Energy Bundle (975), Standard Weapons Bundle (999) | Oferta de entrada e pacotes de 3 min a 3 dias de renda |
| **Presente para outro jogador** | **23** | 507 | 449 | GIFT Classic Bundle (1.149), GIFT Medkit Bundle (249) | **Feito agora:** escolher o amigo na loja e dar o presente |
| Sorteio (ovo, giro, invocação, reroll) | 23 | 595 | 399 | Lucky Bundle (1.111), Trait Reroll | **Não copiamos:** proibido para menores no Brasil |
| **Dobro ou multiplicador** (x2 dinheiro, sorte, velocidade) | 22 | 270 | 249 | X2 MONEY (299), Speed Pack II (249) | Renda em dobro para sempre e **turbo x2 por 10 min (feito agora)** |
| Visual (skin, aura, emote, efeito) | 20 | 142 | 289 | Daily Skin A Legendary (599) | Loja de visual com provador |
| Item de evento ou temporada | 20 | 403 | 499 | +1 Season Pass Level (99), +10 níveis (799) | Item do dia; passe de temporada fica para depois do lançamento |
| **Pular espera, terminar na hora, reviver** | 20 | 177 | **99** | Instant Hatch (9 a 39) | Turbo (o "pular" do motor) |
| Arma, unidade, veículo forte | 18 | 162 | 300 | Exogun Bundle (649) | Poder no Flop Fighters, velocidade no Roubo Selvagem |
| Mais espaço (slots, inventário) | 18 | 60 | 149 | +1 Pet Pen Slot (295), +1 Fruit Storage (400) | A fazer no Roubo Selvagem (mais ovos na base) |
| Moeda do jogo | 16 | 158 | 470 | 24k Money (49), 4m Money (499) | Pacotes de renda (sempre acompanham o progresso) |
| **VIP** | 15 | 34 | 399 | VIP (299 a 799) | VIP: +50% e nome dourado |
| **Boost para o servidor todo** | 10 | 39 | 39 a 159 | Server Luck 2x (19) a 16x (159) | **Feito agora:** x2 para todo mundo por 10 min, com aviso na tela com o nome de quem pagou |
| Automático (auto farm, auto vender) | 3 | 5 | 127 | Auto Farm (175), Auto Sell (79) | Ação automática |

## O que copiamos e como

1. **Escada de preço completa:** do mais barato (3 minutos de renda) ao mais caro (3 dias).
2. **Oferta de entrada:** aparece sozinha 90 segundos depois que o jogador entra; dá 2 horas de renda e 25 minutos de turbo. Os líderes fazem isso com o "starter pack".
3. **Presente:** a loja lista quem está no servidor; o jogador escolhe e compra para o amigo. Os dois veem o aviso. Se o amigo sair antes, o presente fica com quem comprou.
4. **Turbo x2 de 10 minutos:** barato, para compra por impulso, como o "Instant Hatch" dos líderes.
5. **Boost do servidor:** quem compra vira o herói do servidor (todo mundo vê o nome). Os líderes vendem "Server Luck".
6. **VIP e dobro para sempre:** já existiam.

## Onde está

| Jogos | Loja |
|---|---|
| Os 4 do motor (Raise an Alpha, Catch the Kraken, +1 Aura Lendária, Rei do Bairro) | `motor/src/client/Loja.client.luau`; ids em `Produtos` e `Passes` no arquivo de cada jogo |
| Flop Fighters, Roubo Selvagem, Pequenas Lendas | `Loja.server.luau` e `Loja.client.luau`; ids no topo do `Loja.server.luau` |
| Cub to King e Noites das Lendas | Só a loja de visual. Esses dois não têm moeda ainda; a loja entra junto com a moeda |
| Todos os 9 | Loja de visual com provador (UGC) |

Enquanto os ids estiverem em 0, o botão da loja não aparece. Os ids saem ao criar cada produto e passe no Creator Hub (Monetização > Produtos de desenvolvedor / Passes), o que só dá para fazer com o jogo publicado.

## Preços sugeridos (pela mediana dos líderes)

| Item | Robux |
|---|---|
| Oferta de entrada | 49 |
| Turbo x2 (10 min) | 29 |
| Boost do servidor (10 min) | 99 |
| Presente | 199 |
| Pacotes de renda | 19, 49, 199, 799, 1.999, 4.999 |
| VIP | 299 |
| Renda em dobro para sempre | 399 |
