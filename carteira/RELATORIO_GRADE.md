# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 08:17:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 86 | 45 | 0,73 | 123,30 | **+3,30** | +2,75% | +1,15 | +2,15 | +2,0% (mín -0,9%, máx +2,1%) | 22% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 27 | 15 | 0,23 | 121,74 | **+1,74** | +1,45% | +1,15 | +0,59 | +2,0% (mín -0,9%, máx +2,1%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 9 | 5 | 0,11 | 121,48 | **+1,48** | +1,23% | +1,15 | +0,32 | +2,0% (mín -0,9%, máx +2,1%) | 0% |
| 4 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 62 | 30 | 0,53 | 120,78 | **+0,78** | +0,65% | -0,23 | +1,01 | -0,3% (mín -1,9%, máx +0,9%) | 20% |
| 5 | POPCAT | Grid ±5% em 10 degraus | 11 | 5 | 0,57 | 120,26 | **+0,26** | +0,22% | -0,28 | +0,54 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 6 | POPCAT | Grid ±3% em 12 degraus | 30 | 14 | 1,13 | 120,21 | **+0,21** | +0,18% | -0,28 | +0,49 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 7 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 15 | 7 | 0,14 | 120,13 | **+0,13** | +0,11% | -0,23 | +0,36 | -0,3% (mín -1,9%, máx +0,9%) | 0% |
| 8 | POPCAT | Grid ±10% em 10 degraus | 3 | 1 | 0,27 | 119,99 | **-0,01** | -0,01% | -0,28 | +0,27 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 9 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 119,91 | **-0,09** | -0,08% | -0,23 | +0,13 | -0,3% (mín -1,9%, máx +0,9%) | 0% |
| 10 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 15 | 7 | 0,17 | 119,83 | **-0,17** | -0,14% | -0,23 | +0,05 | -0,3% (mín -1,9%, máx +0,9%) | 0% |
| 11 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 24 | 10 | 0,25 | 119,75 | **-0,25** | -0,21% | -0,90 | +0,65 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 12 | BONK | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -0,76 | +0,49 | -1,0% (mín -2,6%, máx +0,2%) | 0% |
| 13 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 27 | 15 | 0,27 | 119,73 | **-0,27** | -0,23% | +1,15 | -1,43 | +2,0% (mín -0,9%, máx +2,1%) | 0% |
| 14 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,72 | **-0,28** | -0,23% | -0,28 | +0,00 | -0,2% (mín -3,0%, máx +0,7%) | - |
| 15 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,72 | **-0,28** | -0,23% | -0,28 | +0,00 | -0,2% (mín -3,0%, máx +0,7%) | - |
| 16 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,34 | +2,03 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 17 | POPCAT | Grid ±10% em 10 degraus com hedge | 3 | 1 | 0,31 | 119,69 | **-0,31** | -0,26% | -0,28 | -0,03 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 18 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,34 | +1,94 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 19 | BONK | Grid ±5% em 10 degraus | 12 | 5 | 0,61 | 119,58 | **-0,42** | -0,35% | -0,76 | +0,34 | -1,0% (mín -2,6%, máx +0,2%) | 0% |
| 20 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 24 | 10 | 0,20 | 119,52 | **-0,48** | -0,40% | -0,90 | +0,42 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 21 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 3 | 0,10 | 119,47 | **-0,53** | -0,44% | -0,90 | +0,37 | -1,4% (mín -2,6%, máx +1,0%) | 0% |
| 22 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,90 | +0,37 | -1,4% (mín -2,6%, máx +1,0%) | 42% |
| 23 | BONK | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 119,46 | **-0,54** | -0,45% | -0,76 | +0,21 | -1,0% (mín -2,6%, máx +0,2%) | 0% |
| 24 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 62 | 30 | 0,65 | 119,35 | **-0,65** | -0,54% | -0,23 | -0,42 | -0,3% (mín -1,9%, máx +0,9%) | 20% |
| 25 | POPCAT | Grid ±5% em 10 degraus com hedge | 11 | 5 | 0,66 | 119,34 | **-0,66** | -0,55% | -0,28 | -0,38 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 26 | BONK | Grid ±5% em 10 degraus com hedge | 12 | 5 | 0,71 | 119,29 | **-0,71** | -0,59% | -0,76 | +0,05 | -1,0% (mín -2,6%, máx +0,2%) | 0% |
| 27 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,24 | **-0,76** | -0,63% | -0,76 | +0,00 | -1,0% (mín -2,6%, máx +0,2%) | - |
| 28 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,24 | **-0,76** | -0,63% | -0,76 | +0,00 | -1,0% (mín -2,6%, máx +0,2%) | - |
| 29 | BONK | Grid ±3% em 12 degraus | 29 | 13 | 1,09 | 119,22 | **-0,78** | -0,65% | -0,76 | -0,02 | -1,0% (mín -2,6%, máx +0,2%) | 0% |
| 30 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 86 | 45 | 0,90 | 119,10 | **-0,90** | -0,75% | +1,15 | -2,05 | +2,0% (mín -0,9%, máx +2,1%) | 22% |
| 31 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,01 | **-0,99** | -0,82% | -0,90 | -0,09 | -1,4% (mín -2,6%, máx +1,0%) | 42% |
| 32 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,66 | **-2,34** | -1,95% | -2,34 | +0,00 | -3,6% (mín -4,7%, máx +0,3%) | - |
| 33 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,66 | **-2,34** | -1,95% | -2,34 | -0,00 | -3,6% (mín -4,7%, máx +0,3%) | - |
| 34 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,63 | **-2,37** | -1,97% | -2,34 | -0,03 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 117,05 | **-2,95** | -2,46% | -2,34 | -0,61 | -3,6% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,38 | **-3,62** | -3,02% | -2,34 | -1,28 | -3,6% (mín -4,7%, máx +0,3%) | 36% |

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
