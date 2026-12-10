# Peneira de estratégias — 10/12/2026, 09:07:05 até 17:33:38 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Criador limpo com stop curto | 69 | 12 / 57 | 17% | 24% | +39,1% / -12,4% | +0,0397 | 0,2787 | **-0,2390** | -0,245 / +0,006 | 0,313 | reprovada |
| 2 | Recuo rápido ajustado | 50 | 14 / 36 | 28% | 42% | +19,7% / -14,3% | -0,0402 | 0,2008 | **-0,2410** | -0,133 / -0,108 | 0,313 | reprovada |
| 3 | Nascimento ajustado | 87 | 25 / 62 | 29% | 41% | +18,6% / -13,1% | +0,0030 | 0,3506 | **-0,3477** | -0,189 / -0,158 | 0,348 | reprovada |
| 4 | Momento com stop móvel largo | 110 | 42 / 68 | 38% | 45% | +29,4% / -24,4% | +0,0204 | 0,4436 | **-0,4232** | -0,299 / -0,124 | 0,575 | reprovada |
| 5 | Sniper deixa correr | 100 | 14 / 86 | 14% | 22% | +45,9% / -12,6% | -0,0395 | 0,4023 | **-0,4417** | -0,228 / -0,214 | 0,560 | reprovada |
| 6 | Nascimento evoluído (original, referência) | 96 | 27 / 69 | 28% | 40% | +26,3% / -17,4% | -0,1076 | 0,3850 | **-0,4925** | -0,481 / -0,012 | 0,504 | reprovada |
| 7 | Nascimento evoluído sem saída do criador | 137 | 50 / 87 | 36% | 44% | +28,7% / -22,7% | +0,0090 | 0,5522 | **-0,5432** | -0,628 / +0,085 | 0,735 | reprovada |
| 8 | Nascimento com criador limpo | 68 | 16 / 52 | 24% | 38% | +35,3% / -21,6% | -0,2867 | 0,2691 | **-0,5558** | -0,604 / +0,048 | 0,619 | reprovada |
| 9 | Sniper paciente | 97 | 13 / 84 | 13% | 25% | +37,3% / -12,5% | -0,1811 | 0,3877 | **-0,5688** | -0,305 / -0,264 | 0,646 | reprovada |
| 10 | Controle (compra qualquer lançamento) | 115 | 25 / 90 | 22% | 31% | +37,4% / -17,1% | -0,1386 | 0,4610 | **-0,5996** | -0,459 / -0,141 | 0,788 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Momento com stop móvel largo** — mesma entrada de força; sem alvo fixo; stop −20%; depois de +15% sai se devolver 30% do pico; até 15 min
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Recuo rápido ajustado** — mesma entrada do Recuo rápido; stop mais curto (−12% em vez de −20%, a perda média era −24%), alvo +15%, até 5 min; não sai só pelo criador
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações
- **Sniper deixa correr** — entrada do Sniper paciente; stop −8%; sem alvo fixo: depois de +15% sai se devolver 12% do pico; até 15 min
- **Criador limpo com stop curto** — entrada do Nascimento com criador limpo; stop −12% (a perda média era −21%); depois de +15% sai se devolver 10%; até 3 min

