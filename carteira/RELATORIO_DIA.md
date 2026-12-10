# Peneira de estratégias — 10/12/2026, 09:07:05 até 10:47:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 47 | 22 / 25 | 47% | 47% | +26,0% / -23,4% | +0,1796 | 0,1925 | **-0,0129** | -0,001 / -0,012 | 0,160 | reprovada |
| 2 | Criador limpo com stop curto | 16 | 2 / 14 | 13% | 19% | +38,0% / -8,9% | +0,0154 | 0,0647 | **-0,0493** | -0,026 / -0,024 | 0,070 | reprovada |
| 3 | Recuo rápido ajustado | 9 | 1 / 8 | 11% | 47% | +16,0% / -14,3% | -0,0634 | 0,0352 | **-0,0986** | -0,083 / -0,016 | 0,115 | reprovada |
| 4 | Nascimento ajustado | 14 | 2 / 12 | 14% | 57% | +8,2% / -10,8% | -0,0575 | 0,0554 | **-0,1129** | -0,048 / -0,064 | 0,113 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 33 | 11 / 22 | 33% | 44% | +25,7% / -20,1% | -0,0272 | 0,1325 | **-0,1597** | -0,093 / -0,067 | 0,361 | reprovada |
| 6 | Sniper deixa correr | 16 | 1 / 15 | 6% | 25% | +41,7% / -14,0% | -0,1062 | 0,0626 | **-0,1689** | -0,122 / -0,046 | 0,169 | reprovada |
| 7 | Sniper paciente | 16 | 1 / 15 | 6% | 26% | +40,0% / -14,0% | -0,1080 | 0,0626 | **-0,1706** | -0,124 / -0,046 | 0,171 | reprovada |
| 8 | Nascimento evoluído (original, referência) | 18 | 4 / 14 | 22% | 67% | +7,8% / -16,0% | -0,1220 | 0,0704 | **-0,1924** | -0,039 / -0,153 | 0,192 | reprovada |
| 9 | Controle (compra qualquer lançamento) | 22 | 4 / 18 | 18% | 39% | +26,9% / -17,1% | -0,1134 | 0,0867 | **-0,2001** | -0,080 / -0,120 | 0,209 | reprovada |
| 10 | Nascimento com criador limpo | 11 | 2 / 9 | 18% | 80% | +6,1% / -24,5% | -0,1672 | 0,0414 | **-0,2086** | -0,018 / -0,191 | 0,209 | reprovada |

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

