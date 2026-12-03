# Estúdio Borrão (jogo 10, já pronto em código)

**Gênero:** terror de fuga em preto e branco (sobrevivência em rodada).
**Formato que inspira:** o reel do jogo "TINTA" e o 99 Nights in the Forest, com 115 mil jogadores.
- No nosso radar, terror de fuga paga US$ 17 mil por 1.000 jogadores.
- No Brasil é o 5º maior gasto.

**Frase da loja:** "Ache as 3 chaves e fuja do estúdio antes que o Borrão transforme você em tinta."

## História
Em 1932, o **Estúdio Lanterna Mágica** fazia desenhos animados em preto e branco. A estrela era o **Borrão**, um personagem de tinta de cartola torta e sorriso enorme.
Na noite da estreia, o projetor pegou fogo, e a tinta do último rolo de filme criou vida. O estúdio foi fechado com tudo lá dentro, e o Borrão também.
Noventa anos depois, um grupo de amigos entra no prédio abandonado atrás do rolo perdido, que valeria uma fortuna. A porta se tranca atrás deles.
O Borrão ainda está lá, e quer novos personagens para o desenho dele.

## Enredo (uma rodada de 7 minutos)
1. **Lobby:** o grupo entra pela porta da frente.
2. **Busca:**
   - o estúdio é um labirinto de salas: mesas de animador, quadros, armários de metal e lâmpadas que piscam;
   - é preciso achar **3 chaves**, carregando **1 por vez**, e levar até o painel da porta de saída.
3. **O Borrão:**
   - patrulha assobiando, e você **ouve antes de ver**;
   - se vê alguém, corre atrás;
   - a lanterna ajuda a enxergar, mas ele vê você de mais longe.
4. **A caçada (a cada 60 a 90 s):**
   - aparece "VOCÊ TEM CINCO SEGUNDOS PARA SE ESCONDER.", vem a contagem 5-4-3-2-1 e todas as luzes apagam;
   - quem não estiver no armário é caçado.
5. **Fim:**
   - com as 3 chaves, a porta abre e quem chega à saída escapa;
   - quem é pego "vira tinta" (o susto, sem sangue) e volta ao lobby.

## Cenário
- Estúdio de animação dos anos 1930, tudo em preto e branco com granulado de filme velho.
- Corredores de lambri escuro, papel de parede gasto, portas com batente e mesas de animador.
- Armários de metal com 3 frestas e poças e respingos de tinta pelo chão e paredes.

## O que já está pronto em código (no `codigo/terror/` da skill)
- Mapa gerado (6x6 salas).
- Monstro com IA (visão, PathfindingService e caçada).
- Lanterna com bateria e correr com fôlego.
- Armários.
- Jumpscare.
- Filme antigo (P&B, granulado, riscos, vinheta e coração).
- DataStore seguro.
- Arquivo para abrir no Studio: `jogos_prontos/10_Estudio_Borrao.rbxlx`.

## Dinheiro (Robux)
- **Passes:** Lanterna Melhor (bateria 2x), Armário Seguro (1 vez por rodada) e Visão de Fresta.
- **Produtos:**
  - Reviver (voltar para a rodada);
  - visuais de "virou tinta" (dourada, arco-íris).
- **Loja de avatar:** cartola torta e luvas brancas, originais.

## Como terminar (o que só dá para fazer no Studio)
1. Abrir o `.rbxlx`, apertar F5 e testar.
2. Pôr os IDs de som na tabela `SOM` (assobio, passos, susto).
3. Opcional: importar `Borrao.fbx` em `ReplicatedStorage.VFXMeshes.Borrao` para a cabeça modelada no Blender.

## Prévia
`Estudio_Borrao.mp4`, feita no Blender com `fazer_previa.py -- terror` e `montar_video_terror.sh`.
