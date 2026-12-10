# Peneira de estratégias — 09/12/2026, 18:07:01 até 22:37:33 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 64 (+1 abertas) | 32 / 32 | 50% | 59% | +14,6% / -20,8% | +0,0616 | 0,2589 | **-0,1974** | +0,018 / -0,215 | 0,385 | reprovada |
| 2 | Sniper paciente | 50 (+1 abertas) | 10 / 40 | 20% | 34% | +19,7% / -10,3% | -0,0129 | 0,2013 | **-0,2142** | -0,057 / -0,157 | 0,214 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 75 (+1 abertas) | 37 / 38 | 49% | 60% | +14,8% / -22,4% | -0,0030 | 0,3022 | **-0,3051** | -0,092 / -0,213 | 0,436 | reprovada |
| 4 | Nascimento ajustado | 57 | 20 / 37 | 35% | 53% | +14,0% / -15,9% | -0,0810 | 0,2283 | **-0,3093** | -0,235 / -0,074 | 0,366 | reprovada |
| 5 | Controle (compra qualquer lançamento) | 74 | 23 / 51 | 31% | 47% | +21,4% / -19,3% | -0,1955 | 0,2948 | **-0,4904** | -0,260 / -0,230 | 0,530 | reprovada |
| 6 | Nascimento evoluído sem saída do criador | 67 (+1 abertas) | 27 / 40 | 40% | 62% | +13,7% / -22,2% | -0,2538 | 0,2656 | **-0,5195** | -0,212 / -0,307 | 0,530 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

