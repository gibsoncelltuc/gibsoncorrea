# Recebimento no Brasil: real, conta internacional e cripto

Versão 1, de 01/12/2026. Regras conferidas nesta data nas páginas oficiais do Roblox e do processador de pagamento, e em fontes brasileiras de imposto. Não é parecer contábil.

---

## Resumo

| Pergunta | Resposta |
|---|---|
| Dá para receber em real? | **Sim, direto.** O processador do Roblox converte e deposita em conta brasileira no seu nome |
| Dá para receber em dólar numa conta internacional? | **Talvez.** O dólar por transferência existe para o Brasil; para conta dos EUA (tipo Wise ou Nomad) só dá para confirmar no cadastro do portal. O ganho é de cerca de 1 ponto percentual |
| Dá para receber em cripto? | **Não.** O Roblox não paga em cripto nem em stablecoin. Dá para comprar cripto depois de receber |
| O imposto muda conforme a rota? | Não. Retenção dos EUA e carnê-leão são iguais em qualquer rota |
| Quanto sobra? | Cerca de 70% do bruto (80% abaixo de US$ 1.000 por mês). Conta completa em `LACUNAS_ROBLOX.md`, seção 8 |
| O que está mudando? | O Roblox Wallet (pagamento diário em dólar) começa em dezembro de 2026 só nos EUA. Outros países em 2027 |

---

## 1. Como o dinheiro sai do Roblox hoje

O jogo vende em Robux. O saque (DevEx) troca Robux ganhos por dinheiro, e quem paga é a Tipalti, processadora contratada pelo Roblox.

| Etapa | Regra | Prazo |
|---|---|---|
| Venda no jogo | O criador fica com 70% dos Robux | Aparece no saldo de Robux ganhos em até 24 horas |
| Pedido de saque | Mínimo de 30.000 Robux ganhos (US$ 114). Um saque concluído por mês | Você escolhe o dia |
| Análise do Roblox | Confere se os Robux são legítimos | Cerca de 10 dias úteis no primeiro saque; 5 nos seguintes |
| Retenção dos EUA | O Roblox desconta antes de mandar para a Tipalti | No mesmo passo |
| Pagamento pela Tipalti | Conforme a forma escolhida no portal | 0 a 3 dias úteis |
| Carnê-leão | Imposto do mês do recebimento | Até o último dia útil do mês seguinte |

- Taxa do saque: US$ 0,0038 por Robux. Para compra de jogador dos EUA com 18+ verificado: US$ 0,0054.
- No primeiro saque chega um e-mail para criar a conta no portal da Tipalti. **Tem uma semana para completar**, senão o pedido é recusado e os Robux voltam.
- Depois de enviado, o pedido não pode ser cancelado.

---

## 2. O que deixar pronto antes do primeiro saque

1. Conta do Roblox com idade verificada (18+), e-mail verificado e verificação em duas etapas.
2. Formulário fiscal em **Creator Hub > Finances > Taxes**: W-8BEN com CPF. Sem formulário válido, a retenção é de 24% sobre tudo.
3. Conta bancária **no seu nome, escrito igual ao do cadastro**. Nome diferente trava o pagamento.
4. Decidir a rota (seção 3) antes de abrir o portal da Tipalti.
5. Acesso ao Carnê-Leão Web (conta gov.br) para lançar cada recebimento.
6. Guardar de cada saque: valor bruto, retenção, data e comprovante. No começo do ano o Roblox emite o formulário 1042-S com o total.

---

## 3. Rotas de recebimento

Para quem mora no Brasil, a Tipalti lista: transferência bancária local em reais, wire em reais ou em dólar, cheque em dólar e PayPal.

Valores no bolso por mês, pessoa física, jogo mundial, dólar a R$ 5,57:

