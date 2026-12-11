# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 02:37:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 32 | 17 | 0,29 | 121,42 | **+1,42** | +1,18% | +0,27 | +1,15 | +0,5% (mín -0,4%, máx +1,5%) | 20% |
| 2 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 39 | 19 | 0,35 | 120,63 | **+0,63** | +0,53% | +0,00 | +0,63 | +0,1% (mín -0,5%, máx +0,9%) | 0% |
| 3 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 9 | 5 | 0,10 | 120,60 | **+0,60** | +0,50% | +0,27 | +0,33 | +0,5% (mín -0,4%, máx +1,5%) | 0% |
| 4 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 4 | 2 | 0,06 | 120,47 | **+0,47** | +0,39% | +0,27 | +0,20 | +0,5% (mín -0,4%, máx +1,5%) | 0% |
| 5 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 5 | 2 | 0,07 | 120,11 | **+0,11** | +0,09% | +0,00 | +0,11 | +0,1% (mín -0,5%, máx +0,9%) | 0% |
| 6 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 120,01 | **+0,01** | +0,01% | +0,00 | +0,01 | +0,1% (mín -0,5%, máx +0,9%) | 0% |
| 7 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 5 | 2 | 0,09 | 119,91 | **-0,09** | -0,07% | +0,00 | -0,09 | +0,1% (mín -0,5%, máx +0,9%) | 0% |
| 8 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 8 | 3 | 0,11 | 119,89 | **-0,11** | -0,09% | -0,48 | +0,37 | -0,7% (mín -0,8%, máx +1,0%) | 0% |
| 9 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 9 | 5 | 0,12 | 119,88 | **-0,12** | -0,10% | +0,27 | -0,39 | +0,5% (mín -0,4%, máx +1,5%) | 0% |
| 10 | POPCAT | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,14 | +0,92 | -1,6% (mín -2,5%, máx +0,7%) | 0% |
| 11 | BONK | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,53 | +0,31 | -0,6% (mín -1,2%, máx +0,2%) | 0% |
| 12 | SOL | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,92 | +1,66 | -2,9% (mín -3,0%, máx +0,3%) | 0% |
| 13 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 39 | 17 | 0,34 | 119,72 | **-0,28** | -0,23% | -0,48 | +0,20 | -0,7% (mín -0,8%, máx +1,0%) | 0% |
| 14 | SOL | Grid ±5% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -1,92 | +1,62 | -2,9% (mín -3,0%, máx +0,3%) | 0% |
| 15 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,65 | **-0,35** | -0,29% | -0,48 | +0,13 | -0,7% (mín -0,8%, máx +1,0%) | 0% |
| 16 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 32 | 17 | 0,36 | 119,64 | **-0,36** | -0,30% | +0,27 | -0,63 | +0,5% (mín -0,4%, máx +1,5%) | 20% |
| 17 | BONK | Grid ±5% em 10 degraus | 7 | 3 | 0,42 | 119,64 | **-0,36** | -0,30% | -0,53 | +0,18 | -0,6% (mín -1,2%, máx +0,2%) | 0% |
| 18 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 8 | 3 | 0,09 | 119,63 | **-0,37** | -0,30% | -0,48 | +0,11 | -0,7% (mín -0,8%, máx +1,0%) | 0% |
| 19 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 39 | 17 | 0,42 | 119,58 | **-0,42** | -0,35% | -0,48 | +0,05 | -0,7% (mín -0,8%, máx +1,0%) | 0% |
| 20 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 39 | 19 | 0,42 | 119,58 | **-0,42** | -0,35% | +0,00 | -0,42 | +0,1% (mín -0,5%, máx +0,9%) | 0% |
| 21 | POPCAT | Grid ±5% em 10 degraus com hedge | 6 | 2 | 0,44 | 119,56 | **-0,44** | -0,37% | -1,14 | +0,70 | -1,6% (mín -2,5%, máx +0,7%) | 0% |
| 22 | BONK | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 119,52 | **-0,48** | -0,40% | -0,53 | +0,06 | -0,6% (mín -1,2%, máx +0,2%) | 0% |
| 23 | BONK | Grid ±5% em 10 degraus com hedge | 7 | 3 | 0,49 | 119,51 | **-0,49** | -0,40% | -0,53 | +0,05 | -0,6% (mín -1,2%, máx +0,2%) | 0% |
| 24 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,47 | **-0,53** | -0,44% | -0,53 | +0,00 | -0,6% (mín -1,2%, máx +0,2%) | - |
| 25 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,47 | **-0,53** | -0,44% | -0,53 | +0,00 | -0,6% (mín -1,2%, máx +0,2%) | - |
| 26 | BONK | Grid ±3% em 12 degraus | 18 | 8 | 0,74 | 119,46 | **-0,54** | -0,45% | -0,53 | -0,00 | -0,6% (mín -1,2%, máx +0,2%) | 0% |
| 27 | POPCAT | Grid ±5% em 10 degraus | 6 | 2 | 0,38 | 119,00 | **-1,00** | -0,84% | -1,14 | +0,14 | -1,6% (mín -2,5%, máx +0,7%) | 0% |
| 28 | POPCAT | Grid ±3% em 12 degraus | 16 | 6 | 0,67 | 118,94 | **-1,06** | -0,89% | -1,14 | +0,08 | -1,6% (mín -2,5%, máx +0,7%) | 0% |
| 29 | POPCAT | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 118,91 | **-1,09** | -0,91% | -1,14 | +0,06 | -1,6% (mín -2,5%, máx +0,7%) | 0% |
| 30 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,86 | **-1,14** | -0,95% | -1,14 | +0,00 | -1,6% (mín -2,5%, máx +0,7%) | - |
| 31 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,86 | **-1,14** | -0,95% | -1,14 | +0,00 | -1,6% (mín -2,5%, máx +0,7%) | - |
| 32 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,08 | **-1,92** | -1,60% | -1,92 | +0,00 | -2,9% (mín -3,0%, máx +0,3%) | - |
| 33 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,08 | **-1,92** | -1,60% | -1,92 | +0,00 | -2,9% (mín -3,0%, máx +0,3%) | - |
| 34 | SOL | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,05 | **-1,95** | -1,63% | -1,92 | -0,03 | -2,9% (mín -3,0%, máx +0,3%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 3 | 0 | 0,27 | 117,71 | **-2,29** | -1,91% | -1,92 | -0,37 | -2,9% (mín -3,0%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 117,21 | **-2,79** | -2,32% | -1,92 | -0,86 | -2,9% (mín -3,0%, máx +0,3%) | 0% |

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
