# Peneira de estratégias — 10/12/2026, 09:07:05 até 17:23:38 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 49 | 14 / 35 | 29% | 42% | +19,7% / -14,3% | -0,0284 | 0,1970 | **-0,2254** | -0,133 / -0,092 | 0,313 | reprovada |
| 2 | Criador limpo com stop curto | 68 | 12 / 56 | 18% | 24% | +39,1% / -12,4% | +0,0487 | 0,2748 | **-0,2261** | -0,292 / +0,066 | 0,313 | reprovada |
| 3 | Nascimento ajustado | 86 | 25 / 61 | 29% | 41% | +18,6% / -13,1% | +0,0105 | 0,3467 | **-0,3362** | -0,189 / -0,147 | 0,336 | reprovada |
| 4 | Sniper deixa correr | 98 | 14 / 84 | 14% | 21% | +45,9% / -12,6% | -0,0178 | 0,3946 | **-0,4123** | -0,228 / -0,184 | 0,560 | reprovada |
| 5 | Momento com stop móvel largo | 110 | 42 / 68 | 38% | 45% | +29,4% / -24,4% | +0,0204 | 0,4436 | **-0,4232** | -0,299 / -0,124 | 0,575 | reprovada |
| 6 | Nascimento evoluído (original, referência) | 95 | 27 / 68 | 28% | 40% | +26,3% / -17,7% | -0,1103 | 0,3809 | **-0,4912** | -0,481 / -0,011 | 0,504 | reprovada |
| 7 | Nascimento evoluído sem saída do criador | 136 | 50 / 86 | 37% | 44% | +28,7% / -23,0% | +0,0063 | 0,5481 | **-0,5419** | -0,628 / +0,086 | 0,735 | reprovada |
| 8 | Nascimento com criador limpo | 67 | 15 / 52 | 22% | 37% | +36,7% / -21,6% | -0,3061 | 0,2647 | **-0,5708** | -0,604 / +0,033 | 0,619 | reprovada |
| 9 | Controle (compra qualquer lançamento) | 114 | 25 / 89 | 22% | 31% | +37,4% / -17,2% | -0,1349 | 0,4570 | **-0,5919** | -0,459 / -0,133 | 0,788 | reprovada |
| 10 | Sniper paciente | 93 | 12 / 81 | 13% | 26% | +35,6% / -12,8% | -0,2392 | 0,3706 | **-0,6098** | -0,305 / -0,305 | 0,646 | reprovada |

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

