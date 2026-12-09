# Peneira de estratégias — 09/12/2026, 18:07:01 até 18:37:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 12 | 6 / 6 | 50% | 49% | +10,4% / -10,0% | +0,0518 | 0,0492 | **+0,0025** | +0,033 / -0,030 | 0,044 | positiva, mas instável/pouca amostra |
| 2 | Nascimento evoluído (original, referência) | 13 | 7 / 6 | 54% | 53% | +12,1% / -13,9% | +0,0547 | 0,0533 | **+0,0013** | +0,055 / -0,054 | 0,068 | positiva, mas instável/pouca amostra |
| 3 | Nascimento ajustado | 9 | 3 / 6 | 33% | 48% | +12,4% / -11,5% | +0,0047 | 0,0363 | **-0,0317** | -0,030 / -0,001 | 0,047 | reprovada |
| 4 | Sniper paciente | 7 | 0 / 7 | 0% | 100% | +0,0% / -7,5% | -0,0245 | 0,0278 | **-0,0523** | -0,034 / -0,018 | 0,052 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 13 | 6 / 7 | 46% | 67% | +6,9% / -14,1% | -0,0053 | 0,0523 | **-0,0576** | +0,002 / -0,060 | 0,068 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 14 | 4 / 10 | 29% | 44% | +22,9% / -17,7% | -0,0295 | 0,0559 | **-0,0854** | +0,031 / -0,117 | 0,126 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

