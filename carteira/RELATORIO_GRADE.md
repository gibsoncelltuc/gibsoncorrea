# Grid, grid com hedge e rebalanceamento — 11/12/2026, 09:07:14 até 09:15:43 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

Robôs "taxa baixa 0,05%": mesma estratégia com o custo de um pool concentrado SOL/USDC (Orca/Raydium, 0,01–0,05%) e, no hedge, a taxa da Hyperliquid com ordem limitada (0,015%). Grid negocia com ordem limitada: compra e vende exatamente no preço do degrau (sem ganhar o pulo do preço).

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BONK | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 120,14 | **+0,14** | +0,11% | +0,13 | +0,01 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 2 | BONK | Grid ±3% em 12 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 120,12 | **+0,12** | +0,10% | +0,13 | -0,01 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 3 | BONK | Grid ±1% em 10 degraus — taxa baixa 0,05% | 2 | 1 | 0,05 | 120,10 | **+0,10** | +0,09% | +0,13 | -0,02 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 4 | BONK | Grid ±5% em 10 degraus | 1 | 0 | 0,19 | 119,99 | **-0,01** | -0,01% | -0,02 | +0,01 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 5 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,98 | **-0,02** | -0,02% | -0,02 | +0,00 | +0,3% (mín -0,2%, máx +0,3%) | - |
| 6 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,98 | **-0,02** | -0,02% | -0,02 | +0,00 | +0,3% (mín -0,2%, máx +0,3%) | - |
| 7 | BONK | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 119,98 | **-0,02** | -0,02% | -0,02 | -0,00 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 8 | BONK | Grid ±3% em 12 degraus | 1 | 0 | 0,19 | 119,97 | **-0,03** | -0,02% | -0,02 | -0,01 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 9 | SOL | Grid ±5% em 10 degraus — taxa baixa 0,05% | 0 | 0 | 0,03 | 119,95 | **-0,05** | -0,04% | -0,05 | +0,00 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 10 | BONK | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 1 | 0 | 0,05 | 119,95 | **-0,05** | -0,04% | +0,13 | -0,18 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 11 | SOL | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 1 | 0 | 0,05 | 119,95 | **-0,05** | -0,04% | -0,05 | +0,00 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 12 | SOL | Grid ±3% em 12 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,94 | **-0,06** | -0,05% | -0,05 | -0,01 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 13 | SOL | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 1 | 0 | 0,05 | 119,94 | **-0,06** | -0,05% | -0,05 | -0,01 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 14 | SOL | Grid ±1% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,94 | **-0,06** | -0,05% | -0,05 | -0,01 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 15 | POPCAT | Grid ±3% em 12 degraus com hedge — taxa baixa 0,05% | 1 | 0 | 0,05 | 119,94 | **-0,06** | -0,05% | -0,23 | +0,17 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 16 | BONK | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 2 | 1 | 0,06 | 119,93 | **-0,07** | -0,06% | +0,13 | -0,20 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 17 | POPCAT | Grid ±1% em 10 degraus com hedge — taxa baixa 0,05% | 2 | 0 | 0,06 | 119,92 | **-0,08** | -0,07% | -0,23 | +0,15 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 18 | SOL | Grid ±5% em 10 degraus | 0 | 0 | 0,15 | 119,83 | **-0,17** | -0,14% | -0,20 | +0,03 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 19 | SOL | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 119,83 | **-0,17** | -0,14% | -0,20 | +0,03 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 20 | SOL | Grid ±5% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,20 | +0,03 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 21 | SOL | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,20 | +0,03 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 22 | POPCAT | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,38 | +0,20 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 23 | BONK | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,02 | -0,15 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 24 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,80 | **-0,20** | -0,17% | -0,20 | +0,00 | -0,0% (mín -0,1%, máx +0,2%) | - |
| 25 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,80 | **-0,20** | -0,17% | -0,20 | +0,00 | -0,0% (mín -0,1%, máx +0,2%) | - |
| 26 | SOL | Grid ±3% em 12 degraus | 1 | 0 | 0,19 | 119,79 | **-0,21** | -0,17% | -0,20 | -0,01 | -0,0% (mín -0,1%, máx +0,2%) | 0% |
| 27 | POPCAT | Grid ±5% em 10 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,78 | **-0,22** | -0,19% | -0,23 | +0,01 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 28 | BONK | Grid ±5% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,19% | -0,02 | -0,20 | +0,3% (mín -0,2%, máx +0,3%) | 0% |
| 29 | POPCAT | Grid ±5% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,19% | -0,38 | +0,15 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 30 | POPCAT | Grid ±3% em 12 degraus — taxa baixa 0,05% | 1 | 0 | 0,04 | 119,76 | **-0,24** | -0,20% | -0,23 | -0,01 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 31 | POPCAT | Grid ±1% em 10 degraus — taxa baixa 0,05% | 2 | 0 | 0,05 | 119,74 | **-0,26** | -0,22% | -0,23 | -0,03 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 32 | POPCAT | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 119,69 | **-0,31** | -0,26% | -0,38 | +0,07 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 33 | POPCAT | Grid ±5% em 10 degraus | 1 | 0 | 0,19 | 119,63 | **-0,37** | -0,31% | -0,38 | +0,01 | -0,3% (mín -0,3%, máx +0,0%) | 0% |
| 34 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,62 | **-0,38** | -0,32% | -0,38 | +0,00 | -0,3% (mín -0,3%, máx +0,0%) | - |
| 35 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,62 | **-0,38** | -0,32% | -0,38 | +0,00 | -0,3% (mín -0,3%, máx +0,0%) | - |
| 36 | POPCAT | Grid ±3% em 12 degraus | 1 | 0 | 0,19 | 119,62 | **-0,38** | -0,32% | -0,38 | -0,01 | -0,3% (mín -0,3%, máx +0,0%) | 0% |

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
