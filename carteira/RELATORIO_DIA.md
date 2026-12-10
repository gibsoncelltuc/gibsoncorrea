# Peneira de estratégias — 10/12/2026, 09:07:05 até 16:27:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Criador limpo com stop curto | 62 | 12 / 50 | 19% | 24% | +39,1% / -12,4% | +0,1028 | 0,2516 | **-0,1488** | -0,201 / +0,052 | 0,313 | reprovada |
| 2 | Momento com stop móvel largo | 87 | 36 / 51 | 41% | 45% | +31,2% / -25,7% | +0,1681 | 0,3535 | **-0,1854** | -0,197 / +0,012 | 0,480 | reprovada |
| 3 | Recuo rápido ajustado | 28 | 5 / 23 | 18% | 47% | +17,9% / -15,9% | -0,1660 | 0,1100 | **-0,2760** | -0,133 / -0,143 | 0,313 | reprovada |
| 4 | Nascimento ajustado | 78 | 23 / 55 | 29% | 41% | +19,2% / -13,2% | +0,0296 | 0,3148 | **-0,2852** | -0,147 / -0,138 | 0,285 | reprovada |
| 5 | Nascimento evoluído (original, referência) | 73 | 19 / 54 | 26% | 42% | +24,3% / -17,3% | -0,1804 | 0,2911 | **-0,4714** | -0,388 / -0,083 | 0,504 | reprovada |
| 6 | Sniper deixa correr | 82 (+1 abertas) | 10 / 72 | 12% | 24% | +39,0% / -12,5% | -0,1796 | 0,3273 | **-0,5069** | -0,184 / -0,322 | 0,507 | reprovada |
| 7 | Nascimento com criador limpo | 50 | 10 / 40 | 20% | 38% | +34,9% / -21,6% | -0,3180 | 0,1960 | **-0,5140** | -0,487 / -0,027 | 0,619 | reprovada |
| 8 | Sniper paciente | 77 (+1 abertas) | 8 / 69 | 10% | 28% | +33,4% / -12,7% | -0,3060 | 0,3050 | **-0,6110** | -0,261 / -0,350 | 0,611 | reprovada |
| 9 | Nascimento evoluído sem saída do criador | 109 | 36 / 73 | 33% | 45% | +27,0% / -21,8% | -0,1853 | 0,4360 | **-0,6213** | -0,388 / -0,234 | 0,735 | reprovada |
| 10 | Controle (compra qualquer lançamento) | 95 | 19 / 76 | 20% | 38% | +28,6% / -17,5% | -0,4115 | 0,3757 | **-0,7872** | -0,363 / -0,424 | 0,787 | reprovada |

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

