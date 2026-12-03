# Jardim em Guerra

**Gênero:** estratégia (defesa de torre).
**Formato que inspira:** Anime Crusaders X, com 104 mil jogadores.
- No nosso radar, defesa de torre paga US$ 61 mil por jogo ativo (sem contar o líder): é o nicho que mais paga por jogo.

**Frase da loja:** "Os besouros querem a sua horta! Ponha gnomos-torre na trilha e derrote o Besouro Rei."

## História
Na Vila das Hortas, os gnomos de jardim são guardiões mágicos que dormem em cima de cogumelos.
A **Rainha Larva** mandou um exército de besouros roxos para comer todas as cenouras do mundo, e cada onda é maior que a outra.
O jogador é o jardineiro-chefe: acorda os gnomos, escolhe onde cada um fica e defende a horta até derrotar o **Besouro Rei**, que usa coroa de ouro.

## Enredo
- **Fases em mapas diferentes:**
  1. Horta da Vovó;
  2. Estufa de Vidro;
  3. Pântano das Abóboras;
  4. Castelo de Doces;
  5. Toca da Rainha Larva, a batalha final com 3 chefes.
- **Cada fase:** 10 a 20 ondas, chefe na última.
- **Modos extras:** Infinito (onde vai o placar) e Desafio Diário com regras malucas.

## Cenário
- Gramado verde com trilha de terra em zigue-zague.
- Cogumelos vermelhos de bolinhas onde os gnomos ficam.
- Horta de cenouras no fim da trilha.
- Os besouros têm casca roxa e olhos verdes acesos.

## Torres (as "unidades" que colecionamos)
| Torre | Raridade | O que faz |
|---|---|---|
| Gnomo Atirador | Comum | Joga sementes |
| Girassol Laser | Raro | Raio em linha |
| Gnomo Mago | Épico | Congela em área |
| Abóbora Bomba | Lendário | Explosão |
| Gnomo Rei | Mítico | Chama outros gnomos e dá aura de velocidade |

Cada torre sobe 5 níveis com moedas da partida e tem visual **Brilhante** raro.

## Momentos "uau"
- **Os tiros:** o gnomo "pula" a cada tiro e o besouro estoura em faíscas verdes (está na prévia).
- **O Besouro Rei:** gigante de coroa, leva 8 tiros e explode (está na prévia).

## Dinheiro (Robux)
- **Passes:** velocidade 2x/3x da partida, +1 espaço de torre, Auto-Colocar e VIP (recompensa diária maior).
- **Produtos:** torres vendidas direto, com a vitrine da semana, e o Gnomo Rei exclusivo do evento. A roleta com serpente só gira com giros ganhos jogando, **nunca vendidos**.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Trilha:** uma pasta de `Waypoints` (Parts). O inimigo anda de ponto em ponto com `CFrame` e lerp no servidor (é mais barato que Humanoid). A função `pos(s)` da prévia é a mesma conta.
2. **Torres:**
   - colocar com raycast do mouse ou do toque;
   - o servidor confere se o lugar é válido e se há dinheiro;
   - a cada 0,5 s, a torre procura o inimigo mais adiantado dentro do alcance.
3. **Tiro e estouro:** projétil visual no cliente (Part Neon com tween), dano no servidor e `VFX.golpe` no acerto.
4. **Ondas:** tabela `ONDAS = {{tipo, qtd, intervalo}}`. O chefe tem vida e barra grande na tela.
5. **Coleção de torres:** `Giro.server.luau` e `Giro.client.luau`.
6. **Pular a cada tiro:** tween de escala 1 → 1,2 → 1. É o "juice" de `skills_extras/game-feel`.
7. **Skill extra:** a skill de defesa de torre do próprio Claude (`tower-defense`) ajuda no balanceamento das ondas.
8. **Modelos:** gnomo, cogumelo e besouro no Blender, por primitivas (veja as funções `gnomo` e `besouro` da prévia).

## Prévia
`Jardim_em_Guerra.mp4`, feita no Blender com `previas_9_jogos.py -- jardim`.