| Rota | Bruto US$ 1.000 | Bruto US$ 5.000 | Bruto US$ 55.000 | Câmbio e taxas |
|---|---|---|---|---|
| **A. Transferência local em reais** (a Tipalti converte) | R$ 4.467 a 4.518 | R$ 20.454 a 20.710 | R$ 214.506 a 217.320 | 2,3% a 3,4% + taxa fixa |
| B. Wire em reais (a Tipalti converte) | R$ 4.386 a 4.436 | R$ 20.373 a 20.628 | R$ 214.426 a 217.238 | 2,3% a 3,4% + taxa fixa maior |
| C. Wire em dólar para banco brasileiro | R$ 4.309 a 4.444 | R$ 20.110 a 20.803 | R$ 211.837 a 219.507 | 1,4% a 4,4% + tarifas |
| D. Dólar para conta internacional no seu nome | R$ 4.535 a 4.581 | R$ 20.708 a 20.941 | R$ 217.086 a 219.644 | 1,4% a 2,4% + taxa fixa pequena |
| E. PayPal | R$ 4.185 a 4.483 | R$ 18.960 a 20.448 | R$ 197.850 a 214.221 | 3,5% a 9,9% |

- **O que é oficial:** a Tipalti cobra de 1,9% a 3% para converter em moeda local, mais uma taxa fixa por saque que depende da forma de pagamento. Prazos: transferência local em 3 dias úteis; wire em até 1 dia útil, com mínimo de US$ 25.
- **O que é suposição minha:** as taxas fixas (US$ 5, 20, 26 e 1), o spread dos bancos e a tarifa da conta internacional. A taxa fixa real aparece no portal na hora de escolher.
- **Leitura:** a diferença entre a melhor e a pior rota séria (A a D) é de 1% a 2% do valor. O PayPal é a pior.
- **Recomendação:** começar pela rota A. É a mais simples, cai em real na sua conta e não depende de nada que eu não consegui confirmar. Quando os valores crescerem, testar a D.
- Cheque em dólar existe, mas não serve para quem mora no Brasil.

---

## 4. Conta internacional em dólar

**Como seria:** no portal da Tipalti, escolher receber em dólar numa conta dos EUA em seu nome (os dados que Wise, Nomad e similares fornecem).

**O que sei:**

- Um criador do Reino Unido relatou no fórum oficial que recebeu assim na Wise, com taxa fixa de US$ 1.
- Ele avisou que, se a opção de país do pagamento não aparece no portal, é preciso pedir ao suporte do Roblox.
- A tabela da Tipalti para o Brasil lista wire em dólar, mas não lista a transferência americana (ACH). **Não consegui confirmar se o portal aceita, para residente no Brasil, uma conta nos EUA.** Só o cadastro mostra.

**Imposto e regras no Brasil:**

- O carnê-leão é devido no mês em que o dinheiro foi creditado, **trazido ou não para o Brasil**. Deixar lá fora não adia imposto.
- Enquanto o dólar fica em conta sem rendimento no exterior, a variação do câmbio não é tributada.
- **Ao trazer para o Brasil, a Receita entende que a variação do câmbio desde o recebimento é tributada, a partir de 15%.** Se o dólar subiu entre receber e trazer, paga sobre a diferença.
- IOF na entrada: 0,38%.
- A conta entra na declaração anual, em Bens e Direitos. Acima de US$ 1 milhão no exterior há declaração ao Banco Central.

**Quando compensa:** para pagar custos em dólar (assinatura de IA, anúncio, ferramentas) sem converter duas vezes, ou para guardar parte em dólar. Para trazer tudo todo mês, o ganho sobre a rota A é pequeno.

---

## 5. Cripto

- **O Roblox não paga em cripto.** A página de formas de pagamento da Tipalti e o anúncio do Roblox Wallet não citam cripto nem stablecoin.
- A Tipalti tem um produto de pagamento em stablecoin (USDC e USDT), mas só para empresas clientes dos EUA que o habilitem. O Roblox não oferece essa opção no saque.
- **O caminho legal é em duas etapas:** receber em real (ou dólar) e depois comprar a cripto numa corretora brasileira.

