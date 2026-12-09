# Peneira de estratégias — 09/12/2026, 18:07:01 até 20:47:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 43 | 23 / 20 | 53% | 54% | +18,1% / -21,4% | +0,1647 | 0,1761 | **-0,0114** | +0,153 / -0,165 | 0,227 | reprovada |
| 2 | Sniper paciente | 38 | 9 / 29 | 24% | 30% | +21,6% / -9,5% | +0,0743 | 0,1544 | **-0,0801** | -0,084 / +0,004 | 0,107 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 55 | 27 / 28 | 49% | 58% | +17,2% / -23,8% | +0,0199 | 0,2220 | **-0,2020** | +0,088 / -0,290 | 0,333 | reprovada |
| 4 | Nascimento ajustado | 39 | 15 / 24 | 38% | 57% | +12,4% / -16,6% | -0,0571 | 0,1562 | **-0,2133** | -0,052 / -0,161 | 0,257 | reprovada |
| 5 | Controle (compra qualquer lançamento) | 55 | 20 / 35 | 36% | 50% | +21,3% / -21,4% | -0,1044 | 0,2198 | **-0,3242** | -0,212 / -0,112 | 0,393 | reprovada |
| 6 | Nascimento evoluído sem saída do criador | 49 | 20 / 29 | 41% | 58% | +17,1% / -23,7% | -0,1508 | 0,1949 | **-0,3457** | -0,013 / -0,333 | 0,356 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

