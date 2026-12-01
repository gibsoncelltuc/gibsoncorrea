# Três jogos novos: terror, "pegue e fuja" e "adote e troque"

De 01/12/2026. Dados da API pública no mesmo dia.

## Contagem

Pelos campeões são **10**: 7 da lista (4 do mundo + 3 do Brasil) + terror + 2 inspirados nos gigantes. Em projetos de jogo são **9**, porque "incremental" e "anime" do Brasil são um jogo só (+1 Aura Lendária).

## Jogo 8: terror

**O que entrou no top 20 de jogadores:** One Block Horrors But Gun. 55 mil simultâneos com 14 dias, 12 milhões de visitas.

- **O que é:** o jogador quebra um bloco que sempre volta, pega material e mais de 90 armas, e sobrevive à noite. É a ideia de "um bloco" do Minecraft com terror e tiro.
- **Onde ele falha:** aprovação de 80%, baixa para um jogo do topo. **Não está entre os 478 que mais faturam**, mesmo com 55 mil jogadores: junta público, ainda não converte. Loja de 56 itens, todos baratos (9 a 2.500 Robux).
- **O nicho inteiro:** 390 jogos ativos, 170 novos em 120 dias, 10 entraram no ranking (6%), mediana de US$ 57 mil brutos por mês para quem entrou.

**O nosso: Legend Nights / Noites das Lendas** (primeira versão escrita em `projeto/terror/`).

- De dia o grupo junta lenha; de noite quem sai da luz da fogueira é caçado.
- **Cada noite é uma lenda brasileira com regra própria:** Curupira (rápido), Mula sem Cabeça (encolhe a luz), Saci (são três), Cuca (noite mais escura), Boitatá (não pode ficar parado). A cada 5 noites vem mais uma criatura.
- **Diferença para os líderes:** cooperativo de verdade (a fogueira é de todos), susto por tensão e sem sangue (idade "leve", abre para mais contas), lendas que nenhum jogo do topo usa.
- **Crescimento:** uma lenda nova por atualização (Lobisomem, Iara, Corpo-Seco, Pisadeira) e depois lendas de outros países (Chupacabra, Llorona, Wendigo).
- Falta: modelos das lendas (hoje são esferas luminosas), sons, abrigo para construir, loja.

## Jogo 9: no caminho do Steal An Egg

**O que é o Steal An Egg:** 445 mil simultâneos, 129 dias de vida, 2º em faturamento, 91% de aprovação, 12 bilhões de visitas, servidor de 7 jogadores.

- O jogador rouba ovos de pets, choca para ganhar pets raros, os pets geram dinheiro, ele melhora a base e treina velocidade numa esteira para **roubar ovos dos outros jogadores**. Tem raridades, tamanhos e mutações.
- Loja de 98 itens, de 1 a 4.999 Robux: pacotes de amostra a 1 Robux, multiplicadores de velocidade, esteiras, ovos limitados.
- **Onde falha:** quem sai da base perde o que tem (frustra os mais novos); vantagem paga de velocidade decide o roubo; tema de ovo já tem 141 cópias "roube um…", das quais só 6 entraram no ranking.

**O nosso: Heist of the Wild / Resgate Selvagem.**

- Em vez de roubar, **resgatar**: bichos raros presos em jaulas no meio do mapa; quem chega primeiro leva para o santuário. Disputa entre jogadores sem tirar o que o outro já conquistou.
- O que é seu fica seu: a base só perde o bicho que ainda está "em transporte".
- Treino de velocidade e de força por minijogo, não só por esteira.
- Mutações de cor e tamanho (aproveita o cruzamento que já existe no motor).
- Servidor de 7 jogadores, como o líder.

## Jogo 10: no caminho do Adopt Me

**O que é o Adopt Me:** 581 mil simultâneos, 9 anos de vida, 5º em faturamento, 86% de aprovação, 45 bilhões de visitas, servidor de 35.

- Adotar e criar pets, **trocar** com outros jogadores, colecionar lendários, montar a casa e brincar de faz de conta. Evento novo quase toda semana.
- Loja pequena, de 22 itens: moeda do jogo (de 9 a 4.140 Robux), experiência em dobro e vaga na central de trocas.
- **Onde falha:** 86% de aprovação, a mais baixa entre os gigantes; golpe em troca é a queixa clássica do gênero; pet raro depende de sorte em ovo; quem chega hoje está 9 anos atrás.

**O nosso: Little Legends / Pequenas Lendas.**

- Adotar filhotes de **criaturas de lendas** (boto, curupira bebê, dragãozinho, kitsune) em vez de cachorro e gato.
- **Troca segura:** os dois lados confirmam duas vezes, com aviso de valor desigual.
- Pet raro por **cuidado e tempo**, não por ovo sorteado (dentro da lei brasileira).
- Cada pet responde com uma frase curta (a fala por IA que já temos).
- Casa e bairro por temporada, para o novato começar junto com todos.

**Honestidade sobre o tamanho:** um jogo do tipo Adopt Me é o mais caro de fazer de todos os dez. Troca entre jogadores, casas, dezenas de pets com animação. O que dá para ter primeiro é o núcleo: adotar, cuidar, crescer, trocar.

## Estado do código

| Jogo | Pasta | Estado |
|---|---|---|
| 8 Noites das Lendas | `projeto/terror/` | Primeira versão escrita, sintaxe conferida |
| 9 Roubo Selvagem (Heist of the Wild) | `projeto/roubo/` | Primeira versão escrita. O roubo foi mantido, com flagrante e seguro; ver `APROVACAO_E_FALHAS.md` |
| 10 Pequenas Lendas | a criar | Só desenho |
