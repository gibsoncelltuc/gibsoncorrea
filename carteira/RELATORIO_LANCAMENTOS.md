# Peneira de estratégias — 09/12/2026, 18:07:01 até 21:27:31 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 50 | 26 / 24 | 52% | 56% | +17,0% / -21,5% | +0,1284 | 0,2037 | **-0,0753** | +0,188 / -0,263 | 0,273 | reprovada |
| 2 | Sniper paciente | 43 (+1 abertas) | 10 / 33 | 23% | 32% | +19,7% / -9,4% | +0,0591 | 0,1743 | **-0,1152** | -0,107 / -0,008 | 0,115 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 61 | 31 / 30 | 51% | 58% | +16,8% / -23,4% | +0,0639 | 0,2469 | **-0,1830** | +0,123 / -0,306 | 0,353 | reprovada |
| 4 | Nascimento ajustado | 49 (+1 abertas) | 18 / 31 | 37% | 55% | +13,1% / -15,8% | -0,0574 | 0,1965 | **-0,2538** | -0,110 / -0,144 | 0,275 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 53 | 22 / 31 | 42% | 59% | +15,9% / -23,0% | -0,1518 | 0,2110 | **-0,3627** | -0,003 / -0,359 | 0,381 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 65 | 22 / 43 | 34% | 49% | +21,4% / -20,5% | -0,1510 | 0,2593 | **-0,4103** | -0,233 / -0,177 | 0,450 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

