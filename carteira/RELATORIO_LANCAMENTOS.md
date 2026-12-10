# Peneira de estratégias — 09/12/2026, 18:07:01 até 21:37:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 53 | 26 / 27 | 49% | 55% | +17,0% / -21,0% | +0,0912 | 0,2151 | **-0,1240** | +0,155 / -0,279 | 0,312 | reprovada |
| 2 | Sniper paciente | 45 | 10 / 35 | 22% | 32% | +19,7% / -9,3% | +0,0525 | 0,1822 | **-0,1297** | -0,107 / -0,022 | 0,130 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 64 | 31 / 33 | 48% | 58% | +16,8% / -22,8% | +0,0266 | 0,2583 | **-0,2317** | +0,098 / -0,330 | 0,362 | reprovada |
| 4 | Nascimento ajustado | 51 | 18 / 33 | 35% | 54% | +13,1% / -15,3% | -0,0648 | 0,2044 | **-0,2692** | -0,110 / -0,159 | 0,284 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 56 | 22 / 34 | 39% | 59% | +15,9% / -22,4% | -0,1905 | 0,2224 | **-0,4128** | -0,028 / -0,385 | 0,423 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 69 | 23 / 46 | 33% | 49% | +21,4% / -20,3% | -0,1686 | 0,2751 | **-0,4438** | -0,223 / -0,220 | 0,484 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

