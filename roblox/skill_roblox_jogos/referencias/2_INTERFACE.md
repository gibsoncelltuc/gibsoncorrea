# 2. Interface (loja, roleta, cartões e avisos)

O reel mostra o antes e o depois: um "mapa vazio" com botão cinza "Buy" contra uma loja colorida com cartões ESPADA 250 e AURA 999, ícones grandes e bordas grossas.
É isso que separa o jogo amador do jogo do topo.

## Receita visual (usada em `codigo/cliente/Giro.client.luau`)
- **Cores por raridade** (iguais em todo o jogo):
  - Comum: 170,180,195
  - Incomum: 90,210,110
  - Raro: 70,160,255
  - Épico: 180,90,255
  - Lendário: 255,80,40
  - Mítico: 255,220,90
- **Painel escuro** (22,24,36) com borda colorida grossa (UIStroke de 3) e cantos arredondados (UICorner).
- **Funções auxiliares** que deixam tudo padronizado:
  - `cantos(obj, raio)`
  - `borda(obj, cor, espessura)`
  - `texto(pai, txt, tamanho, cor)`: fonte FredokaOne com contorno preto.
- **Botão principal verde** (76,175,80), **botão de compra azul** (0,170,255) e **botão de abrir vermelho** (255,70,90) com selo amarelo de contagem.
- **Cartão:** fundo na cor da raridade, nome do prêmio grande e nome da raridade embaixo.

## Roleta em fita (como o reel de jaosalgado)
1. O servidor sorteia o prêmio e devolve o resultado (RemoteFunction `Giro` com ação "girar").
2. O cliente monta uma fita de 40 cartões aleatórios e coloca o prêmio certo na posição 34.
3. Um tween de 5,2 s com `EasingStyle.Quint` e `Out` leva a fita até o cartão 34, com um deslocamento aleatório pequeno (`math.random(-36, 36)` px) para não parar sempre no meio.
4. A agulha "bate" a cada cartão que passa: ela engorda por 0,08 s (no RenderStepped).
5. Ao parar, o cartão vencedor pula com UIScale 1 → 1,12 (EasingStyle.Back) e entra a revelação certa para a raridade (veja `3_EFEITOS.md`).

## Celular primeiro
- Botões nos cantos com no mínimo 56 px de altura e nada no meio da tela.
- Exemplo: botão de giro em `UDim2.new(0,12,0,64)`, botão CORTE em `UDim2.new(1,-212,1,-230)` (acima do pulo).
- Use `UIAspectRatioConstraint` nos cartões e `UIScale` para animar, nunca o `Size` (mudar o Size bagunça o layout).
- Os textos vêm em PT e EN, escolhidos pelo idioma do jogador (`PT = string.sub(plr.LocaleId, 1, 2) == "pt"`).
- O botão só aparece quando faz sentido. Exemplo: CORTE só com o atributo `Katana`, e o selo só quando há giros.

## Avisos
- Mensagem curta no balão de fala ou num cartão no topo, por RemoteEvent (`AvisoReliquia`).
- Some em 2,5 s. Nunca use janela que trava o jogo.

## Lojas
- Os IDs de produto ficam numa linha só no topo (`PRODUTO_GIROS = 0`). Sem ID, o botão de compra some sozinho.
- O `ProcessReceipt` fica num script só por jogo. Para dar o produto da roleta, ele chama o BindableEvent `DarGiros`.
