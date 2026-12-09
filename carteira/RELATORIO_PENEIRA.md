# Peneira de estratégias — 09/12/2026, 08:09:43 até 12:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 2 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 3 | Hype original (referência) | 32 | 12 / 20 | 38% | 51% | +8,1% / -8,4% | -0,0014 | 0,0698 | **-0,0712** | -0,062 / -0,009 | 0,089 | reprovada |
| 4 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 5 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 6 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 7 | Recuo rápido ajustado | 40 | 17 / 23 | 43% | 51% | +19,7% / -20,6% | +0,0226 | 0,1616 | **-0,1390** | -0,139 / +0,000 | 0,153 | reprovada |
| 8 | Hype com stop móvel | 34 (+1 abertas) | 10 / 24 | 29% | 57% | +6,6% / -8,7% | -0,0685 | 0,0737 | **-0,1422** | -0,095 / -0,047 | 0,142 | reprovada |
| 9 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 10 | Hype recuo raso | 33 (+2 abertas) | 8 / 25 | 24% | 49% | +10,2% / -9,7% | -0,0899 | 0,0713 | **-0,1612** | -0,150 / -0,012 | 0,161 | reprovada |
| 11 | Recuo com stop móvel | 39 | 19 / 20 | 49% | 62% | +15,0% / -24,4% | -0,0472 | 0,1563 | **-0,2035** | -0,092 / -0,111 | 0,204 | reprovada |
| 12 | Momento com stop móvel largo | 140 | 64 / 76 | 46% | 50% | +20,4% / -20,2% | +0,3416 | 0,5700 | **-0,2284** | +0,076 / -0,305 | 0,582 | reprovada |
| 13 | Graduação com stop móvel | 34 | 13 / 21 | 38% | 68% | +7,2% / -15,6% | -0,0972 | 0,1353 | **-0,2326** | -0,170 / -0,062 | 0,233 | reprovada |
| 14 | Graduação | 9 | 0 / 9 | 0% | 100% | +0,0% / -28,6% | -0,2255 | 0,0324 | **-0,2578** | -0,208 / -0,049 | 0,258 | reprovada |
| 15 | Recuo longo com stop móvel | 20 | 2 / 18 | 10% | 67% | +10,6% / -21,2% | -0,2851 | 0,0757 | **-0,3608** | -0,184 / -0,177 | 0,361 | reprovada |
| 16 | Momento ajustado | 106 | 33 / 73 | 31% | 44% | +15,3% / -12,2% | +0,0423 | 0,4279 | **-0,3855** | -0,192 / -0,194 | 0,463 | reprovada |
| 17 | Fluxo forte curto | 73 | 14 / 59 | 19% | 50% | +9,2% / -9,2% | -0,1226 | 0,2920 | **-0,4146** | -0,224 / -0,191 | 0,415 | reprovada |
| 18 | Momento com escada | 118 | 38 / 80 | 32% | 42% | +24,4% / -18,0% | -0,0373 | 0,4748 | **-0,5121** | -0,277 / -0,235 | 0,645 | reprovada |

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