**Regras brasileiras em 2026:**

| Ponto | Regra |
|---|---|
| Imposto de renda | A Receita trata cripto, inclusive stablecoin, como bem. O ganho na venda paga de 15% a 22,5% |
| Isenção | Ganho isento se as vendas de cripto no mês não passam de R$ 35 mil |
| IOF | Comprar stablecoin não é câmbio por si só (Solução de Consulta Cosit 218/2026). Um decreto com IOF de 3,5% foi cogitado e não tinha saído até outubro de 2026 |
| Banco Central | A Resolução 521 enquadrou operações com stablecoin nas regras do mercado de câmbio |
| Declaração | Entra em Bens e Direitos; há obrigações próprias de informação à Receita |

- **Cripto não reduz imposto.** O carnê-leão e a retenção dos EUA incidem no recebimento do Roblox, antes de qualquer compra de cripto.
- Riscos: quebra de corretora, erro de endereço na transferência, regra mudando.
- **Nunca vender Robux, itens ou conta por fora**, em real, dólar ou cripto. O Roblox lista "trocar Robux por dinheiro fora do DevEx" como motivo de recusa do saque e de banimento.

---

## 6. Roblox Wallet: o que muda

Anunciado em 11/09/2026.

| Ponto | Regra |
|---|---|
| O que é | Conta financeira dentro do Creator Hub. Os ganhos caem em dólar automaticamente, todo dia útil, sem pedido e sem espera mensal |
| Quem entra primeiro | Criadores dos EUA, 18+, pessoa física, a partir de dezembro de 2026. É opcional |
| Outros países | Em 2027, junto com grupos e empresas, com opção de receber em moeda local |
| Cartão | O Roblox Card gasta o saldo da Wallet em qualquer lugar que aceite cartão. Lançamento em mercados selecionados em 2027 |
| DevEx | Continua nos EUA até meados de 2027 e por mais tempo nos outros países. O fim em cada região será avisado |
| Cripto | Não citado |

**Para o Brasil hoje:** nada muda; segue o saque mensal. O anúncio não cita o Brasil nem dá data. Quando chegar, deve acabar com a espera de um mês e com o mínimo por saque.

---

## 7. Faturamento e desempenho: onde ver e o que acompanhar

**No painel do Roblox:**

| Onde | O que mostra |
|---|---|
| Creator Dashboard > o jogo > Monetization > Overview | Receita por hora e por dia (produtos, passes, comissões), taxa de conversão, pagantes, ARPPU (receita por pagante), ARPDAU (receita por jogador ativo) |
| Creator Hub > Finances | Saldo de Robux ganhos (com até 24 horas de atraso), botão de saque, histórico |
| Creator Hub > Finances > Taxes | Formulário fiscal, retenção de cada saque e o 1042-S do ano |

**De Robux até o bolso** (pessoa física, jogo mundial):

| Robux ganhos no mês | Bruto no saque | No bolso |
|---|---|---|
| 30.000 (mínimo) | US$ 114 | US$ 88 = R$ 488 |
| 100.000 | US$ 380 | US$ 303 = R$ 1.689 |
| 263.158 | US$ 1.000 | US$ 806 = R$ 4.490 |
| 1.000.000 | US$ 3.800 | US$ 2.852 = R$ 15.885 |
| 5.000.000 | US$ 19.000 | US$ 13.506 = R$ 75.230 |
| 10.000.000 | US$ 38.000 | US$ 26.824 = R$ 149.412 |
| 50.000.000 | US$ 190.000 | US$ 133.369 = R$ 742.866 |

**Quantos jogadores simultâneos para cada meta de bolso por mês:**

