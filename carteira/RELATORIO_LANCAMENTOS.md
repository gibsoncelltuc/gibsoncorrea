# Peneira de estratégias — 09/12/2026, 18:07:01 até 18:17:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento evoluído (original, referência) | 5 | 4 / 1 | 80% | 42% | +15,0% / -10,9% | +0,0703 | 0,0214 | **+0,0490** | +0,018 / +0,031 | 0,011 | positiva, mas instável/pouca amostra |
| 2 | Nascimento com criador limpo | 4 | 3 / 1 | 75% | 47% | +12,4% / -10,9% | +0,0433 | 0,0169 | **+0,0264** | +0,018 / +0,009 | 0,011 | positiva, mas instável/pouca amostra |
| 3 | Nascimento ajustado | 5 | 3 / 2 | 60% | 47% | +12,4% / -11,0% | +0,0359 | 0,0208 | **+0,0151** | -0,008 / +0,023 | 0,012 | positiva, mas instável/pouca amostra |
| 4 | Nascimento evoluído sem saída do criador | 5 | 3 / 2 | 60% | 64% | +7,5% / -13,1% | +0,0166 | 0,0204 | **-0,0038** | -0,026 / +0,022 | 0,026 | reprovada |
| 5 | Controle (compra qualquer lançamento) | 4 | 0 / 4 | 0% | 100% | +0,0% / -8,0% | -0,0162 | 0,0158 | **-0,0321** | -0,032 / +0,000 | 0,032 | reprovada |
| 6 | Sniper paciente | 6 | 0 / 6 | 0% | 100% | +0,0% / -5,7% | -0,0103 | 0,0240 | **-0,0343** | -0,034 / -0,000 | 0,034 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

