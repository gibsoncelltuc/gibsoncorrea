# Peneira de estratégias — 09/12/2026, 18:07:01 até 23:27:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 73 | 36 / 37 | 49% | 51% | +19,5% / -20,4% | +0,2456 | 0,2984 | **-0,0528** | -0,011 / -0,041 | 0,385 | reprovada |
| 2 | Nascimento evoluído (original, referência) | 84 | 41 / 43 | 49% | 53% | +19,1% / -21,9% | +0,1811 | 0,3416 | **-0,1605** | -0,202 / +0,042 | 0,436 | reprovada |
| 3 | Sniper paciente | 58 | 10 / 48 | 17% | 34% | +19,7% / -10,1% | -0,0579 | 0,2327 | **-0,2906** | -0,080 / -0,211 | 0,291 | reprovada |
| 4 | Nascimento ajustado | 64 | 22 / 42 | 34% | 53% | +14,4% / -16,2% | -0,1086 | 0,2560 | **-0,3646** | -0,213 / -0,151 | 0,401 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 75 (+1 abertas) | 30 / 45 | 40% | 55% | +18,4% / -22,3% | -0,1543 | 0,2996 | **-0,4538** | -0,346 / -0,108 | 0,530 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 84 | 26 / 58 | 31% | 46% | +21,8% / -18,6% | -0,1746 | 0,3355 | **-0,5101** | -0,324 / -0,186 | 0,558 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

