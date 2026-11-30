# Folha 4 - Pesquisa historica: What If Humans Disappeared?

Fontes:
- [1] The World Without Us: https://en.wikipedia.org/wiki/The_World_Without_Us
- [3] Chernobyl Exclusion Zone: https://en.wikipedia.org/wiki/Chernobyl_Exclusion_Zone
- [5] Great Pyramid of Giza: https://en.wikipedia.org/wiki/Great_Pyramid_of_Giza
- [6] Plastic pollution: https://en.wikipedia.org/wiki/Plastic_pollution
- [7] New York City Subway: https://en.wikipedia.org/wiki/New_York_City_Subway

Cada item: fato + [n] da fonte + como vira cena/modelo. Secao sem item trava o render (verificar_pesquisa.py).

## Geografia
- Nova York: sem as bombas, a agua inundaria os tuneis do metro [1][7] -> v_wif_humans_metro, mapa NEW YORK.
- Chernobyl/Pripyat, evacuada em 1986: lobos, veados e cavalos de Przewalski vivem hoje na zona de exclusao [3] -> v_wif_humans_floresta, mapa CHERNOBYL.
- Gize (Egito): a Grande Piramide tem cerca de 4.600 anos [5] -> v_wif_humans_giza, mapa GIZA, EGYPT.

## Cenarios
- Cidade grande hoje, com carros e luzes [1][2] -> v_wif_humans_cidade.
- Bairros viram floresta, ruas racham e afundam, pontes e predios caem com o tempo [1][2] -> v_wif_humans_mata (predios cobertos de mato, ponte de aco caida).

## Ambientacao
- Sem gente, as usinas param e as luzes se apagam; a natureza toma as cidades [2] -> placa DAYS LATER, noite escura.
- Plasticos duram seculos: suporte de latas ~400 anos, linha de pesca ~600 anos [6] -> garrafa em close, placa 500 YEARS.
- PALETA: asfalto #4a4a4e, vidro #6a8aa8, mato #4f7a3a, ferrugem #8a4a2a, paineis de Pripyat #c8c0b0, roda-gigante amarela #f2c919, areia de Gize #dcc48e.

## Vestimentas
- So o cientista narrador (PRO) e pessoas comuns de hoje (POV) no comeco, antes de sumirem [1].

## Objetos da epoca
- Garrafa de plastico (objeto-heroi) e lixeira [6] -> modelos garrafa e lixeira.
- Roda-gigante do parque de Pripyat, que nunca chegou a abrir [3] -> modelo roda.

## Veiculos da epoca
- Carros parados e abandonados na avenida; vagao do metro parado [1][7] -> modelos carro e vagao.

## Animais
- Cachorros e gatos soltos nas ruas [2]; lobo cinzento, corço e cavalo de Przewalski em Chernobyl [3] -> animais 3D da biblioteca.

## Utensilios
- Semaforos apagados, bombas do metro paradas [1][7] -> modelo semaforo.
