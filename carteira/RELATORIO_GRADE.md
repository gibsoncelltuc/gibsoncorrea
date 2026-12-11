# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 00:37:54 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 24 | 11 | 0,23 | 120,37 | **+0,37** | +0,31% | -0,26 | +0,63 | -0,4% (mín -0,4%, máx +1,5%) | 20% |
| 2 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 32 | 15 | 0,29 | 120,35 | **+0,35** | +0,29% | -0,06 | +0,41 | -0,1% (mín -0,5%, máx +0,9%) | 0% |
| 3 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,98 | **-0,02** | -0,02% | -0,06 | +0,05 | -0,1% (mín -0,5%, máx +0,9%) | 0% |
| 4 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 30 | 14 | 0,27 | 119,96 | **-0,04** | -0,03% | -0,25 | +0,21 | -0,4% (mín -0,6%, máx +1,0%) | 0% |
| 5 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 7 | 3 | 0,08 | 119,96 | **-0,04** | -0,04% | -0,26 | +0,22 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 6 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,95 | **-0,05** | -0,04% | -0,06 | +0,01 | -0,1% (mín -0,5%, máx +0,9%) | 0% |
| 7 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 3 | 1 | 0,07 | 119,93 | **-0,07** | -0,06% | -0,06 | -0,00 | -0,1% (mín -0,5%, máx +0,9%) | 0% |
| 8 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 7 | 3 | 0,10 | 119,90 | **-0,10** | -0,09% | -0,25 | +0,15 | -0,4% (mín -0,6%, máx +1,0%) | 0% |
| 9 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 7 | 3 | 0,10 | 119,90 | **-0,10** | -0,09% | -0,26 | +0,16 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 10 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 7 | 3 | 0,08 | 119,89 | **-0,11** | -0,09% | -0,25 | +0,14 | -0,4% (mín -0,6%, máx +1,0%) | 0% |
| 11 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,88 | **-0,12** | -0,10% | -0,25 | +0,13 | -0,4% (mín -0,6%, máx +1,0%) | 0% |
| 12 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,87 | **-0,13** | -0,11% | -0,26 | +0,13 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 13 | POPCAT | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,66 | +1,44 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 14 | BONK | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,60 | +0,38 | -0,7% (mín -1,2%, máx +0,2%) | 0% |
| 15 | SOL | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,70 | +1,44 | -2,5% (mín -2,8%, máx +0,3%) | 0% |
| 16 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 24 | 11 | 0,28 | 119,72 | **-0,28** | -0,23% | -0,26 | -0,02 | -0,4% (mín -0,4%, máx +1,5%) | 20% |
| 17 | SOL | Grid ±5% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -1,70 | +1,39 | -2,5% (mín -2,8%, máx +0,3%) | 0% |
| 18 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 30 | 14 | 0,33 | 119,67 | **-0,33** | -0,28% | -0,25 | -0,09 | -0,4% (mín -0,6%, máx +1,0%) | 0% |
| 19 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 32 | 15 | 0,35 | 119,65 | **-0,35** | -0,29% | -0,06 | -0,29 | -0,1% (mín -0,5%, máx +0,9%) | 0% |
| 20 | POPCAT | Grid ±5% em 10 degraus com hedge | 5 | 1 | 0,40 | 119,60 | **-0,40** | -0,33% | -1,66 | +1,26 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 21 | BONK | Grid ±5% em 10 degraus com hedge | 6 | 2 | 0,44 | 119,56 | **-0,44** | -0,37% | -0,60 | +0,16 | -0,7% (mín -1,2%, máx +0,2%) | 0% |
| 22 | BONK | Grid ±5% em 10 degraus | 6 | 2 | 0,38 | 119,53 | **-0,47** | -0,39% | -0,60 | +0,13 | -0,7% (mín -1,2%, máx +0,2%) | 0% |
| 23 | BONK | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 119,46 | **-0,54** | -0,45% | -0,60 | +0,06 | -0,7% (mín -1,2%, máx +0,2%) | 0% |
| 24 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,40 | **-0,60** | -0,50% | -0,60 | +0,00 | -0,7% (mín -1,2%, máx +0,2%) | - |
| 25 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,40 | **-0,60** | -0,50% | -0,60 | +0,00 | -0,7% (mín -1,2%, máx +0,2%) | - |
| 26 | BONK | Grid ±3% em 12 degraus | 15 | 6 | 0,64 | 119,35 | **-0,65** | -0,54% | -0,60 | -0,05 | -0,7% (mín -1,2%, máx +0,2%) | 0% |
| 27 | POPCAT | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 118,40 | **-1,60** | -1,34% | -1,66 | +0,05 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 28 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -2,5%, máx +0,7%) | - |
| 29 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -2,5%, máx +0,7%) | - |
| 30 | SOL | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,31 | **-1,69** | -1,41% | -1,70 | +0,02 | -2,5% (mín -2,8%, máx +0,3%) | 0% |
| 31 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,30 | **-1,70** | -1,42% | -1,70 | +0,00 | -2,5% (mín -2,8%, máx +0,3%) | - |
| 32 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,30 | **-1,70** | -1,42% | -1,70 | +0,00 | -2,5% (mín -2,8%, máx +0,3%) | - |
| 33 | POPCAT | Grid ±5% em 10 degraus | 5 | 1 | 0,34 | 118,23 | **-1,77** | -1,48% | -1,66 | -0,11 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 34 | POPCAT | Grid ±3% em 12 degraus | 13 | 4 | 0,58 | 118,03 | **-1,97** | -1,64% | -1,66 | -0,31 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 3 | 0 | 0,27 | 118,02 | **-1,98** | -1,65% | -1,70 | -0,28 | -2,5% (mín -2,8%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 12 | 3 | 0,54 | 117,64 | **-2,36** | -1,96% | -1,70 | -0,65 | -2,5% (mín -2,8%, máx +0,3%) | 0% |

Falhas de leitura de preço: 0; pausas de mais de 1 min: 0; preços malucos ignorados: 0; leituras em que os dois pares discordaram (ignoradas): 0.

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
