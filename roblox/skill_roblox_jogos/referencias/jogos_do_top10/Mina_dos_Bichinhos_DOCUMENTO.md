# Mina dos Bichinhos

**Gênero:** simulação de coleção (pets que quebram blocos).
**Formato que inspira:** Pet Simulator 99, com 127 mil jogadores. O gênero simulação é o mais jogado do Roblox: 2,1 milhões de jogadores ao mesmo tempo.
**Frase da loja:** "Seus bichinhos quebram cristais, chovem moedas e você choca o Pet Gigante Dourado!"

## História
O Vale dos Cristais é cheio de blocos brilhantes que guardam moedas antigas. Só os **Bichinhos Mineiros**, filhotes fofos de orelha pontuda, conseguem quebrá-los.
O jogador é o novo dono da mina e começa com 1 bichinho. Quanto mais cristal ele quebra, mais ovos compra e mais fundo vai no vale:
- Prado;
- Caverna de Gelo;
- Floresta Doce;
- Vulcão;
- Céu de Neon.

## Enredo
- Cada área nova tem cristais mais fortes, ovos novos e um **Ovo Dourado** escondido.
- No fim de cada área há um **Cristal Chefe** que precisa de todos os bichinhos juntos.
- A meta final: o **Bichinho Arco-Íris Gigante**, que só sai do ovo da última área.

## Cenário
- Campos de grama clara com blocos de cristal coloridos em grade (azul, rosa, roxo, verde e dourado).
- Cada área tem uma cor e uma música.
- Os portões para a próxima área custam moedas.

## Como se joga
- **Laço:** clicar num bloco → os bichinhos correm, pulam e batem → o bloco treme e estoura → as moedas voam para o jogador → as moedas compram ovos → bichinhos melhores quebram mais rápido.
- **Fusão:** 5 iguais viram 1 Dourado, e 5 Dourados viram 1 Arco-Íris.
- **Troca entre jogadores** e quadro com o maior Gigante do servidor.

## Raridade
- Comum, Raro, Épico, Lendário e Mítico.
- Mais o tamanho: normal, **Grande** e **Gigante**.

## Momentos "uau"
- **A chuva de moedas** quando o grupo quebra uma fileira inteira (está na prévia).
- **O Ovo Dourado:** cai do céu, treme, explode e o pet gigante pula fora (está na prévia).

## Dinheiro (Robux)
- **Passes:** +2 bichinhos equipados, Moedas 2x, Ovo Triplo (choca 3 de uma vez, pagando com moedas do jogo) e Auto-Quebrar.
- **Produtos:** Bichinho Exclusivo da semana vendido direto, sem sorteio, e poção de moedas. Ovos só com moedas ganhas jogando: **sem sorteio pago**.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Motor de simulador:** `projeto_completo/motor/`, que já tem moedas, renascimento, mundos, baús, relíquia e roleta (é o motor dos jogos 1 a 4).
2. **Áreas:** `Mundos.server.luau` (tabela `TEMAS` com cor e preço do portão).
3. **Bichinhos que seguem e atacam:**
   - formação em círculo atrás do jogador (`AlignPosition`);
   - ao clicar num bloco, cada bichinho vai até ele e "pula" com tween de altura;
   - o dano no bloco é calculado no servidor.
4. **Bloco que estoura:** tween de escala (1 → 1,15 → 0), `VFX.golpe` para o estouro e moedas como Parts douradas voando com tween até o jogador.
5. **Ovos e revelação:** `Giro.server.luau` e `Giro.client.luau`. O Gigante usa o cinema com serpente.
6. **Ovo Dourado:** `Construir.luau` para o ovo "cair montando".
7. **Modelos:**
   - bichinho no Blender: esfera, orelhas de cone e olhos (veja a função `bichinho` da prévia);
   - o Gigante é o mesmo modelo com `Scale` 3 e material dourado.

## Prévia
`Mina_dos_Bichinhos.mp4`, feita no Blender com `previas_9_jogos.py -- mina`.
