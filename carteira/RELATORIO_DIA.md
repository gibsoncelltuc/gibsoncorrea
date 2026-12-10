# Peneira de estratégias — 10/12/2026, 09:07:05 até 12:47:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 17 | 3 / 14 | 18% | 43% | +17,6% / -13,3% | -0,0657 | 0,0674 | **-0,1330** | -0,099 / -0,034 | 0,149 | reprovada |
| 2 | Nascimento ajustado | 38 | 10 / 28 | 26% | 39% | +19,2% / -12,1% | +0,0062 | 0,1532 | **-0,1471** | -0,070 / -0,077 | 0,212 | reprovada |
| 3 | Sniper deixa correr | 50 | 8 / 42 | 16% | 23% | +41,0% / -12,2% | +0,0173 | 0,2018 | **-0,1845** | -0,181 / -0,004 | 0,346 | reprovada |
| 4 | Momento com stop móvel largo | 57 | 23 / 34 | 40% | 47% | +26,2% / -23,5% | +0,0333 | 0,2303 | **-0,1970** | -0,004 / -0,193 | 0,345 | reprovada |
| 5 | Criador limpo com stop curto | 33 | 6 / 27 | 18% | 39% | +17,5% / -11,3% | -0,0688 | 0,1318 | **-0,2006** | -0,049 / -0,151 | 0,221 | reprovada |
| 6 | Sniper paciente | 43 | 5 / 38 | 12% | 23% | +39,9% / -12,1% | -0,0895 | 0,1717 | **-0,2612** | -0,183 / -0,079 | 0,350 | reprovada |
| 7 | Controle (compra qualquer lançamento) | 49 | 10 / 39 | 20% | 38% | +25,5% / -15,8% | -0,1685 | 0,1945 | **-0,3631** | -0,202 / -0,161 | 0,373 | reprovada |
| 8 | Nascimento evoluído sem saída do criador | 59 | 20 / 39 | 34% | 50% | +19,7% / -20,1% | -0,1525 | 0,2351 | **-0,3877** | -0,174 / -0,214 | 0,453 | reprovada |
| 9 | Nascimento evoluído (original, referência) | 47 | 14 / 33 | 30% | 61% | +10,5% / -16,2% | -0,2025 | 0,1859 | **-0,3884** | -0,219 / -0,169 | 0,461 | reprovada |
| 10 | Nascimento com criador limpo | 28 | 5 / 23 | 18% | 77% | +6,8% / -22,6% | -0,3809 | 0,1063 | **-0,4872** | -0,209 / -0,279 | 0,487 | reprovada |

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

