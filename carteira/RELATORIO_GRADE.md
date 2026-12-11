# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 01:37:44 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 36 | 19 | 0,32 | 120,82 | **+0,82** | +0,69% | +0,35 | +0,47 | +0,6% (mín -0,5%, máx +0,9%) | 0% |
| 2 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 4 | 2 | 0,06 | 120,39 | **+0,39** | +0,33% | +0,35 | +0,04 | +0,6% (mín -0,5%, máx +0,9%) | 0% |
| 3 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 24 | 11 | 0,23 | 120,37 | **+0,37** | +0,31% | -0,26 | +0,63 | -0,4% (mín -0,4%, máx +1,5%) | 19% |
| 4 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 120,37 | **+0,37** | +0,30% | +0,35 | +0,01 | +0,6% (mín -0,5%, máx +0,9%) | 0% |
| 5 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 33 | 16 | 0,30 | 120,32 | **+0,32** | +0,27% | +0,02 | +0,30 | +0,1% (mín -0,6%, máx +1,0%) | 0% |
| 6 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 7 | 3 | 0,08 | 120,16 | **+0,16** | +0,13% | +0,02 | +0,14 | +0,1% (mín -0,6%, máx +1,0%) | 0% |
| 7 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 120,15 | **+0,15** | +0,12% | +0,02 | +0,13 | +0,1% (mín -0,6%, máx +1,0%) | 0% |
| 8 | BONK | Grid ±5% em 10 degraus | 7 | 3 | 0,42 | 119,99 | **-0,01** | -0,00% | -0,18 | +0,18 | +0,0% (mín -1,2%, máx +0,2%) | 0% |
| 9 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 7 | 3 | 0,08 | 119,96 | **-0,04** | -0,04% | -0,26 | +0,22 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 10 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 4 | 2 | 0,08 | 119,92 | **-0,08** | -0,06% | +0,35 | -0,43 | +0,6% (mín -0,5%, máx +0,9%) | 0% |
| 11 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 7 | 3 | 0,10 | 119,90 | **-0,10** | -0,09% | +0,02 | -0,12 | +0,1% (mín -0,6%, máx +1,0%) | 0% |
| 12 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 7 | 3 | 0,10 | 119,90 | **-0,10** | -0,09% | -0,26 | +0,16 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 13 | BONK | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 119,87 | **-0,13** | -0,10% | -0,18 | +0,06 | +0,0% (mín -1,2%, máx +0,2%) | 0% |
| 14 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,87 | **-0,13** | -0,11% | -0,26 | +0,13 | -0,4% (mín -0,4%, máx +1,5%) | 0% |
| 15 | BONK | Grid ±3% em 12 degraus | 17 | 8 | 0,70 | 119,84 | **-0,16** | -0,13% | -0,18 | +0,02 | +0,0% (mín -1,2%, máx +0,2%) | 0% |
| 16 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín -1,2%, máx +0,2%) | - |
| 17 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín -1,2%, máx +0,2%) | - |
| 18 | BONK | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,18 | -0,04 | +0,0% (mín -1,2%, máx +0,2%) | 0% |
| 19 | POPCAT | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,66 | +1,44 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 20 | SOL | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,44 | +1,18 | -2,1% (mín -2,8%, máx +0,3%) | 0% |
| 21 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 24 | 11 | 0,28 | 119,72 | **-0,28** | -0,23% | -0,26 | -0,02 | -0,4% (mín -0,4%, máx +1,5%) | 19% |
| 22 | SOL | Grid ±5% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -1,44 | +1,13 | -2,1% (mín -2,8%, máx +0,3%) | 0% |
| 23 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 33 | 16 | 0,36 | 119,64 | **-0,36** | -0,30% | +0,02 | -0,38 | +0,1% (mín -0,6%, máx +1,0%) | 0% |
| 24 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 36 | 19 | 0,39 | 119,61 | **-0,39** | -0,33% | +0,35 | -0,75 | +0,6% (mín -0,5%, máx +0,9%) | 0% |
| 25 | POPCAT | Grid ±5% em 10 degraus com hedge | 5 | 1 | 0,40 | 119,60 | **-0,40** | -0,33% | -1,66 | +1,26 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 26 | BONK | Grid ±5% em 10 degraus com hedge | 7 | 3 | 0,49 | 119,51 | **-0,49** | -0,40% | -0,18 | -0,30 | +0,0% (mín -1,2%, máx +0,2%) | 0% |
| 27 | SOL | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,63 | **-1,37** | -1,14% | -1,44 | +0,07 | -2,1% (mín -2,8%, máx +0,3%) | 0% |
| 28 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,56 | **-1,44** | -1,20% | -1,44 | +0,00 | -2,1% (mín -2,8%, máx +0,3%) | - |
| 29 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,56 | **-1,44** | -1,20% | -1,44 | +0,00 | -2,1% (mín -2,8%, máx +0,3%) | - |
| 30 | POPCAT | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 118,40 | **-1,60** | -1,34% | -1,66 | +0,05 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 31 | SOL | Grid ±5% em 10 degraus | 3 | 0 | 0,27 | 118,39 | **-1,61** | -1,34% | -1,44 | -0,17 | -2,1% (mín -2,8%, máx +0,3%) | 0% |
| 32 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -2,5%, máx +0,7%) | - |
| 33 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -2,5%, máx +0,7%) | - |
| 34 | POPCAT | Grid ±5% em 10 degraus | 5 | 1 | 0,34 | 118,23 | **-1,77** | -1,48% | -1,66 | -0,11 | -2,5% (mín -2,5%, máx +0,7%) | 0% |
| 35 | SOL | Grid ±3% em 12 degraus | 12 | 3 | 0,54 | 118,13 | **-1,87** | -1,56% | -1,44 | -0,43 | -2,1% (mín -2,8%, máx +0,3%) | 0% |
| 36 | POPCAT | Grid ±3% em 12 degraus | 13 | 4 | 0,58 | 118,03 | **-1,97** | -1,64% | -1,66 | -0,31 | -2,5% (mín -2,5%, máx +0,7%) | 0% |

Falhas de leitura de preço: 0; pausas de mais de 1 min: 0; preços malucos ignorados: 0; leituras em que os dois pares discordaram (ignoradas): 3.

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
