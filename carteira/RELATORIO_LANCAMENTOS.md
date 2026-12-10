# Peneira de estratégias — 09/12/2026, 18:07:01 até 22:47:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 67 (+1 abertas) | 33 / 34 | 49% | 52% | +19,0% / -21,0% | +0,1889 | 0,2732 | **-0,0843** | +0,012 / -0,096 | 0,385 | reprovada |
| 2 | Nascimento evoluído (original, referência) | 78 (+1 abertas) | 38 / 40 | 49% | 55% | +18,6% / -22,5% | +0,1244 | 0,3164 | **-0,1921** | -0,119 / -0,073 | 0,436 | reprovada |
| 3 | Sniper paciente | 53 | 10 / 43 | 19% | 34% | +19,7% / -10,0% | -0,0204 | 0,2132 | **-0,2336** | -0,049 / -0,184 | 0,234 | reprovada |
| 4 | Nascimento ajustado | 58 | 20 / 38 | 34% | 54% | +14,0% / -16,2% | -0,1013 | 0,2320 | **-0,3332** | -0,235 / -0,098 | 0,366 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 70 (+1 abertas) | 28 / 42 | 40% | 54% | +18,9% / -22,4% | -0,1319 | 0,2798 | **-0,4117** | -0,239 / -0,172 | 0,530 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 75 | 23 / 52 | 31% | 47% | +21,4% / -19,0% | -0,1988 | 0,2988 | **-0,4976** | -0,331 / -0,167 | 0,538 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

