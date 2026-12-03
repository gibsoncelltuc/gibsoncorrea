# Mares de Âmbar

**Gênero:** RPG de ação (aventura de piratas com poderes).
**Formato que inspira:**
- Blox Fruits: 258 mil jogadores; é o 2º maior gasto do Brasil.
- RPG de anime: 19% dos jogos novos conseguem entrar.

**Frase da loja:** "Navegue entre ilhas, coma uma Fruta de Âmbar e ganhe um poder para enfrentar o Leviatã."

## História
Há mil anos uma árvore gigante de âmbar caiu no mar e virou um arquipélago. Seus frutos, as **Frutas de Âmbar**, guardam a força de uma tempestade presa dentro: Trovão, Maré, Brasa, Vento, Cristal e Sombra.
Quem come uma ganha o poder, mas nunca mais consegue nadar.
O **Leviatã de Jade**, uma serpente marinha gigante, protege as frutas mais raras e acorda sempre que alguém come uma perto dele.

## Enredo
1. **Ilha do Começo:** o jogador é um grumete sem navio. Treina espada com o Capitão Ferrugem e ganha um barquinho.
2. **Mar 1, as Ilhas de Coral:** missões de NPC, primeiros chefes (o Caranguejo Rei e a Capitã Sal) e a primeira fruta, que aparece embaixo de coqueiros a cada hora.
3. **Mar 2, as Ilhas de Brasa:** vulcão, piratas rivais e o chefe do mar, o Leviatã de Jade, que é um evento para o servidor inteiro.
4. **Mar 3, o Coração de Âmbar:** a árvore original. Lá ficam as frutas míticas e o despertar, que é a fruta no nível 2, com visual novo.

## Cenário
- Mar azul-turquesa com ilhas de areia e palmeiras.
- Navios de madeira com velas brancas.
- Ilhas temáticas: coral, vulcão, gelo e floresta de âmbar que brilha à noite.
- O Leviatã: serpente verde-água com chifres e olhos amarelos acesos.

## Como se joga
- **Laço:** missão → XP e Ouro → nível → estatística (força, fruta, espada, defesa) → chefe → próximo mar.
- **Frutas:**
  - dão de 4 a 5 golpes cada (Z, X, C, V e F);
  - no celular, são botões grandes à direita.
- **Navio:** comprar, melhorar o canhão e navegar com amigos.
- **PvP opcional:** zona de caça de recompensa.

## Raridade das frutas
- Comum: Brasa, Vento.
- Raro: Maré.
- Épico: Cristal.
- Lendário: Trovão de Âmbar.
- Mítico: Sombra Profunda.

## Momentos "uau"
- **Comer a fruta:** clarão âmbar e anéis de aura (está na prévia).
- **O Leviatã:** sai do mar e a rajada de âmbar explode na cabeça dele (está na prévia).

## Dinheiro (Robux)
- **Passes:** Bolsa de Frutas (guardar 3), 2x Ouro, Navio Rápido, 2x XP e Espada Lendária.
- **Produtos:** fruta escolhida na vitrine do Mercador (que muda a cada 4 horas e vende direto, sem sorteio), reset de estatística e Baú do Mar com conteúdo mostrado antes. As frutas que nascem no mapa continuam de graça e aleatórias.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Golpes de fruta:**
   - `codigo/servidor/VFX.luau`: `VFX.onda` ("fogo", "gelo" etc.) para a rajada, `VFX.golpe` para o acerto e `VFX.corte` para a espada;
   - o exemplo pronto é `Exemplo_Katana_FlopFighters.server.luau`.
2. **Dano no servidor:** igual ao Flop Fighters, com tempo de recarga, distância e alvo vivo (regras 6 e 8).
3. **Sortear a fruta:** `Giro.server.luau` e `Giro.client.luau`. O Lendário e o Mítico ganham o cinema com serpente.
4. **Chefe Leviatã:**
   - corpo de gomos (Parts Neon e lisas) animado por CFrame no Heartbeat, como o Borrão em `Monstro.luau`;
   - vida no servidor;
   - aviso para o servidor todo.
5. **Ilhas e mares:** `Mundos.server.luau` (portal ou navio leva para o mar seguinte, com a tabela `TEMAS`).
6. **Navio:** `VehicleSeat` em barco com `BodyPosition` ou `AlignPosition` na altura da água.
7. **Modelos:**
   - no Blender: fruta, navio e cabeça do Leviatã (veja `fazer_borrao.py` como exemplo de cabeça de monstro);
   - o brilho âmbar vai no Roblox.

## Prévia
`Mares_de_Ambar.mp4`, feita no Blender com `previas_9_jogos.py -- mares`.
