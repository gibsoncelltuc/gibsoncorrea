# Peneira de estratégias — 10/12/2026, 09:07:05 até 15:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Criador limpo com stop curto | 56 | 11 / 45 | 20% | 23% | +41,0% / -12,3% | +0,1231 | 0,2278 | **-0,1047** | -0,185 / +0,080 | 0,313 | reprovada |
| 2 | Nascimento ajustado | 69 | 20 / 49 | 29% | 39% | +20,4% / -12,9% | +0,0569 | 0,2790 | **-0,2221** | -0,212 / -0,010 | 0,222 | reprovada |
| 3 | Momento com stop móvel largo | 79 | 30 / 49 | 38% | 44% | +31,4% / -24,2% | +0,0763 | 0,3196 | **-0,2433** | -0,138 / -0,105 | 0,454 | reprovada |
| 4 | Recuo rápido ajustado | 25 | 4 / 21 | 16% | 48% | +17,2% / -16,0% | -0,1688 | 0,0978 | **-0,2666** | -0,120 / -0,147 | 0,283 | reprovada |
| 5 | Nascimento evoluído (original, referência) | 70 | 19 / 51 | 27% | 41% | +24,3% / -17,1% | -0,1319 | 0,2798 | **-0,4117** | -0,450 / +0,038 | 0,504 | reprovada |
| 6 | Sniper deixa correr | 73 | 9 / 64 | 12% | 23% | +41,7% / -12,6% | -0,1405 | 0,2917 | **-0,4322** | -0,317 / -0,115 | 0,432 | reprovada |
| 7 | Nascimento com criador limpo | 47 | 10 / 37 | 21% | 39% | +34,9% / -22,4% | -0,2941 | 0,1843 | **-0,4785** | -0,484 / +0,005 | 0,619 | reprovada |
| 8 | Nascimento evoluído sem saída do criador | 104 | 36 / 68 | 35% | 44% | +27,0% / -21,5% | -0,0750 | 0,4178 | **-0,4928** | -0,421 / -0,072 | 0,735 | reprovada |
| 9 | Sniper paciente | 66 | 6 / 60 | 9% | 25% | +37,8% / -12,6% | -0,2652 | 0,2614 | **-0,5266** | -0,321 / -0,206 | 0,527 | reprovada |
| 10 | Controle (compra qualquer lançamento) | 85 | 18 / 67 | 21% | 39% | +26,8% / -17,0% | -0,3185 | 0,3370 | **-0,6555** | -0,368 / -0,288 | 0,656 | reprovada |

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

