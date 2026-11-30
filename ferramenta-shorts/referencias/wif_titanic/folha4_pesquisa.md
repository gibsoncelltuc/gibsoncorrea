# Folha 4 - Pesquisa historica: What If the Titanic Never Sank?

Fontes:
- [1] Titanic: https://en.wikipedia.org/wiki/Titanic
- [2] Sinking of the Titanic: https://en.wikipedia.org/wiki/Sinking_of_the_Titanic
- [3] Lifeboats of the Titanic: https://en.wikipedia.org/wiki/Lifeboats_of_the_Titanic
- [4] International Convention for the Safety of Life at Sea: https://en.wikipedia.org/wiki/International_Convention_for_the_Safety_of_Life_at_Sea
- [5] International Ice Patrol: https://en.wikipedia.org/wiki/International_Ice_Patrol
- [6] RMS Carpathia: https://en.wikipedia.org/wiki/RMS_Carpathia

Cada item: fato + [n] da fonte + como vira cena/modelo. Secao sem item trava o render (verificar_pesquisa.py).

## Geografia
- Atlantico Norte, noite de 14 para 15/04/1912: o Titanic bateu num iceberg e afundou em 2h40; ~1.500 dos 2.208 a bordo morreram [1][2] -> v_wif_titanic_mar (noite, mar, iceberg), mapa NORTH ATLANTIC.
- Destino Nova York (chegada prevista em 17/04); o Carpathia levou os sobreviventes ao cais de Nova York [6] -> v_wif_titanic_ny com o cais e predios de tijolo.
- A conferencia SOLAS de Londres aprovou em 1914 o tratado de seguranca no mar [4] -> v_wif_titanic_londres.

## Cenarios
- Conves dos botes: botes salva-vidas para 1.178 pessoas, cerca de metade de quem estava a bordo [3] -> v_wif_titanic_deck com botes nos turcos e chamines.
- Patrulha Internacional do Gelo criada em 1914 por causa do Titanic e ativa ate hoje [5] -> v_wif_titanic_patrulha (cutter branco entre icebergs).

## Ambientacao
- Mar calmo e noite sem lua; o vigia tocou o sino e avisou "iceberg a frente" [2] -> hora noite, sino em close.
- PALETA: casco preto #1a1a1c, faixa dourada #c9a04a, fundo vermelho #8a2a22, superestrutura branca #f2efe6, chamines amarelo-palha #d9a54a, teca do conves #a8865a, mar noturno #1f4a66.

## Vestimentas
- Oficiais da White Star de uniforme azul-marinho com quepe branco; marinheiros e vigias de malha escura [1][2] -> OFC, VIG.
- Passageiros de 1a classe (cartola, chapeu-coco) e 3a classe (bone, roupa simples) [1] -> PAS, TER; delegados de casaca na conferencia [4] -> DEL.

## Objetos da epoca
- Sino do cesto da gavea tocado pelo vigia Frederick Fleet [2] -> modelo sino (objeto-heroi).
- Tratado SOLAS assinado em papel [4] -> pergaminho em close.

## Veiculos da epoca
- RMS Titanic: 4 chamines, 2 mastros, casco preto [1] -> modelo navio; cutter da Patrulha do Gelo [5] -> modelo patrulha.

## Animais
- Nenhum animal na historia; as aves do mar aparecem ao fundo nas cenas de dia [1] -> gaivotas automaticas no porto.

## Utensilios
- Botes salva-vidas de madeira em turcos (davits) [3] -> botes no conves; radiotelegrafo exigido 24 horas depois do naufragio [4].
