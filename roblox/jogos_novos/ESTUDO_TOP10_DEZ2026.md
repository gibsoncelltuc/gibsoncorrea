# Estudo: os 10 jogos mais jogados do Roblox (1º/12/2026)

**Fontes:**
- bloxlarper.com, relatório diário de 01/12/2026: jogadores ao mesmo tempo, gênero, jogos novos e jogos que mais cresceram.
- livecounts.nl/roblox-charts, ao vivo em 03/12.
- datarefs: visitas de todos os tempos.
- Nosso radar (`radar/RELATORIO_CAMPEOES.md`): quanto cada nicho paga.

## O top 10 de agora
| # | Jogo | Gênero | Jogando ao mesmo tempo | O que prende |
|---|---|---|---|---|
| 1 | Adopt Me! | Roleplay com pets | 593 mil | Chocar ovo, criar o pet, trocar pets, casa própria. É social: brincar de família. |
| 2 | Steal An Egg | Simulação ("roube um…") | 408 mil | Comprar na esteira, ganhar por segundo, roubar a base do outro. |
| 3 | Steal a Brainrot | Simulação ("roube um…") | 395 mil (+698% em 24 h) | Igual, com personagens absurdos e engraçados que viram meme. |
| 4 | Brookhaven RP | Roleplay de cidade | 301 mil | Casa, carro e profissão de graça; cada um inventa a história. É o maior em visitas: 89 bilhões. |
| 5 | Blox Fruits | RPG de ação | 258 mil | Mar com ilhas, comer fruta que dá poder, chefes e subir de nível. |
| 6 | Murder Mystery 2 | Sobrevivência / dedução | 139 mil | Rodada curta. Um é o culpado, um é o detetive, o resto foge. |
| 7 | Pet Simulator 99 | Simulação de coleção | 127 mil | Pets quebram blocos, chovem moedas, ovos raros e pet gigante. |
| 8 | 99 Nights in the Forest | Sobrevivência / terror | 115 mil | Medo à noite, fogueira e cooperação. |
| 9 | Anime Crusaders X | Estratégia (defesa de torre) | 104 mil | Pôr torres na trilha, ondas, chefe e unidades raras. |
| 10 | RIVALS | Tiro | 100 mil | Duelo rápido 1 contra 1, mira e placar. |

**Jogos que estão subindo:**
- Hyper Realistic Ragdoll: 77 mil jogadores com só 33 dias de vida. É o maior jogo novo.
- Snipe For Animals: 53 mil.
- Lifeguard Sim: 26 mil.
- Build a Bakery: 25 mil.

**Gêneros mais jogados:**
1. Simulação: 2,1 milhões de jogadores.
2. Roleplay: 1,1 milhão.
3. Sobrevivência: 790 mil.
4. Ação: 381 mil.
5. RPG: 366 mil.
6. Estratégia: 205 mil.
7. Esporte e corrida: 191 mil.
8. Tiro: 183 mil.

## O que os 10 têm em comum (e entrou em todos os nossos jogos)
1. **Dá para entender em 10 segundos.** O ícone e o primeiro minuto mostram o que fazer: chocar, roubar, dirigir, atirar.
2. **Um momento "uau" curto e repetido.** O ovo que choca, o roubo, a fruta que dá poder, o apagão, o pet gigante.
3. **Coleção com raridade.** Comum até mítico, com revelação maior para o mais raro. A nossa roleta com serpente já faz isso.
4. **Jogar com os outros.** Roubar, trocar, brincar de família, duelar, descobrir o culpado.
5. **Rodada ou volta curta (3 a 8 minutos)** e um motivo para voltar amanhã: renda por segundo, ovo, recompensa diária.
6. **Celular primeiro.** Botões grandes e pouco texto. O nosso HUD já é assim.

## Por que separamos 10 gêneros
Cada jogo nosso pega **o formato** de um campeão, nunca o personagem, o nome ou o visual:

| Formato do campeão | Nosso jogo original |
|---|---|
| Adopt Me! | Ninho das Nuvens |
| Steal a Brainrot / Steal An Egg | Esteira dos Esquisitos |
| Brookhaven | Vila Maré |
| Blox Fruits | Mares de Âmbar |
| Murder Mystery 2 | Quem Apagou a Luz? |
| Pet Simulator 99 | Mina dos Bichinhos |
| Anime Crusaders X | Jardim em Guerra |
| RIVALS | Duelo Relâmpago |
| Esporte e corrida + boneco de pano (o gênero novo que mais sobe) | Ladeira Louca |
| 99 Nights / terror de fuga | Estúdio Borrão (já pronto em código) |

## Quanto cada nicho paga (do nosso radar, 01/12)
Valores brutos por mês para cada 1.000 jogadores:
- **Tiro:** US$ 61 mil, mas o líder leva 89%.
- **Defesa de torre:** US$ 23 mil.
- **RPG de anime:** US$ 19 mil.
- **Terror de fuga:** US$ 17 mil.
- **Boneco de pano:** US$ 14 mil.

**Onde a porta está mais aberta para jogo novo:**
- "Crie um…": 36% dos novos entraram.
- Sobrevivência animal: 23%.
- Sobreviver X noites: 20%.
- Boneco de pano: 19%.
- RPG de anime: 19%.
- Batida de carro: 17%.

**No Brasil, o maior gasto é em "roube um…"** (24,5% do país). Por isso a Esteira dos Esquisitos é a aposta número 1 para o Brasil, e a Ladeira Louca é a aposta da porta aberta.

## Blender ou código? Quem faz o quê
- **Blender:** modela as peças 3D (bicho, kart, navio, cabeça do monstro) e faz os vídeos de prévia.
  - A peça vai para o Roblox como **MeshPart**: exporte em FBX e importe no Studio pelo 3D Importer.
  - O cenário grande (ruas, salas, ilhas, trilha) pode ser feito em peças no Studio ou gerado **por código**, como o labirinto do Estúdio Borrão.
- **Código Luau no Roblox:** tudo que **mexe** e tudo que é **regra**. Animação de desenho por Welds, tweens, efeitos de luz e partículas, câmera, IA do monstro, rodadas, moedas, loja e salvar.
- **A animação de personagem** pode ser:
  - por código (Welds e tweens, como o Borrão), que é o que a skill usa;
  - ou por Animation Editor/Moon Animator no Studio, publicando o ID.
  O Blender não manda animação direto para o jogo.
