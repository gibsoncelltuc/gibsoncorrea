# Grid, grid com hedge e rebalanceamento — 10/12/2026, 16:47:05 até 09:00:00 (fim)

> **Atenção (11/12):** esta noite tinha um erro de conta: o grid comprava/vendia no preço do momento, que às vezes já tinha passado do degrau, e ganhava esse "pulo". Um robô de verdade (ordem limitada) não ganha isso. Os lucros dos grids aqui estão inflados (~3x no grid de ±1%). Corrigido e refeito na noite de 11→12/12.

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%); entraram no teste às 20h25 de 10/12, então comparam com o próprio preço de entrada.

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 86 | 45 | 0,73 | 123,30 | **+3,30** | +2,75% | +1,13 | +2,17 | +1,9% (mín -0,9%, máx +2,4%) | 28% |
| 2 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 27 | 15 | 0,23 | 121,73 | **+1,73** | +1,44% | +1,13 | +0,60 | +1,9% (mín -0,9%, máx +2,4%) | 0% |
| 3 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 9 | 5 | 0,11 | 121,46 | **+1,46** | +1,22% | +1,13 | +0,33 | +1,9% (mín -0,9%, máx +2,4%) | 0% |
| 4 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 71 | 35 | 0,60 | 121,15 | **+1,15** | +0,96% | -0,13 | +1,28 | -0,2% (mín -1,9%, máx +0,9%) | 19% |
| 5 | POPCAT | Grid ±5% em 10 degraus | 11 | 5 | 0,57 | 120,24 | **+0,24** | +0,20% | -0,31 | +0,54 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 6 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 15 | 7 | 0,14 | 120,23 | **+0,23** | +0,19% | -0,13 | +0,36 | -0,2% (mín -1,9%, máx +0,9%) | 0% |
| 7 | POPCAT | Grid ±3% em 12 degraus | 31 | 15 | 1,16 | 120,18 | **+0,18** | +0,15% | -0,31 | +0,48 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 8 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 3 | 1 | 0,06 | 120,00 | **+0,00** | +0,00% | -0,13 | +0,13 | -0,2% (mín -1,9%, máx +0,9%) | 0% |
| 9 | POPCAT | Grid ±10% em 10 degraus | 3 | 1 | 0,27 | 119,96 | **-0,04** | -0,03% | -0,31 | +0,27 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 10 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 15 | 7 | 0,17 | 119,83 | **-0,17** | -0,14% | -0,13 | -0,04 | -0,2% (mín -1,9%, máx +0,9%) | 0% |
| 11 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 24 | 10 | 0,25 | 119,75 | **-0,25** | -0,21% | -0,75 | +0,51 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 12 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 24 | 10 | 0,20 | 119,74 | **-0,26** | -0,22% | -0,75 | +0,49 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 13 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 27 | 15 | 0,27 | 119,73 | **-0,27** | -0,23% | +1,13 | -1,40 | +1,9% (mín -0,9%, máx +2,4%) | 0% |
| 14 | BONK | Grid ±5% em 10 degraus | 12 | 5 | 0,61 | 119,70 | **-0,30** | -0,25% | -0,66 | +0,36 | -0,8% (mín -2,6%, máx +0,2%) | 0% |
| 15 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,69 | **-0,31** | -0,25% | -0,31 | +0,00 | -0,2% (mín -3,0%, máx +0,7%) | - |
| 16 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,69 | **-0,31** | -0,25% | -0,31 | +0,00 | -0,2% (mín -3,0%, máx +0,7%) | - |
| 17 | SOL | Grid ±10% em 10 degraus com hedge | 3 | 0 | 0,31 | 119,69 | **-0,31** | -0,26% | -2,20 | +1,89 | -3,4% (mín -4,7%, máx +0,3%) | 0% |
| 18 | BONK | Grid ±10% em 10 degraus com hedge | 3 | 1 | 0,31 | 119,69 | **-0,31** | -0,26% | -0,66 | +0,35 | -0,8% (mín -2,6%, máx +0,2%) | 0% |
| 19 | POPCAT | Grid ±10% em 10 degraus com hedge | 3 | 1 | 0,31 | 119,69 | **-0,31** | -0,26% | -0,31 | -0,00 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 20 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 8 | 3 | 0,10 | 119,65 | **-0,35** | -0,30% | -0,75 | +0,40 | -1,2% (mín -2,6%, máx +1,0%) | 0% |
| 21 | SOL | Grid ±5% em 10 degraus com hedge | 5 | 0 | 0,40 | 119,60 | **-0,40** | -0,33% | -2,20 | +1,80 | -3,4% (mín -4,7%, máx +0,3%) | 0% |
| 22 | BONK | Grid ±10% em 10 degraus | 3 | 1 | 0,27 | 119,59 | **-0,41** | -0,34% | -0,66 | +0,25 | -0,8% (mín -2,6%, máx +0,2%) | 0% |
| 23 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 50 | 22 | 0,53 | 119,47 | **-0,53** | -0,44% | -0,75 | +0,22 | -1,2% (mín -2,6%, máx +1,0%) | 46% |
| 24 | BONK | Grid ±3% em 12 degraus | 32 | 15 | 1,19 | 119,35 | **-0,65** | -0,54% | -0,66 | +0,01 | -0,8% (mín -2,6%, máx +0,2%) | 0% |
| 25 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,34 | **-0,66** | -0,55% | -0,66 | +0,00 | -0,8% (mín -2,6%, máx +0,2%) | - |
| 26 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,34 | **-0,66** | -0,55% | -0,66 | +0,00 | -0,8% (mín -2,6%, máx +0,2%) | - |
| 27 | POPCAT | Grid ±5% em 10 degraus com hedge | 11 | 5 | 0,66 | 119,34 | **-0,66** | -0,55% | -0,31 | -0,36 | -0,2% (mín -3,0%, máx +0,7%) | 0% |
| 28 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 50 | 22 | 0,43 | 119,30 | **-0,70** | -0,58% | -0,75 | +0,06 | -1,2% (mín -2,6%, máx +1,0%) | 46% |
| 29 | BONK | Grid ±5% em 10 degraus com hedge | 12 | 5 | 0,71 | 119,29 | **-0,71** | -0,59% | -0,66 | -0,05 | -0,8% (mín -2,6%, máx +0,2%) | 0% |
| 30 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 71 | 35 | 0,74 | 119,26 | **-0,74** | -0,62% | -0,13 | -0,61 | -0,2% (mín -1,9%, máx +0,9%) | 19% |
| 31 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 86 | 45 | 0,90 | 119,10 | **-0,90** | -0,75% | +1,13 | -2,02 | +1,9% (mín -0,9%, máx +2,4%) | 28% |
| 32 | SOL | Grid ±10% em 10 degraus | 3 | 0 | 0,27 | 117,83 | **-2,17** | -1,81% | -2,20 | +0,03 | -3,4% (mín -4,7%, máx +0,3%) | 0% |
| 33 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 117,80 | **-2,20** | -1,83% | -2,20 | +0,00 | -3,4% (mín -4,7%, máx +0,3%) | - |
| 34 | SOL | Rebalanceamento a cada 1% de desvio | 1 | 1 | 0,19 | 117,80 | **-2,20** | -1,83% | -2,20 | -0,00 | -3,4% (mín -4,7%, máx +0,3%) | - |
| 35 | SOL | Grid ±5% em 10 degraus | 5 | 0 | 0,34 | 117,31 | **-2,69** | -2,24% | -2,20 | -0,49 | -3,4% (mín -4,7%, máx +0,3%) | 0% |
| 36 | SOL | Grid ±3% em 12 degraus | 13 | 3 | 0,58 | 116,67 | **-3,33** | -2,78% | -2,20 | -1,14 | -3,4% (mín -4,7%, máx +0,3%) | 39% |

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
