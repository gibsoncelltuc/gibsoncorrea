# Peneira de estratégias — 09/12/2026, 08:09:43 até 14:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Recuo rápido ajustado | 61 | 26 / 35 | 43% | 45% | +22,9% / -18,4% | +0,1996 | 0,2492 | **-0,0496** | -0,152 / +0,102 | 0,208 | reprovada |
| 2 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 3 | Hype original (referência) | 43 (+1 abertas) | 18 / 25 | 42% | 50% | +8,6% / -8,7% | +0,0313 | 0,0941 | **-0,0628** | -0,067 / +0,004 | 0,089 | reprovada |
| 4 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 6 | Recuo com stop móvel | 58 | 25 / 33 | 43% | 47% | +22,8% / -20,0% | +0,1453 | 0,2362 | **-0,0909** | -0,199 / +0,108 | 0,261 | reprovada |
| 7 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 8 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 9 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 10 | Hype recuo raso | 49 (+1 abertas) | 15 / 34 | 31% | 49% | +9,1% / -8,8% | -0,0552 | 0,1065 | **-0,1618** | -0,119 / -0,043 | 0,162 | reprovada |
| 11 | Hype com stop móvel | 48 (+1 abertas) | 16 / 32 | 33% | 60% | +5,6% / -8,5% | -0,0794 | 0,1041 | **-0,1836** | -0,116 / -0,068 | 0,184 | reprovada |
| 12 | Recuo longo com stop móvel | 39 | 7 / 32 | 18% | 28% | +53,2% / -21,1% | -0,1493 | 0,1546 | **-0,3039** | -0,338 / +0,034 | 0,521 | reprovada |
| 13 | Graduação | 16 | 1 / 15 | 6% | 49% | +26,3% / -25,0% | -0,2892 | 0,0595 | **-0,3487** | -0,258 / -0,091 | 0,375 | reprovada |
| 14 | Graduação com stop móvel | 58 | 18 / 40 | 31% | 63% | +8,7% / -14,9% | -0,2072 | 0,2301 | **-0,4374** | -0,215 / -0,223 | 0,437 | reprovada |
| 15 | Fluxo forte curto | 100 | 18 / 82 | 18% | 43% | +12,3% / -9,5% | -0,1536 | 0,4003 | **-0,5539** | -0,345 / -0,209 | 0,554 | reprovada |
| 16 | Momento com stop móvel largo | 184 | 80 / 104 | 43% | 52% | +19,6% / -21,6% | +0,0699 | 0,7426 | **-0,6728** | -0,042 / -0,631 | 1,026 | reprovada |
| 17 | Momento com escada | 151 | 46 / 105 | 30% | 41% | +25,4% / -17,9% | -0,1061 | 0,6066 | **-0,7127** | -0,409 / -0,303 | 1,017 | reprovada |
| 18 | Momento ajustado | 145 | 43 / 102 | 30% | 47% | +15,5% / -13,6% | -0,1374 | 0,5819 | **-0,7193** | -0,288 / -0,431 | 0,841 | reprovada |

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

