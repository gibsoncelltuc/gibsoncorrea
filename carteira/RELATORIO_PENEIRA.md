# Peneira de estratégias — 09/12/2026, 08:09:43 até 11:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 2 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 3 | Hype original (referência) | 26 (+1 abertas) | 9 / 17 | 35% | 49% | +9,4% / -9,1% | -0,0124 | 0,0566 | **-0,0691** | -0,033 / -0,036 | 0,089 | reprovada |
| 4 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 5 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 6 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 7 | Momento com stop móvel largo | 131 (+1 abertas) | 62 / 69 | 47% | 49% | +20,7% / -20,2% | +0,4272 | 0,5352 | **-0,1080** | +0,110 / -0,218 | 0,461 | reprovada |
| 8 | Hype com stop móvel | 29 (+2 abertas) | 9 / 20 | 31% | 56% | +7,4% / -9,5% | -0,0615 | 0,0628 | **-0,1243** | -0,042 / -0,083 | 0,132 | reprovada |
| 9 | Hype recuo raso | 27 | 7 / 20 | 26% | 50% | +10,9% / -10,9% | -0,0838 | 0,0583 | **-0,1421** | -0,124 / -0,018 | 0,160 | reprovada |
| 10 | Recuo rápido ajustado | 39 | 16 / 23 | 41% | 50% | +20,6% / -20,6% | +0,0131 | 0,1574 | **-0,1443** | -0,139 / -0,005 | 0,153 | reprovada |
| 11 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 12 | Recuo com stop móvel | 38 | 19 / 19 | 50% | 63% | +15,0% / -25,6% | -0,0484 | 0,1523 | **-0,2007** | -0,092 / -0,108 | 0,203 | reprovada |
| 13 | Graduação com stop móvel | 32 | 12 / 20 | 38% | 67% | +7,7% / -15,4% | -0,0872 | 0,1274 | **-0,2147** | -0,110 / -0,105 | 0,224 | reprovada |
| 14 | Graduação | 9 | 0 / 9 | 0% | 100% | +0,0% / -28,6% | -0,2255 | 0,0324 | **-0,2578** | -0,197 / -0,061 | 0,258 | reprovada |
| 15 | Momento ajustado | 99 | 32 / 67 | 32% | 43% | +15,7% / -12,0% | +0,0982 | 0,4006 | **-0,3024** | -0,162 / -0,140 | 0,380 | reprovada |
| 16 | Fluxo forte curto | 63 | 12 / 51 | 19% | 49% | +9,5% / -9,2% | -0,1019 | 0,2521 | **-0,3540** | -0,209 / -0,145 | 0,354 | reprovada |
| 17 | Recuo longo com stop móvel | 20 | 2 / 18 | 10% | 67% | +10,6% / -21,2% | -0,2851 | 0,0757 | **-0,3608** | -0,184 / -0,177 | 0,361 | reprovada |
| 18 | Momento com escada | 110 | 36 / 74 | 33% | 42% | +25,5% / -18,1% | +0,0180 | 0,4436 | **-0,4255** | -0,300 / -0,126 | 0,558 | reprovada |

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

