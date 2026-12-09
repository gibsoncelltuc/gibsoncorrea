# Peneira de estratégias — 09/12/2026, 18:07:01 até 20:37:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 41 | 22 / 19 | 54% | 53% | +18,8% / -20,8% | +0,1868 | 0,1684 | **+0,0184** | +0,148 / -0,130 | 0,227 | positiva, mas instável/pouca amostra |
| 2 | Sniper paciente | 38 | 9 / 29 | 24% | 30% | +21,6% / -9,5% | +0,0743 | 0,1544 | **-0,0801** | -0,084 / +0,004 | 0,107 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 54 | 27 / 27 | 50% | 58% | +17,2% / -23,5% | +0,0489 | 0,2184 | **-0,1695** | +0,081 / -0,250 | 0,300 | reprovada |
| 4 | Nascimento ajustado | 37 | 13 / 24 | 35% | 58% | +12,1% / -16,6% | -0,0946 | 0,1475 | **-0,2421** | -0,042 / -0,200 | 0,257 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 48 | 20 / 28 | 42% | 58% | +17,1% / -23,4% | -0,1218 | 0,1913 | **-0,3132** | -0,020 / -0,293 | 0,323 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 52 | 18 / 34 | 35% | 50% | +21,3% / -21,7% | -0,1459 | 0,2070 | **-0,3529** | -0,212 / -0,141 | 0,393 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

