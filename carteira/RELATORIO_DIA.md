# Peneira de estratégias — 10/12/2026, 09:07:05 até 11:37:05 (parcial)

10 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 53 | 23 / 30 | 43% | 47% | +26,2% / -23,3% | +0,1188 | 0,2156 | **-0,0968** | +0,100 / -0,197 | 0,244 | reprovada |
| 2 | Criador limpo com stop curto | 23 | 4 / 19 | 17% | 31% | +22,4% / -10,2% | -0,0121 | 0,0925 | **-0,1045** | +0,006 / -0,111 | 0,125 | reprovada |
| 3 | Recuo rápido ajustado | 10 | 1 / 9 | 10% | 47% | +16,0% / -14,2% | -0,0724 | 0,0390 | **-0,1114** | -0,086 / -0,026 | 0,127 | reprovada |
| 4 | Nascimento ajustado | 23 | 4 / 19 | 17% | 39% | +18,8% / -12,2% | -0,0654 | 0,0916 | **-0,1570** | -0,070 / -0,087 | 0,157 | reprovada |
| 5 | Sniper paciente | 27 | 3 / 24 | 11% | 33% | +27,5% / -13,5% | -0,1351 | 0,1065 | **-0,2416** | -0,153 / -0,088 | 0,242 | reprovada |
| 6 | Sniper deixa correr | 28 | 3 / 25 | 11% | 27% | +38,2% / -14,3% | -0,1325 | 0,1105 | **-0,2430** | -0,152 / -0,091 | 0,243 | reprovada |
| 7 | Controle (compra qualquer lançamento) | 36 | 7 / 29 | 19% | 39% | +28,5% / -18,4% | -0,1912 | 0,1418 | **-0,3330** | -0,168 / -0,165 | 0,333 | reprovada |
| 8 | Nascimento evoluído sem saída do criador | 42 | 13 / 29 | 31% | 50% | +22,3% / -22,4% | -0,1955 | 0,1659 | **-0,3614** | -0,194 / -0,168 | 0,361 | reprovada |
| 9 | Nascimento com criador limpo | 18 | 3 / 15 | 17% | 83% | +5,2% / -25,6% | -0,3003 | 0,0674 | **-0,3677** | -0,102 / -0,266 | 0,368 | reprovada |
| 10 | Nascimento evoluído (original, referência) | 31 | 8 / 23 | 26% | 80% | +4,9% / -20,0% | -0,3024 | 0,1197 | **-0,4221** | -0,102 / -0,320 | 0,422 | reprovada |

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

