# Aprovação dos líderes, onde falham e a nossa proposta, nos 10 jogos

De 01/12/2026. A aprovação é medida (curtidas ÷ votos, API pública). As falhas marcadas "leitura" são interpretação minha; o Roblox não publica reclamação escrita.

| # | Nosso jogo | Líder de referência | Aprovação | Onde falha | Nossa proposta | Estado |
|---|---|---|---|---|---|---|
| 1 | Raise an Alpha | Raise a Baby (74º) | **78%** | Medido: a aprovação mais baixa do formato. Leitura: a fala livre do bebê cansa e limita a idade | Fala curta e segura, cruzamento com filhote único, talento sem limite | Código escrito |
| 1 | | Raise A Catboy (79º) | 87% | Leitura: pouco para fazer depois das primeiras horas | Marcos, missões, coleção | Código escrito |
| 2 | Cub to King | FERAL (22º) | **83%** | Medido: aprovação baixa. Leitura: novato morre cedo para jogador grande | Bando que cura, predador só persegue quem é menor, estações | Primeira versão |
| 2 | | Creatures of Sonaria (28º) | 92% | Leitura: 6 anos de sistemas, difícil de entrar; loja de quase 300 itens | Começo simples, espécie por nível | Primeira versão |
| 3 | Flop Fighters | Realistic Ragdoll MMA (93º) | **75%** | Medido: a pior aprovação da lista | Sem sangue, regra da arena muda a cada 3 minutos, bonecos de treino | Primeira versão |
| 3 | | Hyper Realistic Ragdoll (64º) | 92% | Medido: 72 mil jogadores e só US$ 3 mil por 1.000, quase não converte | Progressão (poder, pisão) dá motivo para comprar | Primeira versão |
| 4 | Catch the Kraken | Fish It! (110º) | **83%** | Medido: aprovação baixa com 1,6 milhão de votos | Aquário vivo, peixe do dia, sem sorteio pago | Código no motor; exclusivos a fazer |
| 4 | | Fish for Secret Animals (82º) | 93% | Leitura: é moda de 29 dias, sem fundo | Evolução sem teto do motor | Código escrito |
| 5 e 6 | +1 Aura Lendária | Anime Brawlers (205º) e Anime Champions X (51º) | 94% e 95% | Bem aprovados. Medido: nenhum é brasileiro; usam marcas de anime de terceiros | Heróis originais, em português, fusão e torre sem fim | Código no motor; exclusivos a fazer |
| 7 | Rei do Bairro | Restaurant Tycoon 3 (212º) | 95% | Bem aprovado. Medido: zero conteúdo brasileiro | Comidas e festas brasileiras, rua viva | Código no motor; exclusivos a fazer |
| 7 | | Steal a Brazil (fora do ranking) | 95% | Medido: 1,5 mil jogadores, não fatura | Loja com escada de preço completa | Código escrito |
| 8 | Noites das Lendas | One Block Horrors But Gun | **80%** | Medido: 55 mil jogadores e fora dos 478 que faturam | Cooperação na fogueira, lenda nova a cada noite, loja a fazer | Primeira versão |
| 8 | | 99 Nights in the Forest (12º) | 91% | Leitura: sempre a mesma floresta e o mesmo monstro | Cada noite com regra diferente | Primeira versão |
| 9 | Roubo Selvagem | Steal An Egg (2º) | 91% | Leitura: quem é roubado só perde | **Roubo mantido** + flagrante + seguro (abaixo) | Primeira versão |
| 9 | | Steal a Brainrot (20º) | 85% | Medido: aprovação mais baixa que a do Steal An Egg | Mesmo | Primeira versão |
| 10 | Pequenas Lendas | Adopt Me (5º) | 86% | Medido: a mais baixa entre os dois gigantes. Leitura: golpe em troca, pet raro por sorte | Troca com dupla confirmação, raro por cuidado e tempo | Só desenho |
| 10 | | Brookhaven (14º) | 86% | Leitura: sem progressão | Coleção e crescimento do pet | Só desenho |

## Jogo 9 revisto: o roubo fica

Você tem razão: o Steal An Egg tem 91% de aprovação com 4,8 milhões de votos, então roubar é o que atrai. Tirei a ideia de trocar roubo por resgate. Ficou assim, em `projeto/roubo/`:

| Mecânica | Como funciona |
|---|---|
| Pegar | Ovos selvagens nascem no centro; leva para a base e eles rendem moedas por segundo |
| **Roubar** | Entra na base de outro jogador e leva um ovo dele |
| Fuga | Quem carrega ovo anda 15% mais devagar |
| **Flagrante** | Qualquer jogador que tocar no ladrão devolve o ovo ao dono e ganha prêmio |
| **Seguro** | Se o ladrão conseguir entregar, um ovo da mesma raridade aparece brilhando no centro, e só a vítima pode pegar por 90 segundos |
| Escudo | 60 segundos ao entrar e 45 depois de cada roubo sofrido |
| Ladrão que sai do jogo | O ovo volta para o dono |
| Velocidade | Comprada com moedas do jogo, sem limite de nível |

Raridades: comum, raro, épico, lendário. Servidor de 8 bases.

## O que falta para fechar tudo

1. Escrever o jogo 10 (Pequenas Lendas).
2. Exclusivos ainda sem código: peixe do dia, fusão e torre, rua viva, replay da queda.
3. Loja, presente diário, missões e códigos nos jogos fora do motor (luta, sobrevivência, terror, roubo).
4. Modelos, sons e mapas, depois do primeiro teste no Studio.
