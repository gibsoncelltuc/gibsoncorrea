# Peneira de estratégias — 09/12/2026, 18:07:01 até 20:17:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 38 | 21 / 17 | 55% | 53% | +19,4% / -22,1% | +0,1878 | 0,1563 | **+0,0314** | +0,148 / -0,117 | 0,227 | positiva, mas instável/pouca amostra |
| 2 | Sniper paciente | 30 | 7 / 23 | 23% | 28% | +24,6% / -9,5% | +0,0762 | 0,1222 | **-0,0460** | -0,070 / +0,024 | 0,107 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 47 | 25 / 22 | 53% | 57% | +17,8% / -23,8% | +0,1126 | 0,1913 | **-0,0787** | +0,081 / -0,160 | 0,285 | reprovada |
| 4 | Nascimento evoluído sem saída do criador | 42 | 19 / 23 | 45% | 57% | +17,7% / -23,0% | -0,0242 | 0,1688 | **-0,1931** | -0,020 / -0,173 | 0,273 | reprovada |
| 5 | Nascimento ajustado | 35 | 13 / 22 | 37% | 58% | +12,1% / -17,0% | -0,0762 | 0,1397 | **-0,2160** | -0,042 / -0,174 | 0,231 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 46 (+1 abertas) | 17 / 29 | 37% | 49% | +22,5% / -21,4% | -0,0551 | 0,1844 | **-0,2395** | -0,192 / -0,048 | 0,356 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

