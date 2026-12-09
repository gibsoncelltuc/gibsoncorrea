# PADRAO 3D (ordem do Gibson, 09/12) — vale para todos os videos seguintes

Pipeline: Blender SO' modela e exporta (`ep_*.py -- export` -> web3d/data); a animacao e' codigo (curvas) e o render e' Three.js no navegador (`web3d/player.js` + `render3d.mjs`, `render_web.sh`, `post_ep.py`). Remotion/FFmpeg so' para montagem/audio se precisar.

## Corpo
- Esqueleto + MALHA COM SKINNING por cima (`motor3d.skin_tube`): braco e perna continuos, sem juntas de robo.
- Corrida humana: joelho dobra forte no balanco, tornozelo empurra, bracos opostos as pernas com cotovelo dobrado, quique vertical.
- Camada de vida (molas de 2a ordem, atos espontaneos, peso numa perna, gesto na fala, exagero de desenho animado).

## Rosto (conferir SEMPRE com `CH=<ator> bash face_sheet.sh <pasta>` antes do render)
- 16 expressoes tem que ler sem som: neutro, feliz, riso, triste, raiva, susto, medo, preocupado, determinado, esforco, convencido, dor, forca, gentil, orgulho, serio.
- Sobrancelha grossa em arco e bem inclinada; dentes cerrados (raiva/esforco/medo); O grande no susto; boca triste em arco (abaixo do bigode se tiver bigode); rugas na testa (susto/tristeza) e entre as sobrancelhas (raiva).
- Boca fechada em repouso (nada de boca entreaberta).

## Camera
- Plano-sequencia: nos grandes momentos a camera GIRA em volta da acao (orbita 360 graus continua entre beats, sem corte), desce rente ao chao no impacto.
- Nos outros momentos, arco/travelling continuo; corte so' quando muda a informacao.

## Efeitos (sempre visiveis na tela)
- Fogo em 3 camadas: casca vermelha translucida, meio laranja, miolo amarelo; brasa na base; labaredas que se soltam e sobem; cores saturadas com brilho moderado (brilho alto desbota).
- Metal derretido: cadinho com superficie brilhando, filete em parabola, respingo de faisca, molde enchendo e esfriando.
- Impacto: poeira, pedacos, onda de choque, rachadura no chao, flash.

## Conferencia
- Tiras de quadros (`STEP=n node render3d.mjs <pasta> a-b 360 640`) das cenas-chave antes do render inteiro; olhar cada uma.

## Atualizacao 09/12 (2a rodada)
- CORPO DE ADOLESCENTE: tronco moldado (peito, cintura, ombro redondo) num tubo com skinning entre quadril e coluna; braco com ombro, biceps, cotovelo, antebraco e punho; perna com coxa, joelho, panturrilha e tornozelo; pescoco mais grosso. Nada de boneco palito.
- CATALOGO DE EXPRESSOES (base de todo personagem novo): `bash catalogo_expressoes.sh [CH...]` gera `catalogo_expressoes/<CH>.jpg` com as 16 emocoes rotuladas (nome em portugues + chave usada no roteiro). Personagem novo: adicionar a config em face_test.py, gerar a folha e OLHAR antes de usar.
- CAMERA DIRETORA (em toda cena, no laco da camera): arco lateral alternando o lado a cada cena, dolly lento (entra/sai), CLOSE automatico em cada evento (EVT: impacto, martelada, despejo, pulo, agarrar) que aproxima, segura e abre de novo; giro 360 graus nos grandes momentos; plano aberto de lado nos estouros.
- PARTICULAS onde a cena pede: forja = brasas flutuando no ar o tempo todo + estalos com faiscas; corrida rapida = estouro da barreira do som (cone de vapor, anel de choque, clarao, poeira, lascas) + riscos de vento; estadio = papel picado; impacto = poeira/lascas/onda/rachadura.

## Atualizacao 09/12 (3a rodada): objetos e texturas
- TODO objeto de cena e' MODELADO no Blender pela biblioteca `props3d.py` (cama, mesa, cadeira, prato, bigorna, casa, loja/predio, cabeco do cais, prisma de telhado), com quinas chanfradas (`make(..., bevel=)`) e pecas torneadas (`lathe`). Nada de caixa crua no lugar de objeto. Objeto novo = funcao nova no props3d.py.
- TEXTURA em todo material de cenario: `toon(..., tex='wood'|'brick'|'stone'|'sand'|'asphalt'|'concrete'|'track'|'fabric'|'metal'|'grass'|'tile'|'plaster')`; o player desenha a textura procedural no espaco do objeto (em metros), por cima do toon.