| Nicho | Cada 1.000 jogadores valem (bruto) | R$ 5 mil | R$ 20 mil | R$ 100 mil |
|---|---|---|---|---|
| Sobrevivência animal | US$ 28 mil | 40 | 173 | 905 |
| Defesa de torre | US$ 23 mil | 48 | 211 | 1.102 |
| "Crie um…" | US$ 14 mil | 79 | 347 | 1.810 |
| Boneco de pano com luta ou poderes | US$ 14 mil | 79 | 347 | 1.810 |
| Magnata | US$ 10 mil | 111 | 485 | 2.534 |
| Incremental | US$ 8 mil | 139 | 607 | 3.168 |
| Boneco de pano livre (playground) | US$ 3 mil | 371 | 1.618 | 8.448 |

É a média do nicho, com os líderes dentro. Um jogo novo costuma render menos por jogador; tratar como piso de jogadores, não como promessa.

**Controle mensal:** a planilha `roblox/controle_faturamento.csv` tem uma linha por mês: Robux ganhos e sacados, bruto, retenção, líquido recebido, cotação do carnê-leão, imposto, abatimento, DARF, bolso, e os números de desempenho (jogadores ativos, pico de simultâneos, pagantes, conversão, ARPPU).

**Contas prontas:**

```
cd roblox/radar
python3 bolso.py 5000        # quanto sobra de US$ 5.000 brutos, no CPF e na empresa
python3 pagamentos.py        # rotas, Robux até o bolso e metas de jogadores
python3 campeoes.py          # campeões de cada mercado
```

---

## 8. O que não consegui confirmar daqui

- A taxa fixa de cada forma de pagamento. Só aparece dentro do portal da Tipalti.
- Se o portal aceita, para quem mora no Brasil, uma conta em dólar nos EUA.
- O custo de conversão de cada banco ou conta internacional; ver no aplicativo antes de converter.
- Quando o Roblox Wallet chega ao Brasil.
- O enquadramento fiscal definitivo (CPF ou empresa, abatimento do imposto dos EUA, variação cambial). É assunto para contador antes do primeiro saque grande.

---

## 9. Fontes

- Saque, taxa, requisitos e prazos: https://create.roblox.com/docs/production/monetization/developer-exchange
- Portal de pagamento e taxa de conversão de 1,9% a 3%: https://create.roblox.com/docs/production/monetization/devex-portal
- Formas de pagamento da Tipalti por país (Brasil): https://help.tipalti.com/hc/en-us/articles/31314361313815-Payment-methods-coverage-US-ROW
- Imposto no saque: https://create.roblox.com/docs/production/monetization/tax-information
- Roblox Wallet e Card: https://devforum.roblox.com/t/introducing-roblox-wallet-and-card-get-paid-faster/4865505
- Relato de recebimento em conta Wise em dólar: https://devforum.roblox.com/t/uk-devex-wise-usd-via-ach-direct-deposit-great-idea/4164943
- Stablecoin na Tipalti (só clientes dos EUA): https://tipalti.com/mass-payments/
- Trazer dinheiro do exterior, variação cambial e IOF de 0,38%: https://carvalhobarros.adv.br/blog/artigos/trazer-dinheiro-do-exterior-para-o-brasil-imposto
- Royalty do exterior no carnê-leão e abatimento do imposto dos EUA: https://mistrelloassessoria.com.br/insights/royalties-do-exterior-no-cpf-1042-s-e-carne-leao/
- Stablecoin: Resolução BCB 521, imposto e IOF: https://www.barbieriadvogados.com/o-paradoxo-das-stablecoins-quando-o-real-digital-encontra-o-iof/ e https://valorinveste.globo.com/mercados/cripto/noticia/2026/11/12/criptos-de-dolar-pagam-iof-receita-esclarece-quando-imposto-pode-ser-cobrado.ghtml
- Tarifas do PayPal no Brasil: https://wise.com/br/blog/taxas-paypal
- Métricas de monetização do painel: https://create.roblox.com/docs/production/analytics/monetization
- Dólar de 30/11/2026: https://www.infomoney.com.br/mercados/dolar-hoje-abertura-fechamento-comercial-turismo-30112026/
