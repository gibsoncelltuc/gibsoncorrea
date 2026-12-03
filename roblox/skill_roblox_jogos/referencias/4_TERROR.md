# 4. Terror em preto e branco (jogo 10: Estúdio Borrão)

Referência: reel do jogo "TINTA" (vixyblox_, 02/12/2026, 252 mil views). Nele um desenho antigo vira pesadelo: imagem em preto e branco, corredores de escritório velho, lanterna, "chaves 0/3", armários, o aviso "YOU HAVE FIVE SECONDS TO HIDE", contagem "5" e susto com tinta na parede.
O nosso jogo usa **o mesmo formato com tudo original**: o monstro é o Borrão (cabeça de tinta com cartola torta, máscara branca, olhos de torta e sorriso de dentes), num estúdio de animação abandonado.
**Nunca copie personagem, nome ou visual de outro jogo ou desenho famoso.** O formato pode, o personagem não.

## Arquivos (`codigo/terror/` e `jogos_prontos/10_Estudio_Borrao.rbxlx`)
| Arquivo | O que faz |
|---|---|
| `Mapa.luau` | Gera o estúdio: grade de 6x6 salas de 36 studs, labirinto com laços (busca em profundidade + 35% de paredes abertas), lambri, rodapé, batentes, lâmpadas de teto, armários, mesas de animador, quadros, porta de saída, painel de 3 chaves e lobby |
| `Monstro.luau` | Monta o Borrão com peças e Humanoid; animação de desenho antigo (braços balançando, pernas em tesoura, cabeça quicando); se existir a malha `VFXMeshes.Borrao`, troca só a cabeça |
| `Main.server.luau` | Rodadas, chaves, painel, porta, fuga, lanterna com bateria, armários, IA do monstro, caçada, susto, poças e respingos de tinta, DataStore seguro |
| `Main.client.luau` | Filme antigo (P&B, granulado, riscos, poeira, tremulação a 24 qps), vinheta que pulsa com o coração, HUD serifado, contagem, frestas do armário, jumpscare, correr com fôlego |
| `modelos3d/fazer_borrao.py` | Cabeça do Borrão no Blender (6.996 triângulos, uma peça) e `Borrao.fbx` |
| `videos/previa_terror.mp4` | Prévia de 11 s feita no Blender (corredor, luzes piscando, aviso de 5 s, corrida e susto) |

## Receita do clima de terror
1. **Preto e branco no cliente:** ColorCorrection com Saturation -1, Contrast 0,32. Cada jogador vê o filme; o servidor não precisa saber.
2. **Noite total:** ClockTime 0, Brightness 0, Ambient 18,18,18. A única luz vem das lâmpadas (PointLight com sombra) e da lanterna.
3. **Névoa cinza:** Atmosphere com Density 0,45 e Haze 2. Esconde o fim do corredor.
4. **Filme velho a 24 quadros por segundo:**
   - 70 pontinhos de granulado mudam de lugar a cada quadro;
   - 2 riscos verticais de 1 px aparecem com 12% de chance;
   - uma mancha de poeira aparece com 5% de chance;
   - o brilho treme ±0,025.
5. **Vinheta:** 4 faixas pretas com UIGradient (das bordas para o meio). Com medo, a vinheta fecha e pulsa no ritmo do coração (`sin^6`).
6. **Medo pela distância:** `medo = 1 - (distância - 12) / 45`.
   - O medo controla o ritmo do coração, o desfoque (BlurEffect até 7), o tremor da câmera (`Humanoid.CameraOffset`) e o contraste.
   - Perto do monstro, as lâmpadas piscam 25 vezes mais.
7. **Letra serifada** (Enum.Font.Antique) nos textos: "chaves 0/3", "você carrega 1 chave" e "VOCÊ TEM CINCO SEGUNDOS PARA SE ESCONDER.". É ela que dá o ar de filme mudo.
8. **Som 3D:** o assobio fica em loop dentro do monstro (RollOffMaxDistance 90). O jogador **ouve ele chegando** antes de ver. Os IDs de som ficam na tabela `SOM` (0 = sem som).

