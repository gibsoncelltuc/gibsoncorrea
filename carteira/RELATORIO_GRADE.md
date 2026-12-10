# Grid (grade) e rebalanceamento — 09/12/2026, 22:47:53 até 22:48:09 (parcial)

Conta demo de US$ 120 por robô (≈ 2 SOL), preço real a cada 5 s (DexScreener, par mais líquido), taxa de 0,30% por negócio + US$ 0,002 de rede. "Parado 50/50" = comprar metade e não mexer mais (o que o robô precisa vencer).

| # | Ativo | Robô | Negócios | Ciclos | Taxas (US$) | Valor agora | **Lucro (US$)** | Lucro % | Parado 50/50 | Robô − parado | Preço do ativo | Fora da faixa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SOL | Grade ±5% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 2 | SOL | Grade ±10% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 3 | POPCAT | Grade ±5% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 4 | POPCAT | Grade ±10% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 5 | BONK | Grade ±5% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 6 | BONK | Grade ±10% em 10 degraus | 0 | 0 | 0,15 | 119,85 | **-0,15** | -0,13% | -0,18 | +0,03 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 7 | SOL | Grade ±3% em 12 degraus | 0 | 0 | 0,16 | 119,84 | **-0,16** | -0,13% | -0,18 | +0,02 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 8 | POPCAT | Grade ±3% em 12 degraus | 0 | 0 | 0,16 | 119,84 | **-0,16** | -0,13% | -0,18 | +0,02 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 9 | BONK | Grade ±3% em 12 degraus | 0 | 0 | 0,16 | 119,84 | **-0,16** | -0,13% | -0,18 | +0,02 | +0,0% (mín +0,0%, máx +0,0%) | 0% |
| 10 | SOL | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |
| 11 | SOL | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |
| 12 | POPCAT | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |
| 13 | POPCAT | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |
| 14 | BONK | Rebalanceamento a cada 1% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |
| 15 | BONK | Rebalanceamento a cada 3% de desvio | 0 | 0 | 0,18 | 119,82 | **-0,18** | -0,15% | -0,18 | +0,00 | +0,0% (mín +0,0%, máx +0,0%) | - |

Falhas de leitura de preço: 0; pausas de mais de 1 min: 0.

## O que cada robô faz

- **Grade ±3% em 12 degraus** — 12 degraus geométricos entre −3% e +3% do preço inicial (degrau de ~0.50%); compra quando cai um degrau, vende quando sobe um
- **Grade ±5% em 10 degraus** — 10 degraus geométricos entre −5% e +5% do preço inicial (degrau de ~1.01%); compra quando cai um degrau, vende quando sobe um
- **Grade ±10% em 10 degraus** — 10 degraus geométricos entre −10% e +10% do preço inicial (degrau de ~2.03%); compra quando cai um degrau, vende quando sobe um
- **Rebalanceamento a cada 1% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 51% ou cai abaixo de 49% do total, volta para 50/50 (vende na alta, compra na baixa)
- **Rebalanceamento a cada 3% de desvio** — metade em o ativo, metade em dólar; quando a parte em o ativo passa de 53% ou cai abaixo de 47% do total, volta para 50/50 (vende na alta, compra na baixa)

## As contas (por que dá ou não dá lucro)

**Grade:** cada ciclo completo (comprar num degrau e vender um degrau acima) rende `degrau − 2 × taxa`. Com taxa de 0,3%: degrau de 0,5% → +0,1% por ciclo; degrau de 1% → +0,4%; degrau de 2% → +1,4%. Na pump.fun a taxa é ~1,75% por lado (3,5% ida e volta), então lá a grade só empataria com degraus acima de 3,5% — por isso aqui ela roda em moedas grandes de corretora (SOL, POPCAT, BONK).

**Lucro da grade = (nº de ciclos × lucro por ciclo) + o que o preço fez com a parte em moeda.** Se o preço só cai, a grade vai comprando até ficar 100% em moeda e perde junto com o preço (perde menos que comprar tudo no início). Se só sobe e sai da faixa, ela vende tudo cedo e deixa de ganhar a alta. Ela ganha em mercado que sobe e desce dentro da faixa.

**Rebalanceamento:** mantém 50/50; vende quando a moeda sobe, compra quando cai. Ganha do "parado 50/50" quando o preço vai e volta (o famoso "bônus de rebalanceamento" ≈ ¼ × variância); perde quando o preço vai numa direção só, e cada ajuste paga 0,3%.

**Para ser lucrativo de verdade o robô precisa:** lucro > 0 E lucro maior que "parado 50/50". Uma noite é pouca amostra.
