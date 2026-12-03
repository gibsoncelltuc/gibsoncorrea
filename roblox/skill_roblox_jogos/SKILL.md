---
name: roblox-jogos
description: Faz jogos de Roblox com cara de jogo do topo e traz 10 jogos completos de exemplo. Cobre MODELAGEM 3D (Blender por código), INTERFACE (loja, roleta, HUD de celular), EFEITOS (luz de cinema, revelação com serpente de luz, construção animada, golpes, katana, auras) e TERROR em preto e branco (monstro com IA, caçada de 5 segundos, armários, jumpscare e filme antigo). Use ao criar ou melhorar jogo Roblox, loja, roleta, efeito, luz, monstro, jogo de terror, modelo 3D para importar ou vídeo de prévia.
---

# Skill: roblox-jogos (pasta skill_roblox_jogos)

Responda em português, curto e honesto. Todo o código Luau foi conferido com `stylua --syntax Luau` e com o analisador oficial `luau-analyze`.
Nenhum script foi rodado no Roblox Studio ao montar a skill: teste com F5 antes de publicar.

## Ordem de uso
1. Ache a parte da tarefa:
   - **Modelagem:** `referencias/1_MODELAGEM.md`
   - **Interface:** `referencias/2_INTERFACE.md`
   - **Efeitos:** `referencias/3_EFEITOS.md`
   - **Terror:** `referencias/4_TERROR.md`
   - **Catálogo de todos os efeitos, de onde vieram e onde está cada código:** `referencias/5_TODOS_OS_EFEITOS.md`
2. Copie o código pronto (`codigo/` ou `projeto_completo/`) e mude só as cores, os nomes e os números.
3. Abra um jogo pronto (`jogos_prontos/*.rbxlx`) para ver tudo funcionando junto.
4. Teste no Studio (F5) e grave a tela: Win+Alt+R no Windows, Cmd+Shift+5 no Mac.

## O que tem na pasta
| Pasta | Conteúdo |
|---|---|
| `codigo/servidor`, `codigo/cliente` | Peças avulsas: Cinema, Construir, VFX, Giro (roleta e serpente), Mundos, Relíquia e o exemplo da katana |
| `codigo/terror` | Jogo de terror inteiro: Mapa, Monstro, servidor e cliente |
| `projeto_completo/` | Código-fonte dos 10 jogos (formato Rojo), o gerador `.rbxlx`, os modelos do Blender, as prévias e os documentos de estratégia, loja, nomes e divulgação |
| `jogos_prontos/` | 10 arquivos `.rbxlx` para abrir no Studio com dois cliques |
| `blender/` | Scripts que geram os modelos (katana, pedestal, efeitos da onda e cabeça do Borrão), os FBX e as imagens de prévia |
| `videos/` | Prévias em vídeo: construção, katana, roleta com serpente, mundos e terror, mais o script que as faz |
| `referencias/jogos_do_top10/` | Estudo dos 10 jogos mais jogados do Roblox (dez/2026) e o documento de 10 jogos originais, um por gênero: Ninho das Nuvens, Esteira dos Esquisitos, Vila Maré, Mares de Âmbar, Quem Apagou a Luz?, Mina dos Bichinhos, Jardim em Guerra, Duelo Relâmpago, Ladeira Louca e Estúdio Borrão |
| `referencias/` | Os 5 guias, `REELS_ANALISADOS.md`, `RETOMAR.md` e as folhas de quadros de cada reel estudado |
| `skills_extras/` | Skills de gamedev usadas junto (veja o fim deste arquivo) |

## Os 10 jogos de exemplo
1. **Raise an Alpha:** criar bichos.
2. **Catch the Kraken:** pescaria.
3. **+1 Aura Legends:** anime.
4. **Rei do Bairro:** mercadinho.
   - Os jogos 1 a 4 usam o mesmo motor: simulador com renascimento, relíquia, mundos, baús e roleta.
