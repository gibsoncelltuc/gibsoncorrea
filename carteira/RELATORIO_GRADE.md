# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 07:57:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 86 | 45 | 0,73 | 123,30 | **+3,30** | +2,75% | +0,93 | +2,37 | +1,6% (mín -0,9%, máx +1,6%) | 20% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 26 | 14 | 0,22 | 121,63 | **+1,63** | +1,36% | +0,93 | +0,71 | +1,6% (mín -0,9%, máx +1,6%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 4 | 0,10 | 121,31 | **+1,31** | +1,09% | +0,93 | +0,38 | +1,6% (mín -0,9%, máx +1,6%) | 0% |
| 4 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 61 | 30 | 0,52 | 120,99 | **+0,99** | +0,82% | -0,03 | +1,02 | +0,0% (mín -1,9%, máx +0,9%) | 21% |
| 5 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 15 | 7 | 0,14 | 120,33 | **+0,33** | +0,27% | -0,03 | +0,36 | +0,0% (mín -1,9%, máx +0,9%) | 0% |
| 6 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 120,10 | **+0,10** | +0,08% | -0,03 | +0,13 | +0,0% (mín -1,9%, máx +0,9%) | 0% |
| 7 | POPCAT | Grid ±5% em 10 degraus | 10 | 4 | 0,54 | 120,02 | **+0,02** | +0,01% | -0,50 | +0,52 | -0,5% (mín -3,0%, máx +0,7%) | 0% |
| 8 | POPCAT | Grid ±3% em 12 degraus | 28 | 13 | 1,06 | 119,96 | **-0,04** | -0,04% | -0,50 | +0,46 | -0,5% (mín -3,0%, máx +0,7%) | 0% |
| 9 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 15 | 7 | 0,17 | 119,83 | **-0,17** | -0,14% | -0,03 | -0,14 | +0,0% (mín -1,9%, máx +0,9%) | 0% |
| 10 | BONK | Grid ±5% em 10 degraus | 12 | 5 | 0,61 | 119,81 | **-0,19** | -0,16% | -0,57 | +0,38 | -0,6% (mín -2,6%, máx +0,2%) | 0% |
| 11 | POPCAT | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 119,78 | **-0,22** | -0,18% | -0,50 | +0,28 | -0,5% (mín -3,0%, máx +0,7%) | 0% |
| 12 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 24 | 10 | 0,25 | 119,75 | **-0,25** | -0,21% | -0,74 | +0,50 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 13 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 24 | 10 | 0,20 | 119,75 | **-0,25** | -0,21% | -0,74 | +0,50 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 14 | POPCAT | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -0,50 | +0,24 | -0,5% (mín -3,0%, máx +0,7%) | 0% |
| 15 | BONK | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -0,57 | +0,30 | -0,6% (mín -2,6%, máx +0,2%) | 0% |
| 16 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 26 | 14 | 0,27 | 119,73 | **-0,27** | -0,22% | +0,93 | -1,19 | +1,6% (mín -0,9%, máx +1,6%) | 0% |
| 17 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,19 | +1,88 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 18 | BONK | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 119,69 | **-0,31** | -0,26% | -0,57 | +0,25 | -0,6% (mín -2,6%, máx +0,2%) | 0% |
| 19 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 3 | 0,10 | 119,66 | **-0,34** | -0,28% | -0,74 | +0,40 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 20 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,19 | +1,79 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 21 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,50 | **-0,50** | -0,42% | -0,50 | +0,00 | -0,5% (mín -3,0%, máx +0,7%) | - |
| 22 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,50 | **-0,50** | -0,42% | -0,50 | +0,00 | -0,5% (mín -3,0%, máx +0,7%) | - |
| 23 | BONK | Grid ±3% em 12 degraus | 29 | 13 | 1,09 | 119,48 | **-0,52** | -0,44% | -0,57 | +0,04 | -0,6% (mín -2,6%, máx +0,2%) | 0% |
| 24 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,74 | +0,21 | -1,2% (mín -2,6%, máx +1,0%) | 40% |
| 25 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,43 | **-0,57** | -0,47% | -0,57 | +0,00 | -0,6% (mín -2,6%, máx +0,2%) | - |
| 26 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,43 | **-0,57** | -0,47% | -0,57 | +0,00 | -0,6% (mín -2,6%, máx +0,2%) | - |
| 27 | POPCAT | Grid ±5% em 10 degraus com hedge | 10 | 4 | 0,62 | 119,38 | **-0,62** | -0,52% | -0,50 | -0,12 | -0,5% (mín -3,0%, máx +0,7%) | 0% |
| 28 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 61 | 30 | 0,64 | 119,36 | **-0,64** | -0,53% | -0,03 | -0,61 | +0,0% (mín -1,9%, máx +0,9%) | 21% |
| 29 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,32 | **-0,68** | -0,56% | -0,74 | +0,07 | -1,2% (mín -2,6%, máx +1,0%) | 40% |
| 30 | BONK | Grid ±5% em 10 degraus com hedge | 12 | 5 | 0,71 | 119,29 | **-0,71** | -0,59% | -0,57 | -0,14 | -0,6% (mín -2,6%, máx +0,2%) | 0% |
| 31 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 86 | 45 | 0,90 | 119,10 | **-0,90** | -0,75% | +0,93 | -1,82 | +1,6% (mín -0,9%, máx +1,6%) | 20% |
| 32 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,85 | **-2,15** | -1,79% | -2,19 | +0,03 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 33 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,81 | **-2,19** | -1,82% | -2,19 | +0,00 | -3,3% (mín -4,7%, máx +0,3%) | - |
| 34 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,81 | **-2,19** | -1,82% | -2,19 | -0,00 | -3,3% (mín -4,7%, máx +0,3%) | - |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 117,33 | **-2,67** | -2,23% | -2,19 | -0,49 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,69 | **-3,31** | -2,76% | -2,19 | -1,13 | -3,3% (mín -4,7%, máx +0,3%) | 34% |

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
