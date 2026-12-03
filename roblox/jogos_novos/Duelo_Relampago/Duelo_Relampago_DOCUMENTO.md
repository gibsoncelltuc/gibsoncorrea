# Duelo Relâmpago

**Gênero:** tiro em arena (duelo 1 contra 1).
**Formato que inspira:** RIVALS, com 100 mil jogadores.
- No nosso radar, tiro é o nicho que mais paga por jogador: US$ 61 mil por 1.000 jogadores.
- A nossa versão é de **tinta**: quem leva o tiro "estoura" em tinta e volta na próxima rodada, sem violência.

**Frase da loja:** "1 contra 1 numa arena de neon. Lançador de tinta, cobertura e 5 pontos para vencer."

## História
No futuro, o esporte mais famoso da Cidade Relâmpago é o **Duelo de Tinta**: dois atletas, uma arena de neon e lançadores que disparam bolhas de tinta elétrica.
O jogador é um novato que quer chegar à **Liga Trovão**, onde só jogam os 100 melhores do servidor.

## Enredo
- **Ranque:** Bronze, Prata, Ouro, Diamante e Liga Trovão.
- **Temporadas de 4 semanas** com arena nova e lançador novo.
- O "chefe" da temporada é um jogador lendário NPC que desafia quem chegar ao Diamante.

## Cenário
- Arenas escuras com grade de neon ciano no chão, faixas magenta nas paredes e blocos de cobertura com borda acesa.
- Cada arena tem um tema: Telhado, Fliperama, Metrô e Estádio.
- A tinta fica grudada nas paredes durante a rodada, e cada duelo pinta a arena de um jeito.

## Como se joga
- **Partida:** melhor de 9 pontos (quem faz 5 ganha). Cada ponto dura de 15 a 40 s.
- **Equipamento:** 1 lançador principal, 1 secundário e 1 utilitário (bolha de pulo, parede de espuma ou granada de glitter).
- **Movimento:** deslizar, pulo duplo e esconder atrás do bloco.
- **Fila 1v1** rápida e modo 2v2 com os amigos.

## Lançadores (coleção)
| Lançador | Raridade |
|---|---|
| Pistolinha de Bolha | Comum |
| Rajada Neon | Raro |
| Atirador de Gota | Épico |
| Canhão Trovão | Lendário |
| Arco Prisma | Mítico |

Cada lançador tem **visuais** (tinta arco-íris, tinta de estrelas) que não mudam o dano.

## Momentos "uau"
- **O último ponto:** placar 4 x 4, troca de tiros, salto para fora da cobertura e acerto (está na prévia).
- **A vitória:** quem perde estoura em tinta, fica uma poça no chão e o vencedor levanta os braços (está na prévia).

## Dinheiro (Robux)
- **Passe de Temporada:** visuais, rastros e poses de vitória.
- **Produtos:** visuais vendidos direto (você vê o que compra), lançadores visuais exclusivos e emotes. A roleta só dá giros ganhos jogando, **nunca vendidos**.
- **Pagar nunca dá vantagem de dano.** É o que mantém o jogo justo e o ranque respeitado.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Tiro:**
   - o cliente manda direção e origem;
   - o servidor faz o raycast com tempo de recarga e confere a distância da origem (regras 6 e 8 contra trapaça);
   - o cliente desenha a bolha (Part Neon com tween).
2. **Respingo:** a função `respingo()` do `codigo/terror/Main.server.luau` (raycast na parede e mancha) e a `poca()` para a poça no chão. Troque o preto pela cor do time.
3. **Estouro do derrotado:** `VFX.golpe(pos, cor, forca)` mais partículas.
4. **Rodadas e placar:** o laço de rodada do terror (intervalo, início, fim), com placar de 5 pontos.
5. **Câmera:**
   - por cima do ombro: `Humanoid.CameraOffset` e `UserInputService.MouseBehavior = LockCenter`;
   - veja `skills_extras/camera-systems`.
6. **Neon da arena:** Parts Neon finas no chão. `Cinema.server.luau` no clima noite.
7. **Celular:** botão ATIRAR grande à direita e mira automática leve (assistência de mira).

## Prévia
`Duelo_Relampago.mp4`, feita no Blender com `previas_9_jogos.py -- duelo`.
