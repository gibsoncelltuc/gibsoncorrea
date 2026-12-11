# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 03:37:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 41 | 22 | 0,36 | 121,78 | **+1,78** | +1,49% | +0,47 | +1,31 | +0,8% (mín -0,4%, máx +1,5%) | 16% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 12 | 6 | 0,12 | 120,85 | **+0,85** | +0,71% | +0,47 | +0,38 | +0,8% (mín -0,4%, máx +1,5%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 5 | 2 | 0,07 | 120,74 | **+0,74** | +0,62% | +0,47 | +0,27 | +0,8% (mín -0,4%, máx +1,5%) | 0% |
| 4 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 46 | 21 | 0,40 | 120,13 | **+0,13** | +0,11% | -0,45 | +0,58 | -0,7% (mín -0,8%, máx +0,9%) | 0% |
| 5 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 6 | 2 | 0,09 | 119,91 | **-0,09** | -0,08% | -0,45 | +0,36 | -0,7% (mín -0,8%, máx +0,9%) | 0% |
| 6 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 9 | 3 | 0,12 | 119,88 | **-0,12** | -0,10% | -0,43 | +0,32 | -0,7% (mín -1,4%, máx +1,0%) | 0% |
| 7 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 12 | 6 | 0,15 | 119,85 | **-0,15** | -0,12% | +0,47 | -0,62 | +0,8% (mín -0,4%, máx +1,5%) | 0% |
| 8 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 43 | 19 | 0,38 | 119,83 | **-0,17** | -0,14% | -0,43 | +0,26 | -0,7% (mín -1,4%, máx +1,0%) | 9% |
| 9 | POPCAT | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,95 | +0,73 | -1,3% (mín -2,5%, máx +0,7%) | 0% |
| 10 | BONK | Grid ±10% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,98 | +0,76 | -1,3% (mín -1,4%, máx +0,2%) | 0% |
| 11 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 4 | 1 | 0,06 | 119,74 | **-0,26** | -0,21% | -0,43 | +0,18 | -0,7% (mín -1,4%, máx +1,0%) | 0% |
| 12 | SOL | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -1,88 | +1,62 | -2,8% (mín -3,5%, máx +0,3%) | 0% |
| 13 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 9 | 3 | 0,10 | 119,71 | **-0,29** | -0,24% | -0,43 | +0,15 | -0,7% (mín -1,4%, máx +1,0%) | 0% |
| 14 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 6 | 2 | 0,08 | 119,65 | **-0,35** | -0,29% | -0,45 | +0,10 | -0,7% (mín -0,8%, máx +0,9%) | 0% |
| 15 | SOL | Grid ±5% em 10 degraus com hedge | 4 | 0 | 0,35 | 119,65 | **-0,35** | -0,29% | -1,88 | +1,53 | -2,8% (mín -3,5%, máx +0,3%) | 0% |
| 16 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,56 | **-0,44** | -0,37% | -0,45 | +0,01 | -0,7% (mín -0,8%, máx +0,9%) | 0% |
| 17 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 41 | 22 | 0,45 | 119,55 | **-0,45** | -0,37% | +0,47 | -0,92 | +0,8% (mín -0,4%, máx +1,5%) | 16% |
| 18 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 43 | 19 | 0,46 | 119,54 | **-0,46** | -0,38% | -0,43 | -0,03 | -0,7% (mín -1,4%, máx +1,0%) | 9% |
| 19 | POPCAT | Grid ±5% em 10 degraus com hedge | 7 | 2 | 0,49 | 119,51 | **-0,49** | -0,40% | -0,95 | +0,46 | -1,3% (mín -2,5%, máx +0,7%) | 0% |
| 20 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 46 | 21 | 0,49 | 119,51 | **-0,49** | -0,41% | -0,45 | -0,04 | -0,7% (mín -0,8%, máx +0,9%) | 0% |
| 21 | BONK | Grid ±5% em 10 degraus com hedge | 8 | 3 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,98 | +0,45 | -1,3% (mín -1,4%, máx +0,2%) | 0% |
| 22 | POPCAT | Grid ±5% em 10 degraus | 7 | 2 | 0,42 | 119,32 | **-0,68** | -0,57% | -0,95 | +0,26 | -1,3% (mín -2,5%, máx +0,7%) | 0% |
| 23 | POPCAT | Grid ±3% em 12 degraus | 18 | 7 | 0,74 | 119,25 | **-0,75** | -0,62% | -0,95 | +0,20 | -1,3% (mín -2,5%, máx +0,7%) | 0% |
| 24 | BONK | Grid ±5% em 10 degraus | 8 | 3 | 0,46 | 119,16 | **-0,84** | -0,70% | -0,98 | +0,14 | -1,3% (mín -1,4%, máx +0,2%) | 0% |
| 25 | POPCAT | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 119,11 | **-0,89** | -0,74% | -0,95 | +0,06 | -1,3% (mín -2,5%, máx +0,7%) | 0% |
| 26 | BONK | Grid ±10% em 10 degraus | 1 | 0 | 0,19 | 119,08 | **-0,92** | -0,77% | -0,98 | +0,06 | -1,3% (mín -1,4%, máx +0,2%) | 0% |
| 27 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,05 | **-0,95** | -0,79% | -0,95 | +0,00 | -1,3% (mín -2,5%, máx +0,7%) | - |
| 28 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,05 | **-0,95** | -0,79% | -0,95 | +0,00 | -1,3% (mín -2,5%, máx +0,7%) | - |
| 29 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,02 | **-0,98** | -0,82% | -0,98 | +0,00 | -1,3% (mín -1,4%, máx +0,2%) | - |
| 30 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,02 | **-0,98** | -0,82% | -0,98 | +0,00 | -1,3% (mín -1,4%, máx +0,2%) | - |
| 31 | BONK | Grid ±3% em 12 degraus | 19 | 8 | 0,77 | 118,92 | **-1,08** | -0,90% | -0,98 | -0,10 | -1,3% (mín -1,4%, máx +0,2%) | 0% |
| 32 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 118,12 | **-1,88** | -1,57% | -1,88 | +0,00 | -2,8% (mín -3,5%, máx +0,3%) | - |
| 33 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 118,12 | **-1,88** | -1,57% | -1,88 | +0,00 | -2,8% (mín -3,5%, máx +0,3%) | - |
| 34 | SOL | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 118,09 | **-1,91** | -1,59% | -1,88 | -0,02 | -2,8% (mín -3,5%, máx +0,3%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 4 | 0 | 0,30 | 117,76 | **-2,24** | -1,87% | -1,88 | -0,36 | -2,8% (mín -3,5%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 117,30 | **-2,70** | -2,25% | -1,88 | -0,82 | -2,8% (mín -3,5%, máx +0,3%) | 9% |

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
