# Peneira de estratégias — 09/12/2026, 08:09:43 até 08:19:43 (parcial)

12 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 3 (+1 abertas) | 2 / 1 | 67% | 35% | +37,0% / -20,1% | +0,0672 | 0,0132 | **+0,0540** | +0,002 / +0,052 | 0,020 | positiva, mas instável/pouca amostra |
| 2 | Momento com escada | 3 (+1 abertas) | 2 / 1 | 67% | 34% | +31,5% / -16,2% | +0,0599 | 0,0131 | **+0,0468** | +0,000 / +0,047 | 0,016 | positiva, mas instável/pouca amostra |
| 3 | Graduação | 0 | 0 / 0 | 0% | - | +0,0% / 0,0% | +0,0000 | 0,0000 | **+0,0000** | +0,000 / +0,000 | 0,000 | não operou |
| 4 | Hype com stop móvel | 0 (+1 abertas) | 0 / 0 | 0% | - | +0,0% / 0,0% | +0,0000 | 0,0000 | **+0,0000** | +0,000 / +0,000 | 0,000 | não operou |
| 5 | Graduação com stop móvel | 1 | 0 / 1 | 0% | 100% | +0,0% / -4,0% | +0,0001 | 0,0040 | **-0,0040** | +0,000 / -0,004 | 0,004 | reprovada |
| 6 | Hype recuo raso | 1 (+1 abertas) | 0 / 1 | 0% | 100% | +0,0% / -6,3% | -0,0041 | 0,0021 | **-0,0063** | +0,000 / -0,006 | 0,006 | reprovada |
| 7 | Fluxo forte curto | 3 | 0 / 3 | 0% | 100% | +0,0% / -7,1% | -0,0093 | 0,0119 | **-0,0213** | +0,000 / -0,021 | 0,021 | reprovada |
| 8 | Controle (compra qualquer lançamento) | 3 | 1 / 2 | 33% | 43% | +42,5% / -32,0% | -0,0096 | 0,0119 | **-0,0215** | -0,023 / +0,001 | 0,041 | reprovada |
| 9 | Nascimento evoluído sem saída do criador | 1 | 0 / 1 | 0% | 100% | +0,0% / -22,7% | -0,0190 | 0,0037 | **-0,0227** | -0,023 / +0,000 | 0,023 | reprovada |
| 10 | Nascimento com criador limpo | 1 | 0 / 1 | 0% | 100% | +0,0% / -22,7% | -0,0190 | 0,0037 | **-0,0227** | -0,023 / +0,000 | 0,023 | reprovada |
| 11 | Recuo com stop móvel | 2 | 0 / 2 | 0% | 100% | +0,0% / -16,3% | -0,0250 | 0,0076 | **-0,0327** | +0,000 / -0,033 | 0,033 | reprovada |
| 12 | Sniper paciente | 3 | 0 / 3 | 0% | 100% | +0,0% / -26,1% | -0,0674 | 0,0109 | **-0,0783** | -0,023 / -0,056 | 0,078 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Graduação** — moeda já com 250–385 SOL de valor na curva (70–95% do caminho para se formar), +1 SOL líquido em 30 s; alvo +25%, stop −10%, até 10 min
- **Graduação com stop móvel** — curva com 180–385 SOL, +2 SOL líquido em 30 s; stop −12%, depois de +8% sai se devolver 8% do pico, até 15 min
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Momento com escada** — compra força (15+ compras e 4+ SOL em 40 s, preço +8% a +45%); metade a +30%, resto com stop móvel de 25%; stop −15%, até 10 min
- **Momento com stop móvel largo** — mesma entrada de força; sem alvo fixo; stop −20%; depois de +15% sai se devolver 30% do pico; até 15 min
- **Fluxo forte curto** — 10+ compras e 3+ SOL em 20 s com preço só +3% a +20% (ainda não disparou); alvo +12%, stop −6%, até 2 min
- **Recuo com stop móvel** — queda de 20–30% depois de alta de 30–100%; stop −15%; depois de +10% sai se devolver 8%; até 10 min
- **Hype com stop móvel** — radar diário (morno/quente): recuo de 6–14% do topo de 15 min com compras voltando; stop −7%; depois de +4% sai se devolver 4%; até 1 h
- **Hype recuo raso** — radar diário: recuo de 3–11% do topo de 15 min com compras voltando; alvo +5%, stop −5%, até 30 min
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso

