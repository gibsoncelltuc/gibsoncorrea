# Peneira de estratégias — 10/12/2026, 09:07:05 até 14:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Criador limpo com stop curto | 52 | 11 / 41 | 21% | 23% | +41,0% / -12,4% | +0,1539 | 0,2122 | **-0,0583** | -0,113 / +0,055 | 0,313 | reprovada |
| 2 | Nascimento ajustado | 63 | 19 / 44 | 30% | 38% | +20,9% / -12,8% | +0,0876 | 0,2554 | **-0,1678** | -0,173 / +0,005 | 0,212 | reprovada |
| 3 | Recuo rápido ajustado | 21 | 3 / 18 | 14% | 43% | +17,6% / -13,0% | -0,0988 | 0,0829 | **-0,1818** | -0,112 / -0,070 | 0,198 | reprovada |
| 4 | Momento com stop móvel largo | 72 | 28 / 44 | 39% | 46% | +28,8% / -24,3% | +0,0261 | 0,2906 | **-0,2645** | -0,117 / -0,147 | 0,454 | reprovada |
| 5 | Nascimento evoluído (original, referência) | 65 | 19 / 46 | 29% | 41% | +24,3% / -17,2% | -0,0664 | 0,2608 | **-0,3271** | -0,431 / +0,104 | 0,504 | reprovada |
| 6 | Sniper deixa correr | 63 (+1 abertas) | 8 / 55 | 13% | 23% | +41,0% / -12,0% | -0,0771 | 0,2525 | **-0,3297** | -0,277 / -0,053 | 0,346 | reprovada |
| 7 | Sniper paciente | 56 (+1 abertas) | 5 / 51 | 9% | 23% | +39,9% / -11,9% | -0,1839 | 0,2225 | **-0,4064** | -0,244 / -0,162 | 0,406 | reprovada |
| 8 | Nascimento com criador limpo | 44 | 10 / 34 | 23% | 40% | +34,9% / -23,1% | -0,2620 | 0,1728 | **-0,4348** | -0,376 / -0,058 | 0,619 | reprovada |
| 9 | Controle (compra qualquer lançamento) | 73 (+1 abertas) | 16 / 57 | 22% | 38% | +27,3% / -16,5% | -0,2109 | 0,2905 | **-0,5014** | -0,342 / -0,160 | 0,554 | reprovada |
| 10 | Nascimento evoluído sem saída do criador | 90 | 30 / 60 | 33% | 50% | +21,8% / -21,4% | -0,2708 | 0,3580 | **-0,6288** | -0,394 / -0,235 | 0,735 | reprovada |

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

