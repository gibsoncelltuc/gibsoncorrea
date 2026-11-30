# Folha 4 - Pesquisa historica: What If the Moon Disappeared?

Fontes:
- [1] Moon: https://en.wikipedia.org/wiki/Moon
- [2] Tide: https://en.wikipedia.org/wiki/Tide
- [3] Axial tilt: https://en.wikipedia.org/wiki/Axial_tilt
- [4] Tidal acceleration: https://en.wikipedia.org/wiki/Tidal_acceleration
- [5] Coral reef: https://en.wikipedia.org/wiki/Coral_reef
- [6] Lunar effect: https://en.wikipedia.org/wiki/Lunar_effect

Cada item: fato + [n] da fonte + como vira cena/modelo. Secao sem item trava o render (verificar_pesquisa.py).

## Geografia
- Mares e litorais do mundo: a Lua produz a maior parte da mare; na mare de sizigia a Lua contribui 69% e o Sol 31% [2] -> sem Lua a mare cai para ~1/3 (v_wif_moon_praia, v_wif_moon_vila, mapa OCEANS).
- Marte nao tem lua grande e sua inclinacao varia de 0 a 60 graus em milhoes de anos [3] -> v_wif_moon_campo (planicie gelada, estacoes extremas).

## Cenarios
- Praia rochosa com farol e mare (a Lua puxa as mares) [2] -> v_wif_moon_praia.
- Vila de pescadores que vive da mare, barcos encalhados na mare baixa [2] -> v_wif_moon_vila.
- Observatorio: a distancia da Lua e medida por laser nos refletores da Apollo (aumenta 38 mm por ano) [1] -> v_wif_moon_observatorio com telescopio.

## Ambientacao
- Noite de lua cheia clara x noite sem Lua (escuridao) [1] -> hora noite nas cenas de praia e vila.
- A Terra foi estabilizada pela Lua; sem ela o eixo poderia ficar instavel [3] -> globo em close.
- PALETA: areia #d8c8a0, mar noturno #2a6080, pedra #6a6660, casas caiadas #e8dcc0, telhado #8a3a2a, ceu do observatorio #1a1e2a, gelo #e8eef4.

## Vestimentas
- Pescadores de capa e chapeu de oleado [2] -> figurino PES (pescador); moradores de roupa comum (POV); cientista de jaleco (PRO) [1].

## Objetos da epoca
- Refletores e laser de medida da distancia Terra-Lua [1] -> telescopio grande no observatorio.
- Globo terrestre para mostrar o eixo inclinado [3] -> kit/globe em close.

## Veiculos da epoca
- Barcos de pesca de madeira dependentes da mare [2] -> modelo v_wif_moon_barco encalhado.

## Animais
- Corais sincronizam a desova com a fase da Lua (ex.: Dipsastraea speciosa no quarto minguante) [5]; vermes marinhos desovam dias depois da lua cheia [6] -> gaivotas e aves da praia em cena.

## Utensilios
- Farol para os barcos na noite escura [2] -> modelo v_wif_moon_farol; lampioes nas casas.
