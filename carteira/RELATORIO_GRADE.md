# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 04:37:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 46 | 24 | 0,40 | 121,82 | **+1,82** | +1,52% | +0,32 | +1,50 | +0,6% (mín -0,4%, máx +1,5%) | 21% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 16 | 8 | 0,15 | 120,87 | **+0,87** | +0,73% | +0,32 | +0,55 | +0,6% (mín -0,4%, máx +1,5%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 6 | 3 | 0,08 | 120,65 | **+0,65** | +0,54% | +0,32 | +0,33 | +0,6% (mín -0,4%, máx +1,5%) | 0% |
| 4 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 7 | 2 | 0,10 | 119,90 | **-0,10** | -0,09% | -0,68 | +0,57 | -1,1% (mín -1,1%, máx +0,9%) | 0% |
| 5 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 12 | 4 | 0,14 | 119,86 | **-0,14** | -0,12% | -0,99 | +0,85 | -1,6% (mín -1,6%, máx +1,0%) | 0% |
| 6 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 16 | 8 | 0,18 | 119,82 | **-0,18** | -0,15% | +0,32 | -0,50 | +0,6% (mín -0,4%, máx +1,5%) | 0% |
| 7 | BONK | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,20 | +0,98 | -1,7% (mín -1,7%, máx +0,2%) | 0% |
| 8 | POPCAT | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -1,09 | +0,87 | -1,5% (mín -2,5%, máx +0,7%) | 0% |
| 9 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,74 | **-0,26** | -0,22% | -0,68 | +0,41 | -1,1% (mín -1,1%, máx +0,9%) | 0% |
| 10 | SOL | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -2,43 | +2,16 | -3,8% (mín -3,8%, máx +0,3%) | 0% |
| 11 | SOL | Grid ±5% em 10 degraus com hedge | 4 | 0 | 0,35 | 119,65 | **-0,35** | -0,29% | -2,43 | +2,08 | -3,8% (mín -3,8%, máx +0,3%) | 0% |
| 12 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 46 | 24 | 0,50 | 119,50 | **-0,50** | -0,41% | +0,32 | -0,82 | +0,6% (mín -0,4%, máx +1,5%) | 21% |
| 13 | POPCAT | Grid ±5% em 10 degraus com hedge | 8 | 3 | 0,53 | 119,47 | **-0,53** | -0,44% | -1,09 | +0,56 | -1,5% (mín -2,5%, máx +0,7%) | 0% |
| 14 | BONK | Grid ±5% em 10 degraus com hedge | 8 | 3 | 0,53 | 119,47 | **-0,53** | -0,44% | -1,20 | +0,67 | -1,7% (mín -1,7%, máx +0,2%) | 0% |
| 15 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,99 | +0,46 | -1,6% (mín -1,6%, máx +1,0%) | 10% |
| 16 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,68 | +0,14 | -1,1% (mín -1,1%, máx +0,9%) | 0% |
| 17 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 7 | 2 | 0,08 | 119,38 | **-0,62** | -0,51% | -0,68 | +0,06 | -1,1% (mín -1,1%, máx +0,9%) | 0% |
| 18 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,34 | **-0,66** | -0,55% | -0,68 | +0,01 | -1,1% (mín -1,1%, máx +0,9%) | 0% |
| 19 | POPCAT | Grid ±5% em 10 degraus | 8 | 3 | 0,46 | 119,14 | **-0,86** | -0,72% | -1,09 | +0,23 | -1,5% (mín -2,5%, máx +0,7%) | 0% |
| 20 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 4 | 1 | 0,06 | 119,07 | **-0,93** | -0,77% | -0,99 | +0,07 | -1,6% (mín -1,6%, máx +1,0%) | 0% |
| 21 | POPCAT | Grid ±3% em 12 degraus | 20 | 8 | 0,80 | 119,03 | **-0,97** | -0,81% | -1,09 | +0,12 | -1,5% (mín -2,5%, máx +0,7%) | 0% |
| 22 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 12 | 4 | 0,12 | 119,01 | **-0,99** | -0,83% | -0,99 | -0,00 | -1,6% (mín -1,6%, máx +1,0%) | 0% |
| 23 | POPCAT | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 118,96 | **-1,04** | -0,86% | -1,09 | +0,06 | -1,5% (mín -2,5%, máx +0,7%) | 0% |
| 24 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,91 | **-1,09** | -0,91% | -1,09 | +0,00 | -1,5% (mín -2,5%, máx +0,7%) | - |
| 25 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,91 | **-1,09** | -0,91% | -1,09 | +0,00 | -1,5% (mín -2,5%, máx +0,7%) | - |
| 26 | BONK | Grid ±5% em 10 degraus | 8 | 3 | 0,46 | 118,90 | **-1,10** | -0,92% | -1,20 | +0,10 | -1,7% (mín -1,7%, máx +0,2%) | 0% |
| 27 | BONK | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 118,85 | **-1,15** | -0,96% | -1,20 | +0,06 | -1,7% (mín -1,7%, máx +0,2%) | 0% |
| 28 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 118,82 | **-1,18** | -0,98% | -0,99 | -0,18 | -1,6% (mín -1,6%, máx +1,0%) | 10% |
| 29 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,80 | **-1,20** | -1,00% | -1,20 | +0,00 | -1,7% (mín -1,7%, máx +0,2%) | - |
| 30 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,80 | **-1,20** | -1,00% | -1,20 | +0,00 | -1,7% (mín -1,7%, máx +0,2%) | - |
| 31 | BONK | Grid ±3% em 12 degraus | 20 | 8 | 0,80 | 118,57 | **-1,43** | -1,19% | -1,20 | -0,22 | -1,7% (mín -1,7%, máx +0,2%) | 0% |
| 32 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,57 | **-2,43** | -2,02% | -2,43 | +0,00 | -3,8% (mín -3,8%, máx +0,3%) | - |
| 33 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,57 | **-2,43** | -2,03% | -2,43 | -0,01 | -3,8% (mín -3,8%, máx +0,3%) | - |
| 34 | SOL | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 117,44 | **-2,56** | -2,13% | -2,43 | -0,13 | -3,8% (mín -3,8%, máx +0,3%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 4 | 0 | 0,30 | 116,88 | **-3,12** | -2,60% | -2,43 | -0,69 | -3,8% (mín -3,8%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,20 | **-3,80** | -3,17% | -2,43 | -1,37 | -3,8% (mín -3,8%, máx +0,3%) | 13% |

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
