# Diferenciais: o que cada jogo tem que os outros não têm

De 01/12/2026. As dores abaixo são leitura minha do gênero, somada ao que o radar mostrou (loja dos jogos do ranking, aprovação, idade indicada). Não fiz pesquisa de opinião com jogadores; validar com os primeiros testes.

## As dores que os jogadores mais repetem, e a nossa resposta

| Dor | Resposta em todos os nossos jogos |
|---|---|
| "Zerei em dois dias, não tem mais o que fazer" | Evolução sem teto: marcos que dobram a renda a cada 25 unidades, renascimento sem limite e camadas novas acima dele |
| "Só ganha quem paga" | Nada de sorteio pago. O que se compra acelera, não tranca conteúdo. Tudo pode ser alcançado jogando |
| "Perdi meu progresso" | Salvamento a cada minuto e na saída, com cópia de segurança |
| "Saí e não ganhei nada" | Renda fora do jogo, presente diário de 7 dias, missões do dia |
| "É cópia do outro jogo" | Um elemento exclusivo por jogo (abaixo), que vira o assunto dos vídeos |
| "No celular é ruim" | Botões grandes, tudo com um toque, interface feita primeiro para celular |
| "Jogo sozinho e é chato" | Algo para fazer junto em cada jogo: visitar, trocar, cooperar |

## O elemento exclusivo de cada jogo

| Jogo | O que só ele tem | Por que cresce 10 a 100 vezes |
|---|---|---|
| **Crie um Bando Selvagem** | **O bicho responde e lembra do bando.** Cada bicho tem nome, humor e uma frase própria gerada na hora. **Cruzamento:** dois bichos geram um filhote com cores misturadas, sem repetição | Combinações de cor e espécie praticamente infinitas; cada jogador tem um bando que ninguém mais tem, bom para vídeo |
| **Pesque Bichos Raros** | **Aquário vivo:** o que você pesca nada no seu lote e cresce. **Peixe do dia:** uma espécie que só aparece naquele dia, igual para o mundo todo | Calendário de espécies sem fim; motivo para voltar todo dia |
| **+1 Aura de Herói** | **Fusão de heróis:** dois heróis viram um terceiro com poderes somados. **Torre sem fim:** andares infinitos, placar mundial por andar | Fusões em árvore e torre sem teto dão meta eterna |
| **Meu Mercadinho** | **Rua viva:** clientes andam pela rua e escolhem a loja com melhor atendimento; os lotes vizinhos disputam. **Cardápio brasileiro** que muda por região e por festa (junina, carnaval, Copa) | Eventos do calendário brasileiro, um por mês |
| **Ragdoll Arena** | **Arena que muda a cada 3 minutos:** gravidade baixa, chão de gelo, vento, cama elástica. **Replay da queda** em câmera lenta para compartilhar | Cada regra nova é uma atualização barata e um vídeo novo |
| **Wild Survival** | **Você nasce filhote e a história é sua:** estações do ano, clima, migração. **Bando com papéis** (líder, batedor, caçador) e território marcado | Espécies, biomas e estações se multiplicam; servidor de bando segura o público por meses |

## Evolução sem limite (o que já está no código e o que vem)

| Camada | Estado |
|---|---|
| Comprar unidades com preço crescente | Feito |
| Marco a cada 25 unidades: a renda daquele item dobra, para sempre | **Feito agora** |
| Números até 10^51 na tela | **Feito agora** |
| Renascer com bônus permanente, sem teto | Feito |
| Segunda camada acima do renascimento (era, galáxia, dinastia) | A fazer |
| Talento Instinto sem limite (+25% por nível, cada nível custa 3 vezes mais) | Feito |
| Cruzamento: filhote único de cor misturada a cada 10 minutos | Feito |
| Coleção: bônus por espécie descoberta e por mutação | A fazer |

## Ordem para construir os diferenciais

1. Bando Selvagem: nome e humor de cada bicho, depois cruzamento.
2. Segunda camada de renascimento e árvore de talentos no motor (serve aos 4 jogos).
3. Arena que muda de regra, no jogo de luta.
4. Estações e bando com papéis, na sobrevivência.
5. Peixe do dia, fusão de heróis, rua viva.

Cada item só entra depois do jogo rodar no Studio, para não empilhar código não testado.
