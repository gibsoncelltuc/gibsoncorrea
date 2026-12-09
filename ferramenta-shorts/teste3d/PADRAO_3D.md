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
