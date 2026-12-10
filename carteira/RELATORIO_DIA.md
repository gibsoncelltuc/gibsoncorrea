# Peneira de estratégias — 10/12/2026, 09:07:05 até 10:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 47 | 22 / 25 | 47% | 47% | +26,0% / -23,4% | +0,1796 | 0,1925 | **-0,0129** | -0,009 / -0,004 | 0,160 | reprovada |
| 2 | Criador limpo com stop curto | 15 | 2 / 13 | 13% | 19% | +38,0% / -8,8% | +0,0225 | 0,0608 | **-0,0384** | -0,026 / -0,013 | 0,059 | reprovada |
| 3 | Recuo rápido ajustado | 9 | 1 / 8 | 11% | 47% | +16,0% / -14,3% | -0,0634 | 0,0352 | **-0,0986** | -0,083 / -0,016 | 0,115 | reprovada |
| 4 | Nascimento ajustado | 13 | 2 / 11 | 15% | 57% | +8,2% / -10,8% | -0,0504 | 0,0515 | **-0,1019** | -0,048 / -0,053 | 0,102 | reprovada |
| 5 | Nascimento com criador limpo | 10 | 2 / 8 | 20% | 76% | +6,1% / -19,4% | -0,1044 | 0,0385 | **-0,1429** | -0,018 / -0,125 | 0,143 | reprovada |
| 6 | Sniper deixa correr | 15 | 1 / 14 | 7% | 26% | +41,7% / -14,4% | -0,1014 | 0,0587 | **-0,1601** | -0,114 / -0,046 | 0,160 | reprovada |
| 7 | Sniper paciente | 15 | 1 / 14 | 7% | 27% | +40,0% / -14,4% | -0,1032 | 0,0587 | **-0,1619** | -0,115 / -0,046 | 0,162 | reprovada |
| 8 | Nascimento evoluído (original, referência) | 16 | 4 / 12 | 25% | 69% | +7,8% / -17,8% | -0,1202 | 0,0624 | **-0,1826** | -0,021 / -0,162 | 0,183 | reprovada |
| 9 | Controle (compra qualquer lançamento) | 20 | 3 / 17 | 15% | 37% | +29,1% / -17,4% | -0,1307 | 0,0783 | **-0,2090** | -0,061 / -0,148 | 0,209 | reprovada |
| 10 | Nascimento evoluído sem saída do criador | 27 | 8 / 19 | 30% | 76% | +6,7% / -21,5% | -0,2512 | 0,1045 | **-0,3557** | -0,075 / -0,281 | 0,356 | reprovada |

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

