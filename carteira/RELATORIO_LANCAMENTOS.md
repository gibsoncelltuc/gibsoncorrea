# Peneira de estratégias — 09/12/2026, 18:07:01 até 20:57:01 (parcial)

6 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nascimento com criador limpo | 46 | 23 / 23 | 50% | 55% | +18,1% / -21,8% | +0,1015 | 0,1871 | **-0,0856** | +0,153 / -0,239 | 0,273 | reprovada |
| 2 | Sniper paciente | 39 | 9 / 30 | 23% | 31% | +21,6% / -9,6% | +0,0633 | 0,1582 | **-0,0949** | -0,084 / -0,011 | 0,107 | reprovada |
| 3 | Nascimento evoluído (original, referência) | 56 | 27 / 29 | 48% | 58% | +17,2% / -23,7% | +0,0036 | 0,2257 | **-0,2221** | +0,088 / -0,310 | 0,353 | reprovada |
| 4 | Nascimento ajustado | 42 | 15 / 27 | 36% | 57% | +12,4% / -16,5% | -0,0915 | 0,1677 | **-0,2591** | -0,098 / -0,161 | 0,274 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 50 | 20 / 30 | 40% | 58% | +17,1% / -23,7% | -0,1708 | 0,1985 | **-0,3693** | -0,013 / -0,357 | 0,380 | reprovada |
| 6 | Controle (compra qualquer lançamento) | 59 | 20 / 39 | 34% | 50% | +21,3% / -20,9% | -0,1544 | 0,2351 | **-0,3895** | -0,256 / -0,134 | 0,430 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações

