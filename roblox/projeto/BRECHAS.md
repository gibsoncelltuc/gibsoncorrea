# Brechas dos líderes e como fechamos nos nossos jogos

De 01/12/2026. Junta as três bases: o que o Roblox oferece, o que os 50 primeiros fazem, e onde eles deixam a desejar.

## O que deu para medir

| Medida (50 que mais faturam) | Resultado | Leitura |
|---|---|---|
| Aprovação mediana | 92% | **Os líderes são bem avaliados.** A brecha não é "jogo ruim" |
| Abaixo de 85% de aprovação | 7 de 50; nenhum abaixo de 75% | Os menos aprovados: Prior Extinction (79%), ABA (81%), Bloodlines (82%), FERAL (83%), The Strongest Battlegrounds (84%) |
| Item de 10.000 Robux ou mais (20 primeiros) | 7 de 20 | Preço de baleia |
| Sem nenhum item até 25 Robux (20 primeiros) | 4 de 20 | Entrada cara |
| Criados nos últimos 120 dias | 7 de 50 em faturamento; 14 de 50 em jogadores | O topo de faturamento é de jogo antigo |
| Idade mediana | 3,3 anos | Jogo antigo carrega sistema acumulado: difícil para quem chega |
| Jogos brasileiros entre os 478 do mundo | zero | Ninguém faz conteúdo brasileiro no topo |

O que **não** deu para medir daqui: as reclamações escritas dos jogadores. O Roblox não tem área pública de avaliação com texto. As brechas da próxima tabela marcadas como "leitura" são minhas, do que os dados e o gênero indicam; confirmar com os primeiros jogadores.

## Brechas e a nossa resposta

| # | Brecha dos líderes | Base | Como fechamos | Estado |
|---|---|---|---|---|
| 1 | Sorteio pago e item de 10 mil Robux | Medido | Sem sorteio pago; teto de 4.999; tudo alcançável jogando | Feito |
| 2 | Primeira compra cara | Medido | Pacote de entrada de 19 Robux | Feito |
| 3 | Jogo antigo assusta o novato (anos de sistema acumulado) | Medido (idade) + leitura | Tutorial de 60 segundos e uma dica por vez na tela | Feito |
| 4 | Fim de jogo raso nos jogos de massa novos | Leitura | Marcos a cada 25, renascer sem teto, talento sem limite, coleção de filhotes | Feito no motor |
| 5 | Pouco motivo para voltar amanhã | 5 de 20 citam recompensa diária | Presente de 7 dias, missões do dia, renda fora do jogo | Feito no motor |
| 6 | Conteúdo brasileiro inexistente | Medido | Tudo em português, temas brasileiros (Rei do Bairro), festas do calendário | Idioma feito; festas a fazer |
| 7 | Jogos de luta e sobrevivência menos aprovados (79% a 84%) | Medido | Luta sem sangue e com regra que muda; sobrevivência com bando que ajuda em vez de só punir | Primeira versão |
| 8 | Cópias sem identidade | Leitura | Um elemento exclusivo por jogo (`DIFERENCIAIS.md`) | Parte feita |
| 9 | Códigos e prêmios só para quem acompanha rede social | Leitura | Código visível dentro do jogo a cada meta de curtidas | Feito no motor |
| 10 | Quem não paga fica sem reconhecimento | Leitura | Placar, coleção e nome do filhote para todos; VIP só acelera | Feito no motor |
| 11 | Perda de progresso | Leitura | Salvamento a cada minuto e na saída. Falta cópia de segurança | Parte feita |
| 12 | Presente para amigo (12 dos 20 têm; os pequenos não) | Medido | Comprar pacote para outro jogador | A fazer |

## O que entrou no código nesta rodada

- **Códigos de resgate** no motor, um uso por jogador (`WELCOME` e `BRASIL` de início).
- **Passe VIP:** +50% de renda e etiqueta `[VIP]` no nome.
- A renda agora aceita bônus de vários scripts ao mesmo tempo (talento e VIP se multiplicam).

## O que falta

1. Presente para amigo.
2. Cópia de segurança do salvamento.
3. Festas brasileiras e evento semanal.
4. Levar códigos, VIP, presente diário e missões para a luta e a sobrevivência (hoje só o motor tem).
5. Servidor de 6 a 8 jogadores: é ajuste do jogo no Studio, não de código.
