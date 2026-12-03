# Itens de avatar (UGC) nos nossos jogos

De 03/12/2026. Ideia tirada do reel de rapositia ("fiz 10 mil Robux vendendo UGC"). Regras conferidas na documentação do Roblox nesta data.

## Como o dinheiro entra

| Onde o item é vendido | Criador do item | Dono do jogo | Roblox |
|---|---|---|---|
| No Mercado do Roblox | 30% | — | 70% |
| **Dentro do jogo** | 30% | **40%** | 30% |

- **Item próprio vendido no próprio jogo: ficamos com 70%** (30% de criador + 40% de dono do jogo).
- **Item de outro criador vendido no nosso jogo: ficamos com 40%** sem ter feito o item. Dá para pôr na loja itens populares que combinam com o tema.
- Para criar e vender item: conta com identidade verificada por documento. Taxa de envio de 80 Robux por item (500 se o item brilha; 200 para fundo de avatar), mais a taxa de publicação, que o próprio painel mostra na hora.

## O que já está no código, nos 9 jogos

**Loja de visual** (`LojaAvatar.server.luau` e `LojaAvatar.client.luau` em cada projeto):
- botão "LOJA DE VISUAL" no canto da tela;
- vitrine com foto, nome e preço de cada item;
- **PROVAR** veste o item no personagem na hora; **TIRAR TUDO** volta ao visual original;
- **COMPRAR** abre a compra oficial do Roblox, sem sair do jogo.

Falta só a lista de itens: são os números que aparecem no link de cada item no Mercado.
- Nos 4 jogos do motor, a lista vai em `Avatar = { ... }` no arquivo do jogo.
- Nos outros, a lista vai em `ITENS` no topo do `LojaAvatar.server.luau`.
- Com a lista vazia, o botão não aparece.

## Itens com o tema de cada jogo (para criar)

| Jogo | Itens próprios |
|---|---|
| Raise an Alpha | Orelhas de lobo, rabo de lobo, colar de presa, capa de pele do alfa |
| Catch the Kraken | Chapéu de pescador, tentáculo de kraken nas costas, vara de pesca nas costas |
| +1 Aura Lendária | Aura brilhante de cada herói (é o item que mais vende entre jogos de anime) |
| Rei do Bairro | Avental, boné de feirante, carrinho de picolé nas costas |
| Flop Fighters | Luvas de boxe, faixa de campeão, cinturão |
| Cub to King | Máscara de cada espécie (coelho, raposa, lobo, urso, leão) |
| Noites das Lendas | Gorro do Saci, chapéu de palha do Curupira, tocha nas costas |
| Roubo Selvagem | Ovo nas costas, máscara de ladrão, mochila de ovos |
| Pequenas Lendas | Mini Botinho, Dragãozinho e Fênix no ombro |

Itens de ombro e de costas que lembram o jogo são os mais fáceis de vender, porque o jogador leva o jogo para outros mundos e faz propaganda dele.
