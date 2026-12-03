# 5. Catálogo de todos os efeitos (de todos os reels estudados)

Cada linha diz de qual reel veio, o que é e onde está o código pronto (caminho dentro de `projeto_completo/`).

| Efeito | Reel de origem | Onde está | Como chamar |
|---|---|---|---|
| Golpe em camadas (clarão, anel de choque e faíscas) | 4: aula de efeito de golpe (duart.hc) | `ragdoll/src/server/VFX.luau` | `VFX.golpe(pos, cor, forca)` |
| Rastro no braço durante o soco | 4 | `ragdoll/src/server/VFX.luau` | `VFX.rastro(braco, cor)` |
| Onda de energia 3D que anda e derruba | 7: onda 3D com Claude + Blender (yorusdevs) | `ragdoll/src/server/VFX.luau` e `modelos3d/CabecaOnda, AnelChoque, CabecaGelo` | `VFX.onda(origem, "fogo"/"gelo"/..., alcance, aoAcertar, alvos)` |
| Corte de katana em meia-lua | 10: da foto para a espada 3D (yorusdevs) | `ragdoll/src/server/VFX.luau` | `VFX.corte(cf, cor, raio)` |
| Katana no pedestal, ProximityPrompt "Puxar a espada" e botão CORTE | 10 | `ragdoll/src/server/Main.server.luau` e `ragdoll/src/client/Main.client.luau` | Pronto no Flop Fighters |
| Relíquia girando no pedestal (+50% de renda) | 10 | `motor/src/server/Reliquia.server.luau` | Script solto |
| Luz de cinema (4 climas) | 9: ponte que se constrói (ropilotai) | `*/src/server/Cinema.server.luau` | Script solto; troque `CLIMA` |
| Construção mágica (peças douradas voando e encaixando) | 9 | `*/src/server/Construir.luau` | `Construir.animar(modelo, segundos)` |
| Roleta em fita, agulha e cartões por raridade | 11: roleta com revelação (jaosalgado_) | `*/src/server/Giro.server.luau` e `*/src/client/Giro.client.luau` | Pronto em todos os jogos |
| Revelação de cinema com serpente de luz (Lendário e Mítico) | 11 | `*/src/client/Giro.client.luau`, função `cinema(p)` | Automático na roleta |
| Clarão e cartão gigante (Raro e Épico) | 11 | `*/src/client/Giro.client.luau`, funções `clarao` e `cartaoGrande` | Automático na roleta |
| Auras (rastro azul, gelo, raio, serpente, dragão) | 11 | `*/src/server/Giro.server.luau`, tabela `AURAS` | Vestir pela roleta |
| Mundos com portal, ilhas temáticas e baús | 12: mapas que dão dinheiro (rateblox) | `motor/src/server/Mundos.server.luau` | Tabela `TEMAS` |
| Loja de visual (itens de avatar) | 6: venda de UGC (rapositia) | `*/src/server/LojaAvatar.server.luau` e cliente | Lista de IDs no topo |
| Filme antigo P&B (granulado, riscos, vinheta, tremulação) | 14: TINTA (vixyblox_) | `borrao/src/client/Main.client.luau` | Automático |
| Coração e medo pela distância | 14 | `borrao/src/client/Main.client.luau` | Automático |
| "5 segundos para se esconder", contagem e apagão | 14 | `borrao/src/server/Main.server.luau` (`cacada`) e cliente | Automático a cada 60 a 90 s |
| Visão pelas frestas do armário | 14 | `borrao/src/client/Main.client.luau` (`frestas`) | Atributo `Escondido` |
| Jumpscare com zoom, tremor e borrões de tinta | 14 | `borrao/src/client/Main.client.luau` (`Susto`) | `Susto:FireClient(plr, cabecaCF)` |
| Poças e respingos de tinta | 14 | `borrao/src/server/Main.server.luau` (`poca`, `respingo`) | Automático |
| Monstro de desenho antigo animado por Welds | 14 | `borrao/src/server/Monstro.luau` | `Monstro.criar(pos)` e `Monstro.animar(m, dt, vel)` |
| Mapa de salas gerado por código (labirinto com laços) | 14 | `borrao/src/server/Mapa.luau` | `Mapa.gerar()` |
| Modelos 3D por código (arma, pedestal, efeitos, cabeça do monstro) | 7, 10, 13 e 14 | `modelos3d/*.py` | `blender -b -P arquivo.py` |
| Vídeo de prévia sem Studio | (nosso) | `previas/fazer_previa.py` | `blender -b -P fazer_previa.py -- construir/katana/roleta/mundos/terror` |

(O reel 14 é o do TINTA; os de 1 a 13 estão em `REELS_ANALISADOS.md`.)

## Combinações que funcionam
- **Momento épico** = luz de cinema + construção mágica + som + tremor de câmera. Use ao comprar lote, renascer ou abrir mundo.
- **Prêmio raro** = roleta, depois clarão ou cinema conforme a raridade, depois aura vestida na hora (o jogador já sai mostrando).
- **Combate** = golpe em camadas + rastro + hit-stop de 0,05 s (skill `game-feel`) + ragdoll.
- **Terror** = P&B + escuro + som 3D do monstro + medo pela distância + caçada com aviso + susto curto (menos de 2 s) e volta rápida ao jogo.

## Erros que já cometemos (não repetir)
1. Mover a peça real na construção animada: os ovos ficaram no ar. Quem voa é a cópia.
2. Atmosphere duplicada: sempre use `FindFirstChildOfClass` antes de criar.
3. `math.random` com números quebrados no Luau dá erro. Use inteiros: `math.random(-36, 36)`.
4. Filmic no Blender desbota tudo. Use view transform Standard.
5. `%` no drawtext do ffmpeg apaga o texto. Escreva "por cento".
6. Brilho no modelo 3D: fica impossível mudar a cor por raridade. O brilho vai no Roblox.
7. O susto mostrou a luva em vez da cara: no jumpscare, a câmera fica na altura do rosto e os braços abrem para os lados, nunca para a frente.