5. **Flop Fighters:** ragdoll, golpes, onda e katana.
6. **Cub to King:** sobrevivência em bando.
7. **Noites das Lendas:** terror cooperativo de fogueira.
8. **Roubo Selvagem:** roubar ovos.
9. **Pequenas Lendas:** social, com casa que se constrói.
10. **Estúdio Borrão:** terror P&B com monstro, inspirado no formato do reel do "TINTA".

## A skill é universal
A mesma skill monta qualquer um dos 10 gêneros. O documento de cada jogo (`referencias/jogos_do_top10/`) diz quais arquivos daqui usar, passo a passo. A prévia em vídeo de cada jogo está em `videos/previas_9_jogos.py`.

## As 12 regras que deixaram o resultado bom
1. **Uma peça por modelo 3D.** Arma, suporte e efeito são arquivos separados.
2. **Brilho nunca vai no modelo.** Neon, PointLight, ParticleEmitter e Trail são colocados no Roblox.
3. **Luz Future ligada** (Lighting > Technology > Future; o `.rbxlx` já vem assim).
4. **Na construção animada, quem voa é a cópia.** A peça real fica no lugar, invisível.
5. **A revelação acompanha a raridade.** Comum: cartão. Raro e Épico: clarão mais cartão grande. Lendário e Mítico: cinema com serpente.
6. **Sorteio, dano, chave e acerto são decididos no servidor.** O cliente só anima.
7. **DataStore seguro:** UpdateAsync com 3 tentativas; se o carregamento falhou, não salva.
8. **Todo RemoteEvent é validado:** tempo de recarga, distância, item e se o jogador está vivo.
9. **Celular primeiro:** botões grandes nos cantos, UICorner, UIStroke, texto com contorno e UIScale para animar.
10. **Todo efeito tem som e tremor.** No terror, o som 3D do monstro avisa antes da imagem.
11. **Terror é tensão, não sangue.** Escuro, som, aviso, susto curto (menos de 2 s) e volta rápida ao jogo.
12. **Personagem e nome sempre originais.** Pegue o formato que dá certo, nunca o personagem de outro.

## Como foi feito o efeito da serpente (resumo; detalhe em `3_EFEITOS.md`)
- A tela é tingida na cor da raridade (ColorCorrection), as faixas pretas de cinema entram e a câmera `Scriptable` gira subindo em volta do jogador.
- 30 esferas Neon formam a cobra. A cabeça sai do chão em espiral, e cada gomo ocupa a posição que a cabeça teve 3 quadros antes (histórico do caminho). Uma PointLight vai na cabeça.
- Aos 3,3 s sobe um raio de luz de 220 studs, vem o clarão branco e o cartão gigante pula. Aos 6,4 s tudo volta ao normal.

## Como foi feito o terror (resumo; detalhe em `4_TERROR.md`)
- **Visual:** preto e branco no cliente; noite total, com luz só das lâmpadas e da lanterna; granulado, riscos e tremulação a 24 quadros por segundo.
- **Medo:** a vinheta pulsa com o coração e fica mais forte quanto mais perto o monstro está.
- **Rodada:** 3 chaves, carregando 1 por vez; armários com frestas; caçada a cada 60 a 90 s com "VOCÊ TEM CINCO SEGUNDOS PARA SE ESCONDER." e apagão.
- **Susto:** zoom de FOV 70 para 34, tremor, borrões de tinta na tela e respingo na parede.

## Skills extras (`skills_extras/`)
`router` (comece por ela), `roblox-luau`, `roblox-ui`, `roblox-datastores`, `roblox-networking`, `roblox-simulator-economy`, `roblox-studio-workflow`, `roblox-characters`, `roblox-physics`, `game-feel`, `game-ui-ux`, `game-ai` (IA de monstro), `audio-design`, `camera-systems`, `level-design`, `procedural-gen` (mapas gerados), `performance-optimization`, `save-systems` e `create-game-assets`.
Para instalar no Claude Code, copie esta pasta e as de `skills_extras/` para `.claude/skills/` do projeto.
