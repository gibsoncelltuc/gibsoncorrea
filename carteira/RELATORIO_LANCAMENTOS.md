# Peneira de estratégias — 09/12/2026, 18:07:01 até 23:17:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 70 | 33 / 37 | 47% | 52% | +19,0% / -20,4% | +0,1567 | 0,2848 | **-0,1281** | -0,014 / -0,114 | 0,385 | reprovada |
| 2 | Nascimento evoluído (original, referência) | 81 | 38 / 43 | 47% | 54% | +18,6% / -21,9% | +0,0921 | 0,3280 | **-0,2358** | -0,202 / -0,034 | 0,436 | reprovada |
| 3 | Sniper paciente | 57 | 10 / 47 | 18% | 33% | +19,7% / -9,9% | -0,0384 | 0,2290 | **-0,2674** | -0,080 / -0,187 | 0,267 | reprovada |
| 4 | Nascimento ajustado | 61 | 20 / 41 | 33% | 54% | +14,0% / -16,3% | -0,1430 | 0,2433 | **-0,3863** | -0,242 / -0,144 | 0,401 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 73 | 28 / 45 | 38% | 54% | +18,9% / -22,3% | -0,1844 | 0,2910 | **-0,4754** | -0,346 / -0,130 | 0,530 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 80 | 24 / 56 | 30% | 46% | +21,4% / -18,4% | -0,1992 | 0,3189 | **-0,5181** | -0,353 / -0,165 | 0,558 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

