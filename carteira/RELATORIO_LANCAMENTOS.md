# Peneira de estratégias — 09/12/2026, 18:07:01 até 19:37:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 23 | 14 / 9 | 61% | 38% | +20,3% / -12,2% | +0,2716 | 0,0974 | **+0,1743** | +0,007 / +0,167 | 0,085 | **PROMISSORA** |
| 2 | Nascimento evoluído (original, referência) | 28 | 16 / 12 | 57% | 46% | +19,3% / -16,7% | +0,2258 | 0,1167 | **+0,1091** | -0,050 / +0,159 | 0,164 | positiva, mas instável/pouca amostra |
| 3 | Nascimento evoluído sem saída do criador | 24 | 11 / 13 | 46% | 49% | +19,8% / -19,1% | +0,0680 | 0,0979 | **-0,0299** | -0,152 / +0,122 | 0,162 | reprovada |
| 4 | Nascimento ajustado | 28 | 12 / 16 | 43% | 54% | +12,2% / -14,3% | +0,0305 | 0,1134 | **-0,0828** | -0,022 / -0,060 | 0,113 | reprovada |
| 5 | Sniper paciente | 23 | 4 / 19 | 17% | 31% | +22,5% / -9,9% | -0,0062 | 0,0926 | **-0,0988** | -0,074 / -0,025 | 0,099 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 32 | 9 / 23 | 28% | 50% | +19,3% / -19,3% | -0,1432 | 0,1265 | **-0,2697** | -0,143 / -0,127 | 0,331 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

