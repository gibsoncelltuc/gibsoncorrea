# Peneira de estratégias — 09/12/2026, 08:09:43 até 13:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Hype original (referência) | 39 | 16 / 23 | 41% | 48% | +9,2% / -8,7% | +0,0336 | 0,0854 | **-0,0518** | -0,067 / +0,015 | 0,089 | reprovada |
| 2 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 3 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 4 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 5 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 6 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 7 | Hype recuo raso | 44 | 14 / 30 | 32% | 49% | +9,3% / -9,0% | -0,0455 | 0,0957 | **-0,1412** | -0,160 / +0,019 | 0,161 | reprovada |
| 8 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 9 | Hype com stop móvel | 43 | 14 / 29 | 33% | 58% | +6,3% / -8,7% | -0,0705 | 0,0933 | **-0,1638** | -0,110 / -0,053 | 0,164 | reprovada |
| 10 | Recuo rápido ajustado | 47 | 18 / 29 | 38% | 50% | +19,4% / -19,3% | -0,0194 | 0,1891 | **-0,2085** | -0,152 / -0,056 | 0,208 | reprovada |
| 11 | Recuo com stop móvel | 48 | 21 / 27 | 44% | 58% | +15,5% / -21,8% | -0,0689 | 0,1922 | **-0,2611** | -0,123 / -0,138 | 0,261 | reprovada |
| 12 | Graduação | 14 | 0 / 14 | 0% | 100% | +0,0% / -25,7% | -0,3085 | 0,0511 | **-0,3596** | -0,233 / -0,127 | 0,360 | reprovada |
| 13 | Graduação com stop móvel | 50 | 16 / 34 | 32% | 67% | +7,4% / -14,9% | -0,1884 | 0,1982 | **-0,3866** | -0,168 / -0,219 | 0,387 | reprovada |
| 14 | Fluxo forte curto | 80 | 14 / 66 | 18% | 51% | +9,2% / -9,4% | -0,1722 | 0,3194 | **-0,4916** | -0,301 / -0,190 | 0,492 | reprovada |
| 15 | Recuo longo com stop móvel | 28 | 3 / 25 | 11% | 59% | +15,3% / -22,2% | -0,4032 | 0,1059 | **-0,5091** | -0,217 / -0,292 | 0,509 | reprovada |
| 16 | Momento com stop móvel largo | 154 | 66 / 88 | 43% | 52% | +20,1% / -21,4% | +0,0667 | 0,6217 | **-0,5550** | +0,178 / -0,733 | 0,908 | reprovada |
| 17 | Momento ajustado | 126 | 37 / 89 | 29% | 48% | +14,2% / -13,2% | -0,1467 | 0,5052 | **-0,6519** | -0,201 / -0,451 | 0,730 | reprovada |
| 18 | Momento com escada | 135 | 40 / 95 | 30% | 43% | +23,5% / -18,0% | -0,2307 | 0,5400 | **-0,7708** | -0,299 / -0,472 | 0,903 | reprovada |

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
- **Recuo rápido ajustado** — mesma entrada do Recuo rápido; stop mais curto (−12% em vez de −20%, a perda média era −24%), alvo +15%, até 5 min; não sai só pelo criador
- **Recuo longo com stop móvel** — mesma entrada do Recuo longo; stop −15%; depois de +20% sai se devolver 12% do pico; até 15 min
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações
- **Hype original (referência)** — o Hype de ontem: recuo de 6–14% do topo de 15 min no radar diário; alvo +6%, stop −7%, até 15 min
- **Momento ajustado** — força de compra mais cedo (12+ compras e 3+ SOL em 30 s, preço só +5% a +25%); stop −10%; depois de +10% sai se devolver 8%; até 5 min

