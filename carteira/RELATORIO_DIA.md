# Peneira de estratégias — 10/12/2026, 09:07:05 até 09:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 33 (+1 abertas) | 16 / 17 | 48% | 44% | +25,2% / -19,5% | +0,2086 | 0,1366 | **+0,0721** | +0,044 / +0,028 | 0,088 | **PROMISSORA** |
| 2 | Nascimento com criador limpo | 3 (+1 abertas) | 0 / 3 | 0% | 100% | +0,0% / -6,4% | -0,0073 | 0,0120 | **-0,0193** | -0,019 / +0,000 | 0,019 | reprovada |
| 3 | Criador limpo com stop curto | 3 (+1 abertas) | 0 / 3 | 0% | 100% | +0,0% / -6,4% | -0,0073 | 0,0120 | **-0,0193** | -0,019 / +0,000 | 0,019 | reprovada |
| 4 | Nascimento evoluído (original, referência) | 4 (+1 abertas) | 0 / 4 | 0% | 100% | +0,0% / -5,6% | -0,0064 | 0,0160 | **-0,0224** | -0,019 / -0,003 | 0,022 | reprovada |
| 5 | Nascimento ajustado | 3 | 1 / 2 | 33% | 82% | +4,7% / -21,2% | -0,0261 | 0,0116 | **-0,0377** | -0,042 / +0,005 | 0,042 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 5 (+2 abertas) | 0 / 5 | 0% | 100% | +0,0% / -11,9% | -0,0401 | 0,0195 | **-0,0596** | -0,055 / -0,005 | 0,060 | reprovada |
| 7 | Nascimento evoluído sem saída do criador | 4 (+1 abertas) | 1 / 3 | 25% | 78% | +6,5% / -23,4% | -0,0483 | 0,0153 | **-0,0636** | -0,070 / +0,007 | 0,070 | reprovada |
| 8 | Recuo rápido ajustado | 6 | 1 / 5 | 17% | 51% | +16,0% / -16,8% | -0,0448 | 0,0234 | **-0,0682** | -0,056 / -0,012 | 0,084 | reprovada |
| 9 | Sniper deixa correr | 9 | 1 / 8 | 11% | 27% | +41,7% / -15,5% | -0,0466 | 0,0355 | **-0,0820** | -0,048 / -0,034 | 0,082 | reprovada |
| 10 | Sniper paciente | 9 | 1 / 8 | 11% | 28% | +40,0% / -15,5% | -0,0483 | 0,0354 | **-0,0838** | -0,050 / -0,034 | 0,084 | reprovada |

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

