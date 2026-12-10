# Peneira de estratégias — 10/12/2026, 09:07:05 até 12:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 17 | 3 / 14 | 18% | 43% | +17,6% / -13,3% | -0,0657 | 0,0674 | **-0,1330** | -0,099 / -0,034 | 0,149 | reprovada |
| 2 | Momento com stop móvel largo | 57 | 23 / 34 | 40% | 47% | +26,2% / -23,5% | +0,0333 | 0,2303 | **-0,1970** | -0,037 / -0,160 | 0,345 | reprovada |
| 3 | Criador limpo com stop curto | 31 | 5 / 26 | 16% | 37% | +19,1% / -11,3% | -0,0747 | 0,1236 | **-0,1983** | -0,049 / -0,149 | 0,219 | reprovada |
| 4 | Nascimento ajustado | 35 | 8 / 27 | 23% | 43% | +16,0% / -12,2% | -0,0598 | 0,1400 | **-0,1999** | -0,113 / -0,087 | 0,212 | reprovada |
| 5 | Controle (compra qualquer lançamento) | 45 | 10 / 35 | 22% | 39% | +25,5% / -16,6% | -0,1466 | 0,1788 | **-0,3254** | -0,234 / -0,092 | 0,373 | reprovada |
| 6 | Sniper deixa correr | 43 | 6 / 37 | 14% | 36% | +23,0% / -12,8% | -0,1670 | 0,1704 | **-0,3374** | -0,169 / -0,169 | 0,337 | reprovada |
| 7 | Sniper paciente | 36 | 3 / 33 | 8% | 32% | +27,5% / -12,8% | -0,1998 | 0,1416 | **-0,3414** | -0,171 / -0,171 | 0,341 | reprovada |
| 8 | Nascimento evoluído sem saída do criador | 52 (+1 abertas) | 17 / 35 | 33% | 54% | +18,1% / -20,9% | -0,2163 | 0,2058 | **-0,4221** | -0,174 / -0,248 | 0,429 | reprovada |
| 9 | Nascimento evoluído (original, referência) | 41 | 12 / 29 | 29% | 76% | +5,5% / -17,6% | -0,2855 | 0,1603 | **-0,4458** | -0,219 / -0,227 | 0,461 | reprovada |
| 10 | Nascimento com criador limpo | 26 | 4 / 22 | 15% | 79% | +6,1% / -23,2% | -0,3870 | 0,0981 | **-0,4851** | -0,209 / -0,276 | 0,485 | reprovada |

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

