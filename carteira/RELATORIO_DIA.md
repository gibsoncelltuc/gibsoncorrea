# Peneira de estratégias — 10/12/2026, 09:07:05 até 18:00:00 (fim)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 50 | 14 / 36 | 28% | 42% | +19,7% / -14,3% | -0,0402 | 0,2008 | **-0,2410** | -0,145 / -0,096 | 0,313 | reprovada |
| 2 | Criador limpo com stop curto | 73 | 13 / 60 | 18% | 26% | +36,6% / -12,9% | -0,0071 | 0,2940 | **-0,3011** | -0,255 / -0,046 | 0,322 | reprovada |
| 3 | Nascimento ajustado | 89 | 25 / 64 | 28% | 41% | +18,6% / -13,1% | -0,0139 | 0,3584 | **-0,3723** | -0,182 / -0,191 | 0,372 | reprovada |
| 4 | Sniper deixa correr | 103 | 14 / 89 | 14% | 22% | +45,9% / -12,6% | -0,0687 | 0,4139 | **-0,4825** | -0,238 / -0,244 | 0,560 | reprovada |
| 5 | Momento com stop móvel largo | 114 | 42 / 72 | 37% | 46% | +29,4% / -24,7% | -0,0866 | 0,4579 | **-0,5445** | -0,306 / -0,239 | 0,692 | reprovada |
| 6 | Nascimento evoluído sem saída do criador | 139 | 50 / 89 | 36% | 44% | +28,7% / -22,7% | -0,0263 | 0,5596 | **-0,5859** | -0,639 / +0,053 | 0,735 | reprovada |
| 7 | Sniper paciente | 100 | 13 / 87 | 13% | 25% | +37,3% / -12,6% | -0,2103 | 0,3993 | **-0,6096** | -0,315 / -0,294 | 0,646 | reprovada |
| 8 | Controle (compra qualquer lançamento) | 124 (+1 abertas) | 29 / 95 | 23% | 33% | +35,1% / -17,4% | -0,1346 | 0,4973 | **-0,6319** | -0,470 / -0,162 | 0,788 | reprovada |
| 9 | Nascimento com criador limpo | 76 | 18 / 58 | 24% | 39% | +32,1% / -21,0% | -0,3372 | 0,3004 | **-0,6376** | -0,614 / -0,023 | 0,638 | reprovada |
| 10 | Nascimento evoluído (original, referência) | 108 | 31 / 77 | 29% | 44% | +23,5% / -18,2% | -0,2400 | 0,4311 | **-0,6710** | -0,491 / -0,180 | 0,671 | reprovada |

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

