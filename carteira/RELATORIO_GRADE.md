# Grid, grid com hedge e rebalanceamento — 10/12/2026, 09:08:23 até 10:48:24 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 120,15 | **+0,15** | +0,12% | +0,15 | +0,00 | +0,6% (mín -0,1%, máx +1,0%) | - |
| 2 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 120,15 | **+0,15** | +0,12% | +0,15 | +0,00 | +0,6% (mín -0,1%, máx +1,0%) | - |
| 3 | BONK | Grid ±5% em 10 degraus | 1 | 0 | 0,19 | 120,11 | **+0,11** | +0,10% | +0,10 | +0,01 | +0,5% (mín -0,2%, máx +0,8%) | 0% |
| 4 | SOL | Grid ±5% em 10 degraus | 0 | 0 | 0,15 | 120,11 | **+0,11** | +0,09% | +0,15 | -0,04 | +0,6% (mín -0,1%, máx +1,0%) | 0% |
| 5 | SOL | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 120,11 | **+0,11** | +0,09% | +0,15 | -0,04 | +0,6% (mín -0,1%, máx +1,0%) | 0% |
| 6 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 120,10 | **+0,10** | +0,09% | +0,10 | +0,00 | +0,5% (mín -0,2%, máx +0,8%) | - |
| 7 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 120,10 | **+0,10** | +0,09% | +0,10 | +0,00 | +0,5% (mín -0,2%, máx +0,8%) | - |
| 8 | SOL | Grid ±3% em 12 degraus | 6 | 3 | 0,35 | 120,08 | **+0,08** | +0,07% | +0,15 | -0,06 | +0,6% (mín -0,1%, máx +1,0%) | 0% |
| 9 | BONK | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 120,08 | **+0,08** | +0,06% | +0,10 | -0,03 | +0,5% (mín -0,2%, máx +0,8%) | 0% |
| 10 | BONK | Grid ±3% em 12 degraus | 2 | 1 | 0,22 | 120,07 | **+0,07** | +0,06% | +0,10 | -0,04 | +0,5% (mín -0,2%, máx +0,8%) | 0% |
| 11 | POPCAT | Grid ±3% em 12 degraus | 2 | 1 | 0,22 | 119,90 | **-0,10** | -0,08% | -0,13 | +0,03 | +0,1% (mín -0,3%, máx +0,7%) | 0% |
| 12 | POPCAT | Grid ±5% em 10 degraus | 1 | 0 | 0,19 | 119,90 | **-0,10** | -0,08% | -0,13 | +0,03 | +0,1% (mín -0,3%, máx +0,7%) | 0% |
| 13 | POPCAT | Grid ±10% em 10 degraus | 0 | 0 | 0,15 | 119,89 | **-0,11** | -0,09% | -0,13 | +0,02 | +0,1% (mín -0,3%, máx +0,7%) | 0% |
| 14 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,87 | **-0,13** | -0,11% | -0,13 | +0,00 | +0,1% (mín -0,3%, máx +0,7%) | - |
| 15 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,87 | **-0,13** | -0,11% | -0,13 | +0,00 | +0,1% (mín -0,3%, máx +0,7%) | - |
| 16 | SOL | Grid ±5% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | +0,15 | -0,32 | +0,6% (mín -0,1%, máx +1,0%) | 0% |
| 17 | SOL | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | +0,15 | -0,32 | +0,6% (mín -0,1%, máx +1,0%) | 0% |
| 18 | POPCAT | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,13 | -0,04 | +0,1% (mín -0,3%, máx +0,7%) | 0% |
| 19 | BONK | Grid ±10% em 10 degraus com hedge | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | +0,10 | -0,28 | +0,5% (mín -0,2%, máx +0,8%) | 0% |
| 20 | POPCAT | Grid ±5% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | -0,13 | -0,09 | +0,1% (mín -0,3%, máx +0,7%) | 0% |
| 21 | BONK | Grid ±5% em 10 degraus com hedge | 1 | 0 | 0,22 | 119,78 | **-0,22** | -0,18% | +0,10 | -0,32 | +0,5% (mín -0,2%, máx +0,8%) | 0% |

Falhas de leitura de preço: 0; pausas de mais de 1 min: 0; preços malucos ignorados: 0.

## O que cada robô faz

- **Grid ±3% em 12 degraus** — 12 degraus geométricos entre −3% e +3% do preço inicial (degrau de ~0.50%); compra quando cai um degrau, vende quando sobe um
- **Grid ±5% em 10 degraus** — 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grid ±10% em 10 degraus** — 10 degraus geométricos entre −10% e +10% do preço inicial (degrau de ~2.03%); compra quando cai um degrau, vende quando sobe um
- **Grid ±5% em 10 degraus com hedge** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grid ±10% em 10 degraus com hedge** — grid igual ao lado + venda a descoberto (perpétuo) do mesmo tamanho da moeda em carteira, ajustada a cada negócio: a subida/queda do preço se anula e sobra só o lucro dos degraus; 10 degraus geométricos entre −10% e +10% do preço inicial (degrau de ~2.03%); compra quando cai um degrau, vende quando sobe um
- **Rebalanceamento a cada 1% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 51% ou cai abaixo de 49% do total, volta para 50/50 (vende na alta, compra na baixa)
- **Rebalanceamento a cada 3% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 53% ou cai abaixo de 47% do total, volta para 50/50 (vende na alta, compra na baixa)

## As contas (por que dá ou não dá lucro)

**Grid:** cada ciclo completo (comprar num degrau e vender um degrau acima) rende `degrau − 2 × taxa`. Com taxa de 0,3%: degrau de 0,5% → +0,1% por ciclo; degrau de 1% → +0,4%; degrau de 2% → +1,4%. Na pump.fun a taxa é ~1,75% por lado (3,5% ida e volta), então lá o grid só empataria com degraus acima de 3,5% — por isso aqui ele roda em moedas grandes de corretora (SOL, POPCAT, BONK).

**Lucro do grid = (nº de ciclos × lucro por ciclo) + o que o preço fez com a parte em moeda.** Se o preço só cai, o grid vai comprando até ficar 100% em moeda e perde junto com o preço (perde menos que comprar tudo no início). Se só sobe e sai da faixa, ele vende tudo cedo e deixa de ganhar a alta. Ele ganha em mercado que sobe e desce dentro da faixa.

**Grid com hedge:** o mesmo grid, mas com uma venda a descoberto (contrato perpétuo) do tamanho exato da moeda que o grid tem. Se o preço cai, o grid perde e o hedge ganha o mesmo; se sobe, o contrário. Sobra o lucro dos degraus menos as taxas (0,05% a cada ajuste do hedge). O "parado 50/50" não serve de comparação para ele: o certo é comparar com zero (não fazer nada). Custo que a simulação não inclui: o juro do perpétuo (funding), que pode ser a favor ou contra (em geral ±0,01% a cada 8 h).

**Rebalanceamento:** mantém 50/50; vende quando a moeda sobe, compra quando cai. Ganha do "parado 50/50" quando o preço vai e volta (o famoso "bônus de rebalanceamento" ≈ ¼ × variância); perde quando o preço vai numa direção só, e cada ajuste paga 0,3%.

**Para ser lucrativo de verdade o robô precisa:** lucro > 0 E lucro maior que "parado 50/50". Uma noite é pouca amostra.
