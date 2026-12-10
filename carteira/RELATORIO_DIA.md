# Peneira de estratégias — 10/12/2026, 09:07:05 até 13:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 18 | 3 / 15 | 17% | 43% | +17,6% / -13,2% | -0,0738 | 0,0713 | **-0,1451** | -0,111 / -0,034 | 0,161 | reprovada |
| 2 | Nascimento ajustado | 51 | 14 / 37 | 27% | 38% | +20,5% / -12,7% | +0,0242 | 0,2059 | **-0,1817** | -0,134 / -0,048 | 0,212 | reprovada |
| 3 | Sniper deixa correr | 56 (+1 abertas) | 8 / 48 | 14% | 23% | +41,0% / -11,9% | -0,0194 | 0,2253 | **-0,2447** | -0,175 / -0,070 | 0,346 | reprovada |
| 4 | Criador limpo com stop curto | 42 | 7 / 35 | 17% | 34% | +23,6% / -12,0% | -0,0877 | 0,1677 | **-0,2554** | -0,069 / -0,186 | 0,313 | reprovada |
| 5 | Momento com stop móvel largo | 63 | 25 / 38 | 40% | 48% | +26,6% / -24,3% | -0,0045 | 0,2538 | **-0,2582** | -0,063 / -0,195 | 0,454 | reprovada |
| 6 | Sniper paciente | 49 (+1 abertas) | 5 / 44 | 10% | 23% | +39,9% / -11,8% | -0,1262 | 0,1953 | **-0,3215** | -0,207 / -0,114 | 0,350 | reprovada |
| 7 | Controle (compra qualquer lançamento) | 59 (+1 abertas) | 12 / 47 | 20% | 40% | +25,0% / -16,4% | -0,2358 | 0,2337 | **-0,4695** | -0,261 / -0,209 | 0,470 | reprovada |
| 8 | Nascimento evoluído (original, referência) | 53 | 14 / 39 | 26% | 61% | +10,5% / -16,4% | -0,2825 | 0,2087 | **-0,4912** | -0,373 / -0,119 | 0,491 | reprovada |
| 9 | Nascimento com criador limpo | 33 | 5 / 28 | 15% | 77% | +6,8% / -23,1% | -0,4899 | 0,1245 | **-0,6144** | -0,318 / -0,296 | 0,614 | reprovada |
| 10 | Nascimento evoluído sem saída do criador | 72 | 23 / 49 | 32% | 54% | +18,1% / -21,5% | -0,3545 | 0,2840 | **-0,6385** | -0,272 / -0,366 | 0,639 | reprovada |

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

