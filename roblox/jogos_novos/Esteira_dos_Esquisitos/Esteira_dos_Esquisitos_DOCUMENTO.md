# Esteira dos Esquisitos

**Gênero:** simulação "roube um…" (magnata com roubo).
**Formato que inspira:** Steal a Brainrot (395 mil jogadores, +698% em 24 h) e Steal An Egg (408 mil). No Brasil, é o gênero que mais gasta: 24,5% do país.
**Frase da loja:** "Compre os bichos mais esquisitos da esteira, ganhe dinheiro e roube os dos outros!"

## História
A fábrica de brinquedos do Doutor Parafuso deu defeito, e os brinquedos ganharam vida, todos esquisitos:
- uma torrada que anda;
- um abacaxi de óculos escuros;
- uma meia listrada que dança;
- uma gelatina que pula;
- um sorvete que reclama.

Agora eles passam numa esteira gigante na frente das bases. Quem compra um Esquisito ganha dinheiro por segundo com as palhaçadas dele. Quem não vigia a base perde o Esquisito para o vizinho.

## Enredo (a jornada do jogador)
1. Começa com uma base vazia e US$ 100.
2. Compra Esquisitos baratos na esteira e põe nos pedestais: cada um rende por segundo.
3. Junta dinheiro para os raros, que passam mais rápido e custam mais.
4. Rouba: entra na base de outro, pega um Esquisito (ele vai acima da cabeça) e corre de volta. Se tocarem nele, ele larga.
5. Defende: tranca a base com laser por 60 s (recarrega) e compra torres de travesseiro que empurram os ladrões.
6. Renascer: troca tudo por um multiplicador e uma base maior.

## Cenário
- Um parque industrial colorido: esteira vermelha com ripas amarelas passando o tempo todo pelo meio do mapa.
- 8 bases em volta, cada uma com a cor do dono, muros baixos, pedestais dourados e porta de laser.
- Placa com o placar dos mais ricos.

## Raridade e preço
| Raridade | Exemplos | Renda |
|---|---|---|
| Comum | Torrada Andante, Meia Dançante | US$ 1 a 5/s |
| Raro | Sorvete Reclamão | US$ 15/s |
| Épico | Gelatina Saltitante | US$ 60/s |
| Lendário | Abacaxi de Óculos | US$ 250/s |
| Mítico | o Esquisito do evento da semana | US$ 1.000/s |

Esquisitos **Dourado** e **Arco-Íris** são variações raras do mesmo bicho.

## Momentos "uau"
- **O Mítico entra na esteira:** som, aviso para o servidor todo e luz nele.
- **O roubo:** o Esquisito sobe acima da cabeça e o dono recebe o alerta "ROUBARAM SEU ABACAXI DE ÓCULOS!" (está na prévia).

## Dinheiro (Robux)
- **Passes:** Laser Duplo (tranca por 120 s), Pernas Rápidas (correr 20%) e Pedestal Extra.
- **Produtos:**
  - "Chamar Mítico" (o próximo da esteira é Mítico);
  - escudo de 10 minutos;
  - dinheiro instantâneo.
- **Evento de fim de semana:** um Esquisito exclusivo que só aparece em 2 horas.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Esteira:**
   - os Esquisitos são Models clonados de `ServerStorage`;
   - um laço no servidor move cada um com `PivotTo` a cada Heartbeat;
   - as ripas são texturas que andam (`Texture.OffsetStudsU`).
2. **Comprar:**
   - um `ProximityPrompt` em cada Esquisito;
   - o servidor confere o dinheiro e a distância (regra 8 da skill) e manda o Esquisito andar até o pedestal com `Humanoid:MoveTo`.
3. **Renda por segundo e renascer:** reaproveite o motor dos jogos 1 a 4 em `projeto_completo/motor/` (renda, renascimento, relíquia e baú).
4. **Roubar:** comece do jogo 8 (Roubo Selvagem) em `projeto_completo/roubo/`. Ele já carrega o item acima da cabeça, larga quando é tocado e tem a porta de laser.
5. **Revelação do Mítico:** `Giro.client.luau`, função `cinema(p)`, com a serpente de luz.
6. **Modelos dos Esquisitos:** no Blender, com primitivas (veja a prévia). Os olhos grandes dão a graça. Exporte em FBX.
7. **Salvar:** DataStore seguro, igual ao Estúdio Borrão.

## Prévia
`Esteira_dos_Esquisitos.mp4`, feita no Blender com `previas_9_jogos.py -- esteira`.
