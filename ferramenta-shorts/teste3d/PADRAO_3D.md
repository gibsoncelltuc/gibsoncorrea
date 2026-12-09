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