## Rodada 4 (09/12) — cenario, quarto, ferramentas e argolas modelados no Blender
- **Argolas/pesos**: `M.cuff(loc, rin, rout, h, mat, parent=...)` = aro grosso com bordas salientes chanfradas, sulco, 8 rebites, dobradica e chapa de trava, numa malha so' (vis() continua funcionando). Pulso 0.056/0.098/0.13, tornozelo 0.07/0.122/0.15. As argolas que caem (FREE) e a da mao (HOLD) usam o MESMO modelo. Nunca mais torus/cilindro cru para peso.
- **Quarto**: cama nunca solta no meio da oficina. Em volta dela: parede rebocada com lambri de madeira, `P3.window` (cortina franzida com laco, varao, lua), `P3.shelf` (livros variados + vaso), `P3.picture`, `P3.nightstand` (gavetas + abajur aceso), `P3.rug`, `P3.chest` no pe da cama. Camera da cena da cama abre no quarto (lente 15->21) e chega no personagem; cabeca no travesseiro.
- **Oficina**: `P3.tool_rack` (tenazes, martelos, grosa, ferraduras), `P3.barrel` (tempera), `P3.bellows`. Fogo do fogareiro tem `fade`: apaga em brasa quando a acao do fogo acabou (nada de labareda na frente do personagem em cena calma). Camera nunca com fogo/cadinho entre ela e o rosto.
- **Estadio/cenario aberto**: meio-fio, numeros pintados nas raias (largada e chegada), `P3.starting_block`, `P3.ad_board` (placas com texto na beira do campo), fileiras de cadeiras coloridas, guarda-corpo, faixa na cobertura, `P3.flag` (balancando), `P3.light_tower` (trelica + grade de refletores), `P3.scoreboard`, `P3.tower_block` (predios com grade de janelas, caixa d'agua, antena) e `P3.tree` em volta. Caixa crua de fundo = proibido.
- Cuidado: nao reutilizar nome global do episodio (ex.: `WORDS` e' o tempo das palavras da voz).

## Rodada 5 (09/12) — corpo, argolas na mao, rosto e audio
- **Curvar o corpo**: nunca dobrar so' a coluna (parece quebrado na cintura). A curva se divide: pelve (`hips`) + coluna (`spine`) + pescoco/cabeca levantando; o quadril vai para TRAS dos calcanhares, joelhos a frente, pe chapado (`an = -(coxa + joelho)`). Cansado = maos apoiadas nos joelhos pela cinematica do braco (`M.ik_arm`), respiracao ofegante. Troca corrida -> cansado misturada (`M.mixp`), nunca salto.
- **Mao em parte do corpo**: `M.fk_pt(p, 'cuffwL'|'tipwL'|'cuffaL'|'soleL'|'kneeL'...)` da' o ponto; `M.ik_arm(p, lado, alvo)` ajusta ombro+cotovelo. Seg com `lag=False, life=False, noheavy=True` quando a mao precisa encostar exato.
- **Tirar argola**: pulso = braco levanta na frente do peito, a outra mao agarra a argola e puxa por cima da mao; tornozelo = levanta o joelho (num pe so'), curva e as duas maos puxam pelo pe. A argola SOLTA segue a mao (CARRY) e so' depois cai. Nunca argola caindo sozinha.
- **Rosto**: sobrancelha grossa e abaixo da franja (cabelo nao cobre), ganho de sobrancelha 2.0, boca 25% maior. Conferir com `face_test.py` (VT e RF).
- **Poeira de objeto pequeno caindo**: pequena (size ~0.07), nunca bolas que tapam o personagem.
- **Audio** (`mix_ep.py`, depois de `audio_story.py`): trilha de verdade por cenario (`musica_lib/competicao.mp3` no estadio, `emocao.mp3` na forja/praia/final) com crossfade e abaixando sob a voz (sidechain); torcida sintetizada (rugido em faixas de vogal, palmas, assobios) com intensidade por quadro; efeitos gravados da `sfx_lib/` (booms, whoosh, ooh/gasp/risada de plateia, trovao, chicote) via `lib(nome, t, ganho)` no cues.py.

## Rodada 6 — FISICA (pedido do Gibson: "corpo torto de lado, acima/dentro do chao, sentado com as pernas na terra")
- Chao resolvido DEPOIS das molas e da mistura entre acoes (motor3d `contact_low`): o ponto do corpo mais baixo (sola, joelho, canela, coxa, bumbum, costas, peito, cabeca) encosta no piso. Vale de pe, sentado, ajoelhado e deitado (com o giro do corpo). `dz` negativo da acao e' ignorado; so' pulo (`dz > 0` de pe, ou `air`) tira do chao.
- Piso real: `floor_at` raio para baixo no cenario (ignora personagens e objeto solto < 1,5 m); `at` em funcao (barco, corrida) usa a altura dada -> personagem em barco usa `deck(f)` (ponto do convés com o mesmo balanco do barco), nunca dentro da cabine.
- Quadril inclina de lado sem levar as pernas (contrapposto nao tomba o corpo).
- Medidor: `blender -b -P ep_pesos3d.py -- check` (fisica_check.py): pe flutuando/afundando, corpo enterrado, inclinacao > 6 graus, por cena. Antes: 664 inclinados, 180 afundados, 164 enterrados; depois: 13 / 5 / 4 (restos = pulos, deitado, contorno do piso medido errado; conferidos no quadro).

## Rodada 7 — COLISAO (trava definitiva, 09/12)
- Medidor `fisica_check.colisao`: mede SEM a casca do contorno (ela tem normais invertidas e gerava falso "dentro"), diz o NOME do objeto atingido, ignora efeitos animados (faisca, brasa, vento, onda de choque). Itens: corpo-dentro-objeto, personagem-dentro-personagem, objeto atravessa, escondido-atras-de.
- Piso medido embaixo de CADA ponto de apoio (pe, joelho, bumbum, costas, cabeca): deitado na areia em rampa a cabeca nao entra no morro.
- Troca de cena com personagem em outro lugar = corte (nao desliza); contrapposto so' de pe (sentado/ajoelhado nao inclina de lado).
- Corda: 18 pedacos; cada ponto E o meio de cada pedaco sao empurrados para fora de tabuado, estacas, cabeco (fuste e chapeu), casco, cabine e agua; ponta presa no cabeco chega tangente na volta; ponta solta chicoteia na agua, nunca no tabuado.
- Barco: rota nunca cruza o pier (sai pela lateral, passa da ponta, depois vira).
- Mao em alguem (ombro): IK ate o ponto real, personagem ao lado (camera ve os dois), cotovelo dobrado.
- Resultado da medicao final: corda x cenario 0; afundar 0; inclinar 0; restos conferidos no quadro.