## Regras do jogo (por que dá medo e dá vontade de jogar de novo)
- **3 chaves e 1 por vez:** obriga a ir e voltar pelo mapa, e cada viagem é um risco. Quem é pego deixa a chave cair no chão.
- **Lanterna com bateria:** ligada, o monstro vê de 95 studs; apagada, só de 42. O jogador escolhe entre ver e ser visto.
- **Correr cansa:** 4 s de corrida a 22 e depois andar a 16 (14 carregando chave). O monstro anda a 11 patrulhando, 17 perseguindo e 20 na caçada.
- **Armário:**
  - Seguro, a não ser que o monstro tenha visto você entrar há menos de 2,5 s; aí ele abre e pega.
  - Por dentro, a tela fica preta com 3 frestas, e a câmera respira.
- **Caçada (a cada 60 a 90 s):**
  - Aparece o aviso, a contagem 5-4-3-2-1 pula com UIScale e EasingStyle.Back, e todas as luzes apagam por 14 s.
  - Nesse tempo o monstro sabe onde está todo mundo que ficou fora do armário.
- **Patrulha esperta:** 40% das vezes ele vai para perto de um jogador ("ouviu barulho"), nunca fica parado num canto.
- **Recompensa:** 15 de Tinta por chave entregue, 60 por fugir, 5 por participar. Salva com UpdateAsync, 3 tentativas e `semSave`.

## O susto (jumpscare) passo a passo
1. O servidor manda o `CFrame` da cabeça do monstro (`Susto:FireClient`).
2. A câmera vai para `Scriptable` a 7 studs da cara, olhando para ela.
3. O FieldOfView vai de 70 para 34 em 0,35 s (zoom que "pula" na tela).
4. Clarão branco de 0,25 s e contraste em 0,9.
5. Tremor forte que diminui em 1,4 s (posição ±0,6 e giro ±0,075).
6. Aos 0,55 s, 9 borrões de tinta (Frames redondos) se abrem na tela com EasingStyle.Back.
7. Aos 1,6 s a tela fica preta, a câmera volta e a tela clareia em 1,2 s.
8. No mundo ficam um respingo de tinta na parede mais próxima (raycast) e uma poça no chão.

## IA do monstro (simples e robusta)
- Um laço a cada 0,15 s:
  1. escolhe o alvo (o mais perto que ele vê, ou todos durante a caçada);
  2. calcula o caminho com PathfindingService (AgentRadius 2,2, AgentHeight 11) no máximo a cada 0,6 s;
  3. se vê o alvo, vai em linha reta;
  4. anda de ponto em ponto com `Humanoid:MoveTo`.
- "Vê" = raio da cabeça até o jogador sem parede no meio (`RaycastParams` incluindo só a pasta do mapa).
- `raiz:SetNetworkOwner(nil)`: o servidor controla o monstro, então ninguém consegue trapacear empurrando ele.
- A animação roda no Heartbeat mexendo o `C0` das Welds. Por isso o corpo é de peças: elas balançam como desenho de 1930.

## Para fazer outro terror com a mesma base
- **Outro monstro:** troque `Monstro.criar` (as peças e as cores). O resto do jogo não muda.
- **Outro lugar:** em `Mapa.luau`, mude as cores, os materiais e os móveis. Exemplos: hospital (azulejo e macas), escola (armários de metal e carteiras), circo (lona listrada).
- **Colorido:** apague o ColorCorrection do cliente e ponha cor na lâmpada. Um vermelho fraco na caçada funciona bem.
- **Mais medo:**
  - a lanterna falha quando o monstro chega perto;
  - passos no teto;
  - porta batendo sozinha;
  - rádio que liga sozinho;
  - um segundo monstro mais lento que só aparece no escuro.
