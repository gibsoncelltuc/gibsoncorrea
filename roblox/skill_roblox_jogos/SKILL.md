---
name: roblox-jogos-top
description: Faz jogos de Roblox com cara de jogo do topo. Cobre as 3 frentes que mais pesam (MODELAGEM 3D no Blender, INTERFACE de loja e roleta, EFEITOS e luz de cinema) e traz código Luau pronto para copiar: revelação de cinema com serpente de luz, construção animada, katana com corte, auras, mundos com portais e baús, relíquia no pedestal e luz "Future". Use ao criar ou melhorar um jogo Roblox, uma loja, uma roleta, um efeito de golpe, luz e clima, um modelo 3D para importar ou um vídeo de prévia.
---

# Skill: jogos de Roblox nível top

Responda em português, curto e honesto. Tudo aqui foi escrito e conferido (sintaxe com `stylua --syntax Luau`).
Nenhuma parte foi rodada no Studio nesta sessão: teste com F5 antes de publicar.

## Como usar (ordem)
1. Leia a parte da tarefa:
   - **Modelagem** (objeto 3D, arma, pedestal, cenário): `referencias/1_MODELAGEM.md`.
   - **Interface** (loja, roleta, botões, cartões, aviso na tela): `referencias/2_INTERFACE.md`.
   - **Efeitos** (luz, golpe, aura, revelação de cinema, construção animada): `referencias/3_EFEITOS.md`.
2. Antes de escrever do zero, copie de `codigo/` e mude só as cores, os nomes e os números (tabela abaixo).
3. Teste no Studio com F5. Grave a tela: Win+Alt+R no Windows, Cmd+Shift+5 no Mac.

## Arquivos prontos
| Arquivo | Onde fica no Studio | O que faz |
|---|---|---|
| `codigo/servidor/Cinema.server.luau` | ServerScriptService | Luz de cinema: 4 climas (entardecer, dia, noite_terror, oceano), névoa, bloom, raios de sol, cor, foco e nuvens |
| `codigo/servidor/Construir.luau` (ModuleScript) | ServerScriptService | `Construir.animar(modelo, segundos)`: cópias douradas voam e montam a peça de baixo para cima |
| `codigo/servidor/VFX.luau` (ModuleScript) | ServerScriptService | `VFX.golpe`, `VFX.rastro`, `VFX.onda`, `VFX.corte` (meia-lua de katana) |
| `codigo/servidor/Giro.server.luau` | ServerScriptService | Roleta: sorteio no servidor, raridades, garantia aos 50 giros, giro grátis a cada 4 h, salva no DataStore, auras |
| `codigo/cliente/Giro.client.luau` | StarterPlayerScripts | Tela da roleta: fita de cartões, agulha e a **revelação de cinema com a serpente de luz** |
| `codigo/servidor/Mundos.server.luau` | ServerScriptService | 3 mundos (ilhas) por jogo; portais liberados por renascimento; 5 baús por ilha; multiplicador de renda |
| `codigo/servidor/Reliquia.server.luau` | ServerScriptService | Relíquia girando no pedestal; ProximityPrompt; dá multiplicador 1.5 e salva |
| `codigo/servidor/Exemplo_Katana_FlopFighters.server.luau` | (exemplo) | Jogo inteiro com katana no pedestal, botão CORTE e acerto em cone |
| `blender/fazer_armas.py`, `blender/fazer_modelos.py` | Blender 4 | Geram Katana, Pedestal e efeitos 3D em FBX por código |
| `videos/fazer_previa.py` | Blender 4 | Faz vídeo de prévia (construção, katana, roleta, mundos) sem precisar do Studio |
| `jogos_prontos/*.rbxlx` | Abrir no Studio | 9 jogos completos já com tudo isso |

Os scripts usam `ReplicatedStorage.Shared.Config` só para escolher o clima e o tema (`Cfg.Id`). Fora desse projeto, troque essa linha por um valor fixo.

## As 10 regras que deixaram o resultado bom
1. **Uma peça por modelo 3D.** Katana, pedestal e efeito são arquivos separados. Nunca um modelo só com tudo junto.
2. **Brilho e aura nunca vão no modelo.** Faça o brilho no Roblox com Material Neon, PointLight, ParticleEmitter e Trail.
3. **Luz Future ligada** (Lighting > Technology > Future). Sem isso o Neon e as sombras ficam chapados.
4. **Construção animada:** a peça real fica no lugar, invisível, e quem voa é uma cópia brilhante. Mover a peça real quebra tudo o que é posto em cima dela.
5. **Revelação proporcional à raridade.** Comum: só o cartão. Raro e Épico: clarão mais cartão grande. Lendário e Mítico: cinema completo (serpente, câmera girando, faixas pretas, raio de luz).
6. **Sorteio sempre no servidor.** O cliente só anima o resultado que o servidor mandou, e a fita para exatamente no prêmio.
7. **DataStore seguro:** UpdateAsync com 3 tentativas. Se o carregamento falhou, NÃO salva (marque `SemSave`), senão o progresso do jogador é apagado.
8. **Validação no servidor** de todo RemoteEvent: tempo de recarga (cooldown), distância, se tem o item e se está vivo.
9. **Interface de celular primeiro:** botões grandes nos cantos, UICorner, UIStroke, texto com contorno e UIScale para o "pulo".
10. **Cada efeito tem som e tremor de câmera** (veja a skill `game-feel`).

## Como foi feito o efeito da serpente (resumo; detalhe em `3_EFEITOS.md`)
- 0 s: um ColorCorrection tinge a tela na cor da raridade, e as faixas pretas de cinema entram (12% em cima e embaixo).
- Câmera em `Scriptable`, girando devagar em volta do jogador e subindo.
- 30 esferas Neon formam a serpente. A cabeça sai de um buraco no chão em espiral, e cada gomo ocupa a posição em que a cabeça esteve 3 quadros antes (histórico do caminho). Um em cada 4 gomos é branco para dar brilho.
- Faíscas saem do buraco e um anel cresce e some.
- 3,3 s: a serpente encolhe, um raio de luz de 220 studs sobe, vem um clarão branco e o cartão gigante do prêmio pula (UIScale com EasingStyle.Back).
- 6,4 s: devolve a câmera, apaga a cor e as faixas e destrói tudo.

## Referências que inspiraram (reels analisados)
Veja `referencias/REELS_ANALISADOS.md`: ponte que se constrói (ropilotai), espada 3D em uma peça (yorusdevs), roleta animada (jaosalgado), mapas que dão dinheiro (rateblox), 3 skills de modelagem, interface e efeitos (luisgroblox). As imagens estão em `referencias/*.jpg`.

## Skills extras (pasta `skills_extras/`)
Skills de gamedev usadas junto: `router` (começa por ela), `roblox-luau`, `roblox-ui`, `roblox-datastores`, `roblox-networking`, `roblox-simulator-economy`, `roblox-studio-workflow`, `roblox-characters`, `roblox-physics`, `game-feel` e `game-ui-ux`.
Para instalar no Claude Code, copie cada pasta para `.claude/skills/` do projeto, junto com esta pasta inteira.
