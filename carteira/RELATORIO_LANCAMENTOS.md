# Peneira de estratégias — 09/12/2026, 18:07:01 até 00:27:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 75 | 36 / 39 | 48% | 51% | +19,5% / -20,7% | +0,2019 | 0,3057 | **-0,1038** | -0,083 / -0,021 | 0,385 | reprovada |
| 2 | Nascimento evoluído (original, referência) | 87 | 41 / 46 | 47% | 54% | +19,1% / -22,6% | +0,0961 | 0,3522 | **-0,2561** | -0,191 / -0,065 | 0,436 | reprovada |
| 3 | Sniper paciente | 59 | 10 / 49 | 17% | 35% | +19,7% / -10,4% | -0,0751 | 0,2364 | **-0,3116** | -0,102 / -0,210 | 0,312 | reprovada |
| 4 | Nascimento ajustado | 66 | 22 / 44 | 33% | 53% | +14,4% / -16,0% | -0,1237 | 0,2638 | **-0,3875** | -0,233 / -0,154 | 0,403 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 79 | 31 / 48 | 39% | 54% | +19,6% / -22,9% | -0,1782 | 0,3153 | **-0,4935** | -0,370 / -0,123 | 0,530 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 86 | 26 / 60 | 30% | 46% | +21,8% / -18,8% | -0,2179 | 0,3428 | **-0,5607** | -0,388 / -0,173 | 0,601 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

