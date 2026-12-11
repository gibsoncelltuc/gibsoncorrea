# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 05:37:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 55 | 25 | 0,48 | 121,25 | **+1,25** | +1,04% | -0,56 | +1,81 | -0,9% (mín -0,9%, máx +1,5%) | 18% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 18 | 8 | 0,16 | 120,06 | **+0,06** | +0,05% | -0,56 | +0,62 | -0,9% (mín -0,9%, máx +1,5%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 7 | 3 | 0,09 | 119,90 | **-0,10** | -0,08% | -0,56 | +0,46 | -0,9% (mín -0,9%, máx +1,5%) | 0% |
| 4 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 9 | 3 | 0,12 | 119,88 | **-0,12** | -0,10% | -0,64 | +0,52 | -1,0% (mín -1,9%, máx +0,9%) | 0% |
| 5 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 16 | 6 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,88 | +0,70 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 6 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 18 | 8 | 0,20 | 119,80 | **-0,20** | -0,16% | -0,56 | +0,36 | -0,9% (mín -0,9%, máx +1,5%) | 0% |
| 7 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,80 | **-0,20** | -0,16% | -0,64 | +0,45 | -1,0% (mín -1,9%, máx +0,9%) | 12% |
| 8 | BONK | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,17 | +0,91 | -1,7% (mín -2,6%, máx +0,2%) | 0% |
| 9 | POPCAT | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,96 | +1,69 | -3,0% (mín -3,0%, máx +0,7%) | 0% |
| 10 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,32 | +2,01 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 11 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,32 | +1,92 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 12 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 9 | 3 | 0,10 | 119,49 | **-0,51** | -0,43% | -0,64 | +0,13 | -1,0% (mín -1,9%, máx +0,9%) | 0% |
| 13 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,88 | +0,35 | -1,4% (mín -2,6%, máx +1,0%) | 22% |
| 14 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,64 | +0,11 | -1,0% (mín -1,9%, máx +0,9%) | 12% |
| 15 | BONK | Grid ±5% em 10 degraus com hedge | 9 | 3 | 0,57 | 119,43 | **-0,57** | -0,48% | -1,17 | +0,60 | -1,7% (mín -2,6%, máx +0,2%) | 0% |
| 16 | POPCAT | Grid ±5% em 10 degraus com hedge | 9 | 3 | 0,57 | 119,43 | **-0,57** | -0,48% | -1,96 | +1,38 | -3,0% (mín -3,0%, máx +0,7%) | 0% |
| 17 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 55 | 25 | 0,58 | 119,42 | **-0,58** | -0,49% | -0,56 | -0,02 | -0,9% (mín -0,9%, máx +1,5%) | 18% |
| 18 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 2 | 0 | 0,05 | 119,39 | **-0,61** | -0,51% | -0,64 | +0,03 | -1,0% (mín -1,9%, máx +0,9%) | 0% |
| 19 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 5 | 1 | 0,07 | 119,33 | **-0,67** | -0,56% | -0,88 | +0,21 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 20 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 16 | 6 | 0,15 | 119,26 | **-0,74** | -0,61% | -0,88 | +0,14 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 21 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,05 | **-0,95** | -0,79% | -0,88 | -0,07 | -1,4% (mín -2,6%, máx +1,0%) | 22% |
| 22 | BONK | Grid ±5% em 10 degraus | 9 | 3 | 0,50 | 118,99 | **-1,01** | -0,84% | -1,17 | +0,16 | -1,7% (mín -2,6%, máx +0,2%) | 0% |
| 23 | BONK | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,96 | **-1,04** | -0,87% | -1,17 | +0,13 | -1,7% (mín -2,6%, máx +0,2%) | 0% |
| 24 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,83 | **-1,17** | -0,98% | -1,17 | +0,00 | -1,7% (mín -2,6%, máx +0,2%) | - |
| 25 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,83 | **-1,17** | -0,98% | -1,17 | +0,00 | -1,7% (mín -2,6%, máx +0,2%) | - |
| 26 | BONK | Grid ±3% em 12 degraus | 23 | 9 | 0,90 | 118,62 | **-1,38** | -1,15% | -1,17 | -0,20 | -1,7% (mín -2,6%, máx +0,2%) | 0% |
| 27 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,04 | **-1,96** | -1,63% | -1,96 | +0,00 | -3,0% (mín -3,0%, máx +0,7%) | - |
| 28 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,04 | **-1,96** | -1,63% | -1,96 | +0,00 | -3,0% (mín -3,0%, máx +0,7%) | - |
| 29 | POPCAT | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,03 | **-1,97** | -1,64% | -1,96 | -0,02 | -3,0% (mín -3,0%, máx +0,7%) | 0% |
| 30 | POPCAT | Grid ±5% em 10 degraus | 9 | 3 | 0,50 | 118,02 | **-1,98** | -1,65% | -1,96 | -0,02 | -3,0% (mín -3,0%, máx +0,7%) | 0% |
| 31 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,68 | **-2,32** | -1,93% | -2,32 | +0,00 | -3,6% (mín -4,7%, máx +0,3%) | - |
| 32 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,68 | **-2,32** | -1,93% | -2,32 | -0,00 | -3,6% (mín -4,7%, máx +0,3%) | - |
| 33 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,66 | **-2,34** | -1,95% | -2,32 | -0,02 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 34 | POPCAT | Grid ±3% em 12 degraus | 22 | 8 | 0,87 | 117,60 | **-2,40** | -2,00% | -1,96 | -0,44 | -3,0% (mín -3,0%, máx +0,7%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 117,09 | **-2,91** | -2,42% | -2,32 | -0,59 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,42 | **-3,58** | -2,98% | -2,32 | -1,26 | -3,6% (mín -4,7%, máx +0,3%) | 21% |

Falhas de leitura de preço: 0; pausas de mais de 1 min: 0; preços malucos ignorados: 0; leituras em que os dois pares discordaram (ignoradas): 67.

## O que cada robô faz

- **Grid ±3% em 12 degraus** — 12 degraus geométricos entre −3% e +3% do preço inicial (degrau de ~0.50%); compra quando cai um degrau, vende quando sobe um
- **Grid ±5% em 10 degraus** — 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grid ±10% em 10 degraus** — 10 degraus geométricos entre −10% e +10% do preço inicial (degrau de ~2.03%); compra quando cai um degrau, vende quando sobe um
- **Grid ±5% em 10 degraus com hedge** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grid ±10% em 10 degraus com hedge** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 10 degraus geométricos entre −10% e +10% do preço inicial (degrau de ~2.03%); compra quando cai um degrau, vende quando sobe um
- **Rebalanceamento a cada 1% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 51% ou cai abaixo de 49% do total, volta para 50/50 (vende na alta, compra na baixa)
- **Rebalanceamento a cada 3% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 53% ou cai abaixo de 47% do total, volta para 50/50 (vende na alta, compra na baixa)
- **Grid ±1% em 10 degraus — taxa baixa 0,05%** — 10 degraus geométricos entre −1% e +1% do preço inicial (degrau de ~0.20%); compra quando cai um degrau, vende quando sobe um
- **Grid ±3% em 12 degraus — taxa baixa 0,05%** — 12 degraus geométricos entre −3% e +3% do preço inicial (degrau de ~0.50%); compra quando cai um degrau, vende quando sobe um
- **Grid ±5% em 10 degraus — taxa baixa 0,05%** — 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grid ±1% em 10 degraus com hedge — taxa baixa 0,05%** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 10 degraus geométricos entre −1% e +1% do preço inicial (degrau de ~0.20%); compra quando cai um degrau, vende quando sobe um
- **Grid ±3% em 12 degraus com hedge — taxa baixa 0,05%** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 12 degraus geométricos entre −3% e +3% do preço inicial (degrau de ~0.50%); compra quando cai um degrau, vende quando sobe um

## As contas (por que dá ou não dá lucro)

**Grid:** cada ciclo completo (comprar num degrau e vender um degrau acima) rende `degrau − 2 × taxa`. Com taxa de 0,3%: degrau de 0,5% → +0,1% por ciclo; degrau de 1% → +0,4%; degrau de 2% → +1,4%. Na pump.fun a taxa é ~1,75% por lado (3,5% ida e volta), então lá o grid só empataria com degraus acima de 3,5% — por isso aqui ele roda em moedas grandes de corretora (SOL, POPCAT, BONK).

**Lucro do grid = (nº de ciclos × lucro por ciclo) + o que o preço fez com a parte em moeda.** Se o preço só cai, o grid vai comprando até ficar 100% em moeda e perde junto com o preço (perde menos que comprar tudo no início). Se só sobe e sai da faixa, ele vende tudo cedo e deixa de ganhar a alta. Ele ganha em mercado que sobe e desce dentro da faixa.

**Grid com hedge:** o mesmo grid, mas com uma venda a descoberto (contrato perpétuo) do tamanho exato da moeda que o grid tem. Se o preço cai, o grid perde e o hedge ganha o mesmo; se sobe, o contrário. Sobra o lucro dos degraus menos as taxas (0,05% a cada ajuste do hedge). O "parado 50/50" não serve de comparação para ele: o certo é comparar com zero (não fazer nada). Custo que a simulação não inclui: o juro do perpétuo (funding), que pode ser a favor ou contra (em geral ±0,01% a cada 8 h).

**Rebalanceamento:** mantém 50/50; vende quando a moeda sobe, compra quando cai. Ganha do "parado 50/50" quando o preço vai e volta (o famoso "bônus de rebalanceamento" ≈ ¼ × variância); perde quando o preço vai numa direção só, e cada ajuste paga 0,3%.

**Para ser lucrativo de verdade o robô precisa:** lucro > 0 E lucro maior que "parado 50/50". Uma noite é pouca amostra.
