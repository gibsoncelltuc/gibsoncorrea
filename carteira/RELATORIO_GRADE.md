# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 07:17:29 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 78 | 41 | 0,66 | 123,13 | **+3,13** | +2,61% | +0,83 | +2,30 | +1,4% (mín -0,9%, máx +1,5%) | 16% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 25 | 13 | 0,21 | 121,57 | **+1,57** | +1,31% | +0,83 | +0,75 | +1,4% (mín -0,9%, máx +1,5%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 4 | 0,10 | 121,23 | **+1,23** | +1,02% | +0,83 | +0,40 | +1,4% (mín -0,9%, máx +1,5%) | 0% |
| 4 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 58 | 27 | 0,50 | 120,60 | **+0,60** | +0,50% | -0,32 | +0,92 | -0,5% (mín -1,9%, máx +0,9%) | 23% |
| 5 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 14 | 6 | 0,13 | 119,99 | **-0,01** | -0,00% | -0,32 | +0,32 | -0,5% (mín -1,9%, máx +0,9%) | 0% |
| 6 | POPCAT | Grid ±5% em 10 degraus | 10 | 4 | 0,54 | 119,90 | **-0,10** | -0,08% | -0,60 | +0,50 | -0,7% (mín -3,0%, máx +0,7%) | 0% |
| 7 | POPCAT | Grid ±3% em 12 degraus | 27 | 12 | 1,03 | 119,86 | **-0,14** | -0,12% | -0,60 | +0,46 | -0,7% (mín -3,0%, máx +0,7%) | 0% |
| 8 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 14 | 6 | 0,16 | 119,84 | **-0,16** | -0,13% | -0,32 | +0,16 | -0,5% (mín -1,9%, máx +0,9%) | 0% |
| 9 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 23 | 10 | 0,20 | 119,79 | **-0,21** | -0,17% | -0,69 | +0,48 | -1,1% (mín -2,6%, máx +1,0%) | 0% |
| 10 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 2 | 0 | 0,05 | 119,77 | **-0,23** | -0,19% | -0,32 | +0,09 | -0,5% (mín -1,9%, máx +0,9%) | 0% |
| 11 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 23 | 10 | 0,24 | 119,76 | **-0,24** | -0,20% | -0,69 | +0,45 | -1,1% (mín -2,6%, máx +1,0%) | 0% |
| 12 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 25 | 13 | 0,26 | 119,74 | **-0,26** | -0,21% | +0,83 | -1,08 | +1,4% (mín -0,9%, máx +1,5%) | 0% |
| 13 | POPCAT | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -0,60 | +0,34 | -0,7% (mín -3,0%, máx +0,7%) | 0% |
| 14 | BONK | Grid ±10% em 10 degraus com hedge | 2 | 0 | 0,26 | 119,74 | **-0,26** | -0,22% | -0,85 | +0,59 | -1,1% (mín -2,6%, máx +0,2%) | 0% |
| 15 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 3 | 0,10 | 119,72 | **-0,28** | -0,23% | -0,69 | +0,41 | -1,1% (mín -2,6%, máx +1,0%) | 0% |
| 16 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,14 | +1,83 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 17 | POPCAT | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 119,66 | **-0,34** | -0,28% | -0,60 | +0,26 | -0,7% (mín -3,0%, máx +0,7%) | 0% |
| 18 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,14 | +1,74 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 19 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,69 | +0,16 | -1,1% (mín -2,6%, máx +1,0%) | 36% |
| 20 | BONK | Grid ±5% em 10 degraus | 12 | 5 | 0,61 | 119,47 | **-0,53** | -0,44% | -0,85 | +0,32 | -1,1% (mín -2,6%, máx +0,2%) | 0% |
| 21 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,43 | **-0,57** | -0,48% | -0,69 | +0,12 | -1,1% (mín -2,6%, máx +1,0%) | 36% |
| 22 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,40 | **-0,60** | -0,50% | -0,60 | +0,00 | -0,7% (mín -3,0%, máx +0,7%) | - |
| 23 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,40 | **-0,60** | -0,50% | -0,60 | +0,00 | -0,7% (mín -3,0%, máx +0,7%) | - |
| 24 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 58 | 27 | 0,61 | 119,39 | **-0,61** | -0,51% | -0,32 | -0,29 | -0,5% (mín -1,9%, máx +0,9%) | 23% |
| 25 | POPCAT | Grid ±5% em 10 degraus com hedge | 10 | 4 | 0,62 | 119,38 | **-0,62** | -0,52% | -0,60 | -0,02 | -0,7% (mín -3,0%, máx +0,7%) | 0% |
| 26 | BONK | Grid ±10% em 10 degraus | 2 | 0 | 0,23 | 119,34 | **-0,66** | -0,55% | -0,85 | +0,19 | -1,1% (mín -2,6%, máx +0,2%) | 0% |
| 27 | BONK | Grid ±5% em 10 degraus com hedge | 12 | 5 | 0,71 | 119,29 | **-0,71** | -0,59% | -0,85 | +0,14 | -1,1% (mín -2,6%, máx +0,2%) | 0% |
| 28 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 78 | 41 | 0,81 | 119,19 | **-0,81** | -0,68% | +0,83 | -1,64 | +1,4% (mín -0,9%, máx +1,5%) | 16% |
| 29 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,15 | **-0,85** | -0,71% | -0,85 | +0,00 | -1,1% (mín -2,6%, máx +0,2%) | - |
| 30 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,15 | **-0,85** | -0,71% | -0,85 | +0,00 | -1,1% (mín -2,6%, máx +0,2%) | - |
| 31 | BONK | Grid ±3% em 12 degraus | 28 | 12 | 1,06 | 119,11 | **-0,89** | -0,74% | -0,85 | -0,04 | -1,1% (mín -2,6%, máx +0,2%) | 0% |
| 32 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,92 | **-2,08** | -1,74% | -2,14 | +0,05 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 33 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,86 | **-2,14** | -1,78% | -2,14 | +0,00 | -3,3% (mín -4,7%, máx +0,3%) | - |
| 34 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,86 | **-2,14** | -1,78% | -2,14 | -0,00 | -3,3% (mín -4,7%, máx +0,3%) | - |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 117,42 | **-2,58** | -2,15% | -2,14 | -0,44 | -3,3% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,79 | **-3,21** | -2,68% | -2,14 | -1,08 | -3,3% (mín -4,7%, máx +0,3%) | 31% |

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
