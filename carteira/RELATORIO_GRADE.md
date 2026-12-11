# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 06:37:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 69 | 33 | 0,59 | 122,21 | **+2,21** | +1,84% | -0,26 | +2,47 | -0,4% (mín -0,9%, máx +1,5%) | 16% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 22 | 10 | 0,19 | 120,53 | **+0,53** | +0,44% | -0,26 | +0,79 | -0,4% (mín -0,9%, máx +1,5%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 7 | 3 | 0,09 | 120,21 | **+0,21** | +0,17% | -0,26 | +0,46 | -0,4% (mín -0,9%, máx +1,5%) | 0% |
| 4 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 12 | 4 | 0,14 | 119,86 | **-0,14** | -0,12% | -0,90 | +0,76 | -1,5% (mín -1,9%, máx +0,9%) | 0% |
| 5 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 21 | 8 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,13 | +0,91 | -1,8% (mín -2,6%, máx +1,0%) | 0% |
| 6 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 22 | 10 | 0,23 | 119,77 | **-0,23** | -0,19% | -0,26 | +0,03 | -0,4% (mín -0,9%, máx +1,5%) | 0% |
| 7 | POPCAT | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,66 | +1,40 | -2,5% (mín -3,0%, máx +0,7%) | 0% |
| 8 | BONK | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,43 | +1,16 | -2,1% (mín -2,6%, máx +0,2%) | 0% |
| 9 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,57 | +2,26 | -4,0% (mín -4,7%, máx +0,3%) | 0% |
| 10 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,57 | +2,17 | -4,0% (mín -4,7%, máx +0,3%) | 0% |
| 11 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -1,13 | +0,60 | -1,8% (mín -2,6%, máx +1,0%) | 31% |
| 12 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 56 | 25 | 0,48 | 119,45 | **-0,55** | -0,45% | -0,90 | +0,36 | -1,5% (mín -1,9%, máx +0,9%) | 22% |
| 13 | POPCAT | Grid ±5% em 10 degraus com hedge | 9 | 3 | 0,57 | 119,43 | **-0,57** | -0,48% | -1,66 | +1,08 | -2,5% (mín -3,0%, máx +0,7%) | 0% |
| 14 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 56 | 25 | 0,59 | 119,41 | **-0,59** | -0,49% | -0,90 | +0,31 | -1,5% (mín -1,9%, máx +0,9%) | 22% |
| 15 | BONK | Grid ±5% em 10 degraus com hedge | 11 | 4 | 0,66 | 119,34 | **-0,66** | -0,55% | -1,43 | +0,76 | -2,1% (mín -2,6%, máx +0,2%) | 0% |
| 16 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 69 | 33 | 0,72 | 119,28 | **-0,72** | -0,60% | -0,26 | -0,46 | -0,4% (mín -0,9%, máx +1,5%) | 16% |
| 17 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 12 | 4 | 0,12 | 119,19 | **-0,81** | -0,68% | -0,90 | +0,09 | -1,5% (mín -1,9%, máx +0,9%) | 0% |
| 18 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 7 | 2 | 0,09 | 119,10 | **-0,90** | -0,75% | -1,13 | +0,24 | -1,8% (mín -2,6%, máx +1,0%) | 0% |
| 19 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 21 | 8 | 0,18 | 119,10 | **-0,90** | -0,75% | -1,13 | +0,23 | -1,8% (mín -2,6%, máx +1,0%) | 0% |
| 20 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 2 | 0 | 0,05 | 119,08 | **-0,92** | -0,77% | -0,90 | -0,02 | -1,5% (mín -1,9%, máx +0,9%) | 0% |
| 21 | BONK | Grid ±5% em 10 degraus | 11 | 4 | 0,57 | 118,69 | **-1,31** | -1,09% | -1,43 | +0,11 | -2,1% (mín -2,6%, máx +0,2%) | 0% |
| 22 | BONK | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,65 | **-1,35** | -1,13% | -1,43 | +0,08 | -2,1% (mín -2,6%, máx +0,2%) | 0% |
| 23 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,57 | **-1,43** | -1,19% | -1,43 | +0,00 | -2,1% (mín -2,6%, máx +0,2%) | - |
| 24 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,57 | **-1,43** | -1,19% | -1,43 | +0,00 | -2,1% (mín -2,6%, máx +0,2%) | - |
| 25 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 118,54 | **-1,46** | -1,22% | -1,13 | -0,33 | -1,8% (mín -2,6%, máx +1,0%) | 31% |
| 26 | POPCAT | Grid ±5% em 10 degraus | 9 | 3 | 0,50 | 118,44 | **-1,56** | -1,30% | -1,66 | +0,10 | -2,5% (mín -3,0%, máx +0,7%) | 0% |
| 27 | POPCAT | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,38 | **-1,62** | -1,35% | -1,66 | +0,04 | -2,5% (mín -3,0%, máx +0,7%) | 0% |
| 28 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -3,0%, máx +0,7%) | - |
| 29 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,34 | **-1,66** | -1,38% | -1,66 | +0,00 | -2,5% (mín -3,0%, máx +0,7%) | - |
| 30 | BONK | Grid ±3% em 12 degraus | 27 | 11 | 1,02 | 118,21 | **-1,79** | -1,49% | -1,43 | -0,36 | -2,1% (mín -2,6%, máx +0,2%) | 0% |
| 31 | POPCAT | Grid ±3% em 12 degraus | 24 | 9 | 0,93 | 118,16 | **-1,84** | -1,53% | -1,66 | -0,18 | -2,5% (mín -3,0%, máx +0,7%) | 0% |
| 32 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,43 | **-2,57** | -2,14% | -2,57 | +0,00 | -4,0% (mín -4,7%, máx +0,3%) | - |
| 33 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,43 | **-2,57** | -2,15% | -2,57 | -0,01 | -4,0% (mín -4,7%, máx +0,3%) | - |
| 34 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,31 | **-2,69** | -2,24% | -2,57 | -0,13 | -4,0% (mín -4,7%, máx +0,3%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 116,64 | **-3,36** | -2,80% | -2,57 | -0,80 | -4,0% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 115,92 | **-4,08** | -3,40% | -2,57 | -1,52 | -4,0% (mín -4,7%, máx +0,3%) | 27% |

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
